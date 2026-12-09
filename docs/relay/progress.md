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

## Batch 14

Files: `web/server/tests/test_store_edges.py` (four tests in a new section, *the connection*), `web/server/tests/test_data_version.py` (one test).

Counts (28): killed 7, standing 0, queued 21, bug 0, still left 0.

Tests (each on its own `tmp_path` or the store fixture's copy, nothing read from the working directory):
- `test_a_connection_waits_ten_seconds_for_a_lock_from_its_first_statement`: S14.1.4's 10-second busy timeout, read from SQLite (`PRAGMA busy_timeout`) the moment the driver opens the file, before the key is tested, and after `connect` (`connect` 6, 10, 11). It wraps `sqlcipher3.connect` (the driver, an outside boundary) only to read that pragma on the real connection it returns.
- `test_a_statement_typed_in_the_shell_is_kept_as_it_runs`: the maintenance shell's `CREATE TABLE` and `INSERT` are in the database once the shell has ended (`connect` 8: without `isolation_level=None` the driver opens a transaction the shell never commits, and its close drops the row).
- `test_the_pool_lends_every_worker_thread_a_connection_at_once`: as many connections checked out at once as anyio's thread limit for sync routes (40), the rule `make_engine`'s comment states (`make_engine` 14: a pool of 5 plus 32 lends 37, and the 38th waits for the pool's timeout).
- `test_a_read_keeps_each_kind_of_what_it_read_apart`: `read_once`'s stores by kind, and None in a write (`read_once` 5).
- `test_only_the_generated_triggers_are_dropped`: a trigger named `dataVersionX…` is left by `drop_all_sql` (`drop_all_sql` 14: the unescaped `_` matches any character).

Queued:
- `moolakata.store.copy.x_verify__mutmut_8`, `_9`, `_13`, `_14`; `moolakata.store.data_version.x_drop_all_sql__mutmut_7`; `moolakata.store.db.x_connect__mutmut_17`, `_18`, `_27`, `_28`, `_31`, `_32`: equivalent: SQL keywords, pragma names and pragma values (`delete`, `wal`, `normal`) in another case; SQLite reads them alike.
- `moolakata.store.data_version.x_trigger_name__mutmut_1`: equivalent: the operation's case in a trigger's name (`_INSERT` for `_insert`); SQLite compares names without case, every reader takes the name from `trigger_name` or matches the prefix with a case-blind `LIKE`, and no requirement names it.
- `moolakata.store.db.xǁHeldKeyǁ__init____mutmut_3`: equivalent: `released` None for False; its one reader, `text`, tests its truth.
- `moolakata.store.db.xǁHeldKeyǁtext__mutmut_1`, `_2`, `_3`: equivalent: unread text: the message of the WrongKey a locked copy's engine raises when a connection is asked of it; nothing catches it by message or shows it (links' code catches no WrongKey).
- `moolakata.store.db.xǁHeldKeyǁrelease__mutmut_3`: equivalent: the key's bytes overwritten with 1 for 0; either overwrites it (S11.9.4 names no value), and `text` refuses once released, so nothing reads them.
- `moolakata.store.db.x_make_engine__mutmut_27` (pool 17), `_8` (pool timeout None), `_29` (pool timeout 31): mark: the pool's size and wait, tuning values no requirement names (notes 14); 17 still lends more than the thread limit.
- `moolakata.store.db.x_make_engine__mutmut_16`: equivalent: `pool_timeout` left out is SQLAlchemy's default, 30, the same value.

Every killed one was tried first on a scratch copy of the module (notes 1, 30: absolute PYTHONPATH; the unchanged copy passed and a broken one failed): all 7 killed; the queued `drop_all_sql` 7, `trigger_name` 1 and `make_engine` 27 tried against the new tests survived.

Proof: `pguerrant/MoolaKata:47470540357` (all 28 names), killed 7, survived 9, not run 12: every one counted killed shows killed. The run ends in failure only because job `store.n-3` stopped on memory (notes 28): `make_engine` 8, 16, 27 and 29 each passed 3 GB (every test reaches the engine), then the job passed its 12 GB limit, leaving `connect` 17–32, `trigger_name` 1 and `drop_all_sql` 7 unrun. All 12 not run are queued, so the records' survival stands for them and they need no further proof (notes 20); nothing carries to batch 15's names.

Doubts for the coordinator:
- `make_engine` 14 is killed by a capacity test (the pool lends as many as the server's worker threads) rather than queued `mark:` under notes 14: it pins no value, only the rule the code's comment states, which 5 + 32 = 37 breaks. Say if you'd rather it be queued and the test dropped.
- `connect` runs `SELECT count(*) FROM sqlite_master` to test the key and turns any `sqlcipher3.DatabaseError` into WrongKey ("does not open with this key"); `OperationalError` ("database is locked", after the busy timeout) is a `DatabaseError`, so a database held locked past 10 s at open would be reported as a wrong key (to `key_test`'s Test, the shell, a reencrypt's check). Not tested or queued (no survivor names it); possibly worth an issue.
- The proof names included changes every test reaches (`make_engine`), against notes 28; next batches leave such ones out.

## Batch 15

Files: `web/server/tests/test_store_edges.py` (four tests in *opening, host events, backups and restores*, one in *migrations*, one in a new section, *the records*).

Counts (35): killed 26 (3 of them killed (local), below), standing 0, queued 9, bug 0, still left 0.

Tests (each under a second, on tiny databases where a whole export would take seconds):
- `test_the_data_directory_is_made_private_with_the_folders_above_it`: S14.2, `lock_data_dir` on a data directory two missing folders deep, umask 022: made, 0700, its lock file in it (`lock_data_dir` 2, 4, 5, 7, 8).
- `test_opening_the_store_sets_a_looser_database_file_back_to_private`: a database file found 0644 is 0600 once the store opens (`open_store` 48).
- `test_a_backup_on_the_host_is_refused_while_a_reencryption_is_pending`: read only with a journal pending, the refusal's whole text, which `db backup` prints (`open_store` 14; `test_keys.py`'s `match=` passes the XX text).
- `test_the_copy_a_failed_migration_names_is_under_the_data_key`: a tiny database under the data key at the revision before head, whose migration leaves a broken reference: the copy the refusal names opens with the data key, not without one (`open_store` 51: with `None` the copy was plain). Alembic's `command.upgrade` is stubbed (the library's run of the revisions), as `test_a_migration_that_leaves_a_broken_reference_is_refused` does.
- `test_a_reencryption_on_the_host_is_the_hosts_and_refuses_another_phrase`: a wrong phrase refused with "those words are not this server's key", and the journal's `why` is `host`; the database is a tiny one under neither key, so the run stops at the re-keying with the journal still there to read and no backup made (a full store's backup takes 2 s) (`reencrypt` 3, 4, 5, 10, 16, 17).
- `test_a_shareable_kind_has_its_own_share_record_equal_only_to_itself`: every `SHARE_ENTITIES` class is its kind's, and a direct `_share` call (notes 2) makes a class named as given, of that kind, whose two alike records are two (`_share` 1, 2, 6, 8, 9–16). `_share` runs only at import, so the direct call is what reaches the changes; no import-time mark needed (as batch 12's `register`).

