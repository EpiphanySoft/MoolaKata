# Lane 34 progress

## Batch 1

Files: `tests/test_assets_edges.py`, `tests/test_budgets.py`, `tests/test_envelope.py`,
`tests/test_budget_plan.py`, `tests/test_recurring_schedule.py`, `tests/test_giving_edges.py`.

Counts (40): killed 10, killed (local) 0, standing 2, queued 28, bug 0, still left 0.

Killed (trial, then proof): `assets.x_periods_of__mutmut_10` (read as the server, as the tax
book's residences are, a deleted period is none of a home's), `budgets.xǁTreeǁchildren__mutmut_1`,
`budgets.xǁ_Totalsǁ__init____mutmut_4`, `budgets.x_cash_flow__mutmut_59`,
`budgets.envelope.x__covered_first__mutmut_11`, `budgets.envelope.x__payments__mutmut_23`,
`budgets.plan.x_estimate__mutmut_39`, `_42` (the window test's bill is now paid twice, so its
first payment on the bound decides), `budgets.recurring.x_detect__mutmut_25` (the round's test
no longer has a payee seen once before a series; a new one does),
`giving.x__kept_deductible__mutmut_10` (a hand-made gift naming another owner's deleted charity,
note 22).

Standing:
- `education.x_accounts_for__mutmut_13`: standing: filter. `EducationPlan.deleted == false()`; its
  one caller (`ui/education.start_goal`) reads in the caller's session, whose view hides it.
- `giving.x_funds__mutmut_12`: standing: filter. `Account.deleted == false()`; read only in the
  Giving view's session (`ui/giving`), whose view hides a deleted fund.

Killed, with a line for the owner too (note 3, not counted as queued):
- `budgets.xǁTreeǁchildren__mutmut_1`: remove: `Tree.children` has no caller (`ui/categories`
  calls `categories.children`); killed by a direct test of its rule (note 3), the method could go.
- `budgets.xǁ_Totalsǁ__init____mutmut_4`: remove: `amounts` sets `day` before every count, so
  `_Totals`' `day is not None` test never fails through it; killed by a direct test (note 3).

Queued:
- `budgets.x_amounts__mutmut_87`: equivalent: `t.amount < 0` → `<= 0`; a transfer of nothing
  already `continue`s on the line above (the walk's zero-transfer rule), so 0 never reaches it.
  The round's test (`test_only_money_out_to_a_loan_is_a_payment`) caught it before that line.
- `budgets.xǁ_Totalsǁ__setitem____mutmut_12`: equivalent: `day < first[key]` → `<=`; on the same
  day it writes the same day.
- `budgets.envelope.x__payments__mutmut_16`: equivalent: without `transferId IS NOT NULL` a
  deposit with no transfer finds no other half (`others.get(None)`), never inside the budget.
- `budgets.plan.x__transfers_in__mutmut_14`: equivalent: likewise, `Transaction.id IN (NULL, …)`
  matches nothing for a deposit with no transfer.
- `budgets.plan.x_planned_elsewhere__mutmut_23`: equivalent: `sum(…, ZERO)` → `sum(…)`; inside
  `if plans`, at least one Decimal is summed, so the result is a Decimal either way.
- `budgets.plan.x_planned_elsewhere__mutmut_48`, `_49`: equivalent: inside `plan.ownerId ==
  b.ownerId`, `givers(None, b.ownerId)` and `givers(plan, None)` are both `[b.ownerId]`
  (the call could be `[b.ownerId]`).
- `budgets.plan.x__taken__mutmut_24`: equivalent: without the `transactionId IN own` filter
  every live split is read, but only `parts.get(t.id)` of the bills' own is used.
- `budgets.recurring.x_schedule_of__mutmut_29`, `_30`: equivalent: `days < 20` → `<= 20` /
  `< 21`; `days` is an interval's (15.22 or 30.44 either side), never 20.
- `budgets.recurring.x_schedule_of__mutmut_35`: equivalent: `months=1` is `Schedule`'s default.
- `budgets.recurring.x_payee_key__mutmut_2`: equivalent: a grouping key never shown; its words
  are lowercase letters and `&`, so any joiner without them keeps the same payees together.
- `budgets.reserves.x_given_of__mutmut_10`, `_12`: equivalent: `.join(Budget, None)` / `.join(Budget)`
  infer the same ON from BudgetMove's one foreign key to Budget.
- `budgets.reserves.x_given_of__mutmut_2`, `_18`: equivalent: `.limit(None)` / `.limit(2)`;
  `s.scalar` reads the first row only.
- `education.x_contributions__mutmut_38`: equivalent: without the `transactionId IN` filter every
  live tag is read, but only `tags.get(t.id)` of the 529's own deposits is used (`named` reads
  more people's names, answering the same).
- `giving.x_gift__mutmut_5`, `_6`: equivalent: `to = None` / `False`; `toDeductible` is read only
  for a gift with no live organisation that isn't a contribution, where the `else` sets it.
- `giving.x_gift__mutmut_34`, `giving.x__kept_deductible__mutmut_14`: equivalent: `or "XXXX"`
  differs only for an organisation id equal to the placeholder (note 13b).
- `giving.x__kept_deductible__mutmut_16`, `_17`, `giving.x__kept_name__mutmut_25`, `_26`:
  equivalent: unread text (the `unscoped=` reason, note 4).
- `giving.x__kept_name__mutmut_20`: equivalent: the fallback runs only when `s.get` found no
  row; a live row of the reader's own is always found there, so `deletedAt IS NOT NULL` only
  restates it.
- `giving.x_parts__mutmut_37`, `_39`: equivalent: `.join(Transaction, None)` / `.join(Transaction)`
  infer the same ON from Split's one foreign key to Transaction.

Proof: EpiphanySoft:48913454158, killed 10, survived 30 (the 10 counted killed; the rest are
the standing and queued ones). An earlier dispatch, 48900800885, was cancelled by a later one
on the branch (per-branch concurrency).

Doubts:
- Filters the access view also applies: counted killed where server work reaches them
  unscoped (`periods_of` through the tax book's panels; in batch 2 `servicer_check` through the
  alerts), "standing: filter" where every caller reads in the user's session.
- `_kept_deductible_10`, and batch 2's `_gone_40`, batch 3's `of_item_13` / `receipts_of_19`:
  second guards killed with a hand-made row (note 22).
