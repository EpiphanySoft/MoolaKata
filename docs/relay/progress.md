# Relay progress: settling mutation survivors, lane 25

Batches 12 to 23 of area store (docs/relay/batch-N.txt; the area's batches are numbered across lanes 24 to 26): `moolakata/store/commit_checks.py`, `moolakata/store/copies.py`, `moolakata/store/copy.py`, `moolakata/store/data_version.py`, `moolakata/store/db.py`, `moolakata/store/entities/sharing.py`, `moolakata/store/maintenance.py`, `moolakata/store/mapping.py`, `moolakata/store/migrate.py`, `moolakata/store/reencrypt.py`; whole functions of about 40 survivors, a function with more a batch of its own, 444 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Batch 22 also carries `reencrypt.run`'s seven changes that ended with exit 2 (brief, *Batch 22*), 451 in all. Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on pguerrant/MoolaKata.

## Batch 12

Files: `web/server/tests/test_store_edges.py` (two tests added in a new section, *the checks before a write commits*, one in *the copies on the host*; `test_the_copies_list_passes_over_what_isnt_one` gains a folder not named as a backup).

Counts (37): killed 36, standing 0, queued 1, bug 0, still left 0.

Tests:
- `test_each_copy_is_listed_with_its_kind_time_size_and_what_it_is`: every kind of copy with its whole listed record (kind, name, made, bytes, what, keyring read): a backup with a manifest time and one whose manifest names none, a pre-upgrade copy with and without its keyring beside it, a before-restore folder, a set-aside keyring; modified times set apart from manifest times. Kills `_bytes` 3 and `copies` 15–162 but 97.
- `test_the_copies_list_passes_over_what_isnt_one`: a folder in the backup directory not named `moolakata-*` is no copy (`copies` 5).
- `test_a_registered_check_runs_before_every_write_commits` (`register` 1) and `test_a_write_begins_with_nothing_noted_by_the_one_before` (`reset` 5, asserting the second write is on the same pooled connection so the test means something). `CHECKS` is monkeypatched to an empty list for the first; no module internals stubbed.

Queued:
- `moolakata.store.copies.x_copies__mutmut_97`: equivalent: `_bytes` of a missing keyring is 0 either way (a missing path is no file and globs nothing), so `ring.exists() or True` sizes every pre-upgrade copy the same; the `ring.exists()` guard could go.

Every killed one was tried first on a scratch copy of the module (notes 1): all 36 killed, 97 survived.

Proof: `pguerrant/MoolaKata:47450990785`, killed 36, survived 1 (`copies` 97, queued above): every one counted killed shows killed.

Doubts for the coordinator:
- `copies` 97's guard (`if ring.exists() else 0`) adds nothing; queued `equivalent:` rather than `remove:`, since no output differs; the walk may prefer to drop it.
- `register` runs only at import in the app (`taxes.closed`), but a direct test calling it kills the change (notes 2, 3), so no import-time mark was needed.
