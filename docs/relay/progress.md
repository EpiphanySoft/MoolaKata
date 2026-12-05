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

## Batch 13

Files: `web/server/tests/test_store_edges.py` (five tests added in *the copies on the host*).

Counts (39): killed 22, standing 0, queued 17, bug 0, still left 0.

Tests:
- `test_a_backup_rewritten_under_a_new_key_keeps_its_earlier_phrases_and_a_whole_manifest`: a backup (keyring with an earlier phrase in its list, a database under the old key, a receipts folder, a stale manifest) re-encrypted: its keyring keeps `previous`, its whole manifest (each file's bytes and sha256, `masterKey`, the mac) and `check_backup` pass, the receipts folder is left as it is. Run from `tmp_path` (`monkeypatch.chdir`), see doubts. Kills `_refresh_manifest` 39, 40, 43–46, `reencrypt_with` 15, 25, 37.
- `test_a_copy_whose_database_a_stopped_run_rekeyed_only_takes_its_keyring`: a pre-upgrade copy whose database is already under the new key takes its keyring, nothing left beside it (`reencrypt_with` 25–28).
- `test_a_copy_made_before_a_migration_without_its_keyring_is_removed` (`remove` 11, 12).
- `test_forgetting_a_previous_key_drops_only_it_from_the_keyring`: the keyring read back equals the old one less that entry (`forget_previous` 13, 19, 26).
- `test_a_copy_is_written_into_a_private_folder_made_on_its_way`: `export` to a path whose folders don't exist, umask 022: folder 0700, copy 0600 alone in it, opens under its key (`export` 2, 4, 5, 7, 8). A tiny database of its own, no store.

Queued:
- `moolakata.store.copies.x_remove__mutmut_4`, `_5` (keyring kind), `_9`, `_10` (pre-upgrade's database): remove: `missing_ok` on the copy's own file, which `find` has just listed, so it exists but for a removal racing another; a backup or before-restore folder gone the same way raises (`shutil.rmtree`), so the flag only half-states "a gone copy is no error": the owner decides that rule for all kinds (then a test) or the flag goes.
- `moolakata.store.copies.x__refresh_manifest__mutmut_32`, `_34`, `_35`: mark: the hash's read size (1 MiB, whole file, 2 MiB): a chunk size no requirement names (notes 14); the hash is the same.
- `moolakata.store.copies.x_reencrypt_with__mutmut_19`, `_20`: equivalent: the name of the keyring written aside (`keyring.next` in the copy's folder) is read by nothing; a second run writes and takes the same name, so only the name of a file a crash leaves differs.
- `moolakata.store.copy.x_export__mutmut_13`, `_14`: equivalent: the export's temporary name (`<dest>.part`); written, synced and renamed in one call, read by nothing else (the backup's `.part` folders and the pre-upgrade glob don't match either name), so only the name of a file a crash leaves differs.
- `moolakata.store.copy.x_export__mutmut_23`, `_27`, `_31`: equivalent: SQL keywords and function names in lower case (`key`, `select`, `detach database`); SQLite reads them alike.
- `moolakata.store.copy.x_export__mutmut_28`, `_32`: equivalent: `SQLCIPHER_EXPORT('COPY')`, `DETACH DATABASE COPY`: SQLite's schema names are case-insensitive, so `COPY` is the attached `copy`.
- `moolakata.store.copy.x_export__mutmut_41`: equivalent: the copy opened in text mode only to `fsync` its descriptor; nothing is read.

Also noted (counted killed): `export`'s `parents=True` (2, 5, 8) is killed by a direct test of export's own rule (notes 3), but no caller needs it: `migrate` exports into `data_dir/pre-upgrade/` and `backup` into a `.part` folder it has made, both under folders that exist: remove: `parents=True` could go (the 0700 mode still matters: it makes `pre-upgrade/` at the first migration's copy).

Every killed one was tried first on a scratch copy of the module (notes 1).

Proof: `pguerrant/MoolaKata:47460378290` (all 39), killed 21, survived 18: the 17 queued, and `reencrypt_with` 25, killed locally. Under 25, `copy.verify(None, key)` opens a database named `None` in the working directory: it passes when that file is new or under the same key, fails otherwise, so whether the copy is re-keyed depended on what earlier tests had left there (mutmut's working directory, and my scratch trial's: it left `web/server/None`, removed). The manifest test now runs from its own `tmp_path`, so a wrong path always opens a new database and the copy, left under the old key, fails `check_backup`. Second proof of the 12 changes that test reaches: `pguerrant/MoolaKata:47464573667`, killed 12 (25 among them): every one counted killed shows killed.

Doubts for the coordinator:
- `reencrypt_with` on a before-restore folder: a restore moves the data directory's `keyring.next` (a pending re-encryption's) into that folder (`maintenance.RESTORED`), and the copy's re-encryption writes its own new keyring aside under the same name, `keyring.next`, overwriting it, then renames it to `keyring`. Not tested or queued (no survivor names it); worth a look whether that folder's pending `keyring.next` should be kept.
- A migration's export stopped part-way leaves `pre-upgrade/moolakata-before-*.db.part`, under the data key, which `copies` doesn't list (its glob is `*.db`) and nothing removes, so Settings can't remove it and a re-encryption doesn't rewrite it (S15.7: every copy is listed so it can be removed). Backups' `.part` folders are cleared; this file isn't. Possibly a gap for an issue.
- `remove` 4, 5, 9, 10 queued `remove:` rather than killed by a "removing a gone copy is no error" test, since folders don't follow that rule; say if you'd rather pin it for the two file kinds.
