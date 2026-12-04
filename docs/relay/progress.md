# Relay progress: settling mutation survivors, lane 21

Batches 1 to 14 of area ui (docs/relay/batch-N.txt; the area's batches are numbered across lanes 21 and 22): `moolakata/ui/activity.py`, `moolakata/ui/deps.py`, `moolakata/ui/portfolios.py`, `moolakata/ui/reimbursements.py`, `moolakata/ui/save.py`; whole functions of about 40 survivors, a function with more a batch of its own, 489 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale ui's `ui/dashboard.py` and `ui/conventions.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Merged MojoKata main (eaa698f9, with #802) first, per note 17: merge commit e9e84df6.

Files: `web/server/tests/test_activity_text.py` (new: `test_activity.py` is lane 14's, note 15). It renders plain `Activity` entries through `render` (no database, nothing stubbed).

Counts: killed 27, standing 0, queued 0, bug 0, still left 0 (27).

- killed: all 24 of `_fields` (fields said by their names or as recorded, in order, commas then "and"; none says "details") and all 3 of `_txns` (one transaction singular, none and more plural).

Proof: `EpiphanySoft/MoolaKata:47386939725`, success: killed 27.

Doubts: none.
