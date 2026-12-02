# Relay progress: settling mutation survivors, lane 4

Areas auth, keys, gifts: 49 batches (docs/relay/batch-N.txt), whole functions of about 40 survivors, from the round's starting records (PR #704) at main 62ab54cb. One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_auth_edges.py` (a new section at its end: passwords, sessions and sign-up's own rules, called directly; a `frozen` clock fixture and `T0` of its own).

Counts (39): killed 31, standing 0, queued 1, bug 0, still left 7 (proof pending, below).

Killed by the proof (32 shown killed, 31 counted: `use_fast_hashing_for_tests__mutmut_9` is queued, not counted, and is in the pending job anyway): every survivor of `sessions.rotate`, `sessions.end_all`, `sessions.prune`, `signup.open_to`, `signup._waiting_for`, `signup.prune` (32 of 32).

Queued:

- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_9`: equivalent: drops `type=Type.ID`, argon2's `PasswordHasher` default type (argon2-cffi's signature: `type=Type.ID`); no output can differ.

Still left, proof pending (EpiphanySoft/MoolaKata:46821882482, auth.n-1; the job over passwords.py was still running at 2:06 AM):

- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_6`: expect killed (time_cost 3, not 1) by `test_tests_hash_at_argon2s_least_cost`.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_7`: expect killed (memory_cost 64 MiB, not 8 KiB), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_10`: expect killed (time_cost 2), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_11`: expect killed (memory_cost 9), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_9`: expect survived (the queued equivalent above).
- `moolakata.auth.passwords.x_problem__mutmut_11`: expect killed (`or` to `and`) by `test_a_common_password_is_refused_in_any_case[SunfloweR]` ("sunflower" is on the list, "SunfloweR" and "SUNFLOWER" are not).
- `moolakata.auth.passwords.x_problem__mutmut_13`: expect killed (`lower` to `upper`), same test.

Proof: EpiphanySoft/MoolaKata:46821882482, still running when this was written: auth.n-3 (22 changes) and auth.n-2 (10) done, 32 killed, 0 survived; auth.n-1 (passwords.py, 7 changes) pending.

Doubts:

- The passwords.py job: the tests the pending changes rely on are fast (both well under 0.1 s each locally, no server fixture). The job is slow because of passwords.py's test map, not those tests: `hash_password` and `verify` are reached by nearly every test that signs in or builds the `server` fixture (its first admin's password), and `problem` by every password set, so mutmut's stats and clean run over passwords.py run most of the fast suite (roughly 8 minutes locally on every CPU, so likely an hour or more on a runner's 4 workers), and each `problem` change runs its whole map unless a catcher fails first. `use_fast_hashing_for_tests` is called at conftest's import; which tests the map gives it is unclear to me, and a mutant that swaps in the 64 MiB hasher (mutmut_7) slows every later hash in its session.
- The `_waiting_for` test calls the private function directly (an unscoped session, as the sign-up route runs: `unscoped="a sign-up asked"`), so its `SignupRequest.deleted == false()` survivors (mutmut_3, 6, 13) are killed, not "standing: filter": that route reads unscoped, so the filter is the only guard there.
- `mutate check` would not run in this worktree (no local run's `mutants/` tree; the `agents` submodule also had to be initialised), so the proof alone decided.

## Batch 2

Files: `web/server/tests/test_auth_edges.py` (one test after batch 1's `open_to` test, `test_a_sign_up_while_it_is_closed_is_refused_and_dev_mode_needs_no_mail`, calling `signup.must_be_open` directly; an import of `moolakata.errors.Problem`).

Counts (5): killed 5, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `signup.must_be_open` (mutmut_3: `dev` passed on, so dev mode opens sign-up without SMTP; mutmut_9, 16, 17, 18: the refusal's words, which the person sees, pinned with its status and code).

Proof: EpiphanySoft/MoolaKata:46838530200, success: killed 5, survived 0.

Doubts: none.
