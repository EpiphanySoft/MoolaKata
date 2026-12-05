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
