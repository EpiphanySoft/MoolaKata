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

## Batch 31

Files: `web/server/tests/test_statements.py`.

Counts (29): killed 14, standing 0, queued 15, bug 0, still left 0.

Queued:

- `moolakata.importers.statements.x__date_of__mutmut_7`: remove: `.rstrip(".")` on `LEAD_DATE`'s month group, which stops before its `\.?`, so it never strips (and on lowered text `rstrip("XX.XX")` strips the same dots); no input through a caller can differ.
- `moolakata.importers.statements.x__date_of__mutmut_32`: shape: a three-digit year (`09/04/100`) is read as the year 100 (2100 by the change); `LEAD_DATE` takes `\d{2,4}`, where only two or four digits are a statement's year.
- `moolakata.importers.statements.x__date_of__mutmut_33`: shape: same three-digit year (`< 101`).
- `moolakata.importers.statements.x__dates_in__mutmut_10`: equivalent: groups 1 and 2 are the same alternative's, both set or both unset, so `m.group(2)` tests the same as `m.group(1)`.
- `moolakata.importers.statements.x__dates_in__mutmut_26`: shape: a three-digit year in `DATE_IN_TEXT` (`\d{2,4}`), as for `_date_of`'s 32.
- `moolakata.importers.statements.x__dates_in__mutmut_27`: shape: same (`< 101`).
- `moolakata.importers.statements.x__dates_in__mutmut_36`: remove: `.rstrip(".")` on `DATE_IN_TEXT`'s month group, which stops before its `\.?`; never strips.
- `moolakata.importers.statements.x__dates_in__mutmut_37`: remove: same `rstrip` (`lstrip`).
- `moolakata.importers.statements.x__dates_in__mutmut_41`: remove: same `rstrip` (`"XX.XX"`).
- `moolakata.importers.statements.x__period__mutmut_21`: remove: `.rstrip(".")` on the range pattern's first month group, which stops before its `\.?`; never strips.
- `moolakata.importers.statements.x__period__mutmut_22`: remove: same (`lstrip`).
- `moolakata.importers.statements.x__period__mutmut_26`: remove: same (`"XX.XX"`).
- `moolakata.importers.statements.x__period__mutmut_29`: remove: same `rstrip` on the second month group (or the first's).
- `moolakata.importers.statements.x__period__mutmut_30`: remove: same (`lstrip`).
- `moolakata.importers.statements.x__period__mutmut_37`: remove: same (`"XX.XX"`).

Also queued, for killed ones (note 3): `remove:` the same `.rstrip(".")` in `_date_of` (`x__date_of__mutmut_4`, `_5`): killed by a direct test that hands the helper a dotted `Sep.`, which no caller can (both callers, here and `brokerage.py`, pass `LEAD_DATE`'s groups).

Tried locally first against a scratch copy (note 1): the same 14 killed, 15 survived.

Proof: `EpiphanySoft/MoolaKata:46914075545`, killed 14, survived 15 (the fifteen queued above).

Doubts:

1. `_date_of`'s 4 and 5 are killed only by the direct dotted-`Sep.` assertion (last line of `test_a_lines_date_takes_its_year_from_the_period_the_text_or_today`). If the owner removes the `rstrip(".")` calls, that line goes with them; the parse-level lines in the same test (`Jan. 1 - Jan. 31, 2026`, `Jan. 2`) keep the dotted-month rule pinned through the patterns.
2. `_year_for`'s grace month (a line one month past the period's end keeps the period's year; two months past is the year before) is pinned as the code has it. A November line on a September statement being taken as last November is the rule as written, not something I'd call a bug, but it's the owner's if doubted.

## Batch 32

Files: `web/server/tests/test_statements.py`.

Counts (40): killed 34, standing 0, queued 6, bug 0, still left 0.

Queued:

- `moolakata.importers.statements.x_parse__mutmut_43`: equivalent: `section_sign = None` before any heading; it is only tested for truth (`elif section_sign:`) until a heading sets it, so no output can differ.
- `moolakata.importers.statements.x_parse__mutmut_46`: equivalent: `skipping = None` before any heading; it is only tested for truth.
- `moolakata.importers.statements.x_parse__mutmut_73`: equivalent: a skipped section's sign (0 to 1) is never read: its lines are passed while `skipping`, and every heading that ends the skipping sets its own sign.
- `moolakata.importers.statements.x_parse__mutmut_130`: equivalent: `confidence = 70` is only compared with 97 and then always replaced (92, 88 or 60), so 71 gives the same rows.
- `moolakata.importers.statements.x_parse__mutmut_172`: equivalent: `abs(amount) / section_sign`; a section's sign is only 1 or -1 (`learn` writes no other, a skipped section never reaches the line), and dividing a Decimal by ±1 gives the same value and places as multiplying.
- `moolakata.importers.statements.x__institution__mutmut_9`: equivalent: the pattern upper-cased under `re.I` matches the same lines.

Also queued, for killed ones (note 3):

- `remove:` `Statement.card` (`x_parse__mutmut_22`, `_24`): killed by asserting `st.card`, but nothing reads the field; the `card` argument does the turning.
- `shape:` `name()` with one end of its period (`x_name__mutmut_7`): killed by a direct test (`test_a_statements_name_has_its_period_only_with_both_ends`); its callers pass both ends or neither (`period_and_institution`, or a saved statement's required period).

Tried locally first against a scratch copy (note 1): the same 34 killed, 6 survived.

Proof: `EpiphanySoft/MoolaKata:46920728081`, killed 34, survived 6 (the six queued above).

Doubts:

1. `x_parse__mutmut_104` (`if first or True`) is killed by `test_a_line_whose_only_amount_runs_into_its_date_is_still_read`: the only way the line's amount isn't found after its date is an amount whose digits start inside a hyphenated date (`09-03.50` reads as Sep 3, 3.50, description `.50`). The test pins only that such a line is read and how; whether reading the date's own digits as the amount is right (or a bug, or a `shape:` to make impossible) is the owner's call.
2. Out of this batch, seen while writing the card test: `AMOUNT` is case-sensitive for its `CR`/`DR` suffix, so `10.00 dr` or `2.00 cr` on a line is read as an unsigned amount (signed by its section or words), though `parse_amount` and `_explicit` take either case. No test pins it either way; for the coordinator to raise if it matters.
3. Rows' `section` before any heading is pinned as `None` and `owedSide` as `False` (not `None`): `learn` treats `""` and `None` alike (`if r.section:`), so the section's value matters only as the record's field.
