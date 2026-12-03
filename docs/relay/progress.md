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
