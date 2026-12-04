# Relay progress: settling mutation survivors, lane 21

Batches 1 to 14 of area ui (docs/relay/batch-N.txt; the area's batches are numbered across lanes 21 and 22): `moolakata/ui/activity.py`, `moolakata/ui/deps.py`, `moolakata/ui/portfolios.py`, `moolakata/ui/reimbursements.py`, `moolakata/ui/save.py`; whole functions of about 40 survivors, a function with more a batch of its own, 489 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale ui's `ui/dashboard.py` and `ui/conventions.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Merged MojoKata main (eaa698f9, with #802) first, per note 17: merge commit e9e84df6.

Files: `web/server/tests/test_activity_text.py` (new: `test_activity.py` is lane 14's, note 15). It renders plain `Activity` entries through `render` (no database, nothing stubbed).

Counts: killed 27, standing 0, queued 0, bug 0, still left 0 (27).

- killed: all 24 of `_fields` (fields said by their names or as recorded, in order, commas then "and"; none says "details") and all 3 of `_txns` (one transaction singular, none and more plural).

Proof: `EpiphanySoft/MoolaKata:47386939725`, success: killed 27.

Doubts: none.

## Batch 2

Files: `web/server/tests/test_activity_text.py` (added to batch 1's file). Plain `Activity` entries through `render`, no database, nothing stubbed. Batch 1's import tests already kill the `added_txns` changes on data.

Counts: killed 43, standing 0, queued 51, bug 0, still left 0 (94).

- killed: who made it (a user, else MoolaKata, or "The host" via the host: 15, 20-24); what is unknown reads "something" and "someone" (27, 29, 34, 35, 38, 40, 57, 58); a link exchange's count and its shares joined by "; ", none after an empty list (71, 73, 75, 76, 206, 212); `added_txns` (108-112, 114, 116, 117, 119, 120); a price source's name (121-123, 125, 127, 128); an unlock's fingerprint (130-132, 134, 136, 137); a kind without words reads "{actor}: {kind}" (226).
- x_render__mutmut_4: remove: `a.detail or "{}"`: `activity.detail` is NOT NULL and `activity.record` always writes JSON, so the `or` is never reached.
- x_render__mutmut_13, _31, _33: equivalent: placeholder "XXXX" for an empty actor/subject id or kind; `_names` has no key with an empty or "XXXX" part (note 13b).
- x_render__mutmut_48, _56: equivalent: placeholder "XXXX" for a missing granteeKind/granteeId (note 13b).
- x_render__mutmut_42, _44, _50, _52: equivalent: a missing granteeKind/granteeId looked up as None rather than "": `_names` holds neither, so "someone" either way.
- x_render__mutmut_78 to _86 (9): remove: `values["added"]` is read by no template (`account.imported` reads `added_txns`).
- x_render__mutmut_72, _74, _77 (count), _100, _102, _105 (count_txns), _113, _115, _118 (added_txns), _90, _92, _95 (allow), _124, _126, _129 (source), _133, _135, _138 (fingerprint), _142, _144, _147 (from), _151, _153, _156 (to), _160, _162, _165 (name), _178 (tool), _184, _186, _189 (why), _198 (files): remove: the `.get` default is never shown: every writer of a kind whose template reads that key records it (`link.pulled`/`link.served` count; `transaction.categorised` count, `rules.applied` only when it changed some; account imports and seeds `added`; `_given` an `Allow`, a required choice; prices, keys, host commands, connector, email, categories, tokens, MCP, copies and storage each write theirs), and for every other kind the value is computed and dropped.

Proof: `EpiphanySoft/MoolaKata:47392861224`, success: killed 43, survived 51 (the 51 queued).

Doubts:
1. A bug outside the batch's survivors: `email.opened` reads "Jane opened a written email to bob@x: something": its template's `{subject}` is the entry's item name (it has none), while the email's subject line is in `detail["subject"]`, never read. Test `test_an_opened_email_names_its_subject_line`, `xfail(strict=True, reason="mutation bug: ...")`, not counted in the batch. Yours to file.
2. Templates with no writer in `src/`: `key.made`, `category.moved`, `category.tax-tag`, `category.retention` (categories write only added, renamed, kind, deleted, merged). Dead text or missing records; for the area PR.
3. The `remove:` defaults are one owner choice for the whole `values` dict: drop the defaults (a missing key fails loudly) or build only the values a template reads.

## Batch 3

Proved on pguerrant/MoolaKata from this batch (note 21).

Files: `web/server/tests/test_activity_visible.py` (new: `test_activity.py` is lane 14's, note 15). Entries made with `activity.record` and read in an unscoped session, where `_visible` alone stands between a user and another's entries (the standing access-check kind, tested unscoped: so killed). Nothing stubbed.

Counts: killed 3, standing 0, queued 1, bug 0, still left 0 (4).

- killed: `_visible` 5, 6, 7 (each user is given exactly their own entries: two of Jane's, so one is never the only one she sees, and one of John's).
- x__filtered__mutmut_4: equivalent: the account filter's `subjectKind == "account"` restates the id: ids carry their table's prefix (schema.md), and every writer records an account's id with kind "account", so no entry of another kind has an account's id. Kept or removed is the owner's choice.

Proof: `pguerrant/MoolaKata:47408038920`, success: killed 3, survived 1 (the 1 queued).

Doubts: none.

Ruling (note 22, the coordinator's, after the batch): the account filter's `subjectKind == "account"` is a second guard, kept and tested directly. `x__filtered__mutmut_4` is killed by `test_the_account_filter_keeps_only_entries_about_an_account` (`test_activity_visible.py`: a hand-made entry of kind "portfolio" carrying the account's id is left out), and is added to `batch-4.names`, so batch 4's proof covers it. Batch 3 now counts killed 4, standing 0, queued 0, bug 0, still left 0 (4).
