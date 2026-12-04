# Relay progress: settling mutation survivors, lane 14

Batches 1 to 18 of area core (docs/relay/batch-N.txt; the area's batches are numbered across lanes 14 to 17): `moolakata/access.py`, `moolakata/activity.py`, `moolakata/alerts.py`, `moolakata/app.py`, `moolakata/categories.py`, `moolakata/certs.py`, `moolakata/clock.py`, `moolakata/config.py`, `moolakata/corporate.py`, `moolakata/duration.py`, `moolakata/errors.py`, `moolakata/events.py`, `moolakata/exactjson.py`, `moolakata/figures.py`, `moolakata/filestore.py`, `moolakata/host.py`, `moolakata/ids.py`; whole functions of about 40 survivors, a function with more a batch of its own, 591 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale core's `contract.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_access.py`, `web/server/tests/test_activity.py`,
`web/server/tests/test_alerts.py`; `web/server/src/moolakata/alerts.py` (one import-time
`# pragma: no mutate` with its reason, on `check`'s `CHECKS.append(fn)`). No stand-ins: the
access tests use the module's `household` (dev seed), the others the `server` fixture.

Counts (39): killed 29, standing 1, queued 9, bug 0, still left 0.

Standing:
- `moolakata.alerts.x_check__mutmut_1`: standing: import. `check` runs only as the decorator at
  import, before a mutant is chosen; its result, `CHECKS`, is tested whole
  (`test_every_check_names_the_keys_it_keeps_when_it_fails`); line marked.

Queued:
- `moolakata.access.x_need__mutmut_4`: equivalent: unread text — the ValueError for a name that
  is no permission is a programming error (a 500), its message read by no user.
- `moolakata.access.x_need__mutmut_7`: equivalent: an empty or missing id has no row in any
  access view, so `perms` answers None just as the `if item_id` guard does; the guard saves only
  the query (or remove: the guard).
- `moolakata.access.x_account__mutmut_8`, `x_account__mutmut_14`: remove: `"account"` restates
  `need`'s default from the entity's own name (Account → account); no output can differ.
- `moolakata.access.x_portfolio__mutmut_8`, `x_portfolio__mutmut_14`: remove: `"portfolio"`
  restates the default from Portfolio's name.
- `moolakata.access.x_budget__mutmut_8`, `x_budget__mutmut_14`: remove: `"budget"` restates the
  default from Budget's name.
- `moolakata.alerts.x__ago__mutmut_3`: equivalent: for a delta of zero or more, `//` then `int`
  and `/` then `int` (truncation) agree; a cause's start is never after now, so no title differs.

Tests: `test_a_record_not_read_answers_not_found_never_whether_it_exists` (404 code and words,
scoped and unscoped), `test_a_reader_asking_more_is_told_what_they_may_not_do_naming_the_kind`
(each 403's code and words: write, share, an owner's other permission, the kind from the caller
or the entity), `test_the_accounts_a_user_reads_are_listed_by_name` (read in both row orders,
PRAGMA reverse_unordered_selects), `test_an_entry_is_its_peoples_and_reaches_admins_only_when_recorded_for_them`,
`test_a_failure_is_told_in_hours_below_two_days_and_in_whole_days_from_then` (47, 47.99, 48,
71.99, 72 hours).

Proof: `EpiphanySoft/MoolaKata:47343578143` (success): killed 29, survived 6 (need_4,
portfolio_8/14, budget_8/14, _ago_3: all queued), not run 3 (need_7, account_8/14: queued),
missing 1 (check_1: the mark removes it). Every counted kill shows killed.

Doubts for the coordinator:
1. Item 16(a): I wrote an xfail test that same-named accounts list in one order whichever way
   the rows come; it passed (XPASS) on today's code: the access view's GROUP BY hands the ties
   over in a fixed order that reverse_unordered_selects doesn't reverse, so I dropped it. The tie
   is still left to row order in principle (`order_by=Account.name` alone, #778).
2. The proof helper died once on a connection reset while polling (`gh run view`); the run went
   on, and `--run 47343578143` read it. Its `gh` retry doesn't cover "connection reset".
3. `need_7`, `account_8` and `account_14` show "not run" though the new 404 test reaches them
   through `access.account`: presumably the run's test map doesn't yet hold the new tests' lines.
   All three are queued, so nothing rests on it.
