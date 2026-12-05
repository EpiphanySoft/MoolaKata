# Relay progress: settling mutation survivors, lane 27

Batch 46 of area importers, batch 50 of auth and batch 51 of keys (docs/relay/batch-N.txt): `moolakata/importers/parsed.py`, `moolakata/auth/sessions.py`, `moolakata/auth/tokens.py`, `moolakata/ui/session.py`, `moolakata/keys/breakglass.py`, `moolakata/keys/master.py`; whole functions of about 40 survivors, a function with more a batch of its own, 144 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 46

`importers/parsed.py` `from_json`, 82 survivors. Touched: `web/server/tests/test_importers.py` only.

Counts: killed 74, standing 0, queued 8, bug 0, still left 0.

Tests: `test_a_field_exactly_at_its_bound_crosses_the_pipe` now also takes each bounded text at its
longest (dividend type 30, ticker and instrument class 40, CUSIP 20, account number 60, account
kind 20); `test_what_the_reader_answers_is_refused_unless_its_every_field_is_well_formed` gains one
past each of those; new `test_a_field_its_record_cant_be_without_is_refused_when_missing` (a
security's key, class and dict key, a position's security, day and quantity, a balance's day and
amount) and `test_a_parsed_file_of_up_to_10000_securities_is_taken_and_one_more_refused`. The
field-name changes (fees, dividend type, split ratio, related trade, a security's name,
institution, account number and kind) were already caught by the round-trip tests #768 added
after the rest round's run. No stubs.

Queued (`optional=None` for `optional=False`: `_text`, `_day` and `_dec` test `v is None and
optional`, and None is as false as False, so no input can tell them apart):
- `moolakata.importers.parsed.x_from_json__mutmut_155`: equivalent: a security's dict key, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_172`: equivalent: a security's key, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_193`: equivalent: a security's instrument class, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_234`: equivalent: a position's security, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_242`: equivalent: a position's day, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_251`: equivalent: a position's quantity, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_277`: equivalent: a balance's day, optional=None reads as False.
- `moolakata.importers.parsed.x_from_json__mutmut_283`: equivalent: a balance's amount, optional=None reads as False.

Proof: `EpiphanySoft/MoolaKata:47451115624`, success: killed 74, survived 8 (the 8 queued above).
Every change was tried first on a scratch copy (notes 1), with the same outcome.

Doubts for the coordinator:
1. The field length bounds (30, 40, 20, 60) are pinned as rules, following #768's at-bound test in
   the same file (kind 30, memo 500, "one past each is refused"), under S9.8.4.2.1's check of the
   worker's answer field by field; no requirement names the figures. If they read as note 14's
   values, `_115`, `_120`, `_182`, `_186`, `_195`, `_201`, `_206`, `_210`, `_327`, `_332`, `_336`
   and `_341` move to `mark:`, and so does the 10,000-securities bound (`_144`, `_145`; MAX_ROWS
   already has a pinned bound test).
2. `_157`, `_158` (a security's dict key optional): the worker's answer is JSON, whose keys are
   always text, so through the pipe a None key can't arrive. Killed by a direct `from_json` test
   (notes 3); the `shape:` line: the reader's JSON decoding already makes a key text, so the check
   only matters to a direct caller.

## Batch 50

`auth/sessions.py` `create`, `find`; `auth/tokens.py` `new_token`; `ui/session.py` `info`,
`_address`, `_signed_in`, `_note_address`: 37 survivors. Touched: `web/server/tests/test_auth_edges.py` only.

Counts: killed 34, standing 0, queued 3, bug 0, still left 0.

Tests: `test_a_sign_in_from_a_new_address_is_the_users_own_doing_recorded_and_emailed` (S10.1.9:
each session records its sign-in address; the `signin` and `signin.new-address` entries' actor,
subject kind and id, owner and `forAdmins` False; the notice's recipient, subject and whole body),
`test_a_sign_in_from_a_new_address_by_a_user_without_an_email_sends_nothing`,
`test_a_request_with_no_client_address_counts_as_a_dash` (direct, notes 2),
`test_a_session_token_of_up_to_100_characters_is_looked_up_and_a_longer_one_never` (hand-made
session rows whose hashes are a 100- and a 101-character token's, notes 22 style), and
`test_a_token_is_256_random_bits_in_43_url_safe_characters_kept_as_its_sha_256`. `find`'s `_22`,
`_24` (the lifetimes' `>=`) and `_29`, `_30` (the "expired" text) were already caught by #772's
`test_the_prune_removes_the_sessions_sign_in_calls_expired_and_counts_them`, merged after the
rest round's run. Sign-ins go through the API from a client with a chosen address. No stubs.

Queued:
- `moolakata.auth.tokens.x_new_token__mutmut_2`: equivalent: `secrets.token_urlsafe(None)` takes the default entropy, 32 bytes, the same as `token_urlsafe(32)`.
- `moolakata.ui.session.x_info__mutmut_3`: equivalent: every read in the block is `settings.get`, an explicitly unscoped statement, so the session's user (or none) changes nothing read.
- `moolakata.ui.session.x__signed_in__mutmut_26`: equivalent: `for_admins=None` is left out of the insert and stored as `forAdmins`'s server default 0, the same as False; the entry object nothing reads before then.

Proof: `EpiphanySoft/MoolaKata:47458326543`, success: killed 34, not run 3 (the three queued
above: no test is mapped to their lines; the round's records show them surviving). Every change
was tried first on a scratch copy (notes 1), with the same outcome.

Doubts for the coordinator:
1. `find_3` (`len(token) > 100` to `>= 100`): pinned as a rule, like batch 46's length bounds,
   but no requirement names 100 and, unlike S9.8.4.2's, it bounds a cookie, not a checked answer.
   Real tokens are 43 characters, so no stored session has a 100-character token (`shape:` the
   bound only matters to a hand-made row). If it reads as note 14's tuning value, it moves to
   `mark:` and the test goes.
2. `find_29`, `_30`: `Found.ended`'s text "expired" is read only for its truth (`app.py`,
   `ui/deps.py`; the event stream's "expired" is its own literal), so by note 4 it is unread
   text; but #772's prune test already pins it, so the proof counts it killed. If you'd rather
   it be `equivalent:`, that test would assert truth instead (`ended` could also be a bool:
   `shape:`).
3. `_address_2`: `request.client` is None only when an ASGI server gives no client address; the
   app's listener always does (host commands come over the Unix socket, never `/ui`). Killed by
   the direct test (notes 3); `shape:` line if wanted: the `"-"` branch matters only to an ASGI
   server that omits the client.
