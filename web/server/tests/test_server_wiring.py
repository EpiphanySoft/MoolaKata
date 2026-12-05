"""The server object (moolakata/app.py): its parts wired when it is made, and what it reads
from Settings for the navigation, the uploads and the address ranges."""

import datetime as dt

from moolakata.app import Server


def test_a_job_that_ends_tells_its_user_alone_on_the_live_stream(config, monkeypatch):
    """S13.7.7, S12.6: long work's end, done or failed, is announced on the live stream of the
    user who started it, with the job's id and state; not its start. The stream is stood in
    for: what it is told is the rule."""
    server = Server(config=config)
    told = []
    monkeypatch.setattr(server.events, "publish", lambda *a, **kw: told.append((a, kw)))
    done = server.jobs.create("import", "User_ann")
    failed = server.jobs.create("export", "User_bob")
    server.jobs.update(done, state="running")
    server.jobs.update(done, state="done", progress=1.0)
    server.jobs.update(failed, state="failed", error={"code": "failed", "message": "OSError"})
    assert told == [
        (("job", {"id": done.id, "state": "done"}), {"users": ["User_ann"]}),
        (("job", {"id": failed.id, "state": "failed"}), {"users": ["User_bob"]}),
    ]


def test_a_locked_servers_mailer_has_no_queue_to_read(config):
    """S15.4.1: while the server is locked its database isn't open, so the mail queue reads
    as empty rather than failing."""
    server = Server(config=config)
    mailer = server.services.mailer
    assert server.store is None
    assert mailer.db() is None
    assert (mailer.waiting(), mailer.set_aside(), mailer.expire()) == ([], 0, 0)


MB = 1024 * 1024


def test_the_navigation_counts_unbought_occasions_in_lead_and_sign_ups_for_admins(
    server, admin_client
):
    """S12.1, S12.2, S7.7.3, S10.1.4.2: the navigation's badges, by entry: Gifts counts the
    caller's own occasions inside their lead time with nothing bought or given for them yet
    (an idea or a plan isn't enough), Users and Groups the sign-up requests waiting, for an
    admin alone; an entry with none has no badge."""
    from conftest import make_user, sign_in
    from edits import make
    from test_auth_edges import _waiting

    from moolakata import clock

    clock.fix(dt.datetime(2026, 10, 11, 12, tzinfo=dt.UTC))
    try:
        make_user(server, "jane")
        jane = sign_in(server, "jane")

        def plan(c, name, month, day, *gifts):
            r = make(c, "GfPln", name=name, sex="female", birthMonth=month, birthDay=day)
            assert r.status_code == 200, r.text
            who = r.json()["personId"]
            for status in gifts:
                r = make(c, "Gift", description=status, people=[who],
                         status=status, occasion="birthday", occasionYear=2026)  # fmt: skip
                assert r.status_code == 200, r.text

        plan(jane, "Ann Lee", 10, 20, "idea", "planned")  # 9 days: counts
        plan(jane, "Bea Lee", 10, 25)  # 14 days, the lead's last: counts
        plan(jane, "Cat Lee", 10, 22, "idea", "bought")  # bought: done
        plan(jane, "Dee Lee", 10, 21, "given")  # given: done
        plan(jane, "Gus Lee", 10, 23, "planned")  # 12 days, planned only: counts
        plan(jane, "Eve Lee", 10, 26)  # 15 days: not yet in its lead
        plan(admin_client, "Fay Lee", 10, 13)  # the admin's own, not Jane's
        assert jane.get("/ui/api/badges").json() == {"gifts": 3}
        assert admin_client.get("/ui/api/badges").json() == {"gifts": 1}
        _waiting(server, "gail", "gail@lee.family")
        _waiting(server, "hope", "hope@lee.family")
        assert admin_client.get("/ui/api/badges").json() == {"gifts": 1, "users and groups": 2}
        assert jane.get("/ui/api/badges").json() == {"gifts": 3}
    finally:
        clock.fix(None)


def test_a_request_may_carry_a_file_of_the_largest_size_settings_allow(server):
    """S13.7.6, S16.8, S16.10: an upload's cap holds a file of the larger of the import and
    receipt limits, and the connector's a file of the import limit, each with the form
    around it. How much room the form gets is the code's choice, so only the file's is
    asserted."""
    from moolakata import settings

    with server.db.tx(unscoped="test") as s:
        settings.put(s, "importMaxMb", 3, None)
        settings.put(s, "receiptMaxMb", 5, None)
    assert server.upload_cap() > 5 * MB
    assert server.import_cap() > 3 * MB
    with server.db.tx(unscoped="test") as s:
        settings.put(s, "importMaxMb", 7, None)
    assert server.upload_cap() > 7 * MB


def test_an_uploads_session_is_its_users_while_it_lasts(server):
    """S13.7.6: an upload's session is read from its cookie before its body: the signed-in
    user's while the session lasts, nobody's once it has gone idle or for a token that is
    none."""
    from conftest import make_user, sign_in

    from moolakata import clock
    from moolakata.auth.sessions import COOKIE

    make_user(server, "jane")
    jane = sign_in(server, "jane")
    token = jane.cookies.get(COOKIE)
    me = jane.get("/ui/api/session").json()["user"]["id"]
    assert server.session_user(token) == me
    assert server.session_user("not a session") is None
    clock.fix(dt.datetime.now(dt.UTC) + dt.timedelta(hours=8, minutes=1))
    try:
        assert server.session_user(token) is None
    finally:
        clock.fix(None)


def test_the_apps_allowed_ranges_keep_every_other_address_from_ui_and_mcp(server, admin_client):
    """S16.14: Allowed to use the app guards `/ui` and `/mcp` with it; an address outside
    them is answered as for what doesn't exist, and `/healthz` answers any address. The test
    client calls from no address at all, which no range allows."""
    from conftest import new_client
    from edits import save_settings

    r = save_settings(admin_client, {"networkAppRanges": ["10.0.0.0/8"]})
    assert r.status_code == 200, r.text
    assert server.network_ranges()["app"] == ["10.0.0.0/8"]
    with new_client(server) as c:
        assert c.get("/ui/api/session").status_code == 404
        assert c.post("/mcp", json={}).status_code == 404
        assert c.get("/healthz").status_code == 200
