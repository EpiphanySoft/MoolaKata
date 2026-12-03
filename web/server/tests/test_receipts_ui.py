"""A receipt as the screens show it (requirements S9), at its edges: what each reader may do
with the receipt's links."""

import hashlib

from conftest import make_user, sign_in
from sqlalchemy import select
from test_accounts import add, new_account

from moolakata import access, ids
from moolakata.store.entities.receipts import Receipt, ReceiptLink
from moolakata.store.entities.users import User
from moolakata.ui import receipts as ui_receipts
from moolakata.ui.conventions import Access


def test_a_link_carries_what_its_reader_may_do_with_it_and_nothing_where_they_dont_read_it(
    server,
):
    """S9.3: whoever may change what a link names may take it away. A user's session lists
    only the links they read, so the second guard is shown with the server's session, where
    a link the reader doesn't read (the admin's, of Jane's account) is listed too."""
    jane = make_user(server, "jane")
    c = sign_in(server, "jane")
    t = add(c, new_account(c)["id"], "-12.00", "2030-01-02", payee="Shop")
    with server.db.tx(unscoped="test") as s:
        r = Receipt(
            id=ids.new_id("Rcpt"),
            ownerId=jane.id,
            fileName="shop.png",
            mediaType="image/png",
            size=1,
            sha256=hashlib.sha256(b"x").hexdigest(),
            fileId="0" * 32,
        )
        s.add(r)
        s.flush()
        s.add(ReceiptLink(receiptId=r.id, kind="transaction", itemId=t["id"], linkedById=jane.id))
        admin = s.scalars(select(User).where(User.username == "admin")).one()
    with server.db.read(unscoped="test") as s:
        r = s.get(Receipt, r.id)
        (own,) = ui_receipts.row(s, r, access.READ, jane.id).links
        (other,) = ui_receipts.row(s, r, access.READ, admin.id).links
    changes = Access(mine=False, writable=True, deletable=True, shareable=False, configurable=False)
    assert (own.itemId, own.access) == (t["id"], changes)
    assert (other.itemId, other.access) == (t["id"], None)
