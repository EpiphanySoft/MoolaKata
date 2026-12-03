"""When a receipt's file expires (requirements S14.10.2, S14.10.3), at its edges: which record
sets the date and which the period, a gift's end, a document's account, a link taken away, and
the days exactly on the bounds."""

import datetime as dt

import pytest
from conftest import make_user, sign_in
from edits import detach, make, save_settings
from sqlalchemy import select
from test_accounts import add, new_account
from test_receipts import png, upload
from test_retention import _linked, cat, kept, receipt_on

from moolakata import clock
from moolakata.store.entities.receipts import Receipt

T0 = dt.datetime(2033, 3, 1, 12, tzinfo=dt.UTC)


@pytest.fixture
def frozen():
    clock.fix(T0)
    yield
    clock.fix(None)


def detail(c, rid: str) -> tuple:
    d = c.get(f"/ui/api/receipts/{rid}").json()
    return d["keptState"], d["kept"], d["keptSoon"], d["keptWhy"]


def test_a_statement_of_an_account_not_there_is_kept_for_the_statements_period(
    server, frozen, admin_client
):
    """S14.10.2, S14.10.4: a statement whose account isn't there ended long ago, so it counts
    from its upload, and takes Statements' period: Settings › Storage counts it under
    Statements in the year it expires."""
    from moolakata.ids import new_id

    make_user(server, "jane")
    c = sign_in(server, "jane")
    rid = _linked(server, c, "account", new_id("Acct"))
    assert save_settings(admin_client, {"keepStatementsYears": 5}).status_code == 200
    assert detail(c, rid)[:3] == ("until", "Kept until Mar 2038", False)
    st = admin_client.get("/ui/api/settings/storage").json()
    assert [(y["year"], [x["category"] for x in y["categories"]]) for y in st["byYear"]] == [
        (2038, ["Statements"])
    ]


def test_a_gift_given_or_received_ends_at_the_later_of_its_occasion_and_its_purchase(
    server, frozen
):
    """S14.10.2: a gift received ends as one given does, at its occasion's year end; one
    bought after its occasion ends at its purchase."""
    from moolakata.ids import new_id
    from moolakata.store.entities.education import Gift

    jane = make_user(server, "jane")
    c = sign_in(server, "jane")
    cid, _ = cat(server, "Groceries", 2)
    t = add(c, new_account(c)["id"], "-40.00", "2029-05-01", categoryId=cid)
    received, late = new_id("Gift"), new_id("Gift")
    with server.db.tx(unscoped="test") as s:
        s.add(Gift(id=received, ownerId=jane.id, description="Scarf", status="received",
                   occasionYear=2030, transactionId=t["id"]))  # fmt: skip
        s.add(Gift(id=late, ownerId=jane.id, description="Book", status="given",
                   occasionYear=2028, transactionId=t["id"]))  # fmt: skip
    assert kept(c, _linked(server, c, "gift", received)) == (
        "expired",
        "Expired Dec 2032, prunable",
    )
    assert kept(c, _linked(server, c, "gift", late, (4, 5, 6))) == (
        "expired",
        "Expired May 2031, prunable",
    ), "bought in May 2029, after its occasion's year"


def test_a_link_taken_away_no_longer_keeps_the_file(server, frozen):
    """S14.10.2: a file attached to nothing is kept for ever; a link taken away is not one it
    is attached to, though the server reads every row to work it out."""
    make_user(server, "jane")
    c = sign_in(server, "jane")
    cid, _ = cat(server, "Groceries", 1)
    t = add(c, new_account(c)["id"], "-12.00", "2030-01-02", categoryId=cid)
    rid = receipt_on(c, t["id"], png((3, 1, 4)))
    assert kept(c, rid)[0] == "expired"
    assert detach(c, rid, t["id"]).status_code == 200
    assert kept(c, rid) == ("forever", "Kept for ever")


def test_the_latest_end_and_the_longest_period_may_be_two_records(server, frozen):
    """S14.10.2: a file expires at the latest end plus the longest period, each whichever
    record has it, and the tooltip names the category with the longest."""
    make_user(server, "jane")
    c = sign_in(server, "jane")
    fuel, _ = cat(server, "Fuel", 3)
    groceries, _ = cat(server, "Groceries", 1)
    acct = new_account(c)
    early = add(c, acct["id"], "-30.00", "2029-01-10", categoryId=fuel)
    latest = add(c, acct["id"], "-20.00", "2031-06-01", categoryId=groceries)
    rid = receipt_on(c, early["id"], png((2, 7, 2)))
    r = make(c, "RcLnk", receiptId=rid, kind="transaction", itemId=latest["id"])
    assert r.status_code == 200, r.text
    assert detail(c, rid) == (
        "until",
        "Kept until Jun 2034",
        False,
        "Kept until Jun 2034: Fuel keeps receipts 3 years",
    )


