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

## Batch 2

Files: `web/server/tests/test_alerts.py`. Merged MojoKata main (eaa698f9, #802) first
(coordinator's notes, item 17). No stand-ins: `resolve`'s test writes Alert rows through the
`server` fixture; `_dips` is given plain `recurring.Series` values (the dataclass
`recurring.detect` returns), not a stub.

Counts (35): killed 25, standing 0, queued 9, bug 0, still left 1.

Queued:
- `moolakata.alerts.x_act__mutmut_12`, `x_act__mutmut_13`, `x_act__mutmut_15`: equivalent: the
  key is `left-out:<import id>` and an id (`ids.new_id`: prefix, `_`, base-32 digits) never
  holds `:`, so splitting once, every time, or from the right gives the same id.
- `moolakata.alerts.x__dips__mutmut_4`: mark: the 62 days `_dips` looks ahead for money in is a
  value chosen in code; S7.6.1 says only *its next expected money in* (item 14).
- `moolakata.alerts.x__dips__mutmut_7`, `x__dips__mutmut_22`: equivalent: `recurring.detect`
  skips a 0 transaction, so no series has a usual of 0, and `> 0`/`>= 0`, `< 0`/`<= 0` split
  the same series.
- `moolakata.alerts.x__ordinal__mutmut_5`, `x__ordinal__mutmut_6`, `x__ordinal__mutmut_9`:
  equivalent: 10 and 20 (and 110, 120) take *th* from the last digit as well, so the teens'
  bounds `10 <=`, `11 <=`, `10 <` and `<= 20`, `< 20` give the same word.

Also noted (counted killed): `x__ordinal__mutmut_8` (`% 101`) differs only from 101 on, which
the test pins (`121st`); shape: `_ordinal` is only given a day of the month (1 to 31), where
`n % 100` is `n`.

Still left:
- `moolakata.alerts.x__dips__mutmut_23` (`usual < 1` for `< 0`): it differs only for an account
  already below zero with no payment out expected before money in of under $1: today no dip is
  named (the loop has no payment to start from); the change names the payday. S7.6.1 doesn't
  say what an account already below zero raises, so no test in reason (doubt 1).

Tests: `test_clearing_a_cause_resolves_its_open_alert_only` (another cause's open alert stays
open; the same cause's alert resolved earlier keeps when and how),
`test_cash_dips_on_the_first_day_it_goes_below_zero_and_never_on_reaching_zero`,
`test_any_money_in_a_dollar_among_it_ends_the_payments_counted_and_one_due_that_day_counts`,
`test_with_no_money_in_expected_the_next_31_days_count` (day 31 counted, day 32 not),
`test_a_day_of_the_month_is_named_as_an_ordinal` (1 to 31, and 101, 111 to 113, 121),
`test_a_pledges_period_names_its_year_only_when_not_this_one`.

Proof: `EpiphanySoft/MoolaKata:47380822887` (success): killed 25, survived 10 (act_12/13/15,
_dips_4/7/22, _ordinal_5/6/9: all queued; _dips_23: still left). Every counted kill shows
killed. Each change was first tried against the new tests on a scratch copy of the module
tree (item 1), with the same outcome.

Doubts for the coordinator:
1. `_dips_23`, and S7.6.1 behind it: an account already below zero with no payment out expected
   before its next money in raises no cash-short alert today (nothing is taken off, so no day
   dips); with a payment out, it names that payment's day. S7.6.1's *would fall below zero*
   leaves the already-below case open. The owner's to say whether it alerts (and on which day);
   a test follows that.
2. `_dips_4` is queued `mark:`, but the 62-day look-ahead also decides behaviour: money in
   expected only later than that (a quarterly or yearly income more than 62 days out) counts
   as none, and the next 31 days count instead. If it is a rule, S7.6.1 should name it and a
   test pin it.

## Batch 3

Files: `web/server/tests/test_alerts.py`. No stand-ins: `occasion_title` is given the
`gifts.Date` values `gifts.dates_in` makes from plain `Person` and `Occasion` records, wrapped
in `gifts.Upcoming`; `recipients`' tests write User, Link and Alert rows through the `server`
fixture.

Counts (22): killed 21, standing 0, queued 1, bug 0, still left 0.

Queued:
- `moolakata.alerts.x_recipients__mutmut_11`: remove: `Alert.userId.in_(admins)` restates
  `wanted`'s own filter: `owners` only takes admins out of the admins' list, so a non-admin
  in it changes nothing; no output can differ.

Bug (found beside the counts; its survivor, `x_occasion_title__mutmut_15`, counted killed):
- bug: a wedding anniversary's alert and Dashboard line read *Lisa's Wedding anniversary in 9
  days*: `occasion_title` lowers only the labels *Birthday* and *Anniversary*, and the
  wedding's label from `gifts.dates_in` is *Wedding anniversary*; the wedding is no holiday
  and no name anyone gave, so by the function's own rule it reads *wedding anniversary*.
  Test: `test_a_wedding_anniversary_is_told_in_lower_case` (xfail strict).

Tests: `test_an_occasion_is_told_as_today_tomorrow_or_in_its_days` (0, 1, 2, 9 days),
`test_an_occasion_the_app_names_is_lower_case_and_a_holiday_or_a_name_keeps_its_capitals`
(birthday, Christmas, an unnamed anniversary, *First Date*, a custom occasion named
*Birthday*), `test_a_wedding_anniversary_is_told_in_lower_case` (xfail, the bug),
`test_an_admin_who_owns_what_failed_is_told_once_as_its_owner` (an admin's own open alert of
the cause keeps them off the admins' one; another cause's, a not yet opened or a resolved one
doesn't), `test_a_users_alert_reaches_them_only_while_they_are_an_active_local_user`
(active, deactivated, removed, linked).

Proof: `EpiphanySoft/MoolaKata:47387442886` (success): killed 21, survived 1 (recipients_11:
queued). Every counted kill shows killed. Each change was first tried on a scratch copy of
the module tree (item 1), with the same outcome.

Doubts for the coordinator:
1. The wedding bug's fix also decides what *plain* means: I read the rule as "labels the app
   gives (Birthday, Wedding anniversary, an unnamed Anniversary) are lower case; a holiday and a
   name typed by hand keep their capitals". The kill test for `_15` pins a custom occasion
   named *Birthday* keeping its capital, which holds under that fix.

## Batch 4

Files: `web/server/tests/test_alerts.py`. One stand-in, at the live stream's boundary:
`server.events.publish` records what it is told (the pattern of `test_import_routes.py` and
others). The race test adds a check to `alerts.CHECKS` for its run (as `broken_check` replaces
one) that, after the run's read has begun, resolves two alerts in a transaction of its own, as a
person clearing a cause would (WAL: the run's read still sees them open); no module internals
stubbed. Everything else is real rows through the `server` fixture.

Counts (32): killed 32, standing 0, queued 0, bug 0, still left 0.

Tests: `test_a_cause_with_a_delay_opens_its_alert_once_it_has_held_that_long` (a failing source:
the waiting alert follows its title at 47h59m without opening, opens at exactly 48 hours),
`test_a_new_alert_shows_its_causes_icon`, `test_while_two_checks_fail_each_keeps_its_own_alerts`,
`test_an_alert_resolved_while_the_checks_run_keeps_how_it_ended` (one cleared, one changed, one
changed after them),
`test_an_opened_alert_tells_its_recipients_streams_a_count_only` (kind, `{"count": 1}`, the
admins' ids),
`test_an_opened_alert_is_emailed_to_each_who_chose_each_alert_and_has_an_address` (whole body
with its link from `publicUrl`; daily-summary and no-address admins skipped; each state's
`emailedAt`).

Proof: `EpiphanySoft/MoolaKata:47397663816` (success): killed 32. Each change was first tried on
a scratch copy of the module tree (item 1), with the same outcome.

Doubts for the coordinator:
1. `x_evaluate__mutmut_70` (`continue` → `break`) and `x__announce__mutmut_15` are killed only
   while the skipped item comes before a later one in row order: `_unresolved` and
   `admin_ids` select with no ORDER BY (item 16(a), #778). The tests compare sorted results, so
   they pass in either order; insertion order is what SQLite gives here and in CI.
2. `evaluate`'s `a is not None` / `a is None` halves (an alert deleted between the run's read and
   its write) have no survivor here and no test: alerts are never deleted today.

## Batch 5

Files: `web/server/tests/test_alerts.py`. One stand-in, of the server's settings, not the
module: `_where`'s test gives the `server` fixture a dev-mode `config`
(`dataclasses.replace(..., dev=True, port=37999)`, as `test_link_parts.py` does) for the
link built without a public URL. Everything else is real Alert, AlertState and User rows
through the `server` fixture. `mark_seen`, `dismiss` and `visible` are called in unscoped
sessions, as the alerts task and the daily summary call them: only the code's own filters
pick the rows (the access check kind of `docs/mutation-testing.md`, tested unscoped).

Counts (28): killed 27, standing 0, queued 0, bug 1, still left 0.

Bug:
- `moolakata.alerts.x_visible__mutmut_42` (`>` for `>=` against the 90-day cutoff): bug: a
  resolved alert is still listed at exactly 90 days after it resolved; S12.11.2 keeps it 90
  days, and a span kept and then gone ends at its instant (notes 9, 18), which is the change's
  `>`. Test: `test_a_resolved_alert_is_gone_from_the_list_at_exactly_90_days` (xfail strict).

Tests: `test_an_alert_email_links_its_fix_or_the_alerts_screen_from_the_public_url` (a fix's
name and link, or *See it* and `/ui/alerts`; from the public URL, a dev server's own address
without one, none without either),
`test_seen_and_dismissed_mark_each_persons_own_state_of_that_alert` (two admins with emailed
states on two alerts: each marks seen, one dismisses one; the whole state table and what each
is shown with its own state),
`test_each_person_sees_their_own_alerts_and_an_admin_the_admins_but_those_they_own`,
`test_a_persons_alerts_come_newest_opened_first` (read in both row orders,
PRAGMA reverse_unordered_selects),
`test_a_resolved_alert_stays_listed_for_90_days_and_an_open_one_while_it_lasts` (89d 23h 59m
listed, 90d 1m not, an open one 400 days old listed),
`test_a_resolved_alert_is_gone_from_the_list_at_exactly_90_days` (xfail, the bug).

Proof: `EpiphanySoft/MoolaKata:47406067649` (success): killed 28 (`visible_42` by the bug's
xfail test passing on the change, strict; counted bug). Every counted kill shows killed. Each
change was first tried on a scratch copy of the module tree (item 1), with the same outcome
and the test meant for it failing.

Doubts for the coordinator:
1. The bug's fix also concerns `share_asked` (alerts.py, `Activity.at >= since`, the same
   90 days): a share asked exactly 90 days ago still raises its alert. Not in this batch; the
   same ruling (notes 9, 18) would make it `>`.

## Batch 6

Files: `web/server/tests/test_alerts.py` (two tests; the batch 5 bug's xfail reason now cites
GH #812, its filed issue). No stand-ins: real Alert, AlertState and User rows through the
`server` fixture; `visible`, `unseen`, `mark_seen` and `dismiss` read unscoped, as the alerts
task and the daily summary call them, so only the code's own filters pick the rows. Two rows
are hand-made second-guard cases (coordinator's notes, item 22): an owner's alert not yet
opened beside the admins' open one (they open together), and the admin's key on another
user's alert (the key carries its user's id).

Counts (20): killed 16, standing 0, queued 4, bug 0, still left 0.

Killed already by batch 5's tests (tried on a scratch copy, item 1): `_owned_3`, `_4`, `_5`,
`_6`, `_12`, `_13`, `_14`, `mark_seen_13`.

Queued:
- `moolakata.alerts.x__owned__mutmut_11` (`select(None)` for `select(own.id)`): equivalent:
  inside EXISTS the selected column is never read; SQLite gets `EXISTS (SELECT NULL ...)`,
  true for the same rows.
- `moolakata.alerts.x_unseen__mutmut_4`, `x_mark_seen__mutmut_3`, `x_dismiss__mutmut_2`
  (`visible(None, ...)`): remove: `visible`'s session parameter is never read (it only builds
  the select); no output can differ.

Tests: `test_an_admins_alert_gives_way_only_to_the_admins_own_alert_of_that_cause_and_episode`
(the same episode open, and resolved together: told once as the admin's own; the admin's own
alert of an earlier episode, one not yet opened, and the admin's key on another user's alert
each leave the admins' alert listed),
`test_the_badge_counts_open_alerts_not_seen_and_opening_the_screen_marks_each_once` (fresh,
emailed-only, seen, dismissed and resolved alerts of a user and an admins' one: the count is 2;
opening twice marks the fresh and emailed ones at the first opening, leaves the seen and
dismissed ones as they were, and touches no admins' alert of a non-admin).

Proof: `EpiphanySoft/MoolaKata:47411400863` (success): killed 16, survived 4 (_owned_11,
unseen_4, mark_seen_3, dismiss_2: all queued). Every counted kill shows killed. Each change
was first tried on a scratch copy of the module tree (item 1), with the same outcome.

Doubts for the coordinator:
1. What opening the screen does to a resolved alert's state is left unpinned: `mark_seen` marks
   only open alerts, so a resolved alert never seen reads `seen: false` in `/ui/api/alerts`
   for good, though S12.11.3 says *Opening the screen marks the user's alerts as seen* (all of
   them, read plainly). Nothing reads it today (the screen and the badge read `seen` of open
   alerts only), so the test leaves resolved rows out of its state table. The owner's to say
   whether a resolved alert is marked seen too; `mark_seen_9` (`and` → `or`) is killed here by
   its other effect, re-marking an already seen open alert.
2. `test_the_badge_counts_...` pins that a second opening keeps an alert's first `seenAt`
   (nothing shows that instant on screen; it is the state's record of when it was seen).

## Batch 7

Files: `web/server/tests/test_alerts.py` (three tests), `web/server/tests/test_app_wiring.py`
(new, two tests: `test_app.py` is the browser's; no file of the module's own fits, item 15).
One stand-in, at the live stream's boundary: `server.events.publish` records what it is told
(as in batch 4). The app tests make a `Server` from the plain `config` fixture with no store,
as a locked server is. The daily summary tests use real User, Link, Alert and AlertState rows
through the `server` fixture; the time zone test sets the process's `TZ` to UTC (restored
after, as `test_price_sources.py`'s `chicago` does) so a day read in the host's zone rather
than the user's shows on any machine.

Counts (38): killed 37, standing 0, queued 1, bug 0, still left 0.

Queued:
- `moolakata.alerts.x_daily_summaries__mutmut_56` (`visible(None, ...)`): remove: `visible`'s
  session parameter is never read (it only builds the select); no output can differ (as
  batch 6's `unseen_4`, `mark_seen_3`, `dismiss_2`).

Tests: `test_a_daily_summary_lists_each_users_alerts_opened_in_one_email` (Chicago at exactly
07:00; the whole email of a user with two alerts and an admin with the admins' one: subject's
count and plural, each line newest first, a dismissed one and one opened 25 hours before a
first summary left out),
`test_a_daily_summary_goes_to_active_local_users_who_chose_it_and_have_an_address` (nothing
without SMTP; then ten sent, and passed over: deleted, inactive, linked, *each alert*, *none*,
no address, before its time, summarized earlier today, nothing new; each one's
`alertSummaryAt`),
`test_a_daily_summary_goes_once_on_each_of_the_users_own_days` (Tokyo: one sent this morning
there, yesterday in UTC, holds the next back until tomorrow there),
`test_a_job_that_ends_tells_its_user_alone_on_the_live_stream` (S13.7.7: done and failed,
each with its id and state to its own user; not its start),
`test_a_locked_servers_mailer_has_no_queue_to_read` (S15.4.1: no database, an empty queue).

Each change was first tried on a scratch copy of the module tree (item 1): all 37 killed,
`_56` survived.

Proof: `EpiphanySoft/MoolaKata:47416701460` (failure: its app.py job stopped on memory, every
test reaching `Server.__post_init__`): `daily_summaries` killed 25, survived 1 (`_56`, queued).
The 12 `app.Server.__post_init__` changes count killed (local), from the scratch-copy trial
(coordinator's notes, item 23).

Proof pending: memory (killed on a scratch copy, not yet in CI):
`moolakata.app.xǁServerǁ__post_init____mutmut_2`, `_3`, `_4`, `_5`, `_8`, `_9`, `_11`, `_12`,
`_13`, `_14`, `_15`, `_27`.

Doubts for the coordinator:
1. A user's first summary (no `alertSummaryAt`) covers the 24 hours before it
   (`now - 1 day`); no requirement names that span. The test pins it (one opened 25 hours
   before is left out); the owner's to confirm.
2. Row order: the email's lines follow `visible`'s order (newest opened first, pinned in
   batch 5); alerts opened at the same instant fall to row order (notes 16a), and users are
   read in no stated order, so the mail queue's order rests on the database's. Not pinned.
3. The time zone test sets the process's `TZ` to UTC for its run (restored after, as
   `test_price_sources.py`'s `chicago`): a change reading the day in the host's zone rather
   than the user's shows only when the two differ.

## Batch 8

Files: `web/server/tests/test_server_wiring.py` (four tests), which is batch 7's
`test_app_wiring.py` renamed: `mutation.toml`'s `slow` leaves out every `test_app*` file (the
browser's), so no mutation run ran it (the first proof showed it). No stand-ins: real users, gift
plans, gifts, sign-up requests, sessions and Settings through the `server`, `admin_client` and
sign-in fixtures (the sign-up requests by `test_auth_edges._waiting`), the clock fixed as the
gift tests fix it.

Counts (31): killed 20, standing 0, queued 11, bug 0, still left 0.

Queued:
- `moolakata.app.xǁServerǁimport_cap__mutmut_2`, `xǁServerǁupload_cap__mutmut_2`,
  `xǁServerǁnetwork_ranges__mutmut_2`, `xǁServerǁsession_max_age__mutmut_7`
  (`db.read(unscoped=None)`): equivalent: unread text: their one read, `settings.get` (or
  `settings.span` through it), marks its own statement unscoped, so a session naming no
  reason reads the same.
- `moolakata.app.xǁServerǁsession_user__mutmut_2` (`db.read(unscoped=None)`): equivalent:
  unread text: `sessions.find` reads Session, which has no access view, and the idle span by
  `settings.span`; a session naming neither user nor reason reads both alike (tried: survives
  the test of `session_user`).
- `moolakata.app.xǁServerǁimport_cap__mutmut_15`, `_16`, `_17`, `xǁServerǁupload_cap__mutmut_27`,
  `_28`, `_29` (`+ 2` for `+ 1`, `1025` for `1024`): mark: the room above a file of the limit
  left for the form around it is a tuning value no requirement names (notes, item 14); each
  only makes the cap larger. The test pins that a file of the limit fits (killing `upload_cap_26`,
  `mb - 1`), not how much room the form gets.

Tests: `test_the_navigation_counts_unbought_occasions_in_lead_and_sign_ups_for_admins` (S12.1,
S7.7.3, S10.1.4.2: Jane's occasions at 9, 12 and 14 days with an idea and a plan, a plan only,
or nothing count; one with a bought gift, one given and one at 15 days don't: `gifts: 3`; the
admin's own plan counts for the admin alone; two sign-ups waiting are the admin's
`users and groups: 2` and never Jane's),
`test_a_request_may_carry_a_file_of_the_largest_size_settings_allow` (S13.7.6, S16.8, S16.10:
the larger of the import and receipt limits, either way round),
`test_an_uploads_session_is_its_users_while_it_lasts` (a live session's user; none for a
token that isn't one, nor once idle),
`test_the_apps_allowed_ranges_keep_every_other_address_from_ui_and_mcp` (S16.14: `/ui` and
`/mcp` 404 to an address outside, `/healthz` answers).

Each change was first tried on a scratch copy of the module tree (item 1): the 20 killed, the
11 queued survived.

Proof: `EpiphanySoft/MoolaKata:47429841301` (success) ran without the tests (the file was
still `test_app_wiring.py`, left out as slow): 21 survived, 6 no tests, and 4 stopped on
memory (`network_ranges_2`, `_5`, `_6`, `session_max_age_7`: every request reaches them).
After the rename, `EpiphanySoft/MoolaKata:47451633820` (success), on the 18 kills it could
run (`badges` 17, `upload_cap_26`): killed 18. The 11 queued showed surviving in the first.
`network_ranges_5` and `_6` count killed (local), from the scratch-copy trial (notes, item 23).

Proof pending: memory (killed on a scratch copy, not yet in CI):
`moolakata.app.xǁServerǁnetwork_ranges__mutmut_5`, `_6`.

Doubts for the coordinator:
1. Batch 7's 12 `app.Server.__post_init__` changes (proof pending: memory) are killed by
   tests that were in `test_app_wiring.py`, which no mutation run ran (`slow` matches
   `^test_app`); they are in `test_server_wiring.py` now, so the low-worker proof can reach
   them. Any other lane's new `test_app_*.py` file would be skipped the same way.
2. The six `mark:` items: the room left for the form around a file of the limit (+1 MB) is
   read as a tuning value (item 14); if the owner reads it as part of S13.7.6's limit, a test
   of a body one byte past the cap (413) would kill all six.
3. The badges test borrows `test_auth_edges._waiting` (lane-neutral: imported, not changed).

## Batch 9

Files: `web/server/tests/test_server_wiring.py` (four tests), `web/server/tests/test_categories.py`
(two), `web/server/tests/test_certs.py` (two, and a case added to the probe's table),
`web/server/tests/test_config.py` (a case added), `web/server/tests/test_clock_fixed.py` (new,
one test: no file of clock.py's own, item 15). Note 25: none of the five modules changed on
MojoKata main since 849031dd. Stand-ins: `net.Client` (the network boundary) in the certs tests,
as the file's existing `_Client` does, counting the connections made; the clock fixed. The
categories tests make real rows in the `unscoped` session (`test_budgets._figures_world` and
`_txn`, imported, not changed); one hand-made shape: a shipped category marked deleted (item 22).

Counts (36): killed 18, standing 0, queued 18, bug 0, still left 0.

Queued:
- `moolakata.app.x_create_app__mutmut_4`, `_6` (`129 * 1024 * 1024`, `128 * 1024 * 1025`):
  mark: the 128 MB an upload is held in memory up to is a value chosen in code (item 14);
  S13.7.6 says only that it is never spooled, and uploads stop at 100 MB, so a larger value
  changes nothing.
- `moolakata.app.x_create_app__mutmut_10`, `_15`, `_16`, `_17` (the app's `title` dropped or
  recased): equivalent: unread text: with `openapi_url=None` the title is served nowhere; the
  one reader of `app.openapi()` (`middleware`'s API readers) reads its paths, and the
  contract's document names its own title.
- `moolakata.categories.x_loan_parts__mutmut_7` (the `builtIn.in_(keys)` filter dropped):
  equivalent: the result is read by key (`found.get(k)` for the five loan keys), so the other
  live categories read in change no field; the filter only spares the rows.
- `moolakata.certs.x__probe__mutmut_4` (`address or "XXXX"`): equivalent: neither `""` nor
  `"XXXX"` is an https address with a host, so both answer None.
- `moolakata.certs.x__probe__mutmut_17`, `_20`, `_41`, `_44` (`timeout=None`, `timeout=6`):
  mark: the 5-second wait for this server's own address is a value chosen in code (item 14).
- `moolakata.certs.x_own_key__mutmut_1`, `_2`, `x_own_key_read__mutmut_1`, `_2` (the `use`
  default `"link"` recased or wrapped): equivalent: any `use` but `"connector"` reads the link
  address, so the changed default reads the same (and `Use` is a Literal of the two).
- `moolakata.certs.x_own_key_read__mutmut_6` (`db.read(unscoped=None)`): equivalent: unread
  text: its one read, `own_address`, reads through `settings.get`, which marks its own statement
  unscoped (as batch 8's `import_cap_2`).
- `moolakata.certs.x_own_key_read__mutmut_12` (`own_address(s) or "XXXX"`): equivalent: no
  address set probes `""` or `"XXXX"`, neither an https address, so both answer None (cached
  under their own key, read by nothing else).

Also noted (counted killed): `x_loan_parts__mutmut_8` (the deleted filter dropped) is killed by a
hand-made deleted shipped category (item 22); shape: the app never deletes a shipped category
the server names (`SERVER_KEYS`, categories.py), so no caller sees it today.

Tests: `test_a_dev_servers_page_says_it_is_one` (S17.7: `mk-dev` 1 or empty, by the config),
`test_the_app_serves_no_api_schema_or_docs_pages` (S13.8, R3.9: the three settings None and
no such route; item 22's second guard, see doubt 1),
`test_the_connectors_upload_is_held_to_the_import_limit_not_the_receipts` (import 3 MB,
receipts 5 MB: a body one byte past the import cap is 413 *larger than 4 MB*, one of the cap
is not), `test_behind_a_proxy_the_allowed_ranges_check_the_address_it_forwards` (S16.14,
S13.3: proxy mode lets a forwarded 10.1.2.3 through to the sign-in; tls mode ignores it),
`test_only_a_transaction_of_no_transfer_or_trade_needs_a_category` (S7.3.1),
`test_a_new_loans_parts_start_in_the_live_shipped_categories_only` (S1.9.7.1),
the probe table's new case (an address not reached is Unread, never asked again for its key),
`test_an_addresss_certificate_is_kept_its_span_and_read_again_from_its_end_on` (by address;
one microsecond before the span's end kept, at its end read afresh: notes 9, 18),
`test_an_address_that_cant_be_read_is_kept_unread_as_long`,
`test_the_clock_says_whether_it_is_fixed_while_it_is`, and `configured` with no
`MOOLAKATA_CONFIG` at all reading the default file.

Each change was first tried on a scratch copy of the module tree (item 1): the 18 killed, the
18 queued survived.

Proof: `EpiphanySoft/MoolaKata:47458815065` (failure: its app.py job stopped on memory, 12 GB,
every test reaching `create_app`): killed 14 (`create_app_13`, `_14`, `loan_parts_8`,
`needs_category_8`, `_9`, `_verify_failed_5`, `_at_2`, `_3`, `_8`, `_16`, `frozen_1`,
`configured_4`, `_6`, `_7`), survived 12 (all queued), not run 10 (`create_app`'s other ten).
Every counted kill it ran shows killed. `create_app_27`, `_52`, `_56` and `_72` count killed
(local), from the scratch-copy trial (item 23); the six queued `create_app` changes not run
showed surviving in the round's records and in the trial.

Proof pending: memory (killed on a scratch copy, not yet in CI):
`moolakata.app.x_create_app__mutmut_27`, `_52`, `_56`, `_72`.

Doubts for the coordinator:
1. `create_app_13`, `_14` (`docs_url=None`, `redoc_url=None` dropped) are killed by asserting the
   app's three settings: with `openapi_url=None` FastAPI serves neither page anyway, so this is
   item 22's second guard tested directly. If the coordinator reads it as pinning a setting
   rather than a rule, both move to `remove:` (the two arguments restate `openapi_url=None`).
2. The certs cache tests use `certs.CACHE_SECONDS` rather than 600: the ten minutes is a value
   chosen in code (item 14, no requirement names it); only its end being an expiry (`>=`, notes
   9 and 18) is pinned.
3. `_probe_17` and `_41` (`timeout=None`) would let an unreachable own address hold an
   invitation or pairing code's request for good; queued `mark:` with the other timeouts as
   item 14 says, but the owner may want a bound stated.

## Batch 10

Files: `web/server/tests/test_config.py` (five tests, and five cases added to
`test_a_section_name_or_path_of_the_wrong_kind_refuses_the_start`). Note 25: config.py is the
same on MojoKata main as at 849031dd. No stand-ins: `parse` is given plain dicts, `load` a file
written in `tmp_path`.

Counts (36): killed 29, standing 0, queued 7, bug 0, still left 0.

Queued:
- `moolakata.config.x__proxy__mutmut_3` (`strict=None`): equivalent: `ipaddress.ip_network`
  only tests `strict` for truth, so None reads as False.
- `moolakata.config.x__proxy__mutmut_8` (`"XXXX"` for a non-text entry): equivalent: neither
  `""` nor `"XXXX"` is an address, so both refuse as *not an address*.
- `moolakata.config.x_load__mutmut_8`, `x_load__mutmut_10`, `x_load__mutmut_11`,
  `x_parse__mutmut_192`, `x_parse__mutmut_204` (the file's path left out of `Config.path`):
  remove: `Config.path` is read by nothing in `src/` or the tests; `load` hands it to `parse`
  and `parse` stores it, and no requirement names it (`_10` also passes the path as `where`,
  which formats to the same text).

Tests: `test_a_refusal_says_where_and_what_the_operator_must_fix` (S13.6, S13.3, S15.4: the whole
text of the [keys] refusal, a range written from one of its own addresses (`10.0.0.3/24`: a
range, never *not an address*), a word and a number among the proxies, a blank and a number
among the TLS names, the backups inside the data), the wrong-kind test's new cases (no [paths]
section, a blank socket, each of the three paths relative),
`test_a_refusal_of_a_files_content_names_the_file`,
`test_a_port_from_1_to_65535_is_listened_on` (1, 8080, 65535 kept),
`test_a_port_outside_1_to_65535_refuses_the_start` (0, 65536, `"8080"`),
`test_what_the_file_leaves_out_takes_its_default` (S13.3: `moolakata`, proxy, every
interface, 37373, no proxies, `/run/moolakata/sock`, no TLS).

Each change was first tried on a scratch copy of the module tree (item 1): the 29 killed, the
7 queued survived.

Proof: `EpiphanySoft/MoolaKata:47468847115` (success): killed 29, survived 7 (all queued).
Every counted kill shows killed.

Doubts for the coordinator:
1. The five `Config.path` changes are queued `remove:` rather than killed by a test that the
   config remembers its file (note 3): no reader and no requirement makes that a rule. If the
   coordinator reads it as one, `assert load(f).path == f` and `parse(raw, "x", p).path == p`
   kill all five.

## Batch 11

Files: `web/server/tests/test_corporate_actions.py` (new: no file of corporate.py's own, and
`test_positions.py` and `test_options.py` are other areas', item 15; nine tests). Note 25:
corporate.py is the same on MojoKata main as at 849031dd. No stand-ins: the holdings are made
through the save (`test_accounts.new_account`, `add`, imported, not changed); the payees,
creators and lot method are read from the rows in an `unscoped` session.

Counts (46): killed 45, standing 0, queued 0, bug 1, still left 0.

Bug:
- `moolakata.corporate.x_record__mutmut_291` (`old.amount = cash` for every kind): bug: a
  split, symbol change or spin-off saved with `cashPerShare` takes it and drops it (into the
  action's row, where it is read back) rather than refusing it at that field (R3.11, GH #755;
  note 13c); the change would put that cash in the account. Test
  `test_cash_sent_with_an_action_that_pays_none_is_refused_at_it` (xfail strict, three kinds).
  Without cash sent, `cash` is `0.00` against `Decimal(0)`, the same amount.

Also noted (counted killed):
- `x_record__mutmut_228`, `_229` (the Problem's own code or words None): killed by a direct
  test of `record` (`test_a_refused_action_is_its_first_refusals_code_and_words`, as
  giving's donation test does); shape: its one caller, the save, wraps every refusal with
  errors in its own `save-refused`, reading only the field errors (note 3).
- `x_record__mutmut_304` (an all-cash merger's `lotMethod` left None): killed by reading the
  row (S2.3: the method in force at a sale is recorded on it); remove/shape: the replay sells
  an all-cash merger's lots first in (`lots._corporate`, `"fifo"`), never reading it (doubt 1).

Tests: `test_an_action_on_a_day_nothing_was_held_is_refused_at_its_instrument` (S2.4.1, the
whole error), `test_a_refused_action_is_its_first_refusals_code_and_words` (R3.7),
`test_a_spin_off_or_a_merger_into_shares_is_refused_without_its_ratio` (R3.11),
`test_a_new_symbol_of_12_letters_is_taken`,
`test_a_spin_offs_basis_share_is_more_than_0_and_less_than_100_percent` (0 and 100 refused
with the whole error, 0.5 and 99.99 taken),
`test_a_merger_paid_in_cash_and_shares_asks_a_new_shares_price_above_0` (0 refused with the
whole error, 0.01 taken), `test_an_actions_transactions_are_named_for_it_and_by_who_recorded_it`
(each kind's payees and createdById, note 13a),
`test_an_all_cash_merger_records_the_lot_method_in_force`, and the bug's xfail.

Each change was first tried on a scratch copy of the module tree (notes 1, 30; the unchanged
copy passed, a broken one failed): the 45 killed, the bug's change survived.

Proof: `EpiphanySoft/MoolaKata:47472842673` (success): killed 45, survived 1 (the bug's).
Every counted kill shows killed.

Doubts for the coordinator:
1. `_304`: the replay sells an all-cash merger's lots first in whatever the account's method
   (`lots._corporate`), so the method recorded on it is read by nothing. As every lot goes, only
   an account at average cost holding a fund would differ (each lot's basis averaged, and so
   its short- and long-term split); the owner may want to say whether a fund's all-cash merger
   follows the average.
2. The bug's xfail asserts only the field refused (`cashPerShare`), not a code or words: none
   is set for a corporate action yet (giving's refusals use `not-of-kind`). The same R3.11 class
   reaches other fields this batch had no change on: a ratio sent with a symbol change is
   applied (`leg.quantity = held * ratio`), a new price with a spin-off kept on its new leg, a
   basis share with a merger stored and unread.

Coordinator: the bug belongs to the R3.11 sweep, MojoKata/MoolaKata#755; its xfail reason now cites `#755`.

## Batch 12

Files: `web/server/tests/test_corporate_actions.py` (one test), `web/server/tests/test_duration.py`
(two), `web/server/tests/test_errors_problem_document.py` (new, two: errors.py has no file of
its own and `test_core.py` is shared, note 15), `web/server/tests/test_events_delivery.py` (new,
five: the broker's tests are in the shared `test_core.py`). Note 25: the four modules are the
same on MojoKata main (242f5840) as at 849031dd. One stand-in: the loop in
`test_an_event_published_as_the_loop_closes_goes_nowhere_and_raises_nothing` (asyncio's loop,
open when checked and closed when handed the event, a moment no real loop can be stopped at).
The undo test's two rows pointing at the leg are made by hand (note 22; no save makes them)
and rolled back.

Counts (39): killed 28, standing 0, queued 11, bug 0, still left 0.

Queued:
- `moolakata.duration.x_parse__mutmut_14` (`last` starts at -2): equivalent: every unit's place
  is 0 to 3, so neither `at == last` nor `at < last` holds for the first part at -1 or -2.
- `moolakata.duration.x_parse__mutmut_33` (`ORDER.rindex`): equivalent: each unit is in `"wdhm"`
  once, so its first place is its last.
- `moolakata.duration.x_parse__mutmut_36` (`at <= last`): equivalent: `at == last` is refused
  just above (given twice), so only `at < last` reaches it.
- `moolakata.duration.x_format__mutmut_3` (`/ 60` for `// 60`, then `int`): equivalent: for a
  duration of a minute or more both floor alike; under one (or below 0) both give no part and
  `0m`. Every caller passes whole minutes.
- `moolakata.errors.x_new_error_id__mutmut_4`, `_5` (`token_hex(None)`, `token_hex(7)`): mark: the
  error id's size (12 hex digits) is chosen in code; no requirement names it (S13.7.8 asks only
  that it be in the log), note 14.
- `moolakata.errors.x_problem_body__mutmut_13`, `_14`, `_15`, `_16` (the problem's log level:
  WARNING never, always, or from 501): equivalent: unread text: an argument of a log call; the
  server logs at INFO, so the line is written either way (S13.7.8 holds), only its level name
  differs. `mutation.toml`'s `unread_text` lists `log.info` and the like but not `log.log`.
- `moolakata.events.xǁBrokerǁpublish__mutmut_15` (`running = ""` with no loop running):
  equivalent: `""` is no loop, so `running is loop` is false as with None.

Also noted (counted killed):
- `x_format__mutmut_32`, `_33` (`0m`): killed by a direct test (`test_less_than_a_minute_shows_as_0m`,
  as the browser's helper shows it); shape: no caller formats under a minute (every
  `settings._minutes` range starts at 1 minute or more, and `parse` refuses under one).
- `x__txn__mutmut_6`, `_14` (a leg's payee): killed by batch 11's
  `test_an_actions_transactions_are_named_for_it_and_by_who_recorded_it`; no new test.
- `x_undo__mutmut_8`, `_9`: second guards (note 22), killed with hand-made rows.

Tests: `test_undoing_an_action_deletes_its_live_leg_and_no_other_row_pointing_at_it` (S2.4; who
and when, note 13a), `test_a_refusal_is_worded_whole_for_its_field` (S12.13, R3.7),
`test_less_than_a_minute_shows_as_0m`,
`test_a_problem_document_carries_its_type_title_status_detail_code_id_and_errors` (S13, RFC
9457), `test_a_status_without_a_title_of_its_own_is_titled_error` (410, 423, 428, 502: each is
answered somewhere), `test_an_events_data_is_written_in_key_order`,
`test_on_the_loop_an_event_reaches_every_stream_of_the_users_and_session_it_names` (20 streams a
side, so a stop at the first skipped one is seen whatever the set's order),
`test_off_the_loop_an_event_for_a_session_reaches_only_its_streams`,
`test_off_the_loop_a_users_end_spares_the_session_kept` (S13.7.1), and
`test_an_event_published_as_the_loop_closes_goes_nowhere_and_raises_nothing` (S13.6).

Each change was first tried on a scratch copy of the module tree (notes 1, 30; the unchanged
copy passed, a broken one failed): the 28 killed, the 11 queued survived.

Proof: `EpiphanySoft/MoolaKata:47475798085` (success): killed 28, survived 11 (the queued).
Every counted kill shows killed. Its errors.py and events.py jobs took about 2.5 hours (every
refusal reaches `problem_body`, every save `publish`), but none stopped on memory.

Doubts for the coordinator:
1. `problem_body`'s level: if the owner wants 5xx problems to stand out in the log as warnings
   (a rule), the four changes are killed by a caplog test at 499/500; otherwise `log.log` might
   join `unread_text`'s calls so such changes aren't made.
2. S13.7.8, which `errors.py` and `middleware.py` cite for the error id in the log, is the
   eighth item of S13's seventh (*Errors* ... "Each error carries an id that is also in the
   log"); I read it so, not as a missing section.

## Batch 13

Files: `web/server/tests/test_events_delivery.py` (two tests), `web/server/tests/test_ids_money.py`
(two), `web/server/tests/test_figures.py` (one), `web/server/tests/test_errors_problem_document.py`
(one: note 33's log level, carried from batch 12). Note 25: events.py, exactjson.py, figures.py
and errors.py are the same on MojoKata main as at 849031dd. No stand-ins: the broker tests run on
a real asyncio loop with real `Subscriber` queues and read through `ui.stream.stream` (as
`test_core.py`'s stream tests do); a stream that stopped reading is a queue filled to its 256.

Counts (31 + 4 carried = 35): killed 28, standing 0, queued 7, bug 0, still left 0.

Carried in (note 33, #838 item 11): `moolakata.errors.x_problem_body__mutmut_13`, `_14`, `_15`,
`_16`, queued `equivalent:` in batch 12, now killed by
`test_a_server_error_is_logged_as_a_warning_and_every_other_problem_as_info` (499 INFO, 500
WARNING) and proved with this batch; batch 12's queued line for them no longer holds.

Queued:
- `moolakata.exactjson.x_text__mutmut_7` (`format(d, "F")`): equivalent: a Decimal formats `"f"`
  and `"F"` alike, NaN and Infinity included (tried: `-0`, `1E+2`, `1E-7`, `NaN`, `Infinity`,
  `sNaN`).
- `moolakata.figures.x_step_for__mutmut_3`, `_6`, `_7` (the `days <= 400` branch never taken, or
  at 399 or 401): remove: `1 if days <= 400 else` restates `max(1, days // 365)`, which is 1 for
  every span under 730 days; no output can differ.
- `moolakata.figures.x_step_for__mutmut_4`, `_12`, `_14` (a step of 1 always, at least 2, or
  `// 366`): mark: how many days apart a long range's points are is a value chosen in code; S5.2
  names the ranges, not their points (note 14).

Tests: `test_a_users_end_tells_each_of_their_streams_why_and_ends_it` (S13.7.1: the page reads
`event: session` with the reason and its stream ends; the user's other streams hold the same
event; another user's none),
`test_on_stopping_every_stream_ends_even_one_that_stopped_reading` (S13.6: stopping set, every
stream closed, the reading ones told `closing`, a full one ended untold without raising, one
begun after says hello only), `test_an_exact_number_is_written_with_a_point_and_a_zero_without_its_sign`
(S13.8.2), `test_exact_json_is_written_with_the_options_it_is_given`,
`test_a_charts_points_are_a_whole_number_of_days_apart_and_at_least_one` (spans 0 to 20 years),
and the log level test.

Also noted (counted killed): `close_all_5`, `_6` (`sub.closed` left False): a second guard
(note 22): the stream also stops on `broker.stopping`, set just before, so the test asserts each
subscriber's `closed` directly.

Each change was first tried on a scratch copy of the module tree (notes 1, 30; the unchanged
copy passed, a broken one failed): the 28 killed, the 7 queued survived.

Proof: `EpiphanySoft/MoolaKata:48238372213` (cancelled by the coordinator after its job core.n-3
had run 3h14m; every other job finished): killed 24 (`end_user` 10, `close_all` 5, `step_for`
`_8`, `_9`, `_10`, `_11`, `_13`, `problem_body` `_13` to `_16`), survived 6 (`step_for` `_3`,
`_4`, `_6`, `_7`, `_12`, `_14`: all queued), not run 5 (core.n-3: exactjson's five). Every
counted kill it ran shows killed. `text_9`, `_10`, `_12` and `dumps_16` count killed (local),
from the scratch-copy trial (note 23); `text_7` survived the trial and stays queued (the round's
records show it surviving).

Proof pending: memory (core.n-3, killed on a scratch copy, not yet in CI):
`moolakata.exactjson.x_text__mutmut_9`, `_10`, `_12`, `moolakata.exactjson.x_dumps__mutmut_16`
(and `x_text__mutmut_7`, queued, not run there). Every response reaches `dumps`, so the job
likely ran out of time rather than memory; a per_job=1 run fits them.

Proof (per_job=1): EpiphanySoft/MoolaKata:48328602601, killed (`text_9`, `_10`, `_12`,
`dumps_16`).

Doubts for the coordinator:
1. `exactjson.text` drops the sign of a zero written `-0`, `-0.0` or `-0E+2`, but writes
   `Decimal("-0.00")` as `-0.00` (`"-0.00"` is not in its list). Money goes through
   `money_str` first (no sign, pinned in `test_an_amount_that_rounds_to_zero_...`), so only a
   raw Decimal marked elsewhere (`marked`, a free-form dict) can carry it. Not this batch's
   change; the owner may want every negative zero written without its sign (a test of `-0.00`
   would then be an xfail `bug:`).
2. `step_for`'s `days <= 400` branch is dead (queued `remove:`): if the step is meant to change
   at 400 days, the code says otherwise, as `max(1, days // 365)` is 1 up to 729 days.

## Batch 14

Files: `web/server/tests/test_figures.py` (five tests), `web/server/tests/test_ids_money.py`
(#851's xfail, outside the counts). Note 25: figures.py is the same on MojoKata main (45edfe7c)
as at 849031dd. No stand-ins: the accounts, transactions and closings are made through the
saves and `figures.combine` / `earliest` are called on the rows as the server reads them; the
benchmark's instruments come from `repo.instrument` (a coin sharing a ticker, S2.1) with one
hand-made deletion (`mark_deleted`) and hand-made Price rows, as the 60/40 test makes them.

Counts (33): killed 24, standing 0, queued 9, bug 0, still left 0 (`combine_11`, `_12`, `_15`,
`_16` moved from queued to killed by the coordinator's ruling on doubt 2, proved in batch 15).

Queued:
- `moolakata.figures.x_combine__mutmut_53` (`getattr(a, "closedOn")` without a default): remove:
  every `Account` has `closedOn` (S1.2; None while open) and `combine` is given only Accounts, so
  the default restates the field's own None (`a.closedOn` says the same).
- `moolakata.figures.x_combine__mutmut_77` (`first < gone`): remove: `first <=` restates
  `before`: a series begins on `first`, so a non-empty `before` (days before `gone`) already
  means `gone > first`.
- `moolakata.figures.x_combine__mutmut_81` (`flows.get(None, ZERO)`): remove: `flows` was just
  cut to days before `gone`, so it holds nothing on `gone`; `flows[gone] = -before[-1][1]` says
  the same.
- `moolakata.figures.x_earliest__mutmut_6` (`transactions[:2]`): equivalent: a ledger's
  transactions load oldest first (`order_by(Transaction.date, ...)`), so a second is never
  earlier than the first.
- `moolakata.figures.x_contributions__mutmut_17` (`sum(...)` from int 0): equivalent: `total`
  is already a Decimal, and adding int 0 or a Decimal sum gives the same Decimal, places kept.
- `moolakata.figures.x_benchmark_index__mutmut_18`, `_20` (`.get(inst.id, None)` / no default):
  remove: `market_points` answers every id it is asked (`{i: [] ...}`), so the default is never
  read.
- `moolakata.figures.x_benchmark_index__mutmut_29`, `_32` (a close exactly 7 days before the
  range dropped, or one 8 days before kept): mark: how far back a benchmark may take its
  starting close is a value chosen in code; S5.2.1 names the benchmarks, not the week (note 14).

Tests: `test_a_closed_account_counts_to_its_closing_day_and_then_leaves_as_money_out` (S1.2,
R3.10: closed mid-range with money in on its closing day and a deposit the day after, on the
range's first day, the day before it, the day before its last, on its last, and emptied
before closing; each account's whole series and flow),
`test_a_ranges_points_are_its_step_apart_and_end_on_its_last_day`,
`test_all_begins_on_the_first_day_any_of_the_accounts_has_a_transaction`,
`test_contributions_start_at_the_first_value_and_add_each_steps_money_in_and_out`,
`test_a_benchmark_is_its_listed_funds_closes_never_a_coins_or_a_deleted_ones` (SPY's closes;
VT with only a coin and a deleted fund of that ticker gives no line).

Killed by ruling (batch 14's doubt 2: one price read per owner across many accounts is a
rule, as the Dec 4 ruling on prices asked once per owner made it):
`moolakata.figures.x_combine__mutmut_11`, `_12`, `_15`, `_16` (`price_ahead` asked for one day
or from the last day), by batch 15's `test_a_read_over_an_owners_accounts_asks_their_prices_once`
and proved with batch 15.

Outside the counts: `test_every_negative_zero_is_written_without_its_sign` in
`test_ids_money.py`, `xfail(strict=True, reason="a negative zero with places, -0.00, is written
with its sign (#851)")` (batch 13's doubt 1); it fails on today's code at `-0.00`.

Each change was first tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged
copy passed, a broken one failed): the 20 killed, the 13 queued survived.

Proof: `EpiphanySoft/MoolaKata:48274260621` (success): killed 20, survived 13 (the queued).
Every counted kill shows killed. No change here is reached by every test; nothing pending on
memory.

Doubts for the coordinator:
1. A transaction dated after an account's closing day is taken by the save (only a closing day
   after today is refused, `closed-in-future`), and every figure leaves it out
   (`combine` cuts flows and values at the day after closing). The owner may want such a
   transaction refused at its date, or the closing refused while one exists; today it is
   silently ignored in figures while still in the register.
2. `combine_11` to `_16`: if the read-count saving of `price_ahead` is meant as a rule (one read
   per owner over many accounts), a test counting queries would kill them; I took it as
   performance, not behaviour.

## Batch 15

Files: `web/server/tests/test_figures.py` (four tests). Note 25: figures.py is the same on
MojoKata main as at 849031dd. No stand-ins: the benchmarks are made by `ensure_benchmarks` in a
`server` store; `period_returns` is given plain weekly points shaped as the Returns route reads
them (every 7 days from 5Y's first day to today); the price-read test makes brokerage accounts
through the API (opening balance) and writes its buys and lots straight to the store, as
`test_figures_speed.py` does, then counts the SQL statements reading `TypedPrice` (one per
`_tiers` read) while `figures.combine` runs in a read session.

Counts (39): killed 36, standing 0, queued 3, bug 0, still left 0.

Carried in (the coordinator's ruling on batch 14's doubt 2): `moolakata.figures.x_combine__mutmut_11`,
`_12`, `_15`, `_16`, killed by `test_a_read_over_an_owners_accounts_asks_their_prices_once`
and proved here; counted in batch 14 (its entry updated), not in this batch's 39.

Queued:
- `moolakata.figures.x_ensure_benchmarks__mutmut_2`, `_7`, `_12` (`"vt"`, `"spy"`, `"bnd"`):
  equivalent: `repo.instrument` looks a symbol up upper-cased and makes it upper-cased, so a
  lower-case benchmark symbol makes and finds the same `VT`, `SPY`, `BND`.

Tests: `test_the_benchmarks_are_made_once_as_their_funds` (S5.2.1, S4: VT, SPY and BND, each
with its fund's name and class `etf`, once after two starts; the name is what a holding of one
shows), `test_a_periods_return_is_time_weighted_from_its_first_point_and_a_year_for_3y_and_5y`
(S5.2.2, S5.2.3: 1M, 3M, YTD, 1Y exactly `last / first - 1` from each period's first point,
5Y's on its very first day; 3Y and 5Y annualised over the days between their points, to ten
places), `test_a_history_begun_on_a_periods_second_point_is_a_dash_and_none_has_no_returns`
(S5.2.2: money first on 1M's second point gives a dash for every period; no points, or one worth
nothing, every period a dash, all six named), and
`test_a_read_over_an_owners_accounts_asks_their_prices_once` (one owner's one or three
accounts: one price read; with another owner's account: two).

Each change was first tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged
copy passed, a broken one failed): the 36 and the four carried killed, the 3 queued survived.

Proof: `EpiphanySoft/MoolaKata:48283550154` (success): killed 40 (this batch's 36 and
`combine_11`, `_12`, `_15`, `_16`), survived 3 (`ensure_benchmarks_2`, `_7`, `_12`: queued).
Every counted kill shows killed. No change here is reached by every test; nothing pending on
memory.

Doubts for the coordinator:
1. A history that never held anything (every point 0, more than one) gets 0.00% for every
   period today (`started` falls back to the first point, and `twr` skips steps from 0). The
   owner may want a dash there, as for a history begun inside the period (S5.2.2 doesn't say);
   `period_returns_21` is killed by the one-point case alone, so the many-point answer isn't
   pinned either way.
2. The price-read test tells reads apart by SQL text (`FROM "TypedPrice"`, read once by each
   `_tiers`); a change that read typed prices another way would need it restated.

## Batch 16

Files: `web/server/tests/test_figures.py` (two tests), `web/server/tests/test_filestore.py`
(three), `web/server/tests/test_host.py` (three). Note 25: figures.py, filestore.py and host.py
are the same on MojoKata main as at 849031dd. Stand-ins: the sweep's clock (`filestore.time`,
fixed at a file's mtime plus the grace) and, for a file another remover takes, a `Path`
subclass whose `stat` of that one file unlinks it (no real race can be timed). The net worth
test shares accounts through the save (`edits.share`); the hold test uses a real SQLAlchemy
session on an in-memory SQLite, its commit and rollback firing the real events.

Counts (40): killed 18, standing 0, queued 22, bug 0, still left 0.

Queued:
- `moolakata.filestore.xǁFileStoreǁhold_until_done__mutmut_7`, `_9` (`done[0]` set None or
  False): equivalent: a second `release` ends a `writing` block whose generator has already
  ended, and contextlib's `__exit__` then does nothing (StopIteration, False), so the count is
  taken off once either way (or remove: the `done` flag, which `once=True` also covers).
- `moolakata.filestore.xǁFileStoreǁhold_until_done__mutmut_16`, `_23`, `_27`, `_34`
  (`once=None`/`False` on `after_commit` or `after_rollback`): equivalent: a listener left on
  calls `release` again at a later ending, where `done` (and the ended block) stop it; nothing
  differs.
- `moolakata.host.x_create_host_app__mutmut_2`, `_3`, `_7`, `_8`, `_9` (the title None, left
  out, or reworded): equivalent: unread text: FastAPI shows the title only in the OpenAPI
  description and its pages, which the host app doesn't serve (`openapi_url=None`, pinned).
- `moolakata.host.x_create_host_app__mutmut_5`, `_6` (`docs_url`, `redoc_url` left at their
  defaults): equivalent: FastAPI adds those pages only with an `openapi_url`, which is None, so
  no route is added (the 404 test shows it).
- `moolakata.host.x_prepare__mutmut_5`, `_8` (`mkdir` without a mode, or `0o701`): mark: the
  socket's folder made 0700 from the start leaves no moment it is open to others, a security
  rule no test can see (`prepare` makes it 0700 straight after either way, pinned); the
  coordinator's ruling on doubt 1, moved from `equivalent:`.
- `moolakata.host.x_hypercorn_config__mutmut_6`, `_7` (`graceful_timeout` None or 6): mark: how
  long the socket's server waits for requests in flight at a stop is a value chosen in code
  (note 14).
- `moolakata.host.x_hypercorn_config__mutmut_8` (`accesslog = ""`): equivalent: hypercorn
  makes no access logger for a falsy target, `""` or None.
- `moolakata.host.x_hypercorn_config__mutmut_10`, `_11`, `_12` (the error logger's name None,
  reworded or upper-cased): equivalent: unread text: the line still reaches the server's log
  (the root's handlers, pinned by caplog); only the logger name on it differs.
- `moolakata.host.x_hypercorn_config__mutmut_13` (`include_server_header = None`): equivalent:
  hypercorn tests it for truth, and None is false as False is.

Tests: `test_a_return_is_shown_as_a_percentage_to_two_places` (S5.2.3),
`test_net_worth_counts_ones_own_counted_accounts_and_the_shared_ones_ticked` (S10.7: own
counted in, own left out out even if ticked, shared ticked in, shared not ticked out),
`test_a_file_named_in_a_transaction_is_kept_from_the_sweep_until_it_ends` (S9.7, commit and
rollback), `test_a_file_exactly_the_grace_old_is_swept` (an expiry from its instant on, notes
9 and 18), `test_a_file_another_remover_takes_as_the_sweep_removes_it_is_no_error`,
`test_the_host_socket_serves_no_api_description` (S13.6: `/openapi.json`, `/docs`, `/redoc`
404), `test_the_sockets_folder_is_made_with_its_parents_and_one_only_its_owner_opens_is_left_be`
(parents made; 0o1700 left; 0o660, others may open though its owner can't enter, made 0700),
`test_the_host_sockets_server_logs_its_errors_and_names_no_software` (an error through
hypercorn's logger reaches the log; the answers' headers are `date` alone).

Each change was first tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged
copies passed, broken ones failed): the 18 killed, the 22 queued survived.

Proof: `EpiphanySoft/MoolaKata:48293357714` (success): killed 18, survived 22 (the queued).
Every counted kill shows killed. Its job core.n-2 (10 changes) ran about 1.5 hours, but none
stopped on memory; nothing pending on memory.

Doubts for the coordinator:
1. `prepare_5`, `_8`: without `mode=0o700` the socket's folder exists for a moment with the
   umask's mode (0755 under the usual 022) before `prepare` tightens it; the test can't see that
   moment, so they're queued equivalent. If the owner counts the moment (whoever opens the
   socket is trusted as the host), the mode stays a rule no test can pin: a `mark:`.
2. `hypercorn_config_14` (the `server:` header) is counted killed as a rule: the socket's (and
   the listener's) answers name no software. No requirement says so; if the owner sees it as a
   choice, it's a `mark:` instead.

Rulings (coordinator, Dec 9): doubt 1, `prepare_5`, `_8` move from `equivalent:` to `mark:`
(above); doubt 2, `hypercorn_config_14` stays killed: answers name no server software, as the
main listener's don't.

## Batch 17

Files: `web/server/tests/test_ids_money.py` (four tests); outside the counts,
`web/server/tests/test_figures.py` (note 40's xfail). Note 25: ids.py is the same on MojoKata
main as at 849031dd. Stand-ins: the id's outside inputs, `ids.time` (the clock's nanoseconds)
and `ids.os` (`urandom` giving one byte repeated), so its bits can be read exactly.

Counts (13): killed 6 (local, proof pending: memory), standing 0, queued 7, bug 0, still left 0.

Queued:
- `moolakata.ids.x_uuid7__mutmut_19` (`urandom(3)` for the counter's seed),
  `moolakata.ids.x_uuid7__mutmut_26` (`urandom(9)` for the chance bits): equivalent: the mask
  keeps only the low 10 (or 62) bits, which come from the last bytes either way; the extra
  byte's bits are masked away, and the kept ones are chance as before.
- `moolakata.ids.x_uuid7__mutmut_20` (`& 1024` for `& 0x3FF`): mark: the counter's seed, chance
  below 1,024 so at least 3,072 ids fit in its millisecond, is a value chosen in code (RFC 9562
  leaves the seed to the maker; note 14); ids still count up in order from either seed.
- `moolakata.ids.x_decode__mutmut_7`, `_8`, `_9`, `_13` (the refusal's words None, reworded or
  upper-cased): equivalent: unread text: `is_id` turns any ValueError into False, and `time_of`
  is only called on an id `is_id` passed (`ui/save._new_id`); `_8` is also the tool's
  placeholder (note 13b).

Note 40 (outside the counts): `test_a_history_never_worth_anything_has_no_return_for_any_period`
in `test_figures.py`, `xfail(strict=True, reason="walk: a period with no money in it at any
point has no return, not 0.00 (#838)")`: weekly points worth 0 over five years give 0 for every
period today (`period_returns`), a dash by the walk.

Tests: `test_the_largest_id_decodes_whatever_its_digits_after_the_first` (schema.md §2: `7zzz…`
decodes to 2^128 - 1 and back, and is an id), `test_an_id_holds_the_millisecond_it_was_made_and_62_bits_of_chance`
(the first 48 bits are the millisecond, version 7, RFC variant, every one of the 62 chance bits
kept), `test_ids_made_in_one_millisecond_count_up_by_one_through_every_counter_value` (4,097 ids
in one millisecond: counter 0 to 4,095, then the next millisecond at 0),
`test_ids_made_repeatable_come_from_chance_again_once_turned_off` (S12.9).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed) against `test_ids_money.py`: the 6 killed, the 7 queued survived.

Proof: `EpiphanySoft/MoolaKata:48316045368` (cancelled by the coordinator after 41 minutes: its
job core.n-1 held ids.py's changes, which every test reaches, note 41): not run 13.

Proof pending: memory (killed (local), to prove one per job):
- `moolakata.ids.x_uuid7__mutmut_3`
- `moolakata.ids.x_uuid7__mutmut_8`
- `moolakata.ids.x_uuid7__mutmut_9`
- `moolakata.ids.x_uuid7__mutmut_31`
- `moolakata.ids.x_decode__mutmut_4`
- `moolakata.ids.x_repeatable__mutmut_4`

Proof (per_job=1): EpiphanySoft/MoolaKata:48328602601, killed (all six above).

Doubts for the coordinator:
1. `uuid7_20` is queued `mark:`; if the owner reads the counter's chance seed as a rule (ids
   made by two servers in one millisecond less alike), a test with a seed byte of 0xFF (counter
   starting at 0x3FF) kills it.

## Batch 18

Files: `web/server/tests/test_ids_money.py` (three tests). Note 25: ids.py is the same on
MojoKata main (8cce9cdc) as at 849031dd. No stand-ins: the repeatable ids are made on the fixed
clock (`clock.fix`) and read back through `decode`, `time_of` and `prefix_of`.

Counts (33): killed 29 (local, proof pending: memory), standing 0, queued 4, bug 0, still left 0.

Queued:
- `moolakata.ids.x__counted__mutmut_18` (`digest()[:9]`): mark: which of the hash's bytes fill
  a repeatable id's 62 bits is a value chosen in code; the ids still come out the same each run,
  spread over all 62 bits and below the variant (both pinned), only the digits differ (note 14).
- `moolakata.ids.x_prefix_of__mutmut_4` (`split("_")`), `moolakata.ids.x_prefix_of__mutmut_7`
  (`split("_", 2)`): equivalent: the first part of a split is the text before the first
  underscore whatever the number of splits.
- `moolakata.ids.x_time_of__mutmut_5` (`rpartition`): equivalent: `time_of` is only given an id
  `is_id` passed (`ui/save._new_id`), which holds one underscore (its prefix and its digits have
  none), so the first and last underscore are the same.

Also (notes 3): `prefix_of_5` (`rsplit`) is killed by a direct test of the rule (a prefix ends
at the first underscore, as `is_id` reads it), and remove: `prefix_of` has no caller in the
server (only `test_small_edges.py` and this test call it).

Tests: `test_ids_made_repeatable_hold_the_clocks_millisecond_and_each_kinds_own_count` (S12.9,
schema.md §2: two kinds made in turn on a fixed clock, each a UUIDv7 of RFC 9562's variant, the
clock's millisecond read back by `time_of`, counters Acct 1-4 and Txn 1-3, all different),
`test_ids_made_repeatable_spread_their_count_over_all_62_bits_of_chance` (200 ids: the variant's
bits are `10` on every one, each of the 62 low bits set on some and clear on some),
`test_an_ids_prefix_is_what_comes_before_its_first_underscore`.

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed) against `test_ids_money.py`: the 29 killed, the 4 queued survived.

Proof: none. Every change is ids.py's, which note 41 leaves out of proof names; the 29 kills are
"killed (local)" and the 4 queued survive in the round's records.

Proof: EpiphanySoft/MoolaKata:48329514878 (coordinator), killed 28; x_new_id__mutmut_7 still
pending (per_job=1).

Proof pending: memory (killed (local), to prove one per job):
- `moolakata.ids.x__counted__mutmut_3`, `_4`, `_8`, `_9`, `_12`, `_13`, `_15`, `_19`, `_20`,
  `_21`, `_22`, `_23`, `_25`, `_26`, `_27`, `_28`, `_29`, `_30`, `_31`, `_32`, `_33`, `_35`,
  `_36`, `_37`, `_38`, `_39`, `_40`
- `moolakata.ids.x_new_id__mutmut_7`
- `moolakata.ids.x_prefix_of__mutmut_5`

Doubts for the coordinator:
1. Only `new_id_7` (in `new_id`) is reached by every test. `_counted` runs only with
   `repeatable()` on (three tests in `test_ids_money.py`) and `prefix_of` only in
   `test_small_edges.py` and here, so with tests chosen by changed line their 28 kills would
   likely prove in an ordinary run; I left them out as note 41 says ("its changes").

## Batch 71

Files: `web/server/tests/test_contract.py` (one test). From the re-run of the stale modules at
849031dd (not the round's records). Note 25: contract.py is the same on MojoKata main (8cce9cdc)
as at 849031dd. No stand-ins: the document is built from the real routes by
`contract.openapi_document` and compared with the committed `web/ui/api/openapi.json`.

Counts (22): killed 10, standing 0, queued 12, bug 0, still left 0.

Queued:
- `moolakata.contract.x_openapi_document__mutmut_2`, `_10`, `_11` (the stand-in Config's name
  None, `XXcontractXX`, `CONTRACT`), `_3`, `_12`, `_13` (its mode None, `XXproxyXX`, `PROXY`),
  `_4`, `_15`, `_16` (its data folder None or another path), `_5`, `_18`, `_19` (its backup
  folder None or another path): equivalent: the document comes from the routes alone; the app
  built to read them never opens its folders or names its server in a route, and its mode only
  sets middleware (anything but `tls` acts as `proxy`), which the document doesn't show. Tried:
  each gives a byte-identical `openapi.json` (so `types.js` and `fields.js` too).

Test: `test_the_document_names_the_api_as_the_committed_contract_does` (R3.9, S13.8.9,
docs/api.md: the document's `info` equals the committed contract's, its title `MoolaKata` and its
version the release). It kills `_27`, `_31` (no description), `_32`, `_33`, `_34` (the title
reworded or recased), `_35` to `_39` (the description's two halves reworded or recased). It
compares only `info`; `web/check static` compares the whole files, and a pytest of the whole
document would likely be dropped in a mutation run (tests reading source fail in `mutants/`).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed): the 10 killed, the 12 queued survived with an identical document.

Proof: `EpiphanySoft/MoolaKata:48349001161` (success): killed 10, survived 12 (the queued).
Every counted kill shows killed. Nothing here is reached by every test; nothing pending on
memory.

Doubts for the coordinator:
1. The test takes about 1.5 s (2.1 s cold): building the document is most of it, as for each of
   `test_conventions.py`'s document tests (1.4-1.5 s each). If that counts as slow, the 10 move to
   `slow:` and the test goes.
2. The 10 are counted killed as the published contract's wording (docs/api.md names
   `openapi.json` as the contract). If the owner reads its title and description as text nobody
   reads, they're `equivalent:` ("unread text") instead.

Rulings (coordinator, Dec 9): doubt 1, the 1.5 s test stays (it costs what its peers cost, as
the owner ruled for the store command tests); doubt 2, the document's title and description are
the published contract's: pinned, killed.

## Batch 72

Files: `web/server/tests/test_contract.py` (two tests and a `kinds` fixture). From the re-run
of the stale modules at 849031dd (not the round's records). Note 25: contract.py is the same on
MojoKata main (8cce9cdc) as at 849031dd. No stand-ins: the kinds are those the app registers
when `create_app` imports its routes (on the `config` fixture), and `creates_json` reads the
real tables' declarations.

Counts (37): killed 37, standing 0, queued 0, bug 0, still left 0.

Also (notes 3): `x__saved__mutmut_3`, `_5`, `_7`, `_9` (the `{}` defaults of
`setdefault("components", ...)` and `setdefault("schemas", ...)` dropped or None) are killed by
the direct test on a document with no components, which `_saved` fills all the same; and
remove: in `openapi_document`, `_problems` runs first and always makes `components.schemas`, so
there the defaults restate what is already there (`doc["components"]["schemas"]` says the same).

Tests: `test_each_kind_the_save_takes_is_a_schema_marked_with_its_prefix_and_who_may_make_one`
(S13.8.11, S17.3.9.2: every kind's fields schema under `components.schemas`, marked `x-entity`
with its prefix and `x-creates` with its rule, no `$defs` left inside it, and what it refers to,
such as `TransferLot`, a schema beside it at `#/components/schemas/<name>`),
`test_who_may_make_a_record_is_its_rule_as_the_browser_reads_it` (schema.md §7.9: `Acct`
anyone, `Setng` admin, `Txn` via its account, `RcLnk` all of a receipt's and its item's by
kind, in the keys `draft.canAdd` reads).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed, and the copy's path showed in the failures): the 37 killed.

Proof: `EpiphanySoft/MoolaKata:48360539078` (success): killed 37. Every counted kill shows
killed. Nothing here is reached by every test; nothing pending on memory.

Doubts for the coordinator: none.

## Batch 73

Files: `web/server/tests/test_contract.py` (one test). From the re-run of the stale modules at
849031dd (not the round's records). Note 25: contract.py is the same on MojoKata main (8cce9cdc)
as at 849031dd. Stand-in: the source `problem_codes` reads (`paths.PACKAGE`, pointed at a
temporary folder holding one hand-written module), its input rather than its internals.

Counts (4): killed 3, standing 0, queued 1, bug 0, still left 0.

Queued:
- `moolakata.contract.x_problem_codes__mutmut_26` (a call that is neither a name nor an
  attribute named `"XXXX"` in place of `""`): equivalent: only differs for a call named the
  tool's placeholder, which no problem call is (note 13b).

Test: `test_the_problem_codes_are_every_code_its_calls_and_error_classes_name` (S13.8.3: a
call with exactly two arguments, one by a module's attribute, and an error class's `CODES` give
their codes; another function's call, a call without a second argument, a code in a variable
and a call through a subscript give none). It kills `_17`, `_18` (a call of exactly two
arguments skipped) and `_24` (calls by attribute skipped).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed): the 3 killed, `_26` survived.

Proof: `EpiphanySoft/MoolaKata:48367061505` (success): killed 3, survived 1 (`_26`, queued).
Every counted kill shows killed. Nothing here is reached by every test; nothing pending on
memory.

Doubts for the coordinator: none.

## Batch 74

Files: `web/server/tests/test_contract.py` (two tests; batch 71's info test now builds its own
document again), `web/server/tests/test_events_delivery.py` (no `sleep`, see doubt 1). From the
re-run of the stale modules at 849031dd (not the round's records). Note 25: contract.py is the
same on MojoKata main (de4561de) as at 849031dd. No stand-ins: the document is built from the
real routes by `contract.openapi_document` and compared with the committed
`web/ui/api/openapi.json`.

Counts (196): killed 196, standing 0, queued 0, bug 0, still left 0.

Also (notes 3): `x__problems__mutmut_4`, `_6`, `_8`, `_10` (the `{}` defaults of
`setdefault("components", ...)` and `setdefault("schemas", ...)` None or dropped) and `_219`,
`_221` (`doc.get("paths", None)` / no default) are killed by the direct test on an empty
document; and remove: in `openapi_document`, `get_openapi` always gives `paths` and, for these
routes, `components.schemas`, so there the defaults restate what is already there.

Tests: `test_a_refusal_is_the_problem_document_the_committed_contract_describes` (S13.8.3, RFC
9457, R3.9: the `Problem` and `ProblemFieldError` schemas and the `Problem` response are the
committed contract's, every word and key; their code lists are `problem_codes()`, compared as
such since a mutation run's copy of the source names more; FastAPI's `HTTPValidationError` and
`ValidationError` are gone), `test_the_problems_fill_a_document_with_no_schemas_or_paths_yet`.
The document's wording is pinned as the published contract's (batch 71's ruling, doubt 2).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed and the copy's path showed): all 196 killed.

Proof 1: `EpiphanySoft/MoolaKata:48383246268` (success): killed 15, survived 181. The document
came from a module-scoped fixture, so mutmut's map tied `_problems` only to the first test that
made it (the info test), and the refusal test never ran for these changes. Fixed by building the
document within each test (fbb91f94 to 4b0ada8b).

Proof 2: `EpiphanySoft/MoolaKata:48404366637` (success): killed 196. Every counted kill shows
killed. Nothing here is reached by every test; nothing pending on memory.

Doubts for the coordinator:
1. Proof 1's stats stage failed on `test_waits.py` (`test_no_test_sleeps_for_a_time_of_its_own`):
   lane 14's batch 13 test in `test_events_delivery.py` ran the loop with
   `run_until_complete(asyncio.sleep(0))`. Now `loop.call_soon(loop.stop); loop.run_forever()`
   (one turn of the loop, no sleep); test_waits passes and proof 2's stats stage ran clean. Every
   lane-14 proof since batch 13 had mutmut make its own stats (slower, same outcomes).
2. The two document tests take about 1.5 s each (building the document), as batch 71's.

## Batch 75

Files: `web/server/tests/test_contract.py` (five tests and one case in
`test_a_field_is_typed_for_the_drafts`). From the re-run of the stale modules at 849031dd (not
the round's records). Note 25: contract.py is the same on MojoKata main (de4561de) as at
849031dd. No stand-ins: the document is built from the real routes and the generated text
compared with the committed `web/ui/api/types.js` and `fields.js`.

Counts (38): killed 27, standing 0, queued 11, bug 0, still left 0.

Queued:
- `moolakata.contract.x_openapi_json__mutmut_5` (`ensure_ascii=None`): equivalent: `json.dumps`
  tests it for truth, and None is false as False is.
- `moolakata.contract.x__js_type__mutmut_8`, `_13` (`rsplit("/")`, `rsplit("/", 2)`),
  `moolakata.contract.x__field__mutmut_58`, `_63`, `moolakata.contract.x__refs__mutmut_9`, `_12`
  (the same in `_field` and `_refs`): equivalent: the last part of a split from the right is the
  text after the last `/` however many splits are made.
- `moolakata.contract.x__js_type__mutmut_14`, `moolakata.contract.x__field__mutmut_64`,
  `moolakata.contract.x__refs__mutmut_13` (`[+1]` for `[-1]`): equivalent: `rsplit("/", 1)` of a
  `$ref` holding a `/` has two parts, so `[1]` is `[-1]`; every `$ref` the routes' document holds
  is a pointer `#/components/schemas/<name>` (pinned in batch 72's kinds test), so a `$ref`
  without one, where they'd differ, never comes.
- `moolakata.contract.x__field__mutmut_74` (`_field(target, None)`): equivalent: it is called
  only when the target is an enumeration, which `_field` types by its `enum` alone, never reading
  `schemas`.

Also (notes 3): `x__created__mutmut_2`, `_4` (`doc.get("paths", None)` / no default) are killed by
the direct test on an empty document; and remove: `get_openapi` always gives `paths`, so in
`openapi_document` the default restates what is there. `x_types_js__mutmut_42`, `_43` (a schema
with properties and no `type` not typed as an object) are killed by a direct test; and remove:
every schema with properties the routes give says `"type": "object"`, so there the `or
"properties" in schema` restates it.

Tests: `test_a_201_names_where_what_it_made_is_read_as_the_committed_contract_does` (S13.8.4,
R3.9: every 201's `Location` in the committed contract is the one `_created` writes; a document
with no paths left as it is), `test_the_generated_files_are_the_committed_ones` (R3.9, S17.5:
`types_js` and `fields_js` of the routes' document equal the committed files, the problem codes
taken from the committed contract since a mutation run's copy of the source names more; kills
the header lines, the blank lines between schemas, optional enum fields and lists of them typed
through `schemas`), `test_a_jsdoc_tag_breaks_its_union_only_when_the_whole_line_passes_the_width`
(#777: 100 with its tag and name, at 100 and 101), `test_a_union_inside_a_union_keeps_to_its_line_when_it_fits_its_indent`
(its width less the four of `  | `, at and one past), `test_a_schema_with_properties_and_no_type_is_typed_as_an_object`,
and the case `allOf` of one `$ref` to an enumeration typed as its choices (`_field_44`).

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed and the copy's path showed): the 27 killed, the 11 queued survived.

Proof: `EpiphanySoft/MoolaKata:48420360045` (success): killed 27, survived 11 (the queued). Every
counted kill shows killed. Nothing here is reached by every test; nothing pending on memory.

Doubts for the coordinator:
1. `test_the_generated_files_are_the_committed_ones` compares the whole generated files (about
   1.5 s, building the document); a routes change that forgets `web/dev.sh codegen` now also fails
   this test, besides `web/check static`. If the owner wants one place for that failure, the test
   could compare only the header and a sample of kinds, at the cost of the kills that rest on real
   fields (`_field_21`, `_191`, `fields_js_73`).

## Batch 76

Files: `web/server/tests/test_contract.py` (one test; batch 75's generated-files test also kills
here). From the re-run of the stale modules at 849031dd (not the round's records). Note 25:
contract.py is the same on MojoKata main (de4561de) as at 849031dd. No stand-ins.

Counts (33): killed 25, standing 0, queued 8, bug 0, still left 0.

Queued:
- `moolakata.contract.x_fields_js__mutmut_28`, `_30` (`schemas.get(..., None)` / no default
  when following refs): equivalent: `_refs` of None finds nothing, as of `{}`.
- `moolakata.contract.x_fields_js__mutmut_78` (`ensure_ascii=None`): equivalent: `json.dumps`
  tests it for truth, and None is false as False is.
- `moolakata.contract.x_main__mutmut_7` (no command read as `"XXXX"`): equivalent: only differs
  for a command named the tool's placeholder (note 13b); no command still prints the usage.
- `moolakata.contract.x_main__mutmut_8`, `_10`, `_11`, `_12` (the document not handed to
  `openapi_json`, `types_js`, `fields_js`): equivalent: each then builds the same document
  itself (`doc or openapi_document()`); the files are the same, only built up to three times.

Also (notes 3): `x_fields_js__mutmut_39`, `_41` (`schemas.get(name, None)` / no default for a
wanted name's properties) are killed by a direct test with a reference to a schema the document
lacks; and remove: every reference in the routes' document names a schema it holds (batch 72's
kinds test), so there `schemas[name]` says the same.

Test: `test_the_fields_follow_references_two_deep_skip_a_missing_one_and_keep_text_as_it_is`
(S17.3.9.2: a kind's field refers to `Mid`, which refers to `Deep`, both typed; a reference to
`Missing` typed json by its name with no fields of its own; a choice `écarlate` written as it is,
as the OpenAPI file is). Kills `_33` (refs followed one deep only), `_39`, `_41`, `_80`, `_81`
(`ensure_ascii` true or left at its default). The header, comment and `CREATES` lines (`_50` to
`_99`) and the camel-case keys (`_73`) are killed by batch 75's generated-files test.

Each change was tried on a scratch copy of the module tree (notes 1, 30, 37; the unchanged copy
passed, a broken one failed and the copy's path showed): the 25 killed, the 8 queued survived.

Proof: `EpiphanySoft/MoolaKata:48424389614` (success): killed 25, survived 8 (the queued). Every
counted kill shows killed. Nothing here is reached by every test; nothing pending on memory.

Doubts for the coordinator:
1. `main_8` to `_12` are queued `equivalent:` (same files, the document built up to three
   times). If building it once is read as a rule, as the one price read per owner was
   (batch 14's doubt 2), a test counting `openapi_document` calls in `main` kills all four.
