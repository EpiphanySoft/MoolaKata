# Relay progress: settling mutation survivors, lane 12

Lane 1's batches 40 to 43 (docs/relay/batch-N.txt, keeping lane 1's numbers), split off lane 9 on Dec 3 to run alongside it: areas giving (`ui/giving.py`) and loans, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). Its tests go in test files of its own (lane 9 keeps `test_giving_edges.py` and the files it made), so the branches merge cleanly. One agent at a time; the coordinator checks each batch before the next starts. Proofs on donclaudio777/MoolaKata.

## Batch 40

Files: `web/server/tests/test_giving_ui_edges.py` (new; lane 9 keeps `test_giving_edges.py`):
`test_a_donation_read_back_counts_as_its_owners_plan_for_its_year` (a 2026 plan counting grants
as granted beside a 2027 one counting them when funded; a 2025 grant with no plan),
`test_a_reader_of_a_donation_is_told_he_may_not_change_it` (403 share-read-only and its words),
`test_a_donation_names_none_of_its_owners_organisations_once_deleted`,
`test_a_donation_names_an_organisation_of_its_own_giving_not_one_of_a_plan_it_reads` (John reads
Jane's plan, so her organisation is in his session; refused recorded and changed),
`test_a_plan_changed_is_one_the_caller_reads_and_not_deleted_whatever_the_session` (direct
`_gplan_editable` in an unscoped session: another's plan and a deleted one are 404),
`test_nothing_is_added_to_a_plan_shared_to_read` (organisation and donation: 403 read-only and
its words), `test_a_donation_added_to_a_plan_shown_is_in_the_plans_year` (2025-12-31 into a
2026 plan: field, code, words), `test_a_plan_neither_shared_nor_there_is_not_found_to_change`,
`test_a_plan_a_writer_changes_reads_back_with_what_he_holds` (writable, not mine, not
shareable), `test_a_donation_recorded_into_a_plan_is_its_owners_activity_and_its_recorders`
(S10.8: kind, actor, text in both feeds), `test_a_receipt_taken_off_a_donation_is_no_longer_kept_with_it`
(two receipts, one removed: its links empty, the other's the donation),
`test_a_donation_sent_back_with_its_amount_unchanged_is_not_refused`. Nothing stubbed; every
record made through the API (the one direct call uses a `SimpleNamespace` ctx, as lane 2's do).

Counts (40): killed 38, standing 0, queued 2, bug 0, still left 0.

`_gplan_editable_15` (`p.deleted or held is None` → `and`) restates the session's scoping (a
user's session reads neither a deleted plan nor one they hold nothing on); per the brief it is
counted killed, by the unscoped-session test.

Queued:

- `moolakata.ui.giving.x__writable__mutmut_6`: remove: the noun "donation" passed to `access.need` restates its default, `Donation.__name__.lower()`; the refusal's words are the same without it.
- `moolakata.ui.giving.x__writable__mutmut_12`: remove: the same argument left out.

Also for the owner (coordinator's note 3), killed by a test of the rule:

- `moolakata.ui.giving.x__donation_current__mutmut_7`: remove: `out["amount"] = d.amount` restates the line above it (`amount` is one of `DonationIn.model_fields`, so `getattr(d, "amount", None)` already put it there).
- `moolakata.ui.giving.x__org_of__mutmut_6`, `x__gplan_editable__mutmut_15`: remove: each `o.deleted` / `p.deleted` (and `held is None`) restates the session's scoping on every path that reaches it through the API; only a session reading as the server tells them apart.

Tried each change before the proof against the new file, on a copy of `src/` in the scratchpad
(the unchanged copy passing first): 38 killed, the 2 queued survived. Copy deleted.

Proof: `donclaudio777/MoolaKata:47070484763`: killed 38, survived 2 (the 2 queued). About 56 minutes.

Doubts:

- `_gplan_read`'s fallback `held or access.OWNER`: no path I found reads a plan back with no
  perms (the create's read sees its own new row), so the fallback looks unreachable; no survivor
  shows it, for the owner to weigh.
- The existing `test_a_writer_changes_and_deletes_the_plans_entries_a_reader_cant` accepts 403 or
  404 for a reader's change; the new test pins 403 `share-read-only` for a donation.

## Batch 41

Files: `web/server/tests/test_giving_ui_edges.py` (its docstring, and five tests):
`test_a_change_naming_the_plan_shown_moves_nothing_and_is_not_refused` (a writer's change sent
with `planId`), `test_a_donations_notes_change_after_the_fact_and_blank_ones_are_none`,
`test_only_a_grant_from_a_fund_is_paid_or_not` (a cash gift's tick stays none; a grant's change
leaving it unsaid keeps it), `test_a_donation_to_an_organisation_since_deleted_still_changes_after_the_fact`,
`test_a_contribution_into_a_fund_is_given_to_no_organisation` (a change naming one leaves none).
The refusal's code and words (`_19` to `_29`) and the notes (`_37`, `_38`) were already caught
by batch 40's `test_a_donation_sent_back_with_its_amount_unchanged_is_not_refused`. Nothing
stubbed; every record made through the API.

Counts (16): killed 16, standing 0, queued 0, bug 0, still left 0.

Tried each change before the proof on a copy of `src/` in the scratchpad (the unchanged copy
passing first): 16 killed. Copy deleted.

Proof: `donclaudio777/MoolaKata:47080887201`: killed 16. About 51 minutes.

Doubts:

- A DAF contribution's organisation: `_record` stores one if a create sends it (the dialog hides
  the field for that kind, so it sends none), while `_donation_update` ignores one sent with a
  change. The new test pins the change's side (none); the create's side is for the owner to
  weigh (refuse it, or drop it as the change does).

## Batch 42

Files: `web/server/tests/test_loans_history_edges.py` (new; `test_loans_edges.py` is main's, its
helpers imported): `test_read_as_the_server_a_loans_deleted_terms_are_no_terms`,
`test_read_as_the_server_a_deleted_payment_or_part_of_a_split_counts_for_nothing` (both in the
`unscoped` session: a budget's month reads `loan_of` and `history` as the server, S7.3, so the
`deleted` filters there are the only ones), `test_a_record_with_no_payment_recorded_has_no_start`
(direct, note 3), `test_a_loan_secured_by_a_home_has_its_servicer_check` (a home with no value
typed, so `terms_of` reads the session). Nothing stubbed.

Counts (39): killed 5, standing 1, queued 33, bug 0, still left 0.

Killed: `loan_of_5`, `history_13`, `history_23`, `_record_starts_4`, `servicer_check_41`.

Standing:

- `moolakata.loans.x_modes__mutmut_7`: standing: filter: `Transaction.deleted == false()`; `modes`' only callers (`ui/loans.py`: the loan's view, candidates, the payoff plans) read in the user's session (`db.read(user=...)`), whose Transaction view (`Seen.child("accountId")`) hides a deleted row.

Queued:

- `moolakata.loans.x__record_starts__mutmut_4`: remove: the `if real else None` guard (killed by the direct test): `split_for`, its one caller, always passes the payment being split, which is recorded.
- `moolakata.loans.x_servicer_check__mutmut_31`: remove: `clock.today()` passed to `history` restates its default (`today or clock.today()`).
- `moolakata.loans.x_history__mutmut_22`: equivalent: without the transaction-id filter every live split is read, but only the loan's own transactions' are looked up (`splits.get(t.id)`); the filter keeps the read small.
- `moolakata.loans.x_history__mutmut_50`: equivalent: a row of 0 is skipped just above, so `< 0` and `<= 0` read the same rows as draws.
- `moolakata.loans.x_history__mutmut_70`, `_72`, `_74`, `_75`: equivalent: each default (`""` for no category, `""` for one not shipped) only leads to `by_part`'s own default, principal; no part's key is `""`, `None` or `"XXXX"`. `by_part.get(keys.get(sp.categoryId), "principal")` reads the same (the owner may remove the two defaults).
- `moolakata.loans.x_history__mutmut_104`, `_109`, `_112`: equivalent: in `history`, Automatic can't change the result: with no payment recorded (`paid` false), assumed and recorded here both assume until today and there is nothing to split; with one, Automatic is recorded here whatever the connection. A 0.00 row (`>= 0`) or the connection test only matter where the mode doesn't (`row.paymentsMode or RECORDED` would read the same; the owner may weigh `remove:`).
- `moolakata.loans.x_settle__mutmut_6`: equivalent: `covered` is read only when assumed days are added (`if assume`).
- `moolakata.loans.x_settle__mutmut_9`: equivalent: `catch_up=None` reads as False.
- `moolakata.loans.x_settle__mutmut_17`, `_28`: equivalent: the sort's tie-break tag never decides: a recorded payment dated on a payment day pays that day, so no assumed one shares its date (and the sort is stable with the recorded ones first).
- `moolakata.loans.x_settle__mutmut_85`, `_88`: equivalent: given the walk, `split_for` reads `draws` and `catch_up` only to build one.
- `moolakata.loans.x_settle__mutmut_89`, `_96`: equivalent: without the walk, `split_for` builds the same one from the payments before (speed only: a walk per payment instead of one).
- `moolakata.loans.x_day_of__mutmut_12`: equivalent: the loop's starting guess; the day a payment goes with is never before the one `months_between - 1` names, so starting one lower walks one step more to the same day.
- `moolakata.loans.x__covered__mutmut_23`, `moolakata.loans.xǁ_Walkerǁ_day_for__mutmut_9`: equivalent: at `low == k`, taking `low` is taking `k`.
- `moolakata.loans.x__owed_before__mutmut_13`, `x_balance_on__mutmut_12`, `x_balance_on__mutmut_19`: equivalent: the sum's start is added to a Decimal (the principal, or `ZERO`), so int 0 keeps the result a Decimal of the same value.
- `moolakata.loans.xǁ_Walkerǁ__init____mutmut_13`, `_20`, `_23`: equivalent: `low` starting one past the record's first day reads the same: `settled` is the day of the first payment recorded, which pays that day itself (`day_of`), and the days walked before it (assumed) are all below `low` either way; with catch-up off `low` is never read.
- `moolakata.loans.x__due__mutmut_2`, `_59`: equivalent: `balance_on`, read to the day before, already leaves out a payment dated on the day (or on `e`).
- `moolakata.loans.x__due__mutmut_89`: equivalent: the row's balance is read by no caller (`_as_scheduled` reads its parts, `_missed` sets its own).
- `moolakata.loans.x_split_for__mutmut_11`: equivalent: the payment looked up (`walker.look`, `_record_starts`) is read only by its day and whether it is assumed, never its amount.
- `moolakata.loans.x_split_for__mutmut_17`: equivalent: `settled` only sets the oldest day unpaid, which only catching up reads.
- `moolakata.loans.x_split_for__mutmut_91`: equivalent: at `rest == 0` the branch leaves every part as it was and rest 0 (`Decimal("0")` for `0.00`: the same value; Money writes cents).

Tried each change before the proof on a copy of `src/` in the scratchpad (the unchanged copy
passing first): 5 killed, 34 survived. The pure functions' equivalents were also checked by
running 3,000 random loans (amortized and daily, HELOC draws, resets, typed payments, split and
whole payments, both modes) through `settle`, `summary`, `split_new` and `balance_on` with each
change: every output the same, `_record_starts_4` differing only through the direct call. Copy
and scripts deleted.

Proof: proof pending (donclaudio777/MoolaKata:47091211648, mutate loans.n-1): its test map, stats and plan
jobs passed; the one mutate job (all 39 changes) was still running at 6:30 AM, about 92 minutes
in. Expected from the local tries: killed 5 (the five above), survived 34 (the standing one and the
33 queued).

Doubts:

- `history`'s Automatic (`_104`, `_109`, `_112`): it can't change what `history` gives, so it
  reads as dead logic; queued as equivalents rather than `remove:`, since the owner may want the
  mode read the same way everywhere (`modes` does matter for the screen).
- 33 of 39 queued, nearly all equivalents of one kind: redundant bounds and defaults in the
  schedule's walk. Queued one line each as the brief asks; the owner may settle them in bulk.

## Batch 43

Files: `web/server/tests/test_loans_history_edges.py` (this lane's):
`test_a_loans_start_is_checked_against_its_earliest_payment_or_draw` (direct: a real `Ctx` on
the `unscoped` session, its caller and request unread by `_start_fits`; SQLite's
`PRAGMA reverse_unordered_selects` on the test's own store, since the (accountId, date) index
otherwise returns the rows in date order with no `order_by` at all). Nothing stubbed.

Counts (26): killed 1, standing 5, queued 20, bug 0, still left 0.

Killed: `moolakata.ui.loans.x__start_fits__mutmut_3`.

Standing:

- `moolakata.ui.loans.x__equity__mutmut_41`: standing: filter: `Loan.deleted == false()`; `_equity` is read only by `view`, whose one caller (`get_loan`) reads in the user's session (`db.read(user=...)`), whose Loan view (`Seen.child("accountId")`) hides a deleted row.
- `moolakata.ui.loans.x__unpaired_payments__mutmut_8`: standing: filter: `Transaction.deleted == false()`; read only by the payment candidates' route, in the user's session (Transaction: `Seen.child("accountId")`).
- `moolakata.ui.loans.x__plans__mutmut_7`: standing: filter: `PayoffPlan.deleted == false()`; read by `list_plans` (`db.read(user=...)`) and `follow_plan` (`db.tx(user=...)`) (PayoffPlan: `Seen.child("accountId")`).
- `moolakata.ui.loans.x__following__mutmut_7`: standing: filter: `PayoffPlan.deleted == false()`; read only by `view` (`get_loan`, the user's session).
- `moolakata.ui.loans.x__start_fits__mutmut_8`: standing: filter: `Transaction.deleted == false()`; run only by the save (`db.tx(user=c.id)`).

Queued:

- `moolakata.loans.x_schedule__mutmut_38`, `_41`, `_42`: equivalent: `_walk` gives one entry per payment (`[w.add(p) for p in payments]`), so `zip`'s `strict` never fires.
- `moolakata.loans.x_schedule__mutmut_126`, `_128`: equivalent: assumed as scheduled (`catch_up` off), `settled` is today, so every payment day before today is in `paid` and `max(paid) + 1` sets `k`: the bound's assumed branch (`timedelta(0)`) never decides (the owner may weigh `remove:` for the loop in that mode).
- `moolakata.loans.x_schedule__mutmut_201`: equivalent: `balance_on`, read to the day before `e`, already leaves out a payment dated on `e` (as batch 42's `_due_2`, `_59`).
- `moolakata.loans.x_schedule__mutmut_219`: equivalent: `None` reads as false as `False` does.
- `moolakata.loans.x__missed__mutmut_6`: equivalent: payment day 1 is never missed: recorded here, the days before the record's start are settled and the first payment recorded pays the record's start day itself, so day 1 is in `paid` wherever the record starts; with none recorded, every day before today is settled.
- `moolakata.loans.x__missed__mutmut_16`, `_18`: remove: `max`'s `default=t.start` is never read: a day missed needs a payment recorded (above), so `payments` is never empty there.
- `moolakata.ui.loans.x_view__mutmut_69`, `_72`: remove: `today` passed to `history` restates its default (`today or clock.today()`; `view`'s today is `clock.today()`).
- `moolakata.ui.loans.x_view__mutmut_87`, `_90`: equivalent: without the history given, `servicer_check` reads the same `history(s, a, clock.today())` again (speed only).
- `moolakata.ui.loans.x__equity__mutmut_18`: equivalent: `valuation.prices` reads a `None` day as `clock.today()`, `view`'s today.
- `moolakata.ui.loans.x__equity__mutmut_23`: equivalent: an item with no metal has no spot (`_spot_ids` reads only items at spot, which always name their metal), so `.get("")` and `.get("XXXX")` both find none.
- `moolakata.ui.loans.x__equity__mutmut_52`: equivalent: the sum is added to `owed`, a Decimal, so int 0 keeps the result a Decimal of the same value.
- `moolakata.ui.loans.x__terms__mutmut_41`, `_45`: equivalent: `access._want` reads `None` and the default `"read"` alike: no permission asked beyond reading.
- `moolakata.ui.loans.x__following__mutmut_37`: equivalent: `Following.actual` is `Money`, whose validator makes int 0 a Decimal: the same model and JSON (checked).

Tried before the proof: the `_start_fits_3` change on a copy of `src/` in the scratchpad (the
unchanged copy passing first): killed. The ten `moolakata/loans/__init__.py` changes were run
through `settle`, `summary` and `schedule` (with and without a plan's extra) on 1,500 random
loans (amortized and daily, HELOC draws, resets, PMI, 0 to 12 payments recorded, both modes):
every output the same; the harness, checked with three changes of its own, told them apart.
Copy and scripts deleted.

Proof: `EpiphanySoft/MoolaKata:47107076515` (its first try failed in setup, a 403 on the Deno
download in test map 6; the coordinator reran the failed jobs): killed 1, survived 25 (the
five standing and the 20 queued), as the local tries said.

Doubts:

- `schedule`'s first-day-ahead loop and `_missed`'s default (`_126`, `_128`, `_16`, `_18`)
  only matter in shapes the record's start already settles; the owner may simplify both.
