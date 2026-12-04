# Relay progress: settling mutation survivors, lane 15

Batches 19 to 36 of area core (docs/relay/batch-N.txt; the area's batches are numbered across lanes 14 to 17): `moolakata/jobs.py`, `moolakata/listener.py`, `moolakata/mail.py`, `moolakata/main.py`, `moolakata/mcp.py`, `moolakata/middleware.py`; whole functions of about 40 survivors, a function with more a batch of its own, 606 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale core's `contract.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 19

Files: `web/server/tests/test_jobs.py` (new: jobs' only tests were in `test_core.py`, which no lane adds to), `web/server/tests/test_listener.py`.

Counts (30): killed 26, standing 0, queued 4, bug 0, still left 0.

Killed by: `test_a_job_is_named_by_an_id_of_its_own_kind` (create_11); `test_a_started_job_runs_its_work_on_its_own_thread_and_ends_with_the_dict_it_returns` (start_9, 10, 11, 13, 35, 36, 41, 45, and daemon 51, 54, 55: S13.6, a job's thread never holds a stopping server); `test_a_job_ends_and_is_announced_when_it_is_done_or_has_failed_and_not_before` (update_10, 11); `test_a_finished_job_is_kept_until_a_day_after_it_ended` (_prune_2); `test_the_self_signed_pair_is_kept_in_a_directory_of_the_servers_own` (self_signed_18, 21, 92; sets umask 0o022 for its call); `test_a_new_self_signed_certificate_is_a_leaf_good_from_now_naming_addresses_as_addresses` (self_signed_51, 73, 79, 83, 84); `test_a_self_signed_certificate_30_days_from_its_end_is_signed_again` (_fits_22); `test_a_key_of_another_kind_in_the_pairs_place_is_made_anew` (_load_key_6: an Ed25519 key in the key's place is replaced by a new EC key, where the change kept it and the signing then raised).

Walk rule: `test_a_finished_job_is_gone_from_the_instant_its_day_is_up`, xfail(strict, "walk: an expiry counts from its instant on"): `_prune` keeps a job finished exactly a day ago (`finished < cutoff`); the walk's rule makes it gone from that instant. `xǁJobsǁ_prune__mutmut_4` (`<=`) makes it pass, so the strict xfail catches it: counted killed. The fix (`<=` in `_prune`) is the area PR's; the mark goes then.

Queued:
- `moolakata.jobs.xǁJobsǁstart__mutmut_50` — equivalent: unread text: the job thread's name (`mk-job-<kind>`); the log format (main.py) carries no thread name, nothing reads it.
- `moolakata.jobs.xǁJobsǁstart__mutmut_53` — equivalent: unread text: the same name left to threading's default.
- `moolakata.listener.x_self_signed__mutmut_75` — mark: the certificate's 5 minutes of back-dating (`not_valid_before(now - 5 min)`, here 6) is a clock-skew allowance no requirement names (notes, item 14); the test pins only that it is good from now.
- `moolakata.listener.x_renew__mutmut_5` — shape: `config.tls_cert and config.tls_key` vs `or` differs only with one of the two set, which config.py refuses at load (`[tls] needs both cert and key, or neither`); Config could hold the pair as one optional value (the same test is at `hypercorn_config`, line 173).

Proof: `EpiphanySoft/MoolaKata:47342543856`, killed 26, survived 4 (the four queued).

Doubts:
1. `_prune`'s day as an expiry: I read "kept a day" (schema.md §4.4) as an expiry under the walk's `<=` rule (notes, items 9 and 13d), not a time limit; if the coordinator reads it otherwise, the xfail test goes and `_prune_4` is queued instead.
2. self_signed_84 (BasicConstraints critical) is pinned as part of the certificate's whole shape, though RFC 5280 §4.2.1.9 lets an end-entity certificate mark it either way; if that is judged a choice rather than a rule, it moves to `equivalent:`.
3. The proof's stats part 4 failed on `test_doccheck.py::test_s17_1_s_layout_names_every_document_and_folder_tracked_in_docs` (`['relay/']`: the relay's own `docs/relay/` is tracked on the branch), so the job for jobs.py made its own stats and took about 70 minutes; the run still succeeded. Every lane's proof will hit this while `docs/relay/` is on its branch.

Ruling (coordinator's notes, item 18): `moolakata.listener.x_self_signed__mutmut_84` (BasicConstraints marked critical) is `equivalent:`: RFC 5280 §4.2.1.9 leaves the flag open for an end-entity certificate, so no test stricter than the real judge pins it. The certificate-shape test no longer asserts the flag (its `ca` and `path_length` stay). Counts (30): killed 25, standing 0, queued 5, bug 0, still left 0.
- `moolakata.listener.x_self_signed__mutmut_84` — equivalent: BasicConstraints' critical flag, which RFC 5280 §4.2.1.9 leaves open for a leaf; TLS clients accept either.
