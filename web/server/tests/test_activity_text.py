"""The words of an Activity entry (S10.8): the fields a change touched, listed as a sentence,
and a count of transactions with its plural. Plain entries, no database: render reads only
the entry and the names it is given."""

import json

import pytest

from moolakata.store.entities.core import Activity
from moolakata.ui.activity import render

NAMES = {("user", "usr_jane"): "Jane", ("account", "acc_1"): "Checking"}


def _say(kind: str, **detail) -> str:
    a = Activity(id="act_1", kind=kind, actorId="usr_jane", subjectKind="account",
                 subjectId="acc_1", detail=json.dumps(detail))  # fmt: skip
    return render(a, NAMES)


@pytest.mark.parametrize(
    ("fields", "said"),
    [
        # None recorded: the entry still reads as a sentence.
        ([], "details"),
        # A field with a name of its own is said by that name.
        (["displayName"], "the name"),
        # A field without one is said as recorded.
        (["terms"], "terms"),
        (["payee", "terms"], "the payee and terms"),
        (["displayName", "memo", "plan"], "the name, the memo and plan"),
        (["date", "amount", "payee", "memo"], "the date, the amount, the payee and the memo"),
    ],
)
def test_changed_fields_are_listed_as_a_sentence(fields, said):
    """The fields are named in their order, the last joined by "and", the rest by commas."""
    assert _say("account.updated", fields=fields) == f"Jane changed {said} of Checking"


def test_no_fields_recorded_says_details():
    """An entry recording no fields at all names "details" rather than nothing."""
    assert _say("account.updated") == "Jane changed details of Checking"


@pytest.mark.parametrize(
    ("added", "said"),
    [(0, "0 new transactions"), (1, "1 new transaction"), (2, "2 new transactions")],
)
def test_a_count_of_transactions_is_plural_except_for_one(added, said):
    """One transaction is singular; none and more than one are plural."""
    assert _say("account.imported", added=added) == f"Jane imported {said} into Checking"


@pytest.mark.parametrize(("count", "said"), [(1, "1 transaction"), (3, "3 transactions")])
def test_a_count_without_an_adjective_reads_plainly(count, said):
    """A count with no adjective has a single space between the number and the noun."""
    assert _say("transaction.categorised", count=count) == (
        f"Jane changed the category of {said} in Checking"
    )
