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

## Batch 51

`keys/breakglass.py` `BreakGlass.__init__`; `keys/master.py` `hkdf`, `key_id`, `_unb64`,
`Keyring.from_json`, `_aad`, `unwrap`, `read_keyring`, `DataKeys.derive`: 25 survivors.
Touched: `web/server/tests/test_keys.py`, `web/server/tests/test_keys_edges.py`.

Counts: killed 20 (18 by the proof, 2 killed (local), below), standing 0, queued 5, bug 0, still left 0.

Tests: `test_a_keyring_made_before_opens_to_the_same_data_key_and_keys` (a known keyring, pinned
as text, unwraps under its master key to its data key, which derives pinned database, receipts
and secrets keys: S15.3, S14.6, a copy opens with the keys of its day in every later version;
kills `hkdf`, `_aad` and every `derive` label), `test_a_master_key_id_is_the_first_16_hex_digits_of_its_labelled_hash`
(S15.3.5), `test_a_keyring_the_start_cant_use_is_refused_in_these_words` (the missing-keyring and
not-a-keyring refusals pinned whole, and a `nonce` or `wrapped` with a character outside base64
refused, never read by skipping it), and `test_a_break_glass_takes_no_code_before_it_issues_one_by_either_of_its_guards`
(S15.5.2: the no-code guard alone, with the monotonic clock below its zero, and the initial expiry
alone, with a hash set by hand and no issue, at the clock's 0.0 and 1000.0; notes 22 style).
`test_a_keyring_changed_on_disk_does_not_unwrap` now pins its refusal whole (a host command shows
it, S15.7.2): `match=` found the words inside the `XX…XX` change. Stubbed: `time.monotonic` only
(the clock). No other stubs.

Queued (the writer, `Keyring.to_json`, always writes `previous` and `dataKeyId`, since the first
keyring format (#7); no installs, so no keyring without them exists):
- `moolakata.keys.master.xǁKeyringǁfrom_json__mutmut_55`: remove: `previous`'s default `[]` is read only for a keyring no version writes (None there fails to iterate).
- `moolakata.keys.master.xǁKeyringǁfrom_json__mutmut_57`: remove: the same default, left out.
- `moolakata.keys.master.xǁKeyringǁfrom_json__mutmut_61`: remove: `dataKeyId`'s default `""` is read only for a keyring no version writes (None there is as unknown as "": every caller tests truth or equality with a real id).
- `moolakata.keys.master.xǁKeyringǁfrom_json__mutmut_63`: remove: the same default, left out.
- `moolakata.keys.master.xǁKeyringǁfrom_json__mutmut_67`: remove: the same default, "XXXX".

Proof: `EpiphanySoft/MoolaKata:47466104503`, failure by a memory stop (job `mutate keys.n-2`,
"stopping: 12.0 GB past the 12 GB limit"): killed 18, not run 7 (the 5 queued above, and the two
below). Every test that opens a store reads the keyring, so `read_keyring`'s changes reach them all
(notes 23, 28).

Proof pending: memory (killed (local): the scratch-copy trial showed each killed by
`test_a_keyring_the_start_cant_use_is_refused_in_these_words`):
- `moolakata.keys.master.x_read_keyring__mutmut_3`
- `moolakata.keys.master.x_read_keyring__mutmut_4`

No next batch on this lane, so no changes left unrun carry over.
Every change was tried first on a scratch copy (notes 1), with the same outcome.

Doubts for the coordinator:
1. The five `from_json` defaults: with them gone, a keyring missing either field is refused at
   the start like one missing `masterKeyId` ("cannot be read: 'previous'"), R3.11's spirit for a
   file the server reads. If the owner keeps them instead, a direct test (notes 3) would pin
   "a keyring without them reads as never rotated, its data key unnamed".
2. `BreakGlass.__init___4` (`_until = 1.0`) is told apart only at a clock reading in [0, 1)
   (the test's 0.0), and `_2` only below 0.0: Python leaves a monotonic clock's zero undefined,
   so both are stated as rules, but on Linux the clock never reads there. If that reads as too
   contrived, `_2` and `_4` move to `equivalent:` (the other guard refuses at every real reading)
   and the test keeps only the hand-set hash at 1000.0 (`_3`).
3. The known keyring and the derived keys are pinned as hex: no requirement names the database,
   receipts or secrets labels or the keyring's associated data, but changing any of them makes
   every existing copy unopenable, which S15.3 and S14.6 forbid.
