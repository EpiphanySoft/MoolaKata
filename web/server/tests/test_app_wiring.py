"""The server's own parts wired to it when it is made (moolakata/app.py)."""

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
