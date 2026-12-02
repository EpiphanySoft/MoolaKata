# Relay progress: settling mutation survivors, lane 7

Lane 3's batches 30 to 45 (docs/relay/batch-N.txt, keeping lane 3's numbers), split off on Dec 2 to run alongside it: areas importers, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 30

Files: `web/server/tests/test_importers.py`, `web/server/tests/test_statements.py`.

Counts (40): killed 35, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.importers.parsed.x_from_json__mutmut_57`: equivalent: `_day(..., optional=None)` refuses a missing date exactly as `optional=False` (`v is None and None` is falsy), so no output can differ.
- `moolakata.importers.parsed.x_from_json__mutmut_66`: equivalent: `_text(..., optional=None)` refuses a missing kind exactly as `optional=False`; no output can differ.
- `moolakata.importers.parsed.x_from_json__mutmut_76`: equivalent: `_dec(..., optional=None)` refuses a missing amount exactly as `optional=False`; no output can differ.
- `moolakata.importers.statements.x_parse_amount__mutmut_34`: remove: `t.replace(",", "")` restates the `re.sub(r"[^\d.]", "", ...)` that already strips every comma; no output can differ.
- `moolakata.importers.statements.x_parse_amount__mutmut_35`: remove: same `replace` (commas into `XXXX`, which the `re.sub` strips too).

Proof: `EpiphanySoft/MoolaKata:46901942361`, killed 35, survived 5 (the five queued above).

Doubts:

1. The row limit's test (`test_a_parsed_file_of_rows_up_to_the_limit_is_taken_and_one_more_refused`) lowers `parsed.MAX_ROWS` to 2 with `monkeypatch`, so it needn't send 200,000 rows (0.3 s plain, several seconds through mutmut's trampolines). It's a module constant, not a stubbed internal, but say if you'd rather have the full-size list.
2. `parse_amount("-12.00 CR")` is 12.00: CR wins over a minus or brackets written with it. The test pins that as the rule. I don't read it as a bug, but it's the owner's to confirm if it's ever doubted.