Queued:
- `moolakata.store.entities.sharing.x__share__mutmut_3`, `_5`, `_7`: equivalent: `kw_only` None, left out or False: the class declares no field of its own, and every field it inherits keeps `ItemShare`'s keyword-only; the constructor's signature is the same (checked).
- `moolakata.store.entities.sharing.x__share__mutmut_4`: equivalent: `eq=None` is falsy, as False: no `__eq__` made, `__hash__` left as object's (checked).
- `moolakata.store.maintenance.x_open_store__mutmut_4`, `_7`, `_10` (no `parents`), `_9` (mode 0701): remove: `open_store`'s mkdir of the data directory: both callers (`runtime.start`, `db backup`) take `lock_data_dir` first, which makes it (0700, with its parents), and the keyring `open_store` reads next is in it, so a missing directory can only end in the keyring's refusal; the mkdir changes nothing.
- `moolakata.store.maintenance.x_open_store__mutmut_35`: equivalent: `select 1` for `SELECT 1`; SQLite reads them alike.

Also noted (counted killed): `maintenance.reencrypt` has no caller in `src/` (`keys reencrypt` runs `reencrypt.at_once`); only tests call it, as a helper to re-encrypt an open store. remove: it could move to the tests, or go (notes 3); its six changes are killed by a direct test of the rule `at_once` follows too (a host's run is the host's, a wrong phrase refused by those words).

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed; for `_share` the import-time calls kept the original, as mutmut's trampoline does): the 26 killed, the 9 queued survived.

Proof: `EpiphanySoft/MoolaKata:47482775864` (all 35 names), killed 23, survived 4 (`_share` 3, 4, 5, 7, queued above), not run 8: every one counted killed that ran shows killed. The run ends in failure only because job `store.n-2` stopped on memory (notes 28: 12 GB after 56 minutes) in `open_store`'s changes, which every store test reaches through the `store` fixture, leaving all eight of them unrun. Five are queued (4, 7, 9, 10, 35), so the records' survival stands (notes 20).

Proof pending: memory (notes 23; killed (local) in the scratch trial above, every one): `moolakata.store.maintenance.x_open_store__mutmut_14`, `_48`, `_51`. Nothing carries to batch 16's names.

Doubts for the coordinator:
- I didn't know `open_store` was one of the every-test functions until the proof stopped on it; it belongs on notes 28's list (`maintenance.open_store`).
- `maintenance.reencrypt` (no caller in `src/`) is counted killed by a direct test, with a remove: line above (notes 3); say if you'd rather queue its six as remove: alone.
- The re-encryption test reads the journal of a run stopped at the re-keying (a database under neither key) so it needs no 2-second backup; it pins `why` in the journal, which the report copies, rather than in a finished report.
- `_share` wraps a subclass that declares no field in `dataclass(...)`; the subclass would inherit the same `__init__`, `__eq__` and `__hash__` without it. Not a survivor here (no change drops the decorator), but the wrapper may be removable; worth a look in the area PR.


## Batch 16

Files: `web/server/tests/test_store_edges.py` (in *opening, host events, backups and restores*: `test_a_host_event_goes_to_the_queue_the_server_hasnt_taken` reworked, six tests and a `_tiny_store` helper added; in *the re-encryption's journal*: one test in three cases, one of them an xfail, for notes 33's lane 25 item).

Counts (40): killed 36, standing 0, queued 4, bug 0, still left 0 (the walk's bug below comes from no survivor and isn't counted).

