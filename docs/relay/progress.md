# Relay progress: settling mutation survivors, lane 9

Lane 1's batches 33 to 43 (docs/relay/batch-N.txt, keeping lane 1's numbers), split off on Dec 3 to run alongside it: areas giving, loans, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 33

Files: `web/server/tests/test_giving_edges.py`, a new section "What a year's giving reads":
`test_a_years_giving_and_income_run_from_its_january_1_to_its_december_31` (donations and
income on the days either side of 2025 and on its first and last),
`test_a_gift_is_named_by_its_fund_or_organisation_and_generically_once_that_is_deleted`,
`test_charitable_spending_is_money_out_named_by_its_payee_or_giving` (-0.01, a payee-less
line, 0.00 and a 0.50 refund), `test_without_a_plan_a_donor_advised_fund_counts_when_funded`,
`test_a_typed_income_is_the_plans_whatever_its_transactions` (gross and agi),
`test_read_as_the_server_a_years_gifts_leave_out_what_is_deleted` (`giving.donations` and
`giving.income` in an unscoped session after a donation, an organisation and an account are
deleted through the API), `test_no_income_is_a_decimal_nothing` (pins `Decimal`),
`test_a_users_giving_plans_come_newest_first` (direct `giving.plans`, the clock moved a second
between plans so their ids ascend). Nothing stubbed; every record made through the API.

Counts (40): killed 35, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.giving.x_gift__mutmut_4`: equivalent: a donation without an organisation looked up as "XXXX" finds none, as "" doesn't: organisation ids are prefixed synthetic ids.
- `moolakata.giving.x_gift__mutmut_10`: remove: `if d.dafAccountId` is never false for a contribution: a save refuses one without its fund (`ui/giving.py`, fund-missing); `s.get(Account, d.dafAccountId)` would say so.
- `moolakata.giving.x_donations__mutmut_78`: equivalent: a charitable line without a payee looked up as "xxxx" finds an organisation only if one is named "XXXX" (any case), as "" finds none; only that name tells them apart.
- `moolakata.giving.x_income__mutmut_13`: equivalent: unread text: the `as_server` reason.
- `moolakata.giving.x_income__mutmut_14`: equivalent: unread text: the same.

Also for the owner (coordinator's note 3), killed by a direct test of the rule:

- `moolakata.giving.x_plans__mutmut_4`, `_8`: remove: the order can't matter through the
  callers: `plan_for` picks by year and id (one plan per owner a year) and `shared` keeps one
  year's plans, which `year.desc()` doesn't sort among themselves; the docstring's "newest
  first" is pinned by `test_a_users_giving_plans_come_newest_first`.

`organisations_5`, `donations_33` and `_accounts_5` (the `deleted == false()` filters) are counted
killed, not "standing: filter": the tax panels and the pledge alert read `donations`, and
`income` always reads, as the server (`as_server`, `db.read(unscoped=...)`), where no access view
applies.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 35 killed, the 5 queued
survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47055684214`: killed 35, survived 5 (the 5 queued). It took about
73 minutes, most of it the one mutate job.

Doubts:

- `donations_78` isn't strictly equivalent (an organisation named "XXXX" would match a payee-less
  line); queued as lane 1 queued its "XXXX" fallbacks, rather than pinned with that name.
- Read as the server, a contribution to a deleted fund keeps the fund's name (`s.get` finds the
  deleted account), while its owner sees "Donor-advised fund": the tax panel and the giving page
  can name the same gift differently. No survivor shows it; for the owner to weigh.

## Batch 34

Files: `web/server/tests/test_giving_edges.py`: its imports moved to the top (batch 33's tests
imported `giving`, `Decimal` and `dt` inside themselves), and new tests:
`test_a_split_transaction_is_its_parts_each_in_its_own_category` (direct `giving.parts`, a
plain transaction and a split one), `test_a_years_income_counts_a_split_by_its_live_parts_within_the_year`
(a split income transaction on 2025-12-31 and one in 2026, then one part deleted and the other
raised to the whole in one save), `test_a_percentage_target_is_that_share_of_the_income_to_the_dollar`
(15% of $10,003 typed), and a section "Pledges (S7.9.5)" of plain-value tests (an
`Organisation` as its save leaves it and `Gift`s, no database):
`test_a_pledges_period_begins_on_the_first_of_its_month_or_year`,
`test_this_periods_pledge_is_short_what_was_given_from_its_first_day` (a gift on the 1st and
one the day before; pins `Decimal`),
`test_a_monthly_pledge_falls_due_each_25th_across_the_new_year_oldest_paid_first` (set in
November, a gift on its first day; its `today` is a `_Today`, a date that fails the test once
asked whether a period is due 1,000 times, so a count made endless fails at once), `test_a_yearly_pledge_falls_due_each_december_1`. Nothing
stubbed.

