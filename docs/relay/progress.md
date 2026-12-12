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

## Batch 2

Files: `tests/test_loans_history_edges.py`, `tests/test_projection_edges.py`,
`tests/test_projections.py`.

Counts (37): killed 14, killed (local) 0, standing 2, queued 21, bug 0, still left 0.

Killed (trial, then proof): `loans.x_servicer_check__mutmut_11` (read as the server, as the
alerts' reconcile check is, a deleted typed balance is no servicer check),
`projections.x__gone__mutmut_7`, `_8`, `_11`, `_12`, `_18`, `_24`, `_26`, `_39`, `_40` (a direct
test of who is told a deleted portfolio's name, every path one row; `_40` a live portfolio
named deleted, note 22), `projections.x_base_of__mutmut_47` (one shared a projection and its
portfolio is told the deleted portfolio's name), `projections.assumptions.x_defaults__mutmut_13`
(S6.3 names education inflation's 5%), `projections.engine.x__simulate__mutmut_85` (the round's
test, a school costing nothing, can't tell `&=` from `=`; a run short one school year and paid
the next has failed), `projections.engine.x__simulate__mutmut_148` (a retirement short by half a
cent still paid its year, a tenth of a cent more is short: the code's "to the cent").

Standing:
- `receipts.x_links__mutmut_10`: standing: filter. `ReceiptLink.deleted == false()`; its callers
  (`delete`, `matches`, `ui/receipts`) read in the user's session, whose view hides it.
- `receipts.x_on_tax_documents__mutmut_10`: standing: filter. `TaxDocument.deleted == false()`;
  read only in the user's session (`delete`, `ui/receipts`).

Queued:
- `loans.x_history__mutmut_28`: equivalent: without the `transactionId IN` filter every live
  split is read, but only `splits.get(t.id)` of the loan's own is used.
- `projections.x_asset_class__mutmut_4`, `_6`: equivalent: `or "XXXX"` for a missing name or
  symbol; no class's pattern matches the placeholder (note 13b).
- `projections.x__gone__mutmut_14`, `_16`: equivalent: `.join(Group, None)` / `.join(Group)` infer
  the same ON from UserGroup's one foreign key to Group.
- `projections.x__gone__mutmut_27`: equivalent: `select(None)` inside `exists(...)`: the same rows
  exist whatever is selected.
- `projections.x__gone__mutmut_58`, `_59`, `projections.x_education_school__mutmut_29`, `_30`:
  equivalent: unread text (the `unscoped=` reason, note 4).
- `projections.x_built_on__mutmut_63`, `_64`, `_67`, `_76`, `_77`, `_78`, `_79`, `_87`:
  equivalent: an unchosen base's value, mix and bitcoin are never read: `prepare` refuses it
  (Unready) and `compute` reads only its label; tracking reads only its (empty) accounts. A
  `shape:` could give an unchosen base no figures at all.
- `projections.x_prepare__mutmut_5`, `_8`, `_9`: mark: `as_server(..., expire=False)` →
  `None` / default / `True`; expiring the user's session after reading the owner's assumptions
  only reloads what it holds. `base_of`'s same line is marked `# pragma: no mutate`.

Proof: EpiphanySoft:48917560159, with batch 3's names in one run (the coordinator's ruling
after per-branch concurrency cancelled 48904331149): killed 14 of this batch's, the 14 counted
killed; the rest survived.

Doubts:
- `_simulate_148` pins the code's half-cent bound ("to the cent", S6.4.2.1) as a rule; if the
  owner reads it as a tuning value, it becomes `mark:`.

## Batch 3

Files: `tests/test_receipts_edges.py`, `tests/test_reading_edges.py`,
`tests/test_receipts_retention.py`, `tests/test_budgets.py`.

Counts (38): killed 8, killed (local) 5, standing 6, queued 19, bug 0, still left 0.

Killed (trial, then proof): `receipts.x_of_item__mutmut_13` (a hand-made link of another kind
naming an item's id, note 22), `receipts.reading.xǁReaderǁread_one__mutmut_62` (a receipt the
upload couldn't draw whose file is lost stays undrawn), `receipts.reading.x__payees__mutmut_11`,
`_26` (a blank or missing payee is none), `receipts.retention.x__link__mutmut_67` (lane 10's
test, which the receipts area PR didn't carry, restated: a gift with no purchase is never
looked up by a null key), `receipts.retention.x_retention__mutmut_108` (links kept as long and
ending on one day are named by category, the later id first), `receipts.retention.x_storage__mutmut_50`
(Storage reads the newest first now, so the round's pruned receipt came last; a pruned newest
one leaves the rest counted), `ui.budgets.x__names__mutmut_8` (a direct test: the names of the
accounts asked for, no others).

Killed (local), every-test functions, left out of the proof names (notes 28, 38):
`receipts.x_receipts_of__mutmut_9`, `_34` (501 transactions asked about, the 501st with a
receipt: listed once), `_19` (a hand-made link of another kind naming a transaction's id),
`receipts.reading.xǁWorkerǁstop__mutmut_3`, `_10` (a worker whose process won't end in the
wait is let go, nothing of its answer kept; the process stood in, note 6).

Standing:
- `receipts.x_of_item__mutmut_15`, `_16`: standing: filter. `ReceiptLink.deleted`,
  `Receipt.deleted`; every caller (`ui/items`, `ui/gifts`, `ui/giving`, `ui/education`) reads in
  the user's session.
- `receipts.x_receipts_of__mutmut_21`, `_22`: standing: filter. The same two; its callers
  (`ui/transactions.shape`, `ui/receipts`) read in the user's session.
- `receipts.x_matches__mutmut_28`: standing: filter. `Transaction.deleted`; read only in the
  receipt's detail, in the user's session.
- `ui.budgets.x__moves_out__mutmut_14`: standing: filter. `BudgetMove.deleted`; both callers (the
  month's view, a move's read) read in the user's session.

Queued:
- `receipts.x_of_item__mutmut_18`, `_20`, `receipts.x_receipts_of__mutmut_24`, `_26`,
  `receipts.reading.x__payees__mutmut_13`, `_15`: equivalent: the join's ON inferred from the one
  foreign key is the same.
- `receipts.reading.x__payees__mutmut_20`: equivalent: `count(None)` is SQLAlchemy's `count(*)`,
  and a transaction's id is never null.
- `receipts.reading.x__payees__mutmut_34`: equivalent: ties by count, not name, keep the rows'
  order, and SQLite returns a GROUP BY's groups in the payee's order (binary, as Python's): the
  same list. Tried with the test above.
- `receipts.reading.xǁWorkerǁ_start__mutmut_37`, `_38`: equivalent: unread text; `call` catches the
  OSError and answers "the reader couldn't start".
- `receipts.reading.xǁWorkerǁ_send__mutmut_3`: equivalent: `os.set_blocking(fd, None)` reads None
  as false, as `False`.
- `receipts.reading.xǁWorkerǁcall__mutmut_30`: equivalent: `to_bytes(4)`'s byte order is `"big"`
  by default.
- `receipts.reading.xǁWorkerǁstop__mutmut_4`: mark: the 5-second wait after a kill is a tuning
  value no requirement names (note 14).
- `receipts.retention.x_deleted_only__mutmut_17`: equivalent: a live receipt not pruned names a
  file `needed` holds, so `not_in(needed)` already leaves every live one out.
- `ui.budgets.x__user_names__mutmut_11`, `_12`, `_13`: equivalent: unread text (the `unscoped=`
  reason).
- `ui.budgets.x__give_landed__mutmut_39`, `_42`: equivalent: the viewer passed to `tree` sets only
  the loans it sees, which change the reserves' balances; `_give_landed` reads only which
  reserves are held where and what is unassigned of the money landed.

Proof: EpiphanySoft:48917560159 (with batch 2's names), on `batch-3-proof.names`: the 24 not
every-test; killed 8, the 8 counted killed; the rest survived. An earlier dispatch, 48904391208,
was cancelled by the next.

Proof pending: memory (every-test functions, notes 28, 38): `receipts.x_receipts_of__mutmut_9`,
`_19`, `_34`, `receipts.reading.xǁWorkerǁstop__mutmut_3`, `_10` (killed (local)); the other
every-test names here are queued or standing and were not proved.

Doubts:
- `_link_67` (group b): lane 10's test (`test_a_gift_with_no_purchase_is_kept_for_ever_…`) never
  reached main with the receipts area PR (#761); restated here as it was.
- `storage_50` and `_names_8` (group b): their round tests still exist; Storage now reads
  receipts newest first (#888's sortings) and the budget views ask only for ids they look up,
  so a new direct test states each rule.

## Batch 4

Files: `tests/test_assets_edges.py`, `tests/test_loans_routes.py`, `tests/test_projection_edges.py`.

Counts (31): killed 7, killed (local) 0, standing 6, queued 18, bug 0, still left 0.

Killed (trial, then proof): `ui.items.x__values__mutmut_123`, `_132`, `_133` (a property's
closing costs below zero are refused at their field), `_305`, `_330` (a gift valued at spot, and
a property given and depreciated, keep the giver's holding and every field of their kind),
`ui.loans.x__check__mutmut_283` (points on another loan are refused as not of its kind alone,
never also checked as a mortgage's), `ui.projections.x__num__mutmut_1` (a blank figure is refused
only where read as it is or asked for).

Standing:
- `ui.budgets.x__ba_rows__mutmut_10`: standing: filter. `BudgetAccount.deleted`; every caller reads
  in the user's session.
- `ui.education.x_contributions_view__mutmut_15`: standing: filter. `Contribution.deleted`; read in
  the user's session (the route, a tag's read).
- `ui.items.x__secured__mutmut_12`: standing: filter. `Account.deleted`; `list_items` and `detail`
  read in the user's session (a direct test reads it unscoped, but no server work does).
- `ui.loans.x__equity__mutmut_45`, `ui.loans.x__unpaired_payments__mutmut_12`,
  `ui.loans.x__plans__mutmut_10`: standing: filter. `Loan.deleted`, `Transaction.deleted`,
  `PayoffPlan.deleted`; read only in the user's session (the loan's view, candidates, the plans).

Queued:
- `ui.budgets.x__budget_delete__mutmut_13`, `_14`, `_15`, `ui.receipts.x_row__mutmut_10`, `_11`:
  equivalent: unread text (the `as_server`/`unscoped=` reason).
- `ui.budgets.x__budget_delete__mutmut_18`, `_21`, `_22`: mark: `as_server(..., False)` → `None` /
  default / `True`; expiring the user's session after clearing the followers only reloads what
  it holds, read by nothing after. (As batch 2's `prepare`.)
- `ui.education.x_contributions_view__mutmut_14`: equivalent: without the `transactionId IN`
  filter every tag the user reads is read, but only its rows' are looked up.
- `ui.giving.x__org_values__mutmut_108`: remove: `pledgeEvery if body.pledge else None`; a save
  sending how often with no pledge is refused (`not_of_kind`, R3.11) and a pledge of 0 is
  refused, so `body.pledgeEvery` is already None without a pledge (note 7).
- `ui.items.x__secured__mutmut_14`, `_16`: equivalent: the join's ON inferred from Loan's one
  foreign key to Account is the same.
- `ui.loans.x__check__mutmut_250`: equivalent: `has |= …` → `has = …` on the empty set it starts as.
- `ui.projections.x_row__mutmut_12`: equivalent: a row reads only the tracking's status, the same
  for every viewer (the viewer changes only its points).
- `ui.projections.x__extra__mutmut_4`, `_7`, `_8`: equivalent: every field `_extra` is given is
  dotted (`builtOn.`, `inputs.`…), so `rsplit(".")`, `rsplit(".", 2)` and `[+1]` give its last
  part as `rsplit(".", 1)[-1]` does.
- `ui.projections.x__extra__mutmut_12`: equivalent: `not_of_kind({field: False})` refuses it as
  `True` does (only None, "" and [] are unsent).

Proof: EpiphanySoft:48904617471, killed 7, survived 24 (every one counted killed shows killed;
the rest are the standing and queued ones).

Doubts:
- The proofs of batches 1 to 3 dispatched while another of this branch's ran were cancelled by
  the workflow's per-branch concurrency (48900800885, 48904331149, 48904391208); not a run
  failure. Each batch is proved again, one at a time.