Tests:
- `test_a_host_event_goes_to_the_queue_the_server_hasnt_taken` (reworked): the server really takes the queue (moved to `.taking`) as the line's lock is granted, where the old test only pretended the file was gone; the line goes to a new queue and the taken one stays empty (`queue_host_event` 46); root's queue is given to 10001 as user and group (55, 60); an unreadable line followed by a good one: both good lines are taken (`take_host_events` 22).
- `test_a_host_event_on_a_host_with_no_data_directory_makes_it_private`: S14.2, a data directory two missing folders deep, umask 022: made 0700, event queued (`queue_host_event` 2, 4, 5, 7, 8). Reached through the callers: `db shell` queues its event before opening anything, and `keys unlock`/`keys verify` queue a refusal on a host with no keyring, so no `remove:`.
- `test_a_backup_is_a_private_folder_of_the_database_and_keyring_its_manifest_names`: the first backup into a backup directory two missing folders deep, umask 022: directory 0700, backup folder 0700, keyring 0600, the whole manifest (format, made, server, masterKey, revision, each file's bytes and sha256, mac), `check_backup` passes (`backup` 4, 6, 7, 9, 10, 35, 67, 80–83, 86, 87). Runs on a tiny database at the head revision (`_tiny_store`), since a whole store's backup takes 2 s.
- `test_a_backup_cut_off_part_way_is_never_listed_and_the_next_one_clears_it`: `shutil.copy2` stubbed to raise ENOSPC as the keyring is copied (a full disk, the outside boundary); nothing is listed, and the next backup leaves only itself (`backup` 32, 33).
- `test_a_cut_off_backup_that_cant_be_removed_stops_nothing`: a 0500 `.part` folder with a file in it (as a root-run `db backup` would leave for the server's account) doesn't make `clear_parts` raise, is never listed, and is really still there (`clear_parts` 7, 9, 10). Skipped when run as root, since root removes it; CI's runner isn't root.
- `test_only_a_finished_backups_folder_is_a_backup`: a `.part` folder, a folder of another name and a file named like a backup aren't backups (`backups` 3, 4, 8, 9).
- `test_a_manifests_code_is_the_same_in_every_release`: a known answer (S15.6.8: a later release checks and restores an earlier one's backup), on a manifest whose keys are out of order at both levels (`manifest_mac` 3, 5, 9, 20, 21).
- `test_a_copy_set_aside_mid_reencryption_still_opens_after_the_next_one[next|rekeyed|keyring]`: notes 33, #841 item 2. The `next` and `keyring` cases pass; `rekeyed` fails (bug below).

Queued:
- `moolakata.store.maintenance.x_queue_host_event__mutmut_45`: equivalent: `same = None` for False; `if same:` only tests whether it's true.
- `moolakata.store.maintenance.x__sha256__mutmut_13`, `_15`, `_16`: mark: the hash's read size (the whole file, 2 MiB, 2 MiB): a chunk size no requirement names (notes 14); the hash is the same.

Bug (the walk's, notes 33; from no survivor, so not counted):
- bug: (high) A copy set aside mid-rotation doesn't open after the next re-encryption, and stops it (#841 item 2). Suppose a restore runs while a re-encryption is pending past its re-keying. It sets aside a `before-restore-*` folder whose database is under the run's new data key, which only that folder's `keyring.next` holds, next to its old `keyring`. The next re-encryption sees that `keyring` naming the live data key and rewrites the copy by default. `copies.reencrypt_with` first writes its own new keyring aside as `keyring.next`, overwriting the only wrap of the database's key. Then `copy.rekey` from the old key raises WrongKey, so the run stops at that copy. On every resume `keyring` is unchanged, so it stops there again and the journal stays pending. Test: `test_a_copy_set_aside_mid_reencryption_still_opens_after_the_next_one[rekeyed]`, `xfail(strict=True, reason="walk: a copy set aside mid-rotation still opens after re-encryption (#841)")`; it fails on WrongKey from `reencrypt.run` → `_copy` → `copies.reencrypt_with` → `copy.rekey`.

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed): the 36 killed, the 4 queued survived.

Proof: `EpiphanySoft/MoolaKata:48239020101` (all 40 names), killed 36, survived 4 (the queued ones): every change counted killed shows killed. No memory stops; nothing carries over to batch 17's names.

Doubts for the coordinator:
- `clear_parts`'s `ignore_errors=True` is pinned as a rule (a leftover the server can't remove stops neither its start nor a backup). Its log line still says "removed" when nothing was. Such a leftover also stays for good: never listed, so Settings can't remove it. Say if you'd rather queue these three changes.
- The mid-rotation copy is already wrong before any re-encryption. `copies` lists it by its `keyring`, so a rotation shows it as holding the current data key, but its database only opens under the key in its `keyring.next`. A fix probably has `reencrypt_with` (and the listing) take the folder's `keyring.next` when the database opens only under it, and never write over it.
- This lane's agents share the coordinator-side scratchpad with others: a scratch folder named `trial` vanished mid-trial (another lane cleaned it), so mine now carry the lane and batch in their names.

## Batch 17

Files: `web/server/tests/test_store_edges.py`. In *opening, host events, backups and restores*: four tests added, and `test_a_backups_time_comes_from_its_manifest` now pins the renamed refusal's whole text. In *the re-encryption's journal*: the mid-rotation xfail's reason now cites #844 beside #841 (coordinator).

Counts (39): killed 28, standing 0, queued 11, bug 0, still left 0.

Tests (each on `_tiny_store`'s small database, under 0.2 s):
- `test_a_backups_time_comes_from_its_manifest` (changed): the renamed backup's refusal, whole: "… was made 2026-10-01 00:00:00 UTC, not when its name says: it was renamed" (`made_of` 31, 32).
- `test_a_restore_puts_back_the_backup_it_names_and_sets_aside_a_private_folder`: S15.6.8, S14.2. A backup moved out of the backup directory into a folder named `kept.db` (the host's own copy) is restored. The aside folder is named for the given time, `before-restore-20261002-081530`, and is 0700 under umask 022. It holds only the database and keyring. The restored database and keyring are 0600, and `restored.json`, which the unlock's restore check reads, matches whole (`restore` 20, 28–31, 35–37, 49, 50; `_copy_in` 6, 9, 57, 60, 61, 66, 86; `_source` 1).
- `test_a_restore_stopped_at_the_receipts_is_finished_by_the_next_with_the_phrase_asked`: the restore stops at receipts under the replaced keyring's other phrase (no `ask`), and its journal names the folder and source. The next restore, given `ask`, finishes into the same folder, and the receipt opens under the restored key (`restore` 33, 41, 28, 29).
- `test_a_restore_refused_says_why_in_full`: three refusals, each with its whole text: the server holding the lock, a backup at a newer revision (re-signed), and the current phrase kept when its question is declined. The tests' `match=` passed the XX texts (`restore` 6; `_copy_in` 18, 19, 55).
- `test_a_backup_whose_manifest_has_no_code_is_not_its_own`: a manifest without `mac` is refused with the manifest's own error, not a TypeError (`check_backup` 30, 32).

Queued:
- `moolakata.store.maintenance.x_write_manifest__mutmut_3`, `_4`: equivalent: an old `mac` kept in the copied dict is overwritten by the new one, and `manifest_mac` leaves it out anyway. Only the `mac` key's place in the file can differ, and every reader parses the JSON.
- `moolakata.store.maintenance.x_write_manifest__mutmut_15`, `_17`, `_18`: equivalent: the manifest file's layout (one line, or indented 3), which no requirement names; every reader parses the JSON.
- `moolakata.store.maintenance.x_check_backup__mutmut_35`: equivalent: the default for a missing `mac` as "XXXX" for "" (notes 13b). A code is hex, so it never equals either, and a missing one is refused the same way.
- `moolakata.store.maintenance.x_check_backup__mutmut_44`, `_45`; `moolakata.store.maintenance.x__copy_in__mutmut_31`, `_32`: equivalent: the name of the scratch copy, in a temporary folder of its own that nothing else reads.
- `moolakata.store.maintenance.x__copy_in__mutmut_4`: equivalent: `verify_backup` reads `config` only when no path is given, and `_copy_in` always gives one.

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed): the 28 killed, the 11 queued survived.

Proof: `EpiphanySoft/MoolaKata:48246724392` (all 39 names), killed 28, survived 11 (the queued ones): every change counted killed shows killed. No memory stops; nothing carries over to batch 18's names.

Notes 36: none of #838–#842 or #755 changes what this lane's earlier tests state (#838 item 6, a backup cut off by a stop is cleared and made again, agrees with batch 16's cut-off test), so nothing was restated.

Doubts for the coordinator:
- `_source` 1 is killed by a restore from a backup folder named `kept.db`. Folders named that way are rare, but the rule (a folder is a backup whatever its name; only a `.db` file is a pre-upgrade copy) is what `_source` states. Say if you'd rather queue it `shape:`.
- `restore` given a file that is neither a `.db` nor a folder (the keyring, a manifest) ends in a raw `NotADirectoryError` rather than a refusal naming the path. No survivor names this, so there's no test; possibly worth a line in the store PR.

## Batch 18

Files: `web/server/tests/test_store_edges.py`. In *opening, host events, backups and restores*: two tests added, and `test_the_maintenance_shell_runs_each_statement_and_shows_its_rows` now pins its banner and prompts. In *the records*: one test added.

Counts (37): killed 31, standing 0, queued 6, bug 0, still left 0.

Tests:
- `test_receipts_the_restored_key_opens_need_no_other_phrase`: S15.6.8. A receipt file already under the restored key, beside a replaced keyring under another phrase, with no way to ask: nothing is asked, `[]` comes back, and the file is unchanged (`_rewrap_restored` 19: with no name, no file "opens", so the run went on to ask for the replaced keyring's phrase).
- `test_the_maintenance_shell_runs_each_statement_and_shows_its_rows` (changed): its whole output, the first line too ("<db path> (<fingerprint>). End with Ctrl-D."), and each prompt typed at ("sql> ", then "...> " for a statement going on) (`shell` 15, 21–27). The old test skipped the first line.
- `test_a_rotation_keeps_the_running_servers_data_keys_under_the_new_keyring`: S15.7.1, S15.7.2. The journal's `by` is the one who asked (notes 13a). The store returned holds the same data keys and raw data key under the keyring on disk. A second rotation is refused with the whole text an admin sees, the 409's detail (`rotate_running` 3, 18, 46, 47, 50, 51).
- `test_a_records_version_is_its_saves_lock_and_a_soft_deleting_ones_deleted_is_read_only`: schema.md §2, §4.1. `_versioned` maps classes of the test's own onto a real soft-deleting table (Category) and a real one without soft deletion (Quote). Each mapper's `version_id_col` is the table's `version`, with `version_id_generator` False. The soft-deleting one maps every column but `deleted`, and `deleted` follows `deletedAt` on the record and compiles to `deletedAt IS NOT NULL` in a query. Quote maps every column and has no `deleted`. Options passed to `_versioned` reach the mapper (`_map` 1–5, 10, 13, 16–19; `_versioned` 3, 4, 7, 8, 9). The records are mapped once, by the session fixture, so a test of the mapping's result alone is never chosen for these changes (mutmut credits that mapping to the session's first test). The test calls `_map`/`_versioned` directly (notes 2). It monkeypatches `mapping.mapper_registry` with a fresh `registry()` so its classes don't join the server's mapping. That is a real registry, not a stub.

Queued:
- `moolakata.store.maintenance.x__rewrap_restored__mutmut_11`: equivalent: `glob` on a missing receipts folder finds nothing (checked), so `all([])` returns `[]` either way; the `is_dir()` guard could go.
- `moolakata.store.maintenance.x_restore_checked__mutmut_1`, `_3`: remove: `missing_ok` on `restored.json`: the one caller (`runtime`) calls `restore_checked` only after `after_restore` has just read that file, so it exists except when a removal races another. As with batch 13's `remove` 4, 5, 9, 10, the owner decides whether "a gone mark is no error" is a rule; otherwise the flag goes.
- `moolakata.store.maintenance.x_write_restore_report__mutmut_4`, `_6`, `_7`: equivalent: `restore-report.json`'s layout (one line, or indented 3), which no requirement names; its one reader, `restore_report`, parses the JSON (as batch 17's `write_manifest` 15, 17, 18).

Also noted (counted killed): remove: `_versioned`'s `**kw`. No caller passes options to `_versioned` (`map_all` calls it with an entity and a table only), so `_versioned` 9 is killed only by the direct test's `eager_defaults` (notes 3).

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed and a broken one failed). The 31 killed failed on the tests' assertions, not on the session's mapping. The 6 queued survived.

Proof: `EpiphanySoft/MoolaKata:48254373041` (all 37 names), killed 31, survived 6 (the queued ones). Every change counted killed shows killed. No memory stops, so nothing carries over to batch 19's names.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Doubts for the coordinator:
- The shell's banner and prompts are pinned as text the person at the host's terminal reads (which database, which key's fingerprint, how to end, and that a statement is going on). If you'd rather treat the prompts' wording as unread text, queue `shell` 21–27 (and 15) `equivalent:` and drop the two new asserts.
- The mapping test monkeypatches the module's registry (a fresh real one, not a stub of behaviour) so its classes stay out of the server's mapping. Say if notes 6 should count that as stubbing an internal.

## Batch 19

Files: `web/server/tests/test_store_edges.py`. In *the records*: one test added. In *migrations*: four tests added, and a `_schema_at` helper.

Counts (33): killed 21 (16 of them killed (local), below), standing 0, queued 12, bug 0, still left 0.

Tests (each under half a second):
- `test_a_record_written_in_the_background_is_counted_and_reads_its_count_back`: schema.md §2. `_counted` maps a class of the test's own onto prices' real `Price` table, in a fresh `registry()` and a fresh `COUNTED` set (both monkeypatched, as batch 18's ruling allows). The class is in `COUNTED`, its mapper reads defaults back with the save (`eager_defaults is True`), its version locks nothing, and options passed go through to the mapper (`_counted` 1, 4, 7, 8, 9).
- `test_a_database_from_a_newer_release_is_refused_in_full`: S13.6, S14.1.3. A database at an unknown revision is refused with the whole text, and no copy is made (`upgrade` 7, 8, 9).
- `test_a_database_at_this_releases_revision_is_neither_copied_nor_migrated`: `upgrade` returns False and makes no copy (`upgrade` 13).
- `test_the_copies_before_a_migration_are_the_three_newest_each_with_its_keyring`: S14.1.3, S15.7. The copy is named `moolakata-before-<head>-<UTC stamp>.db`; the stamp is checked between the UTC moments before and after, with the host's TZ set to America/Chicago so local time differs. Its keyring is beside it, 0600 from a 0644 source. Of three older copies, whose name order differs from their modified-time order, the oldest by time goes with its keyring (`upgrade` 17, 19, 20, 21, 51, 59, 61, 70). Alembic's `command.upgrade` is stubbed (the library's run of the revisions, as the earlier migration tests do) by one that creates this release's tables, its result. So the database copied is a small one: copying even empty tables takes 2 s.
- `test_a_new_revision_is_numbered_and_named_for_its_message_wherever_moolakata_is_installed`: the alembic folder is copied under `tmp_path/"Moola Kata"/store` and `migrate.HERE` points there. `head()` and `known()` match the installed ones. A real `revise("the next change")` writes `00NN_the_next_change.py` beside them, with `command.upgrade` stubbed by `create_all` plus alembic's real `stamp` (`alembic_config` 6: without `path_separator` alembic splits the versions path at the space; 39: alembic refuses a non-boolean `revision_environment` when revising; 47, 48: the file's name).

Queued:
- `moolakata.store.migrate.x_alembic_config__mutmut_24`, `_25`: equivalent: without `version_locations` alembic reads `<script_location>/versions`, the same folder; the line restates the default and could go.
- `moolakata.store.migrate.x_alembic_config__mutmut_37`, `_38`: equivalent: `revision_environment` defaults to false, and only `revise` reads it.
- `moolakata.store.migrate.x_alembic_config__mutmut_45`, `_46`: equivalent: alembic's default `file_template` is `%%(rev)s_%%(slug)s`, the same value.
- `moolakata.store.migrate.x_upgrade__mutmut_83`, `_84`, `_95`, `_96`, `_102`, `_103`: equivalent: pragma names and values (`foreign_keys`, `off`, `on`, `foreign_key_check`) in another case; SQLite reads them alike.

Also noted (counted killed, notes 3):
- remove: `_counted`'s `**kw`: no caller passes options (`map_all` gives an entity and a table), so `_counted` 8 is killed only by the direct test's `batch=False`.
- remove: `upgrade`'s return value: its one caller, `maintenance.open_store`, ignores it, so `upgrade` 13 is killed only by the direct test of the docstring's rule ("Returns whether anything changed").

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed). The 21 failed on the tests' assertions (39 on alembic's own refusal of the value), and the 12 queued survived.

Proof: `EpiphanySoft/MoolaKata:48258864043` (all 33 names), cancelled by the coordinator after 98 minutes. Job `store.n-2` held `migrate`'s changes, which every test that opens a database reaches (notes 38). As the run stands: killed 18, not run 15. Those are the 5 `_counted` changes (proved), `alembic_config` 6, and `upgrade` 7, 8, 9, 13, 17, 19, 20, 21, 51, 59, 61, 70. The 15 not run are `alembic_config` 24, 25, 37, 38, 39, 45–48 and `upgrade` 83, 84, 95, 96, 102, 103. Of those, 12 are queued, so the records' survival stands (notes 20).

Proof pending: memory (notes 38; `migrate`'s 28 changes):
- killed (local), and also killed in the cancelled run: `moolakata.store.migrate.x_alembic_config__mutmut_6`; `moolakata.store.migrate.x_upgrade__mutmut_7`, `_8`, `_9`, `_13`, `_17`, `_19`, `_20`, `_21`, `_51`, `_59`, `_61`, `_70`.
- killed (local), not run: `moolakata.store.migrate.x_alembic_config__mutmut_39`, `_47`, `_48`.
- queued, as they stand (not run): `moolakata.store.migrate.x_alembic_config__mutmut_24`, `_25`, `_37`, `_38`, `_45`, `_46`; `moolakata.store.migrate.x_upgrade__mutmut_83`, `_84`, `_95`, `_96`, `_102`, `_103`.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Doubts for the coordinator:
- `alembic_config` 6 is killed by a path with a space in it, where the line's job is to make alembic split paths on `os.pathsep`. A server's image installs at a fixed path without spaces, but a developer's checkout may have them. Say if you'd rather queue it `equivalent:` for the server.
- The revision test runs a real `revise` (autogenerate against a database stamped at head) into a copied alembic folder. It's 0.5 s, and it filters autogenerate's two warnings about the expression index it can't compare.

## Batch 20

Files: `web/server/tests/test_store_edges.py`. In *the re-encryption's journal*: four tests added. In *migrations*: `test_a_new_revision_is_numbered_and_named_for_its_message_wherever_moolakata_is_installed` now runs from an empty folder and asserts it stays empty, and `test_a_revision_is_generated_with_the_next_number` runs from its own `tmp_path` (it asserts nothing new there).

Counts (30): killed 22, standing 0, queued 8, bug 0, still left 0.

Tests (each under 0.1 s but the revision test, 0.5 s):
- `test_a_new_revision_is_numbered_and_named_for_its_message_wherever_moolakata_is_installed` (changed): S14.1.3. The database it compares against is a throwaway one, so nothing is left in the folder it is run from (`revise` 1, 7: with no path the driver opens a file named `None` there). Batch 19's form of the test already killed `revise` 10, 11, 14–17 and 25 (the upgrade stand-in stamps the target it is given, and env.py needs the config's connection), which the round's records predate.
- `test_a_scheduled_reencryption_is_journaled_privately_with_when_who_and_each_copys_choice`: S15.7.2, S14.2, schema.md §2 (notes 13a). With a fixed clock and umask 022, the journal returned and the one on disk are the same whole record (why, scheduledAt, by, copies, steps, to), the file is 0600, and `started_at` reads the time back (`_write` 12, 15; `schedule` 13–17).
- `test_a_journal_written_as_root_is_given_to_the_servers_account`: S14.2. `os.geteuid` and `os.chown` stubbed (the OS boundary, as the copies' root test does): the journal goes to 10001:10001 (`_write` 34).
- `test_a_reencryption_already_pending_is_never_replaced`: S15.7.2. A second schedule is refused with the whole text Settings shows as the 409's detail, and the journal is unchanged (`schedule` 7, 8, 9).
- `test_a_stage_without_counts_shows_none`: S15.7.2. `set("done")` after `set("copies", 2, 3)` reads 0 of 0 (`Progress.set` 1, 2). The run calls `set` without counts for its backup, database, secrets and done stages.

Queued:
- `moolakata.store.migrate.x_revise__mutmut_4`, `_5`: equivalent: the throwaway database's name, in a temporary folder of its own that nothing else reads (as batch 17's scratch copies).
- `moolakata.store.reencrypt.x__write__mutmut_4`, `_5`: equivalent: the temporary name the journal and report are written under before the rename (`<name>.new`). Nothing reads it, so only the name of a file a crash leaves differs (as batch 13's `export` 13, 14).
- `moolakata.store.reencrypt.x__write__mutmut_24`, `_27`, `_28`: equivalent: the layout of `reencrypt.json` and `reencrypt-report.json` (one line, or indented 3), which no requirement names. Every reader parses the JSON (as batches 17 and 18).
- `moolakata.store.reencrypt.x_schedule__mutmut_4`: equivalent: unread text (notes 4). It is the ValueError's message for a choice other than reencrypt, delete or leave. No caller passes one: Settings refuses it first with its own field error ("Each copy: reencrypt, delete or leave."), and the host's `keys reencrypt` maps every answer to one of the three. The guard is left as it is (notes 22).

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed). Each of the 22 failed on the test named for it above, and the 8 queued survived.

Proof: `EpiphanySoft/MoolaKata:48281443234` (all 30 names), killed 22, survived 8 (the queued ones). Every change counted killed shows killed. No memory stops (`revise` isn't an every-test function), so nothing carries over to batch 21's names.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Doubts for the coordinator:
- `revise` 1 and 7 had a side effect beyond the tests: in my first scratch trial, `test_a_revision_is_generated_with_the_next_number` (no chdir then) left a database named `None` in `web/server/` (removed). That's the same file `copies.reencrypt_with` 25 once opened in batch 13. Under mutmut those two changes leave such a file in the run's working folder for later tests. Both revision tests now run from folders of their own.
- Settings' `_copies_choices` and `schedule` each refuse a choice outside the three. The API's check is the one a user meets, so `schedule`'s ValueError is a second guard whose message nobody reads. Its message is queued; the guard itself had no survivor.

## Batch 21

Files: `web/server/tests/test_store_edges.py`. In *the re-encryption's journal*: three tests added, with a `_receipt` and a `_secret_row` helper.

Counts (36): killed 28, standing 0, queued 8, bug 0, still left 0.

Tests (each under 0.3 s; the secrets test's 1 s is the `store` fixture's setup):
- `test_each_receipt_is_left_rewritten_or_set_aside_privately`: S15.7.2, S14.2. `rewrap_files` called directly (notes 2) on five receipts in name order: one already under the new key, two under the old, one under a third key, one not sealed. With umask 022: the set-aside list is the last two, the first three open under the new key, `receipts-set-aside/` holds the two and is 0700 (`rewrap_files` 30, 54: a `break` after the one left or the first rewritten leaves the next unrewritten; 61, 63, 65: the second set-aside file meets the folder; 62, 64: its mode).
- `test_the_receipts_stage_counts_from_none_done_to_all_of_them`: S15.7.2 (the locked screen's "Receipt files", done of total). A `Progress` subclass of the test's own records each state. With 100 receipts: the first is receipts 0 of 100, the last 100 of 100, every one is receipts of 100, the counts never go back, and one lies between 0 and 100. How often the count moves isn't pinned (notes 14), only that it moves (`rewrap_files` 11, 13–22, 81–88).
- `test_each_secret_is_left_rewrapped_or_named_and_the_run_goes_on_past_each`: S15.7.2. `_rewrap_secrets` called directly on five real secrets made in the order old, new, old, neither, old, so a `break` skips one whichever way the rows are read (forward or reversed). The one under neither is named, the four others open under the new key, the new and the broken one are unchanged, and each old one has a new nonce and wrapped key (`_rewrap_secrets` 23, 38).

Queued:
- `moolakata.store.reencrypt.x_rewrap_files__mutmut_12`: mark: the count moves every 25 receipts, not 26: an update interval no requirement names (notes 14).
- `moolakata.store.reencrypt.x_rewrap_files__mutmut_31`, `_32`, `_33`, `_55`, `_56`, `_57`: equivalent: unread text (notes 4). `why` goes only into the log line "receipt file … set aside"; the report lists names alone.
- `moolakata.store.reencrypt.x__rewrap_secrets__mutmut_2`: equivalent: unread text (notes 4). `unscoped=None` leaves the session with no stated reason. `Secret` is an exception table no access view guards, so it is read the same.

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed): the 28 killed, the 8 queued survived.

Proof: `EpiphanySoft/MoolaKata:48287518524` (all 36 names), killed 28, survived 8 (the queued ones). Every change counted killed shows killed. No memory stops, so nothing carries over to batch 22's names.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Doubts for the coordinator:
- `rewrap_files` 11 (`i / 25 == 0`: the count set only at the first receipt) is killed by asserting the count moves at least once during 100 receipts. That pins no interval below 100, but it does say the stage shows progress while it runs, not only at its ends. If you'd rather count that as tuning too, queue 11 `mark:` with 12 and drop the `any(0 < c < 100 …)` assert.
- 13 and 14 (the first count set at the second receipt) are killed by "the stage starts at 0 of N", i.e. the screen says "Receipt files" before the first one is read, not one receipt late. Same question if you see that as tuning.

Coordinator's ruling on batch 21's doubts: the locked screen shows the stage's count, so starting at 0 of N and moving while it runs is a rule; `rewrap_files` 11, 13 and 14 stay killed.

## Batch 22

Files: `web/server/tests/test_store_edges.py`. In *the re-encryption's journal*: `test_a_run_stopped_among_the_copies_redoes_none_already_done` fixed as the brief says, eight tests added (one an xfail), with `_Seen`, `_fixed_clock` and `_other_phrase_copy` helpers.

Counts (90): killed 77, standing 0, queued 10, bug 3, still left 0.

Tests (each under 0.3 s but the resume test, whose `store` fixture takes 1.2 s):
- `test_a_run_stopped_among_the_copies_redoes_none_already_done` (fixed): the brief's ruling. The stand-in `_copy` raises the test's own `Stopped`, once (the first time it reaches the second copy), in place of `KeyboardInterrupt` on every second call. Under the seven exit-2 changes, the resumed run copies both again, and the test fails on `calls == [second]` rather than stopping the session (`run` 342, 343, 344, 399, 400, 405, 406, all killed).
- `test_a_run_shows_each_stage_on_the_locked_screen_and_reports_in_full`: S15.7.2, S14.2. A whole run on `_tiny_store`'s small database (plus its Secret table), with two receipts, a fixed clock, and a 0644 keyring beforehand. Its copies are one under another phrase that the choices don't name, one named "leave" whose name sorts after the run's own backup, and the run's own backup. A `Progress` subclass of the test's own records each state. The stages are backup, database, secrets, receipts 0/2 and 2/2, copies 0/3 to 3/3, then done. The report is asserted whole and in its order: the run's own backup goes last, the other phrase's unnamed copy is "left", and the file on disk matches. The run's backup passes `check_backup` and its manifest names the head revision. `keyring.old` is 0600. Kills `run` 133, 134, 145, 156, 231, 232, 264–266, 305, 309, 323, 345–348, 359, 361–365, 378, 381, 407–416, 418–425, 464, 465. It runs from `tmp_path`, so 145's database opened at `None` lands there.
- `test_a_new_servers_run_changes_its_key_and_makes_no_database`: S15.7.2. With no database, the stages are copies 0/0 then done, and no database file is made (`run` 116–122, and 227–229, which also take the database stage).
- `test_a_resumed_run_redoes_no_stage_the_journal_names_and_keeps_what_they_set_aside`: S15.7.2. The journal has rekeyed, secrets and receipts `["lost.mkr"]`, with `keyring.next` beside it. The stages are copies 0/0 then done (no database or receipts stage), the report keeps `lost.mkr`, and the keyring ends at the new key (`run` 289, 290).
- `test_a_rotation_whose_keyring_reached_the_new_phrase_reports_it_finished`: no `rotationUnfinished` (`run` 45).
- `test_a_keyring_next_nothing_explains_is_set_aside_under_when_it_was_found`: S15.7.2, S15.7. With a fixed clock, the copies list it as `keyring.next.set-aside-20261002-081530` (`run` 8, 10, 11).
- `test_a_new_keyring_made_as_root_is_given_to_the_servers_account`: S14.2. `os.geteuid` and `os.chown` are stubbed (the OS boundary, as batch 20's journal test does), and `keyring.next` goes to 10001:10001 (`run` 208).
- `test_a_run_refused_says_why_in_full`: S15.7.2. Four refusals, each with its whole text:
  - `keyring.old` missing with no backup named;
  - the new keyring missing, with a backup named and with none;
  - the wrong phrase;
  - a `keyring.next` under another phrase.
  The older tests' `match=` passed the XX texts. Kills `run` 68, 69, 98, 106, 107, 187–190.

Bug:
- `moolakata.store.reencrypt.x_run__mutmut_53`, `_54`, `_55`: bug: (medium) a run whose journal says its keyring is in place (`keyring: true`) but whose `keyring.old` is gone stops with `read_keyring`'s refusal for a missing keyring. That refusal says "restore it from a backup, or, on a new server, empty the data directory and open the page, whose welcome makes the key". Emptying the data directory is wrong advice mid-re-encryption. It should give the refusal the run gives before the journal records the keyring: set `reencrypt.json` aside and restore the run's backup by name. Each change drops the `keyring` check on line 251, so that refusal is given and the xfail passes (strict, so the proof shows them killed). Test: `test_a_run_whose_keyring_is_in_place_but_lost_its_old_one_names_the_backup`, `xfail(strict=True, reason="mutation bug: a run whose journal has its keyring in place but keyring.old gone gives a new server's missing-keyring refusal, not the way back through the backup")`.

Queued:
- `moolakata.store.reencrypt.x_run__mutmut_32`, `_33`: equivalent: with the `unrotated` step's key misspelt, every resume records it again. The value is the same each time: the keyring's master id never changes between runs, since a resume must unwrap it with the same phrase. Only an extra journal write differs.
- `moolakata.store.reencrypt.x_run__mutmut_113`: equivalent: `setdefault("backup")` defaults to None, the same value.
- `moolakata.store.reencrypt.x_run__mutmut_124`, `_126`: equivalent: a new server's `secrets` step as None, not `[]`. It is still "in steps", so the stage is skipped, and the report reads `steps.get("secrets") or []`. The journal holding it is removed at the end.
- `moolakata.store.reencrypt.x_run__mutmut_150`: equivalent: the backup's `Unlocked` without its keyring. `maintenance.backup` copies the keyring file from disk and never reads `store.keys.ring`.
- `moolakata.store.reencrypt.x_run__mutmut_331`, `_338`: equivalent: the `keyring` step recorded as None or False after the keyring is put in place. Nothing later in the run reads it. A resume finds the keyring under the journal's `next` key with `keyring.old` beside it (made just before), and line 251 records the step as True again.
- `moolakata.store.reencrypt.x_run__mutmut_384`, `_385`: equivalent: the default choice's "leave" misspelt. `_copy` leaves any choice other than delete or reencrypt, with the same outcome, "left".

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed). Each of the 77 failed on the test named for it above, the 3 bug changes on the xfail's strict pass, and the 10 queued survived.

Proof: `EpiphanySoft/MoolaKata:48295744701` (all 90 names), killed 80 (the 77 and the 3 bug changes, by the strict xfail), survived 10 (the queued ones). Every change counted killed shows killed, the seven exit-2 changes included. No memory stops, so nothing carries over to batch 23's names.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Doubts for the coordinator:
- 53–55 are counted `bug:` though the proof shows them killed: the strict xfail passes under them. Say if you'd rather count them killed and file the bug from the test alone.
- 331 and 338 rely on line 251's recovery, which needs `keyring.old`. Where that file is missing, the result is the bug above either way, so I didn't count them under it.

## Batch 23

Files: `web/server/tests/test_store_edges.py`. In *the re-encryption's journal*: three tests added, and batch 22's xfail reason (`test_a_run_whose_keyring_is_in_place_but_lost_its_old_one_names_the_backup`) now cites #858.

Counts (7): killed 7, standing 0, queued 0, bug 0, still left 0.

Tests (each under 0.05 s, on `keyed_config` alone: a new server, no database):
- `test_a_reencryption_on_the_host_is_refused_in_full_while_the_server_runs`: S15.7.2. With the data directory's lock held, `at_once` is refused with the whole text `keys reencrypt` prints ("… is in use by a running MoolaKata; stop the server first, or schedule it in Settings › Key Storage"), and no journal is written (`at_once` 3, 6, 7, 8).
- `test_a_reencryption_on_the_host_is_reported_as_the_hosts`: S15.7.2. The report returned and the one on disk say `why` is `host`; Settings › Key Storage shows it (`ui/settings.py` reads the report's `why`) (`at_once` 13).
- `test_a_keyring_set_aside_is_left_even_when_reencrypt_is_chosen`: S15.7.2, S15.7. A `keyring.next.set-aside-*` under this phrase with another data key, given "reencrypt" (Settings' choice for every copy it isn't told otherwise), is reported "left" and its bytes are unchanged. Without the kind check it was rewritten under the new data key, losing the key it held (`_copy` 12, 13).

Every change was tried first on a scratch copy of the module (notes 1, 30; the unchanged copy passed, a broken one failed): each of the 7 failed on the test named for it above.

Proof: `EpiphanySoft/MoolaKata:48304014713` (all 7 names), killed 7. Every change counted killed shows killed. No memory stops.

Notes 36: no decision in #838–#842 or #755 changes what the touched tests state.

Lane 25's batches (12 to 23) are all settled; nothing carries over.

Doubts for the coordinator:
- None for this batch.