Counts (27): killed 17, standing 0, queued 10, bug 0, still left 0.

`parts_7` and `_8` (the year's first and last days) are killed by batch 33's
`test_a_years_giving_and_income_run_from_its_january_1_to_its_december_31`, counted here.

Queued:

- `moolakata.giving.x_parts__mutmut_1`: equivalent: with no categories or no accounts, the queries' empty `IN` finds nothing, as the early return gives.
- `moolakata.giving.x_parts__mutmut_29`: equivalent: `join(Transaction)` without its clause takes Split's one foreign key to Transaction, the same join.
- `moolakata.giving.x_parts__mutmut_31`: equivalent: the same.
- `moolakata.giving.x_target__mutmut_10`: remove: the 10% default for a percentage plan without one: a save refuses it (`ui/giving.py`, percent-invalid, R3.11), so `plan.percent` is always set.
- `moolakata.giving.x_target__mutmut_11`: remove: the same.
- `moolakata.giving.x_pledge_short__mutmut_1`: remove: `or o.pledgeEvery not in (...)` restates the save, which keeps a pledge and its period together (`pledge` 0 or none clears both); `if not o.pledge` alone decides.
- `moolakata.giving.x_pledge_unmet__mutmut_1`: remove: the same, and `pledgeFrom` too (the database's `pledge_from` check: pledge and pledgeFrom null together).
- `moolakata.giving.x_pledge_unmet__mutmut_2`: remove: the same.
- `moolakata.giving.x_pledge_unmet__mutmut_23`: equivalent: a yearly pledge's `pledgeFrom` is always January 1 (the save sets it by `period_of`), so `replace(month=12)` keeps day 1 without `day=1`.
- `moolakata.giving.x_pledge_unmet__mutmut_60`: equivalent: what is given is never negative (donations are more than zero, charitable spending is counted negated) and the pledge more than zero; `/` and `//` truncate alike, short of a quotient within 1e-28 of a whole number, which cents can't reach.

Also for the owner (coordinator's note 3), killed by a direct test of the rule:

- `moolakata.giving.x_parts__mutmut_11`, `_41`: remove: no caller reads `Part.categoryId` (`donations` and `_income` read a part's transaction and amount); its rule, each part in its own category (S7.3.1), is pinned by `test_a_split_transaction_is_its_parts_each_in_its_own_category`.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 17 killed
(`pledge_unmet_39` by a timeout: December's next month is the same year's January, an endless
loop), the 10 queued survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47066756570`: killed 16, survived 10 (the 10 queued), not run 1:
`pledge_unmet_39` (December's next month the same year's January, an endless loop) grew its
worker past 3.0 GB before mutmut's time limit and was stopped, which counts not run. Bounded by
`_Today` (f0790fc6) and proved again: `EpiphanySoft/MoolaKata:47077297460`: killed 17,
survived 10 (the 10 queued). Each took about an hour.

Doubts:

- `_Today` is a test device, not a plain value: an endless loop is otherwise either a timeout
  or a memory stop, and the memory stop counts not run. Any other survivor that makes a loop
  endless and keeps appending (here `due`) will meet the same; worth a line in the brief.
- `pledge_short_1`, `pledge_unmet_1` and `_2` queued `remove:` rest on the save keeping a pledge,
  its period and its start together; the database only checks pledge with start
  (`pledge_from`), not pledge with period, so a row written outside the save could have a
  pledge without a period.

## Split

On Dec 3 the coordinator split this lane again: batches 40 to 43 (ui/giving, loans) moved to lane 12 (branch `h1-29-lane-12`, proofs on donclaudio777). This lane does 34 to 39.

## Batch 35

Files: `web/server/tests/test_giving_edges.py`, a new section "The year's figures (S7.9.4,
S7.9.6, S8.9)": `test_the_plan_shown_carries_its_target_and_income_as_saved` (the screen's plan
keeps its amount and typed income), `test_a_years_shares_come_largest_first` (three
organisations whose order by name, by amount rising and by amount falling all differ),
`test_a_donor_advised_fund_is_its_owners_worth_its_cash_and_shares_with_its_grants` (direct
`giving.funds` in Jane's own session: a fund funded with cash and with 4 shares priced at
$331.50, one granted from; an idle fund, pins `Decimal` for its nothings; a deleted fund; John's
fund shared to her at Read, which her session sees and her giving doesn't count),
`test_a_leap_years_pace_runs_over_its_366_days` (pins `Decimal`),
`test_the_years_giving_by_month_is_a_running_total_counted_as_the_plan_counts` (a plan counting
on grants; two gifts in January, a contribution and a grant in March, one on December 31), and
`test_form_8283_is_for_deductible_goods_over_500_and_an_appraisal_for_an_item_over_5000` (goods
of exactly $500 beside $600 cash and non-deductible goods, then an item of exactly $5,000 beside
one of $5,000.01, the notes' full text). Imports `Donation` and `GivingPlan`. Nothing stubbed.

Counts (38): killed 33, standing 1, queued 4, bug 0, still left 0.

Standing:

- `moolakata.giving.x_funds__mutmut_8`: standing: filter: `Account.deleted == false()`; `funds` is
  only read in the caller's session (`get_giving`, `db.read(user=...)`), whose access view hides
  a deleted account (the test's deleted fund isn't listed either way).

Queued:

- `moolakata.giving.x_tax_notes__mutmut_10`: equivalent: the goods' sum is only compared with
  $500; started at int 0 it is the same number, and with no goods 0 > 500 is false either way.
- `moolakata.giving.x_tax_notes__mutmut_24`: remove: the 'An item' fallback: a save refuses goods
  without a description (`ui/giving.py`, description-missing), and only goods reach it.
- `moolakata.giving.x_tax_notes__mutmut_25`: remove: the same.
- `moolakata.giving.x_tax_notes__mutmut_26`: remove: the same.

Also for the owner (coordinator's note 3), killed by a direct test of the rule:

- `moolakata.giving.x_funds__mutmut_36`, `_41`, `_56`, `_57`, `_58`: remove: no caller reads
  `Fund.grants` (`FundOut` has no grants); its rule, a fund's grants are the year's grants from
  it, is pinned by `test_a_donor_advised_fund_is_its_owners_worth_its_cash_and_shares_with_its_grants`.
- `moolakata.giving.x_funds__mutmut_45`, `_52`: through the API a Money field shows int 0 as
  "0.00" alike; killed by pinning `Decimal` (note 9), not by anything a user sees.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 33 killed, the 5 others
survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47092156897`: killed 33, survived 5 (the standing one and the 4
queued). It took about 70 minutes.

Doubts:

- `funds_6` (the owner filter) is killed, not standing: the access view lets a fund shared at
  Read through, so the owner filter is what keeps someone else's fund off one's Giving screen
  (S7.9.1: sharing never reads the money of those it is shared with).
- The trial left Jane's deleted fund in the funds test as a statement of the rule though it
  can't tell `funds_8` apart in her session; drop it if it reads as a test of nothing.

## Batch 36

Files: `web/server/tests/test_giving_edges.py`: `test_a_plan_chosen_that_isnt_there_is_not_found`
now asks for the plan on the giving screen, the organisations and the donations, and pins the
404's words too; imports `Problem`, `User`, `moolakata.ui.giving` (as `giving_ui`) and `Caller`; a
new section "The plan's checks and the organisations listed (S7.9.1, S7.9.5)":
`test_a_plan_takes_any_target_and_typed_income_more_than_zero` (a percentage, an amount and a
typed income of exactly 1), `test_a_refused_plan_or_organisation_is_its_first_refusals_code_and_words`
(direct `_plan_checked` and `_org_values`),
`test_organisations_are_listed_by_name_case_aside_each_as_saved_with_this_years_giving` (Jane
without a plan: "[Local] Food Bank", "animal Rescue", "Zoo Friends", each record's every field;
two gifts and one of the year before to one, a fund contribution naming it, none to another),
`test_a_plan_shared_from_another_year_lists_its_owners_organisations` (John reads Jane's 2025
plan), `test_an_organisation_of_a_plan_shared_to_read_is_not_changed_even_read_as_the_server`
(direct `_writable_org` in an unscoped session, at read and at write). Nothing stubbed.

Counts (40): killed 29, standing 0, queued 11, bug 0, still left 0 (corrected in batch 37: see the
follow-up below).

`_writable_org_5` (the `writable` permission) is the access check that restates the session's
scoping, tested in an unscoped session: killed.

Queued:

- `moolakata.ui.giving.x__plan_checked__mutmut_29`: equivalent: `body.percent and` already refuses 0, so `0 <` and `0 <=` refuse alike.
- `moolakata.ui.giving.x__plan_checked__mutmut_52`: equivalent: the same for the amount (`body.amount and`).
- `moolakata.ui.giving.x__plan_checked__mutmut_96`: equivalent: the same for the typed income (`body.income and`).
- `moolakata.ui.giving.x__plan_checked__mutmut_144`: equivalent: `GivingPlanRecord` adds no field to `PlanIn` (and a Model forbids extras), so `include=None` dumps the same fields.
- `moolakata.ui.giving.x__orgs_view__mutmut_4`: equivalent: with no plan chosen, the givers are the caller whether `_shown` finds the caller's own plan (its owner) or none.
- `moolakata.ui.giving.x__orgs_view__mutmut_11`: equivalent: the same.
- `moolakata.ui.giving.x__orgs_view__mutmut_13`: remove: `giving.givers` never reads its session `s`.
- `moolakata.ui.giving.x__writable_org__mutmut_6`: equivalent: without its name `access.need` says the entity's own, "organisation", the same words.
- `moolakata.ui.giving.x__writable_org__mutmut_12`: equivalent: the same.
- `moolakata.ui.giving.x__given_to__mutmut_11`: shape: the owner decided (Dec 3) a fund contribution names no organisation, refused at create and change; then `g.kind != "daf-contribution"` in `_given_to` restates it.
- `moolakata.ui.giving.x__given_to__mutmut_12`: shape: the same.

Also for the owner (coordinator's note 3), killed by a direct test of the rule:

- `moolakata.ui.giving.x__plan_checked__mutmut_133`, `_134`, `x__org_values__mutmut_82`, `_83`:
  remove: the problem's own code and words reach no one (the save answers `save-refused`, each
  refusal at its field); its rule, the first refusal's code and words, is
  `errors.refuse_all(e)`'s, which says it once.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 31 killed, the 9 queued
survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47106385768`: its first attempt failed in setup (a 403 on the Deno
download, one test-map job); the coordinator reran its failed jobs: killed 31, survived 9 (the 9
queued). About 40 minutes in all.

Doubts:

- The save takes and keeps an organisation on a fund contribution (`_record`), though the
  dialog hides the field for one; `_given_to_11` and `_12` are killed by such a contribution not
  counting as given to it. Should the owner make that shape impossible, they are `shape:`.
- `_orgs_view_41` (sorting by `.upper()`) is killed only by a name with a character between `Z`
  and `a` (a bracket); the test states "a bracket sorts before the letters", the order `.lower()`
  gives.

Follow-up (batch 37, Dec 3): the owner decided a fund contribution may not name an organisation
(refused at create and change). `_given_to_11` and `_12` move from killed to queued `shape:`
(above). `test_organisations_are_listed_by_name_case_aside_each_as_saved_with_this_years_giving`
pins much else (the order, every field, a gift of the year before), so it stays, without its
fund contribution naming the Zoo and the docstring's clause about it; `_given_to_10` (`==`) is
still killed by it (no gift to an organisation would count). Tried on a scratch copy: `_10`
killed, `_11` and `_12` survived. The proof's 31 killed are now 29 killed and 2 queued.

## Batch 37

Files: `web/server/tests/test_giving_edges.py`: batch 36's follow-up (above); imports
`Transaction`; a new section "A donation as listed, and what recording one makes (S7.9.1, S7.9.3,
S7.9.4)": `test_a_donation_is_listed_as_saved_and_counted_as_the_plan_counts` (a plan counting a
fund when it grants; goods with a description and notes, shares from a lot, a contribution, a
grant, and a Giving transaction alone, whose access is its transaction's and has no id or
version), `test_recording_a_transaction_as_cash_files_it_under_giving_unless_it_is_split` (a
split one keeps its parts; an uncategorised one beside it, and one whose parts were all taken
out, are filed under Giving),
`test_what_a_donation_pays_is_made_by_its_recorder_and_paid_to_whom_it_was_given` (John writes
Jane's plan: a cash gift, a contribution and a grant; each transaction's payee, and
`createdById` read from the rows, as other tests read it),
`test_a_donation_into_anothers_plan_draws_only_on_the_owners_accounts_the_writer_changes` (his
own account, one of hers he can't see, one that isn't there: the same field, code and words),
`test_ones_own_donation_draws_only_on_an_account_one_may_change` (an account shared to her at
Read: 403, share-read-only, its words). Nothing stubbed.

Counts (30): killed 27, standing 1, queued 2, bug 0, still left 0.

Standing:

- `moolakata.ui.giving.x__split__mutmut_5`: standing: filter: `Split.deleted == false()`; `_split` runs only in the save's session (`db.tx(user=...)`), where Split's access view (child of its transaction) hides a deleted part; tried with a transaction whose parts were all deleted, it survives.

Queued:

- `moolakata.ui.giving.x_donations_view__mutmut_11`: remove: `giving.givers` never reads its session `s` (as batch 36's `_orgs_view_13`).
- `moolakata.ui.giving.x__giving_category__mutmut_9`: remove: `if cat` is never false: the shipped Giving category is added at every start (`ensure_categories`), and the query has no deleted filter, so even one an admin deleted is found.

Also for the owner: `_txn_8` and `_15` (`createdById`) are killed by reading the rows; nothing in
the app reads a transaction's `createdById` today.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 27 killed, the 3 others
survived. Copy deleted.

Proof: `MojoKata/MoolaKata:47116585625` (pushed there as `h1-29-lane-9`, also to EpiphanySoft):
killed 27, survived 3 (the standing one and the 2 queued). About 47 minutes.

Doubts:

- `_giving_category` finds the shipped Giving category even once an admin has deleted it (no
  `deleted` filter; categories are everyone's, so no access view hides it), so a recorded
  transaction would be filed under a deleted category. No survivor shows it wrong; for the
  owner to weigh (a deleted shipped category may be impossible in practice: deleting one in use
  is refused).
- The listing test's `quantity` is "2.0" as the API answers it for shares (as the holdings do).

Follow-up (batch 38, Dec 3), doubt 1: the shipped Giving category can't be deleted, by an admin
or anyone, used or not. `_category_delete` (`ui/categories.py`) refuses every category the
server counts in by its key (`categories.SERVER_KEYS`, Giving among them) with `category-kept`
("MoolaKata counts in this category by its own rules: it stays.") before it asks whether it is
in use or who is deleting it; a merge refuses it as the source the same way and, as a child of
the category merged, moves it as it is (`categories.py`, `category-kept`); and a parent with
children is in use, so it can't be deleted from under Giving. Pinned for Giving and the other
server-named categories by `test_categories.py::test_what_the_server_counts_in_keeps_its_kind_and_stays`
(the delete refused for an admin, `allowed.delete` and `allowed.merge` off). So no donation can
be filed under a deleted Giving through the routes; no bug test. `_giving_category_9` stays
queued `remove:`.

## Batch 38

Files: `web/server/tests/test_giving_edges.py`: imports `asked` and `edit`; a new section
"Shares given (S7.9.3, S2.2, S2.3)" with a helper `_bought` (a brokerage and its buy of 10 VTI,
returning the buy too) and `_basis_missing` (the dashboard's basis-missing lines):
`test_shares_given_are_more_than_none_and_up_to_what_their_lot_still_holds` (no quantity, 0
and 10.5 refused at the field, code and words; exactly 1, then the 9 left; then none once the
lot is given away whole),
`test_shares_given_leave_as_shares_out_to_whom_they_were_given_by_the_method_of_their_day`
(the transfer out's kind, $0.00, payee, symbol, -2 shares, no pair; then the account set to
LIFO and the buy typed again as 1 share: the picks-dropped question says the gift takes its
lots first in, first out, S2.3's "the method in force at the sale is recorded on it"),
`test_shares_into_a_fund_arrive_as_shares_in_from_their_account_with_the_lots_basis` (the
fund's transfer in: account, kind, $0.00, payee the brokerage, 4 shares, basis $400.00,
paired; no lot missing a basis on the dashboard; then shares from a lot moved in without a
basis: the gift's basis none, its transfer in's none, and "2 lots without a cost basis"), and
the bug test `test_a_gift_of_shares_to_an_organisation_names_no_fund` (xfail strict). Nothing
stubbed.

Counts (31): killed 27, standing 0, queued 3, bug 1, still left 0.

Queued:

- `moolakata.ui.giving.x__shares_given__mutmut_11`: equivalent: placeholder: shares with no account looked up as "XXXX" or "" find none alike (not found for one's own plan, `account-not-plans` into another's); only an account id "XXXX" tells them apart.
- `moolakata.ui.giving.x__shares_given__mutmut_18`: remove: `body.lotId or ""` is never reached: `_record` calls `_shares_given` only `if body.lotId`.
- `moolakata.ui.giving.x__shares_given__mutmut_157`: equivalent: a `LotPick`'s `createdAt` defaults to `clock.now()` (`Kept`), the value passed; passing it restates the default.

Bug:

- `moolakata.ui.giving.x__shares_given__mutmut_158`: bug: a gift of shares to an organisation (`securities`) takes and keeps a donor-advised fund (`dafAccountId`), a field its kind doesn't have, where R3.11 (GH #755) refuses it at that field; with the field refused, `and body.dafAccountId` restates the check that a contribution names its fund. Test: `test_a_gift_of_shares_to_an_organisation_names_no_fund`.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 27 killed, the 4 others
survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47129102090`: killed 27, survived 4 (the 3 queued and the bug). About 26
minutes.

Doubts:

- A transfer out's picks aren't shown: `TxnOut.picks` is read only for a `sell`
  (`ui/transactions.py`, `sales`), so the lot a gift of shares picked is seen only in the
  holdings (which lot is smaller), and the transaction's dialog can't show or change it. S2.3
  speaks of a sale's picks; for the owner whether a gift's (and any transfer out's) should show.
- The gift records its method as `specific` while a typed sale with picks records the account's
  (`ui/transactions.py`, `lotMethod=a.lotMethod`); both take first in once their picks go only
  when the account was FIFO at the sale. The test pins the gift's (S2.3: the method of its day,
  not the account's now), which either reading gives here.
- `_158`'s xfail covers a `securities` gift naming a fund; a `daf-grant` sent with a lot (shares
  granted out of a brokerage account) is another kind/field pair GH #755's sweep should look at.

## Batch 39

Files: `web/server/tests/test_giving_edges.py`: imports `ids`; the donation refusal table gains a
contribution without its fund (`fund-missing`) and goods with no description sent at all
(`description-missing`); a new section "What recording a donation takes and makes (S7.9.1,
S7.9.2, S7.9.3, R3.11)": `test_a_donation_takes_any_amount_more_than_zero` (exactly 1),
`test_a_refused_donation_is_its_first_refusals_code_and_words` (direct `_record` with no
session or caller: its checks read nothing),
`test_a_donation_into_anothers_plan_names_only_the_owners_fund_and_transactions` (John's own
fund on a grant, a transaction of his own: field, code and words),
`test_money_given_from_an_account_is_filed_under_giving_and_into_a_fund_is_a_transfer` (cash
from checking, a QCD from an IRA, a contribution: account, kind, amount, category),
`test_a_contribution_paid_from_no_account_is_recorded_without_a_transaction` (S7.9.1's "from
none"), `test_a_donation_keeps_the_account_it_was_paid_from` (a change resending its account
beside a note is taken; another account is `donation-fixed`),
`test_a_donation_recorded_without_a_drafts_id_is_given_one_of_its_own` (direct `_record` in
Jane's `db.tx`, no id: `ids.is_id(d.id, "Dnatn")`), and three bug tests (xfail strict, four
cases): `test_a_gift_of_shares_names_the_lot_they_come_from`,
`test_only_a_grant_says_whether_it_was_paid`,
`test_goods_and_a_grant_name_no_account_they_were_paid_from` (goods, daf-grant). Nothing
stubbed.

Counts (48): killed 36, standing 0, queued 6, bug 6, still left 0.

Killed by batches 37's and 38's tests (taken from records that predate them), counted here:
`_186` (description none), `_203` (notes), `_209`, `_210`, `_212`, `_222`, `_314`, `_349`, `_378`
(payees).

Queued:

- `moolakata.ui.giving.x__record__mutmut_118`: equivalent: `org` is only asked for its truth (`org.id if org`, `org.name if org`); `""` and None are both false.
- `moolakata.ui.giving.x__record__mutmut_135`: equivalent: the same for `fund`, but for `fund is not None`, asked only of a contribution or a grant, which always name a fund (`fund-missing`), so `fund` is never left at its start.
- `moolakata.ui.giving.x__record__mutmut_213`: remove: the "Donation" payee fallback is never reached: every kind names an organisation (`organisation-missing`) but a contribution, which names its fund (`fund-missing`).
- `moolakata.ui.giving.x__record__mutmut_214`: remove: the same.
- `moolakata.ui.giving.x__record__mutmut_215`: remove: the same.
- `moolakata.ui.giving.x__record__mutmut_216`: remove: the same.

Bug:

- `moolakata.ui.giving.x__record__mutmut_64`: bug: a gift of shares (`securities`) without a lot is recorded: no shares leave, and with no amount sent it is a $0 gift (R3.11: a blank is never read as 0), drawing $0 from its account as a cash withdrawal; S7.9.3 says shares come from a lot, so it should be refused at `lotId`. Once it is, `body.kind != "securities"` restates `not body.lotId`. Test: `test_a_gift_of_shares_names_the_lot_they_come_from`.
- `moolakata.ui.giving.x__record__mutmut_65`: bug: the same.
- `moolakata.ui.giving.x__record__mutmut_208`: bug: the same: a lotless gift of shares sent with no amount is the only one that reaches the `Decimal(0)` default (a lot's gift and a transaction's set their own amount); refused, the default is never read (`remove:`).
- `moolakata.ui.giving.x__record__mutmut_197`: bug: a donation other than a grant sent with `granted` takes and drops it, where R3.11 (GH #755) refuses it at that field. Test: `test_only_a_grant_says_whether_it_was_paid`.
- `moolakata.ui.giving.x__record__mutmut_300`: bug: goods and a grant sent with `fromAccountId` (a field their kind doesn't have; the dialog hides it for them) draw a cash withdrawal of the amount from that account, in no category, and a grant then takes nothing from its fund; R3.11 (GH #755) refuses it at that field, after which only cash and a QCD (in Giving) and a contribution (a transfer) reach the line. Test: `test_goods_and_a_grant_name_no_account_they_were_paid_from`.
- `moolakata.ui.giving.x__record__mutmut_337`: bug: the same: only a grant (or a gift naming a fund its kind doesn't have) with `fromAccountId` tells `or` apart. Test: the same.

Also for the owner (coordinator's note 3), killed by a direct test of the rule:

- `moolakata.ui.giving.x__record__mutmut_108`, `_109`: remove: the problem's own code and words reach no one (the save answers `save-refused`, each refusal at its field), as batch 36's `_plan_checked` ones; pinned by `test_a_refused_donation_is_its_first_refusals_code_and_words`.
- `moolakata.ui.giving.x__record__mutmut_402`, `_403`, `_404`, `_405`: remove: `donation_id or ids.new_id("Dnatn")`: `_record`'s one caller, the save's create, always passes the draft's id; the prefix rule is pinned by `test_a_donation_recorded_without_a_drafts_id_is_given_one_of_its_own`.
- `moolakata.ui.giving.x__record__mutmut_333`: a donation's `fromAccountId` is read only by the change's fixed-field check (`DonationOut` has no `fromAccountId`), so it is killed by a change resending it, not by anything a user sees.

Tried each change before the proof against `test_giving_edges.py` and `test_giving.py`, on a
copy of `src/` in the scratchpad (the unchanged copy passing first): the 36 killed, the 12
others survived. Copy deleted.

Proof: `EpiphanySoft/MoolaKata:47135796887` (pushed there as `h1-29-lane-9`, also to MojoKata):
killed 36, survived 12 (the 6 queued and the 6 bugs). About 35 minutes.

Doubts:

- `_64`'s right answer is the owner's: the bug test refuses a lotless gift of shares at `lotId`
  (S7.9.3: "shares from a lot"); the other reading, shares given without a lot but with their
  value typed, would make the change itself (the amount check applied to shares) the fix.
- The dialog has no `when` rule for `fromAccountId` (`web/ui/screens/giving.js`, `DonationRec`):
  an account picked under cash stays in the draft when the type is changed to goods or a grant,
  so the `_300` bug is reachable from the screen, not only through the API.
- A donation paid from no account is recorded without a transaction (S7.9.1), so a contribution
  named only by its fund leaves the fund's balance short of it; the test pins only that nothing
  is taken out of the fund, so a deposit into it later would still pass.
- `test_a_refused_donation_is_its_first_refusals_code_and_words` calls `_record(None, None, ...)`:
  its checks read nothing before refusing; should they move to a `_donation_checked` as the plan's
  did (`_plan_checked`), the test follows them.