@pytest.mark.parametrize(
    ("day", "state", "label", "soon"),
    [
        ("2030-03-01", "expired", "Expired Mar 2033, prunable", False),  # until today
        ("2030-03-02", "until", "Kept until Mar 2033", True),
        ("2030-05-30", "until", "Kept until May 2033", True),  # until in exactly 90 days
        ("2030-05-31", "until", "Kept until May 2033", False),  # in 91
    ],
)
def test_a_file_expires_on_its_day_and_is_soon_from_90_days_before(
    server, frozen, day, state, label, soon
):
    """S14.10.2, S14.10.3: an expiry counts from its day, so a file whose period ends today
    has expired; the warning shows from 90 days before, that day included."""
    make_user(server, "jane")
    c = sign_in(server, "jane")
    cid, _ = cat(server, "Groceries", 3)
    t = add(c, new_account(c)["id"], "-10.00", day, categoryId=cid)
    rid = receipt_on(c, t["id"], png((5, 3, 5)))
    assert detail(c, rid)[:3] == (state, label, soon)


def test_a_document_on_an_account_is_kept_while_it_is_open_then_the_statements_period(
    server, frozen, admin_client
):
    """S14.10.1.2, S9.3: a document on an account that isn't a statement is kept while the
    account is open (the loan, for a loan's), then for Statements' period from its closing;
    what sets it is that link, Statements, and its years."""
    from moolakata.receipts import retention
    from moolakata.store.entities.accounts import Account
    from moolakata.store.entities.receipts import ReceiptLink

    make_user(server, "jane")
    c = sign_in(server, "jane")
    assert save_settings(admin_client, {"keepStatementsYears": 5}).status_code == 200
    checking = new_account(c, name="Checking")
    loan = new_account(c, name="Mortgage", type="mortgage")
    on_checking = upload(c, png((6, 6, 1))).json()["id"]
    on_loan = upload(c, png((6, 6, 2))).json()["id"]
    for rid, acct in ((on_checking, checking), (on_loan, loan)):
        r = make(c, "RcLnk", receiptId=rid, kind="account", itemId=acct["id"])
        assert r.status_code == 200, r.text
    assert detail(c, on_checking) == (
        "open",
        "Kept while the account is open",
        False,
        "Kept while the account is open, then Statements' 5 years",
    )

    def found(rid):
        with server.db.read(unscoped="test") as s:
            link = s.scalar(select(ReceiptLink.id).where(ReceiptLink.receiptId == rid))
            return retention.retention(retention.Context(s), s.get(Receipt, rid)), link

    rt, link = found(on_loan)
    assert rt == retention.Retention(
        "open", openWhat="the loan", category="Statements", years=5, link=link, document=True
    )
    with server.db.tx(unscoped="test") as s:
        s.get(Account, loan["id"]).closedOn = dt.date(2027, 6, 30)
    rt, link = found(on_loan)
    assert rt == retention.Retention(
        "expired", dt.date(2032, 6, 30), category="Statements", years=5, link=link, document=True
    )
    assert detail(c, on_loan)[3] == (
        "Expired Jun 2032: Statements keeps a loan's documents 5 years after it is paid off"
    )


def test_a_gift_with_no_purchase_is_kept_for_ever_without_asking_the_store_for_none(server, frozen):
    """S14.10.2: a gift with no transaction has no period, so its file is kept for ever. Its
    transaction isn't looked up by a null key, which SQLAlchemy warns may become an error."""
    import warnings

    from sqlalchemy.exc import SAWarning

    from moolakata.ids import new_id
    from moolakata.receipts import retention
    from moolakata.store.entities.education import Gift

    jane = make_user(server, "jane")
    c = sign_in(server, "jane")
    gid = new_id("Gift")
    with server.db.tx(unscoped="test") as s:
        s.add(Gift(id=gid, ownerId=jane.id, description="Scarf", status="given", occasionYear=2020))
    rid = _linked(server, c, "gift", gid)
    with server.db.read(unscoped="test") as s, warnings.catch_warnings():
        warnings.simplefilter("error", SAWarning)
        rt = retention.retention(retention.Context(s), s.get(Receipt, rid))
    assert rt == retention.Retention("forever")
