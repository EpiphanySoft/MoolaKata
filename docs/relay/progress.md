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
