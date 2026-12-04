"""Applying a linked copy's inbox (requirements S11.4, S11.9.5.3, link-protocol.md §4.3.6):
every waiting change opened and checked, each following the last one applied, then all of them
in one transaction; a failure sets the whole inbox aside and is recorded on the link."""

import datetime as dt

import pytest
from sqlalchemy import select
from test_changes_inbox import _keyed, _peer
from test_copies import setup  # noqa: F401
from test_sealed import signed_change

from moolakata import checkpoints, clock
from moolakata.links import changes, copydb, keys
from moolakata.links import copy as lcopy
from moolakata.store.entities.links import Link, LinkFile

ITEM = {"id": "Acct_1", "kind": "account", "name": "Mom's IRA"}
PREFIX = "A pulled change can't be applied, so everything is asked for: "


@pytest.fixture
def locked(server, setup):  # noqa: F811
    """A link whose copy has its key and is locked, its peer's key named on it, so what is
    enqueued waits in the inbox. The link, the peer's key, and a way to open the copy without
    the unlock's own apply."""
    link_id, admin, jane, _ = setup
    peer = _peer(server, link_id)
    words = " ".join(_keyed(server, admin, link_id))
    with server.db.tx(unscoped="test") as s:  # this server's link key, made on first use
        keys.public_of(s, server.keys.secrets)
    jane_id = jane.get("/ui/api/session").json()["user"]["id"]

    def open_copy():
        with server.db.read(unscoped="test") as s:
            public = s.get(Link, link_id).copyPublicKey
        return server.copies.unlock(
            server.config.data_dir, link_id, public, words, jane_id, clock.now()
        )

    return link_id, peer, open_copy


def _removals(peer, seq, removed: list[str], **more) -> dict:
    """A paused link's change: its registry alone, signed (link-protocol.md §4.3.6)."""
    return changes.sign(
        peer, {"seq": seq, "asOf": clock.now().isoformat(), "removed": removed, **more}
    )


def _items(o) -> list[str]:
    with o.engine.connect() as conn:
        return sorted(conn.execute(select(copydb.Item.c.id)).scalars())


def _applied(o) -> list[tuple]:
    with o.engine.connect() as conn:
        q = select(copydb.Applied.c.seq, copydb.Applied.c.appliedAt).order_by(copydb.Applied.c.seq)
        return [tuple(r) for r in conn.execute(q).all()]


def _link(server, link_id) -> Link:
    with server.db.read(unscoped="test") as s:
        return s.get(Link, link_id)


def _refused(server, link_id) -> str:
    """The apply's refusal, which is also what the link records."""
    with pytest.raises(changes.ChangeError) as e:
        changes.apply(server, link_id)
    link = _link(server, link_id)
    assert link.lastError == PREFIX + str(e.value) and link.needsFull
    assert changes.waiting(server.config.data_dir, link_id) == [], "the inbox is set aside"
    return str(e.value)


def test_an_open_copy_with_nothing_waiting_applies_nothing_and_is_not_used(server, locked):
    # S11.9.4.1: applying is background work, never a person's use of the copy, so it doesn't
    # move the copy's last use even when there is nothing to apply.
    link_id, _, open_copy = locked
    now = [1000.0]
    server.copies.clock = lambda: now[0]
    o = open_copy()
    now[0] += 60
    assert changes.apply(server, link_id) == 0
    assert o.used == 1000.0


def test_an_entry_longer_than_a_chunk_is_read_back_whole(server, locked):
    # The entry beside a change is sealed in chunks of sealed.CHUNK; one longer than a chunk
    # (here a long owner's name in the registry) opens to the bytes written, joined as they are.
    link_id, peer, open_copy = locked
    owner = "C" * (70 * 1024)
    changes.enqueue(
        server,
        link_id,
        signed_change(peer, 1, server, link_id, items=[{**ITEM, "ownerName": owner}]),
    )
    o = open_copy()
    assert changes.apply(server, link_id) == 1
    with o.engine.connect() as conn:
        assert conn.execute(select(copydb.Item.c.ownerName)).scalar_one() == "C" * 120  # §4.2


@pytest.mark.parametrize("extra", ["a field", "a sealed part"])
def test_a_paused_links_removals_holding_anything_more_are_refused(server, locked, extra):
    # link-protocol.md §4.3.6: a paused link's change is its removals and narrowings alone,
    # with no sealed part; either more is refused before any of it is applied.
    link_id, peer, open_copy = locked
    if extra == "a field":
        change = _removals(peer, 1, ["Acct_x"], items=[{"id": "Acct_2", "kind": "account"}])
    else:
        change = _removals(peer, 1, ["Acct_x"], sealed=changes.b64(b"more"))
    changes.enqueue(server, link_id, change, {"registryOnly": True})
    open_copy()
    assert _refused(server, link_id) == "change 1 holds more than removals and narrowings"


def test_this_servers_own_words_are_recorded_whole_however_long(server, locked):
    # S13.7.9 bounds the text a peer chose (here the sequence, 161 digits, under its 200),
    # never this server's own refusal around it, which is recorded as it was raised.
    link_id, peer, open_copy = locked
    seq = 10**160
    changes.enqueue(
        server, link_id, _removals(peer, seq, ["Acct_x"], full=True), {"registryOnly": True}
    )
    open_copy()
    why = _refused(server, link_id)
    assert why == f"change {seq} holds more than removals and narrowings" and len(why) > 200


def test_a_change_numbered_0_doesnt_follow_an_empty_copy(server, locked):
    # S11.9.5.3: each change follows the last applied; a copy with none applied has 0, and a
    # change numbered 0 doesn't follow it.
    link_id, peer, open_copy = locked
    changes.enqueue(server, link_id, signed_change(peer, 0, server, link_id, items=[ITEM]))
    o = open_copy()
    assert _refused(server, link_id) == (
        "change 0 doesn't follow the last one applied (0); if the other server was restored "
        "from a backup, reset the copy"
    )
    assert _items(o) == []


def test_a_sequence_too_long_to_show_is_named_as_not_shown(server, locked):
    # S13.7.9: a peer's text past 200 characters is never quoted; a sequence of 251 digits,
    # sent twice, is refused the second time as "(not shown)".
    link_id, peer, open_copy = locked
    seq = 10**250
    for _ in range(2):
        changes.enqueue(server, link_id, signed_change(peer, seq, server, link_id, items=[ITEM]))
    open_copy()
    assert _refused(server, link_id).startswith(
        "change (not shown) doesn't follow the last one applied ("
    )


def _bad_entry(server, link_id, peer) -> None:
    """A waiting change whose sealed entry isn't one: this server's own words say so."""
    changes.enqueue(server, link_id, signed_change(peer, 1, server, link_id, items=[ITEM]))
    (p,) = changes.waiting(server.config.data_dir, link_id)
    p.with_suffix(changes.ENTRY).write_bytes(b"junk")


def _long_seq(server, link_id, peer) -> None:
    """A change whose sequence isn't a number, and too long to show: Python's words would
    quote 200 characters of it."""
    changes.enqueue(server, link_id, signed_change(peer, "x" * 300, server, link_id, items=[ITEM]))


@pytest.mark.parametrize(
    ("make", "why"), [(_bad_entry, "not a sealed file"), (_long_seq, "ValueError")]
)
def test_another_errors_words_are_recorded_only_as_shown(server, locked, make, why):
    # S13.7.9: an error other than this server's refusals may quote what the peer sent, so
    # its words are kept only as `shown` keeps them, and past that only the error's kind.
    link_id, peer, open_copy = locked
    make(server, link_id, peer)
    open_copy()
    assert _refused(server, link_id) == why


def test_a_change_without_its_entry_sets_the_whole_inbox_aside(server, locked):
    # S11.9.5.3: whatever fails, nothing of the inbox is applied; what of it is there is set
    # aside, the part already gone skipped, and the failure recorded.
    link_id, peer, open_copy = locked
    changes.enqueue(server, link_id, signed_change(peer, 1, server, link_id, items=[ITEM]))
    (p,) = changes.waiting(server.config.data_dir, link_id)
    p.with_suffix(changes.ENTRY).unlink()
    o = open_copy()
    assert _refused(server, link_id).startswith("[Errno 2] No such file or directory")
    aside = lcopy.folder(server.config.data_dir, link_id) / "set-aside"
    assert sorted(x.name for x in aside.iterdir()) == ["0000000001.mks"]
    assert _items(o) == []


def _with_file(peer, seq, server, link_id, fid) -> dict:
    f = {"id": fid, "itemId": ITEM["id"], "sha256": "0" * 64, "length": 3}
    return signed_change(peer, seq, server, link_id, items=[ITEM], files=[f])


def test_every_receipt_not_arrived_is_asked_for_once_from_every_change(server, locked):
    # S11.4: a receipt whose file isn't there is one not yet arrived, asked for again: from
    # each change applied together, and never twice for one already asked for.
    link_id, peer, open_copy = locked
    with server.db.tx(unscoped="test") as s:
        s.add(LinkFile(linkId=link_id, fileId="F1", missedAt=clock.now()))
    changes.enqueue(
        server, link_id, _with_file(peer, 1, server, link_id, "F2"), {"fileNames": {"F2": "r2"}}
    )
    changes.enqueue(
        server, link_id, _with_file(peer, 2, server, link_id, "F1"), {"fileNames": {"F1": "r1"}}
    )
    open_copy()
    assert changes.apply(server, link_id) == 2
    with server.db.read(unscoped="test") as s:
        missed = s.scalars(select(LinkFile.fileId).where(LinkFile.linkId == link_id)).all()
    assert sorted(missed) == ["F1", "F2"]


def test_a_receipt_already_gone_from_the_disk_is_removed_without_fault(server, locked):
    # S11.4: a receipt the change removes is deleted with its row; one whose file is already
    # gone (whatever took it) leaves only its row to delete.
    link_id, peer, open_copy = locked
    receipts = lcopy.private(server.config.data_dir, link_id, "receipts")
    (receipts / "r1").write_bytes(b"abc")
    changes.enqueue(
        server, link_id, _with_file(peer, 1, server, link_id, "F1"), {"fileNames": {"F1": "r1"}}
    )
    o = open_copy()
    assert changes.apply(server, link_id) == 1
    with o.engine.connect() as conn:
        assert conn.execute(select(copydb.File.c.fileName)).scalars().all() == ["r1"]
    (receipts / "r1").unlink()
    changes.enqueue(
        server, link_id, signed_change(peer, 2, server, link_id, items=[ITEM], filesRemoved=["F1"])
    )
    assert changes.waiting(server.config.data_dir, link_id) == [], "applied as it arrived"
    with o.engine.connect() as conn:
        assert conn.execute(select(copydb.File.c.id)).all() == []


T1 = dt.datetime(2026, 3, 2, 9, 0, tzinfo=dt.UTC)


def test_a_paused_links_removals_are_no_applied_change(server, locked, monkeypatch):
    # link-protocol.md §4.3.6: a paused link's removals carry the sequence of the last change
    # sent, which they don't move: the copy's record of that change stays as it was applied.
    link_id, peer, open_copy = locked
    monkeypatch.setattr(clock, "_fixed", T1)
    o = open_copy()
    changes.enqueue(server, link_id, signed_change(peer, 1, server, link_id, items=[ITEM]))
    monkeypatch.setattr(clock, "_fixed", T1 + dt.timedelta(hours=1))
    changes.enqueue(server, link_id, _removals(peer, 1, ["Acct_1"]), {"registryOnly": True})
    assert changes.waiting(server.config.data_dir, link_id) == [], "applied as it arrived"
    assert _items(o) == []
    assert _applied(o) == [(1, T1.isoformat())]


def test_a_change_after_a_paused_links_removals_is_applied_with_them(server, locked):
    # link-protocol.md §4.3.6: the next change follows the one before the removals, and an
    # inbox holding both applies both, in order.
    link_id, peer, open_copy = locked
    changes.enqueue(server, link_id, signed_change(peer, 1, server, link_id, items=[ITEM]))
    changes.enqueue(server, link_id, _removals(peer, 1, ["Acct_1"]), {"registryOnly": True})
    two = {"id": "Acct_2", "kind": "account", "name": "Dad's IRA"}
    changes.enqueue(server, link_id, signed_change(peer, 2, server, link_id, items=[two]))
    o = open_copy()
    assert changes.apply(server, link_id) == 3
    assert _items(o) == ["Acct_2"]
    assert [seq for seq, _ in _applied(o)] == [1, 2]


def test_the_sequence_recorded_is_the_sources(server, locked):
    # S11.9.5.3: the sequence is the source's, whatever it starts at, so a change numbered
    # below it is refused next.
    link_id, peer, open_copy = locked
    changes.enqueue(server, link_id, signed_change(peer, 7, server, link_id, items=[ITEM]))
    o = open_copy()
    assert changes.apply(server, link_id) == 1
    assert [seq for seq, _ in _applied(o)] == [7]
    with pytest.raises(
        changes.ChangeError, match=r"^change 6 doesn't follow the last one applied \(7\)"
    ):
        changes.enqueue(server, link_id, signed_change(peer, 6, server, link_id, items=[ITEM]))


def test_a_second_apply_meanwhile_leaves_the_first_nothing_to_fault(server, locked, monkeypatch):
    # S17.5.10: an unlock's apply and a pull's can run at once on one inbox; the one that
    # finishes second finds the inbox's files already deleted, and that is no failure.
    link_id, peer, open_copy = locked
    changes.enqueue(server, link_id, signed_change(peer, 1, server, link_id, items=[ITEM]))
    o = open_copy()
    ran = []

    def second():
        if not ran:
            ran.append(None)  # once: the second apply passes this point too
            ran[0] = changes.apply(server, link_id)

    monkeypatch.setitem(checkpoints.HOOKS, "apply.opened", second)
    assert changes.apply(server, link_id) == 1
    assert ran == [1]
    assert changes.waiting(server.config.data_dir, link_id) == []
    assert list(changes.inbox(server.config.data_dir, link_id).iterdir()) == []
    assert _items(o) == ["Acct_1"] and _link(server, link_id).lastError is None


# Every part a change can carry, each in its shape: what `_shape` lets through.
WELL_FORMED = {
    "seq": 7,
    "removed": ["Acct_0"],
    "narrowed": [{"id": "Acct_1", "viewers": ["Per_1"]}],
    "items": [{"id": "Acct_1", "kind": "account", "version": 3}],
    "docsRemoved": [{"itemId": "Acct_1", "path": "notes", "viewer": "Per_1"}],
    "docs": [
        {"itemId": "Acct_1", "path": "plan", "viewer": "Per_1", "body": {"x": 1}},
        {"itemId": "Acct_1", "path": "log", "viewer": "", "append": True, "body": {"items": []}},
    ],
    "filesRemoved": ["File_0"],
    "files": [{"id": "File_1", "itemId": "Acct_1", "sha256": "ab", "length": 5}],
}
DOC = {"itemId": "Acct_1", "path": "plan", "viewer": "Per_1", "body": {}}
FILE = {"id": "File_1", "itemId": "Acct_1", "sha256": "ab"}


def test_a_change_with_every_part_in_its_shape_is_let_through():
    assert changes._shape(WELL_FORMED) is None
    assert changes._shape({"seq": None}) is None, "every part may be left out"


@pytest.mark.parametrize(
    "part",
    [
        {"removed": "Acct_0"},
        {"removed": [1]},
        {"narrowed": [{"viewers": ["Per_1"]}]},
        {"narrowed": [{"id": "Acct_1", "viewers": [1]}]},
        {"items": [{"kind": "account"}]},
        {"items": [{"id": "Acct_1"}]},
        {"items": [{"id": "Acct_1", "kind": "account", "version": "3"}]},
        {"docsRemoved": [{"path": "notes", "viewer": "Per_1"}]},
        {"docsRemoved": [{"itemId": "Acct_1", "viewer": "Per_1"}]},
        {"docsRemoved": [{"itemId": "Acct_1", "path": "notes"}]},
        {"docs": [{k: v for k, v in DOC.items() if k != "itemId"}]},
        {"docs": [{k: v for k, v in DOC.items() if k != "path"}]},
        {"docs": [{k: v for k, v in DOC.items() if k != "viewer"}]},
        {"docs": [{k: v for k, v in DOC.items() if k != "body"}]},
        {"docs": [{**DOC, "append": True, "body": {"items": "x"}}]},
        {"filesRemoved": [1]},
        {"files": [{k: v for k, v in FILE.items() if k != "id"}]},
        {"files": [{k: v for k, v in FILE.items() if k != "itemId"}]},
        {"files": [{k: v for k, v in FILE.items() if k != "sha256"}]},
        {"files": [{**FILE, "length": "5"}]},
    ],
    ids=lambda p: repr(p)[:60],
)
def test_a_change_with_any_part_out_of_its_shape_is_refused_whole(part):
    # S11.9.5.3: a signed change that isn't one is refused before any of it is applied, each
    # part checked: a list of texts, rows holding each key they're read by as text, a whole
    # number where one is counted, an appended doc's body a list of items.
    with pytest.raises(changes.ChangeError) as e:
        changes._shape({**WELL_FORMED, **part})
    assert str(e.value) == "change 7 isn't in the shape of a change"
