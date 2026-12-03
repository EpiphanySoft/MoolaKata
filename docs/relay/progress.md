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

## Batch 33

Files: `web/server/tests/test_statements.py`, `web/server/tests/test_import_routes.py`.

Counts (21): killed 13, standing 0, queued 7, bug 1, still left 0.

Queued:

- `moolakata.ui.imports.x_accepted__mutmut_13`: equivalent: a response header's name goes out in lower case whatever its case (Starlette's `init_headers` lowers every key), so `location` sends the same header; no output can differ.
- `moolakata.ui.imports.x_accepted__mutmut_14`: equivalent: same (`LOCATION`).
- `moolakata.ui.imports.x__hold__mutmut_3`: equivalent: unread text: an upload's key is opaque; every route finds it whole in `_held`, nothing reads its `Upl_` prefix, and it is no table's id (schema.md §3).
- `moolakata.ui.imports.x__hold__mutmut_4`: equivalent: unread text: same prefix (`upl_`).
- `moolakata.ui.imports.x__hold__mutmut_5`: equivalent: unread text: same prefix (`UPL_`).
- `moolakata.ui.imports.x__hold__mutmut_6`: equivalent: unread text: the length of the key's random part (`token_urlsafe(None)` takes 32 bytes); nothing reads it, and a longer key is no easier to guess.
- `moolakata.ui.imports.x__hold__mutmut_7`: equivalent: unread text: same (19 bytes).

Bug:

- `moolakata.importers.statements.x_learn__mutmut_36`: bug ([#718](https://github.com/MojoKata/MoolaKata/issues/718)): a kept line of 0.00 teaches its section money out (-1), turning a section learned or kept as money in (a deposits section with a 0.00 adjustment after its payroll is learned as money out); a line of nothing has no sign and teaches none. Test `test_a_kept_line_of_nothing_teaches_its_section_no_sign`, xfail(strict); it fails under the change too (`>= 0` makes the zero line +1, turning a fees section), so the change survives.

Walk rule: `_hold`'s sweep keeps an upload at its exact expiry (`until < now`), as do `_held_for` and `apply_mapping`; the walk's rule is that every expiry counts from its instant on (`<=`), uploads too. `test_an_upload_is_swept_from_the_instant_it_expires` states it, xfail(strict, "walk: an expiry counts from its instant on"); the fix (the sweep and both lookups together) is the area PR's. `x__hold__mutmut_9` (`<=` in the sweep) makes that test pass, so the strict xfail catches it: counted killed. Once the area PR makes the sweep `<=`, the test passes and its mark goes.

Tried locally first against a scratch copy (note 1): the same 13 killed, 8 survived.

Proof: `MojoKata/MoolaKata:46933911612` (notes item 10), killed 13, survived 8 (the seven queued and the bug). The first proof, `EpiphanySoft/MoolaKata:46925840833`, failed in three stats jobs' setup (a runner's network reset); its rerun sat queued and was left.

### Batch 32 follow-up

Doubt 2 of batch 32 is a bug ([#717](https://github.com/MojoKata/MoolaKata/issues/717)): `AMOUNT` matches `CR`/`DR` only in capitals, while `parse_amount` and `_explicit` take either case on purpose (they upper-case the text), and S1.3.3.1 puts a line's own sign before its section's. So `10.00 dr` under a Deposits heading reads as +10.00 (section, 88) instead of -10.00 (its own sign, 92), and `2.00 cr` under Withdrawals as -2.00. Test `test_a_lines_cr_or_dr_signs_it_in_either_case` (`test_statements.py`), xfail(strict).

Doubts:

1. Reading CR/DR in either case (#717) also reads `10.00 Dr. Smith` as a debit; rare, since a line's amounts end it, but the fix may want the suffix at a line's end or before another amount only.
2. The cap of fifty lines to ignore (`ignoring`) is not in S1.3.3.4; `test_at_most_the_fifty_newest_lines_to_ignore_are_kept` pins it as the code has it.
3. The `_hold` tests call the helper directly with plain ids and a monkeypatched `IN_FLIGHT` (10 bytes) and `_held` (an empty dict), through `clock._fixed`; no route or world, as the rule is the helper's own.

## Batch 34

Files: `web/server/tests/test_import_routes.py`.

Counts (60): killed 53, standing 1, queued 6, bug 0, still left 0.

Standing:

- `moolakata.ui.imports.x__run__mutmut_30`: standing: filter: `ImportMapping.deleted == false()` in the saved mapping's lookup; the `ImportMapping` view (`_learned`) keeps only rows `NOT effectiveDeleted`, and the lookup runs in the person's session. `test_a_csv_is_read_with_the_mapping_saved_for_its_institution` states the rule (a deleted mapping asks again) and passes under the change.

Queued:

- `moolakata.ui.imports.x__run__mutmut_195`: equivalent: unread text: the job's id in the log line of an unexpected failure (`None`).
- `moolakata.ui.imports.x__run__mutmut_197`: equivalent: unread text: same id left out (the line logs `import %s failed` unformatted).
- `moolakata.ui.imports.x__run__mutmut_198`: equivalent: unread text: the logger's name (`None`, the root logger); `main.py`'s `basicConfig` writes every logger's records alike, and the record keeps its message and traceback.
- `moolakata.ui.imports.x__run__mutmut_199`: equivalent: unread text: same logger name (`XX…XX`).
- `moolakata.ui.imports.x__run__mutmut_200`: equivalent: unread text: same logger name (upper case).
- `moolakata.ui.imports.x__run__mutmut_201`: equivalent: unread text: the log line's words (`XXimport %s failedXX`).

Tried locally first against a scratch copy (note 1): the same 53 killed, 7 survived.

Stubbed at a boundary (note 6): the `run` fixture wraps `parsing._call` (the reader's worker process) to record what it is asked and the job's state and progress at that moment, then calls the real worker; `server.events.publish` is replaced by a recorder, as `test_categories.py` and `test_watchlist_quotes.py` do. The tests call `imports._run` directly in the test's thread with a job from `server.jobs.create`, as the pool would.

Proof: `MojoKata/MoolaKata:46946969712` (notes item 10), killed 53, survived 7 (the standing one and the six queued). The mutate job took about 30 minutes for its 60 changes: each test builds a server and runs the real worker.

Doubts:

1. The write check in `_run` (`x__run__mutmut_90`, `_94`) is killed by a run whose person only reads the account; through the routes that happens only if the share is cut to Read between the upload (or the mapping's check, which doesn't check write again) and the run. The test calls `_run` directly for it; I read it as a rule (write access as the import runs), not a guard restating the upload's.
2. `_run`'s result has `leftOut` as a list (the rows left out), while `ImportRow.leftOut` is a count; the test pins the list as the code has it (`[]` for the bank's file).
3. The OFX of no rows and no dates (`_ofx(rows=False)`) is `bank.ofx` with its `STMTTRN` lines and `BANKTRANLIST` stripped; it imports as done with nothing added and no dates covered, which is what kills `x__run__mutmut_151` and `_156`.

## Batch 35

Files: `web/server/tests/test_import_routes.py`.

Counts (39): killed 25, standing 3, queued 11, bug 0, still left 0.

Standing:

- `moolakata.ui.imports.x__save_mapping__mutmut_11`: standing: filter: `ImportMapping.deleted == false()` in the lookup of the owner's mapping to replace; the `ImportMapping` view (`_learned`) keeps only rows `NOT effectiveDeleted`, and `_run` saves in the importer's session.
- `moolakata.ui.imports.x__layout__mutmut_7`: standing: filter: `StatementLayout.deleted == false()`; the `StatementLayout` view (`_learned`) keeps only live rows, and every caller of `_layout` runs in the person's session.
- `moolakata.ui.imports.x__present__mutmut_7`: standing: filter: `Transaction.deleted == false()`; Transaction's generated child view reads only live rows (access_views: "Only live records have rows"), and every caller of `_present` runs in the person's session.

Queued:

- `moolakata.ui.imports.x__save_mapping__mutmut_18`: equivalent: the saved mapping's text with its keys in the client's order (`sort_keys=None`); its only readers (`_run`, `connector/files.py`) `json.loads` it, so no output can differ.
- `moolakata.ui.imports.x__save_mapping__mutmut_20`: equivalent: same (no `sort_keys`).
- `moolakata.ui.imports.x__save_mapping__mutmut_21`: equivalent: same (`sort_keys=False`).
- `moolakata.ui.imports.x__parse__mutmut_8`: equivalent: the first parse is read only for its institution, which `card` doesn't touch.
- `moolakata.ui.imports.x__parse__mutmut_9`: equivalent: the first parse's institution is read only where the account names none (`_institution_key`, the second parse), and then `account.institution` is None anyway; `parse` reads it from the lines either way.
- `moolakata.ui.imports.x__parse__mutmut_10`: equivalent: the first parse is read only for its institution, which the period doesn't touch.
- `moolakata.ui.imports.x__parse__mutmut_16`: equivalent: same (period left out).
- `moolakata.ui.imports.x__parse__mutmut_44`: equivalent: `account.institution and first.institution` gives the account's when it names one (the first parse was given it) and None when it doesn't, where `parse` reads the same institution from the lines itself (`if st.institution is None`). Also `remove:` the `or first.institution`, which restates that fallback.
- `moolakata.ui.imports.x__figures__mutmut_33`: equivalent: `zip(..., strict=None)`; `_marked` returns one flag per row, so the lengths always match.
- `moolakata.ui.imports.x__figures__mutmut_36`: equivalent: same (no `strict`).
- `moolakata.ui.imports.x__figures__mutmut_41`: equivalent: same (`strict=False`).

Also queued, for killed ones (note 3): `remove:` the first `statements.parse` in `_parse` takes `card`, `account.institution` and `period` though only its `institution` is read (8, 9, 10, 16 above); passing `lines` alone would do (or `_institution(lines)` directly).

Tried locally first against a scratch copy (note 1): the same 25 killed, 14 survived.

Stubbed at a boundary (note 6): the `statement` fixture subclasses `reading.Worker` (the reader's worker process) to record what `read` is asked (time limit, pages, user), then calls the real worker. The tests call `imports._run_statement` directly in the test's thread with a job from `server.jobs.create`, as the pool would, so a crash fails the test rather than leaving the job running. The layouts test adds `StatementLayout` rows in an unscoped transaction, each holding what `statements.learn` makes of one line to ignore, rather than saving two more statements through the routes.

Proof: `MojoKata/MoolaKata:46960103585` (notes item 10), killed 25, survived 14 (the three standing and the eleven queued).

Doubts:

1. `_figures`' `periodStart`/`periodEnd` can be None only for a part with no lines of a statement whose whole names no period (a single statement with no lines fails as `statement-empty` before it, and one with lines takes their dates). `test_a_part_of_no_lines_in_a_statement_naming_no_period_has_none` reaches it that way.
2. A statement naming no period is dated by its lines, which take today's year (`_year_for` with no period end): an August line read in January would be dated in the coming August. Pinned as the code has it (with today in October); the owner's if doubted.
3. The card statement's line confidences come out as 60, 92 (the payment, written with its own minus) and 60; pinned as the parser gives them, as part of the whole result.

## Batch 36

Files: `web/server/tests/test_import_routes.py`, `web/server/tests/test_statements.py`.

Counts (35): killed 35, standing 0, queued 0, bug 0, still left 0.

Twelve of them (`x__run_statement__mutmut_161`, `_165`, `_173` to `_175`, `_178` to `_182`) were already killed by batch 35's whole-result assertion in `test_a_card_statement_with_no_period_is_read_dated_by_today_and_on_the_cards_side`; the batch was taken from the round's starting records, before it.

New or extended tests: the `statement` fixture records the job's state and progress as the worker is asked (`running`, 0.1); a `_held_as` helper reads an upload held for its check (account, person, file name, lines, method), asserted for a checked statement, a statement of several accounts, an empty one and a brokerage one; `test_a_statement_with_no_lines_is_held_to_be_kept_naming_its_period_or_none` pins the whole `statement-empty` error with no period; `test_a_brokerage_statement_is_held_under_its_name_for_its_check`; `test_a_statement_read_by_one_who_only_reads_the_account_holds_nothing` (write access as the statement is read).

Tried locally first against a scratch copy (note 1): the same 35 killed.

Stubbed at a boundary (note 6): as in batch 35, the `statement` fixture subclasses `reading.Worker` to record what it is asked, and now the job's state and progress then; the real worker reads.

Proof: `MojoKata/MoolaKata:46973251003` (notes item 10), killed 35, survived 0.

Bug found while settling (not a survivor's; for the coordinator to file):

- `_run_statement` doesn't catch a refusal (or any error) after reading: `access.account(..., "write")` raises `Problem` (403 `share-read-only`) out of the pool thread, so the job is left `running` at 0.1 for good and the live stream never hears its end (S13.8.7), where `_run` fails its job in the refusal's words. Test `test_a_statement_read_refused_write_access_ends_its_job_in_the_refusals_words` (`test_import_routes.py`), xfail(strict, "mutation bug: a statement read refused write access leaves its job running"); it states only the state and the message, not the error's code, which is the fix's to choose. The passing test that kills 28 and 32 (`..._holds_nothing`) holds under the fix too.

### Batch 35 follow-up

Doubt 2 of batch 35 is a bug: a statement naming no period dates its month-and-day lines in today's year (`fallback_year = (st.periodEnd or today).year`, and `_year_for` returns it whole with no period end), so an August line read on Jan 13, 2027 is dated Aug 15, 2027, seven months in the future. A statement holds what has happened, and the importer's own rule when the period is known anchors a line's year to the period's end with one month's grace (a month past the next one is the year before); with no period, today is that anchor. S9.8.2.5.2 reads a receipt's date the same way, never in the future. Test `test_a_line_of_a_statement_naming_no_period_is_never_dated_in_the_future` (`test_statements.py`), xfail(strict, "mutation bug: a statement naming no period dates a line in today's year, in the future"): read on Jan 13, 2027, `08/15` and `Dec 20` are 2026's and `01/05` 2027's, and the period runs Aug 15, 2026 to Jan 5, 2027. It leaves out a line in the grace month (a February line read in January), which the rule as written would put a few weeks ahead.

Doubts:

1. `..._holds_nothing` wraps the run in `contextlib.suppress(Problem)`, since today the refusal escapes `_run_statement`; once the bug above is fixed the suppress does nothing and the test still holds.
2. A brokerage statement's held lines are the reader's (runs of spaces made one), so its test compares with `SCHWAB`'s lines with their spaces run together rather than as written.

## Batch 37

Files: `web/server/tests/test_import_routes.py`.

Counts (37): killed 37, standing 0, queued 0, bug 0, still left 0.

New test: `test_a_statement_of_several_accounts_offers_each_part_to_the_accounts_it_could_fill`, the whole result of `_hold_parts` for `COMBINED` uploaded to an account naming no institution: the 4821 part goes to the UMB checking ending in 4821 (its one candidate), its payroll line marked as already there; the 9030 part, matching no account, is offered every account that keeps statements and may be written, by name, never a cash account ending in 9030 (kills `_8`); it takes the whole's institution, as neither it nor the uploading account names one (`_32`); the job is done at 1.0; the whole is held under the uploading account and its person, by name, as read, with each part's parse, the first as its statement (`_88`), and no decisions yet. Batch 36's `test_a_part_of_no_lines_in_a_statement_naming_no_period_has_none` also asserts the held fields, file name and method.

Tried locally first against a scratch copy (note 1): the same 37 killed.

Stubbed at a boundary (note 6): as in batches 35 and 36, the `statement` fixture's `reading.Worker` subclass only records what it is asked; the real worker reads.

Proof: `MojoKata/MoolaKata:46985880780` (notes item 10), killed 37, survived 0.

Doubts:

1. A part's institution is the first line in its own top eight naming a bank (`statements._institution`), so `COMBINED`'s 4821 part, read into an account naming no institution, is named `UMB Bank, n.a. Page 2 of 3` (its page header), not the whole's `UMB Bank, n.a.`; `_hold_parts` takes the whole's only when the part names none. Its layout would then be learned under that page-header key (S1.3.3.4) and not found again for the next statement. The test steers around it (the 4821 part goes to an account naming UMB Bank); whether a part should take the whole's institution first, or the page header be read as no institution, is the owner's (not a survivor's, so not queued as a bug).

## Batch 38

Files: `web/server/tests/test_brokerage.py`, `web/server/tests/test_import_routes.py`.

Counts (31): killed 20, standing 1, queued 10, bug 0, still left 0.

New tests (`test_brokerage.py`): `test_an_account_is_kept_by_snapshots_until_a_trade_of_its_own_names_an_instrument` (S1.3.3.8.1, R3.2: a dividend of a fund, a file's buy naming no security and a deleted buy leave an account kept by snapshots; a live buy naming an instrument ends it, and only for its own account), and `test_a_position_is_matched_by_its_cusip_then_its_symbol_then_its_name_never_a_coin` (S1.3.3.8.2: the CUSIP first, then the symbol in any case, then a fund's name; never a coin sharing a ticker or name, never a deleted instrument, and a blank label matches no instrument named by nothing). Both call the function directly in Jane's scoped session.

Standing:

- `moolakata.ui.imports.x_snapshot_kept__mutmut_8`: standing: filter: `Transaction.deleted == false()`; Transaction's child view reads only live rows, and both callers (`_run_brokerage`, `save_brokerage`) run in the person's session. The deleted buy in the test states the rule and passes under the change.

Queued:

- `moolakata.ui.imports.x_snapshot_kept__mutmut_15`: remove: the `typed` query: `Lot.transactionId` is NOT NULL (a lot is made by a transaction, S2.2; the `Lot` table), so `Lot.transactionId IS NULL` matches no row and `typed` is always None (here set to None).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_23`: remove: same query (`select(None)`, still None).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_17`: remove: same query (account condition `None`; no row has no transaction).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_20`: remove: same query (account condition dropped).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_24`: remove: same query (another account's lots; none has no transaction).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_18`: remove: same query (deleted condition `None`).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_21`: remove: same query (deleted condition dropped).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_25`: remove: same query (deleted rows only).
- `moolakata.ui.imports.x_snapshot_kept__mutmut_19`: equivalent: with `transactionId IS NULL` gone, `typed` is any live lot of the account; every lot is made by (and deleted with) a live buy, reinvestment, reward or transfer in naming its instrument (`apply_import`, the transaction save, options' stock leg, giving's transfer in, bitcoin's confirmed transfer), so `traded` is set whenever `typed` is.
- `moolakata.ui.imports.x_snapshot_kept__mutmut_22`: equivalent: same (condition dropped).

Also, for the docstring: "no lot typed on its own" names a lot the schema no longer has (a lot standing in for missing history is the replay's, never a row); the `remove:` above takes the clause with the query.

Tried locally first against a scratch copy (note 1): the same 20 killed, 11 survived.

Stubbed at a boundary (note 6): none. The buy of no instrument is a file's, through `repo.apply_import` (a CSV row of kind `buy` with no security), since the transaction save refuses a trade without its instrument (`trade-incomplete`); the instruments are made with `repo.instrument` in an unscoped transaction, as the code makes them.

Proof: `MojoKata/MoolaKata:46996014113` (notes item 10), killed 20, survived 11 (the standing one and the ten queued).

### Batch 37 follow-up

Doubt 1 of batch 37 is a bug: a part of a statement of several accounts read into an account naming no institution takes the first bank-like line in its own top eight (`statements._institution`), so `COMBINED`'s checking part is named `UMB Bank, n.a. Page 2 of 3`, a page header. S1.3.3.4 learns a layout per institution so the next statement from it is read with it; `_institution_key` keys it by that page header, which the next statement (another page count, or the header past the top eight) doesn't repeat, so what the person taught is not found again. The kept statement is named by it too (`_keep_file` takes the first saved part's institution: *UMB Bank, n.a. Page 2 of 3 statement, Sep 1 – Sep 30, 2026*, S1.3.3.6). Test `test_a_part_of_a_statement_of_several_accounts_is_named_by_the_statements_institution` (`test_import_routes.py`), xfail(strict, "mutation bug: a statement part is named by a page header near its top"): `COMBINED` uploaded to a checking account ending in 4821 naming no institution gives both parts `UMB Bank, n.a.`, the whole's. It states only the institution, which either fix gives (a part taking the whole's institution first, or a page header read as none).

Doubts:

1. `_find_instrument`'s change dropping `Instrument.deleted == false()` (`_4`) was killed: the Instrument view (household-seen) shows deleted rows in a person's session, so the filter is the code's own, not the view's.
2. A statement's position of no label, saved for an account kept by snapshots, makes an instrument named `""` (`save_brokerage` passes `p.label` to `repo.instrument`, which keeps it as given). The test makes one to kill `x__find_instrument__mutmut_19` (a blank label would match it by name); whether a blank name should be kept as none is the owner's (`shape:`), not queued as one of this batch's.

## Batch 39

Files: `web/server/tests/test_import_routes.py`.

Counts (97): killed 87, standing 0, queued 9, bug 1, still left 0.

New tests (all through the `statement` fixture, `_run_statement` in the test's thread, the real worker reading): `test_a_brokerage_photo_is_held_to_be_kept_naming_its_period_or_none` (the whole `brokerage-photo` error of a plan statement naming no period, and what is held: kills 4 to 54); `test_a_brokerage_statement_is_read_for_its_check_against_what_the_account_holds` (SCHWAB's whole result: summary, totals, every position's figures, held, basis, difference and hint, every activity field, with the owner's layout for Schwab ignoring the deposit, a buy after the period's end that must not count, and a sweep fund known as an instrument that the cash line must not match; then what is held); `test_a_difference_is_pointed_at_only_by_a_trade_line_of_its_quantity` (a `Sell` line's hint names a sale of the negative difference; a stock split's quantity and a buy of no quantity point at nothing); `test_a_brokerage_statement_naming_no_institution_or_period_takes_its_accounts_and_lines` (PLAIN: the account's institution, the activity's dates in today's year, a position matched by its CUSIP and one by a fund's name, the cash line by nothing); `test_a_plan_statement_naming_no_period_and_no_activity_has_none`. Helpers `_instruments`, `_bought`, `_ignoring`; the fixture takes `method=` to have the worker say it read the file by OCR.

Queued:

- `moolakata.ui.imports.x__run_brokerage__mutmut_122`: equivalent: a trade line's instrument looked for with label `None` for `""`; `_find_instrument` skips a falsy label either way.
- `moolakata.ui.imports.x__run_brokerage__mutmut_127`: equivalent: label `"XXXX"` for `""` matches a trade line of unknown symbol to an instrument named exactly `XXXX`, the change's own text; no real name tells it apart. (Not strictly equivalent; the coordinator may prefer `shape:` or a test with such an instrument.)
- `moolakata.ui.imports.x__run_brokerage__mutmut_137`: equivalent: `\b(SOLD|SELL)\b` with `re.I` matches what `\b(sold|sell)\b` with `re.I` does.
- `moolakata.ui.imports.x__run_brokerage__mutmut_278`: equivalent: `zip(..., strict=None)` over the positions; `rows` is built one per position and `holdingcheck.compare` returns one line per row, so the lengths always match.
- `moolakata.ui.imports.x__run_brokerage__mutmut_282`: equivalent: same (no `strict`).
- `moolakata.ui.imports.x__run_brokerage__mutmut_283`: equivalent: same (`strict=False`).
- `moolakata.ui.imports.x__run_brokerage__mutmut_311`: equivalent: `zip(..., strict=None)` over the activity; `_marked` returns one flag per line.
- `moolakata.ui.imports.x__run_brokerage__mutmut_314`: equivalent: same (no `strict`).
- `moolakata.ui.imports.x__run_brokerage__mutmut_319`: equivalent: same (`strict=False`).

Bug:

- `moolakata.ui.imports.x__run_brokerage__mutmut_64`: bug: a brokerage statement read into an account naming no institution looks its layout up under `""` (`(account.institution or "").strip()`), but `save_brokerage` keeps what the person asked to ignore under the statement's institution (`account.institution or b.institution`), so it is never found again; S1.3.3.8 says corrections are learned per institution as for banks, and the bank reader (`_parse`, `_institution_key`) takes the statement's institution. The mutant's `"XXXX"` is found no more than `""` is, so it survives until the fix. Test `test_a_brokerage_statement_into_an_account_naming_no_institution_is_read_with_its_layout` (`test_import_routes.py`), xfail(strict, "mutation bug: a brokerage account naming no institution never reads with what was learned"): SCHWAB saved with `remember=["Deposit MoneyLink"]` keeps a layout under *Charles Schwab & Co., Inc.* (passes today), and the same statement read again shows its deposit ignored (fails today).

Tried locally first against a scratch copy (note 1): the same 87 killed, 10 survived.

Stubbed at a boundary (note 6): the `statement` fixture's `reading.Worker` subclass, as in batches 35 to 38, now also reports the read's method as `ocr` when asked (the photo test); the real worker still reads. The owner's layout for Schwab is a `StatementLayout` row added in an unscoped transaction holding what `brokerage.learn` makes of the line to ignore, as batch 35's layouts test does; instruments are made with `repo.instrument` in an unscoped transaction, as batch 38's are; buys through the transaction save.

Proof: `MojoKata/MoolaKata:47008760302` (notes item 10), killed 87, survived 10 (the nine queued and the bug).

Doubts:

1. The cash line's `held` is the account's cash balance on the period's last day (`ledger.balance`), which counts the buys' amounts: the test funds the account with an opening deposit so the figure reads as cash (6,869.35), not a negative.
2. A brokerage statement's trade line of a corporate action (`Stock split MSFT ... 10.0000 0.00 0.00`) is read with its quantity and is kept out of the hints only by `a.kind != "trade"`; pinned as the rule (S1.3.3.8: corporate actions are not read, and a hint points at a trade line).

## Batch 40

Files: `web/server/tests/test_import_routes.py`.

Counts (33): killed 21, standing 0, queued 12, bug 0, still left 0.

`holdingcheck_row`'s price, market value and cost basis (`_7`, `_17`, `_8`, `_18`, `_9`, `_19`) were already killed by batch 39's whole-result test (`test_a_brokerage_statement_is_read_for_its_check_against_what_the_account_holds`), since the batch was taken before it: the review's positions read them from the row.

New or extended tests: `test_another_persons_upload_is_gone_to_you` asserts the whole refusal (404, `upload-gone`, its words) at the keep, statement and brokerage routes (kills `_held_for`'s 10, 14, 17 to 19); `test_a_statement_that_doesnt_add_up_is_refused_by_how_much_and_a_line_left_out_isnt_added` (the whole `statement-does-not-add-up` refusal, 3,079.42 short with the check left out; accepted, five added: kills `_checked`'s 18, 34, 35, 42, 43, 46 to 48); `test_a_statement_of_one_day_is_saved` (`_49`).

Walk rule: `test_an_upload_is_gone_to_its_routes_from_the_instant_it_expires` calls `_held_for` directly (plain ids, `_held` monkeypatched, `clock._fixed`, as batch 33's `_hold` tests): a moment short of its expiry the upload is its person's and gone to another, from the instant on gone. xfail(strict, "walk: an expiry counts from its instant on"); `x__held_for__mutmut_7` (`<=`) makes it pass, so the strict xfail catches it: counted killed. It goes with batch 33's sweep test once the area PR makes the sweep and both lookups `<=`.

Queued:

- `moolakata.ui.imports.x_holdingcheck_row__mutmut_1`: equivalent: unread placeholder: the row's `id` (`None` for `""`); the row is never saved, and `holdingcheck.compare` and the review read only its label, instrument, quantity, price, value, basis and cash. Also `remove:`/`shape:`: the row could be a type of just those fields rather than a `HoldingCheck` record with placeholder `id`, `accountId` and `asOf`.
- `moolakata.ui.imports.x_holdingcheck_row__mutmut_21`: equivalent: unread placeholder: same `id` (`"XXXX"`).
- `moolakata.ui.imports.x_holdingcheck_row__mutmut_2`: equivalent: unread placeholder: the row's `accountId` (`None`).
- `moolakata.ui.imports.x_holdingcheck_row__mutmut_22`: equivalent: unread placeholder: same `accountId` (`"XXXX"`).
- `moolakata.ui.imports.x_holdingcheck_row__mutmut_3`: equivalent: unread placeholder: the row's `asOf` (`None` for `date.min`); `compare` is given the day itself.
- `moolakata.ui.imports.x__checked__mutmut_4`: equivalent: `zip(..., strict=None)`; `present` is `_marked(body.rows, ...)` at every caller, one flag per row, so the lengths always match.
- `moolakata.ui.imports.x__checked__mutmut_7`: equivalent: same (no `strict`).
- `moolakata.ui.imports.x__checked__mutmut_8`: equivalent: same (`strict=False`).
- `moolakata.ui.imports.x__checked__mutmut_13`: equivalent: same, the `kept` line (`strict=None`).
- `moolakata.ui.imports.x__checked__mutmut_16`: equivalent: same (no `strict`).
- `moolakata.ui.imports.x__checked__mutmut_17`: equivalent: same (`strict=False`).
- `moolakata.ui.imports.x__checked__mutmut_26`: equivalent: `sum(...)` with no `Decimal(0)` start begins at int 0; a Decimal less an int 0 is the same Decimal, so the difference keeps its value and type whether no line or some are counted.

Tried locally first against a scratch copy (note 1): the same 21 killed, 12 survived.

Stubbed at a boundary (note 6): none; the `_held_for` test uses `SimpleNamespace(id=...)` for the caller, as the helper reads only its id.

Proof: `MojoKata/MoolaKata:47018693136` (notes item 10), killed 21, survived 12 (the twelve queued above).

Doubts:

1. `save_statement` and `save_brokerage` raise the same `upload-gone` words themselves for an upload of the other kind; the new GONE assertion reaches only `_held_for`'s (another person's upload), and `test_a_statements_save_and_keep_refuse_a_period_backwards_or_missing` and `test_a_brokerage_save_refuses_what_isnt_its_statement` pin those two's status and code, not their words.

## Batch 41

Files: `web/server/tests/test_import_routes.py`.

Counts (37): killed 35, standing 0, queued 2, bug 0, still left 0.

New tests: `test_a_statement_saved_adds_its_lines_by_sign_and_name_and_its_balances_and_is_done` (S1.3.3.3, S13.8.7: lines of 0.50, -10.00, 0.00 and 1.00 sent as the person checked them, saved as deposit, withdrawal, withdrawal, deposit, each `payeeRaw` its description stripped, a blank one none; the anchors 100.00 on Aug 31 and 91.50 on Sep 30; the answer's job `import`, `done`, progress 1.0, found again at `/jobs/{id}`; the stream told the job's end and `import` for the account, to its person only: kills `_apply`'s 19, 23 to 35 and all 19 of `_done`); `test_a_statement_is_kept_dated_by_its_periods_end_and_read_as_it_was` (the receipt's date is the period's end, its `readMethod` the read's `ocr`: `_keep_file`'s 19 and 30); `test_a_statement_of_no_file_name_is_imported_as_statement` (`_run_statement` called with `""` as the upload route passes it: `_apply`'s 49 to 51); `test_a_statement_saved_by_one_who_now_only_reads_the_account_writes_nothing` (a write share lowered to read after the read: 403 `share-read-only` in its words, and no file in the receipts store, which `_prepared` would write before the transaction's own check: `_owners`' 8 and 12).

Queued:

- `moolakata.ui.imports.x__apply__mutmut_7`: remove: `institution=st.institution` on the statement's `ParsedFile`; `apply_import` never reads a parsed file's institution (the layout is learned from `st` by `_learn`, the receipt named from the caller's institution by `_keep_file`), so `None` changes nothing.
- `moolakata.ui.imports.x__apply__mutmut_13`: remove: same line dropped.

Tried locally first against a scratch copy (note 1): the same 35 killed, 2 survived.

Stubbed at a boundary (note 6): the stream's `server.events.publish` is replaced to record what it is told (as the import run's test does); the OCR test uses the `statement` fixture's worker subclass, the real worker still reading.

Proof: `MojoKata/MoolaKata:47027245446` (notes item 10), killed 35, survived 2 (the two queued). Its mutate job ran 10:18 to about 10:47 PM, after an hour of queueing and setup.

Doubts:

1. A 0.00 line is saved as a `withdrawal` (pinned: `r.amount > 0`, as the CSV, OFX and brokerage readers decide; kills `_28`, `>= 0`). Note 11 makes a 0.00 line a $0 transaction; that its kind is withdrawal rather than deposit is pinned as every importer has it, not decided by the owner.
2. The read-only test kills `_owners`' check only by the file `_prepared` writes (left to the orphan sweep, S14.6); the refusal's answer is the same either way, as the transaction checks write access again.

## Batch 42

Files: `web/server/tests/test_import_routes.py`.

Counts (32): killed 25, standing 0, queued 7, bug 0, still left 0.

New tests: `test_a_statements_part_is_refused_as_it_is_decided_without_an_account_it_may_write` (S1.3.3.5, S9.6: a part with no account, the whole `account-missing` refusal; a part to an account the person only reads, the whole `share-read-only` refusal, and the part not taken as decided: `_21`, `_22`, `_29` to `_33`, `_38`, `_42`); `test_a_statements_parts_are_saved_with_the_last_counting_each_line_already_there_once` (`COMBINED`'s checking part with its payroll already in the account and unticked: it still counts towards the part's closing balance as the part is decided (`_50`, `_54`) and as all are saved (`_115`, `_119`), and is never added again; the last part's whole answer, each part's `accountId` and `leftOut`, the statement's `accountId` (`_141` to `_148`, `_197` to `_199`); the upload let go (`_175`); the stream told the jobs' ends and `import` for each account filled, by id (`_137`)); `test_a_statement_whose_upload_is_let_go_as_its_parts_are_saved_is_still_saved` (`_177`, below).

Queued:

- `moolakata.ui.imports.x__save_part__mutmut_92`: remove: `closed.label(s, "Import anyway")` in `_save_part`: a bank statement's save never asks the closed-year question, so the label is never shown. Its lines are added as rows naming no instrument (`_apply`), and `closed._moves_gains` says a bank transaction never moves gains; a line matching a row already there changes no amount (`_loose_key` matches by cents) and carries no FITID; the layout, anchors, receipt and transfer proposals are no gains input (`closed._INPUTS`).
- `moolakata.ui.imports.x__save_part__mutmut_95`: remove: same label (`XXImport anywayXX`).
- `moolakata.ui.imports.x__save_part__mutmut_96`: remove: same label (`import anyway`).
- `moolakata.ui.imports.x__save_part__mutmut_97`: remove: same label (`IMPORT ANYWAY`).
- `moolakata.ui.imports.x__save_part__mutmut_102`: remove: the write check as the parts are saved (`access.account(..., "write")`, here read) restates `_owners`' write check of the same accounts just before it in the same request, which refuses first (403 `share-read-only`); the line is needed only for the account it returns.
- `moolakata.ui.imports.x__save_part__mutmut_106`: remove: same check (`want` left out, read).
- `moolakata.ui.imports.x__save_part__mutmut_149`: equivalent: `r = ""` for `None` when every part is left out; the answer's `r.id if r else None` reads both as none.

`_177` (`_held.pop(upload_id)` with no default) differs only when the upload is let go while its parts are saved. The test lets it go through the real route (`DELETE /imports/{id}`) from a SQLAlchemy `before_flush` listener that fires once the import's `Import` row is written, standing for the person's Cancel in another tab; no module internal is stubbed (note 6). Without the default the save fails with a `KeyError` after its transaction committed.

Tried locally first against a scratch copy (note 1): the same 25 killed, 7 survived.

Stubbed at a boundary (note 6): the stream's `server.events.publish` is replaced to record what it is told, as in batch 41.
Proof: `EpiphanySoft/MoolaKata:47039225417`, killed 25, survived 7 (the seven queued above).

Doubts:

1. The four `closed.label` changes are queued `remove:` on the reading that a bank statement's save can never move a filed year's gains. If the owner keeps the label for a future where a statement line could match a trade, the line stays and these four would need a test that today can't be written.
2. `_177`'s test makes an HTTP request (the let-go) from inside the save's flush, through the same client. It's deterministic and passes whole-file under `-n 2`, but it is an unusual shape; say if you'd rather call the let-go's pop under `_held_lock` directly in the listener.
3. The line already there is sent unticked (`include: false`), so a change that forgets what's present is refused both as the part is decided and as all are saved. A ticked line already there would kill only the save's half (`_115`, `_119`, by adding it twice), so the unticked shape is the one that pins both.

## Batch 43

Files: `web/server/tests/test_import_routes.py`.

Counts (28): killed 27, standing 0, queued 1, bug 0, still left 0.

New test: `test_a_statement_to_keep_is_read_for_its_period_and_kept_as_it_was_read` (S1.3.3.6: `_run_keep` run as the pool runs it, with Settings' reading on, through the `statement` fixture, which now takes `keep=True`; the worker asked while the job is `running` at 0.1 (`_5` to `_9`); the job `done` at 1.0 (`_45`, `_49`) with its whole answer: `keep`, the upload, `fileName`, `read`, the period, the institution read and the account (`_50` to `_52`, `_56` to `_61`, `_72` to `_76`); once kept, the receipt is `read` by `ocr` holding the reader's lines (`_30`, `_31`, `_36` to `_38`) and the import is listed as `kept` under `s.pdf`, not `statement.pdf` (`_29`)).

Queued:

- `moolakata.ui.imports.x__run_keep__mutmut_11`: equivalent: `method = ""` for `None` when the statement isn't read; the held upload's `method` is read only by `reading.kept_unread`, and only when it has lines, which an unread one never has (`lines or None`), so its receipt is `off` either way. Also `remove:`: the `method = None` start could go with `lines`/`method` set together from the read.

Tried locally first against a scratch copy (note 1): the same 27 killed, 1 survived.

Stubbed at a boundary (note 6): the reader's worker is the `statement` fixture's watching subclass (the real worker still reads; it reports `ocr` as the method).

Proof: `EpiphanySoft/MoolaKata:47047519053`, killed 27, survived 1 (the one queued above).

Doubts:

1. The not-read path (Settings › Imports' reading off) has no test of its own here: its only survivor is `_11`, an equivalent; its answer (`read: false`, no period or institution) and a receipt kept `off` are untested by this batch.

## Batch 44

Files: `web/server/tests/test_import_routes.py`.

Counts (34): killed 21, standing 1, queued 12, bug 0, still left 0.

New tests: `test_a_statement_teaches_each_kept_lines_section_as_it_was_read_by_its_line_or_its_words` (S1.3.3.4: UMB's statement saved with the first payroll's words changed and found by its `line` 0 only, the second left out, the withdrawals sent with no line and found by date and words, the check sent with a line past what was read, and a line the person typed in; the layout learned is exactly the three sections' signs: `_learn`'s 4 to 7, 9 to 11, 15 to 18, 22 to 24, 29, 33); `test_a_layout_keeps_what_it_learned_and_forgets_a_line_to_ignore_as_asked` (September's statement remembering *Daily balance*, then October's keeping only its deposits, remembering *Online transfer* and forgetting *Daily balance*: the withdrawals' and checks' signs kept, `skip` only `online transfer`: `_48`, `_55`, `_56`); `test_an_imports_rows_left_out_are_its_own_until_let_go_and_one_on_the_start_day_fits` (S1.9.3: two loan imports each leaving rows out, each route listing only its own (`_left_out_rows`' `_16`), one let go no longer listed, and the start moved to the draw's own day making it fit (`_left_out_row`'s `_23`)).

Batch 43 follow-up: `test_a_statement_to_keep_with_reading_off_is_kept_unread_for_the_period_typed` (S1.3.3.6: `_run_keep` with reading off, through the `statement` fixture, which now takes `reads`: no worker asked, the job `done` at 1.0 answering `read: false` with no period or institution; kept with the period typed, its receipt `off`, no method, no text).

Standing:

- `moolakata.ui.imports.x__left_out_rows__mutmut_17`: standing: filter: `ImportLeftOut.deleted == false()`; `access.listing` joins the row's access view, which leaves out effectively deleted records (`NOT "effectiveDeleted"`). The new test lists an import after its row is let go: empty either way.

Queued:

- `moolakata.ui.imports.x__learn__mutmut_13`: equivalent: a kept line's `description = None`; `statements.learn` reads only a kept line's `section` and `amount`. Also `remove:`: the kept lines could carry only those two.
- `moolakata.ui.imports.x__learn__mutmut_14`: equivalent: same (always the person's words).
- `moolakata.ui.imports.x__learn__mutmut_26`: equivalent: same, the kept line's date (`None`).
- `moolakata.ui.imports.x__learn__mutmut_27`: equivalent: same, its description (`None`).
- `moolakata.ui.imports.x__learn__mutmut_61`: equivalent: the layout's text with its keys in learned order (`sort_keys=None`); every reader `json.loads` it, as batch 35's `_save_mapping` (`_18`, `_20`, `_21`). At most an unchanged layout is written again when its stored order differs (after `forget_ignored_line`, which sorts).
- `moolakata.ui.imports.x__learn__mutmut_63`: equivalent: same (no `sort_keys`).
- `moolakata.ui.imports.x__learn__mutmut_64`: equivalent: same (`sort_keys=False`).
- `moolakata.ui.imports.x__import_row__mutmut_24`: remove: `names.get(i.userId, "")`'s default (here `None`): `names` holds every `User`, deleted ones too, and an import's `userId` names a user, never removed (schema.md §4), so the default is never used.
- `moolakata.ui.imports.x__import_row__mutmut_26`: remove: same (no default).
- `moolakata.ui.imports.x__import_row__mutmut_27`: remove: same (`"XXXX"`).
- `moolakata.ui.imports.x__left_out_rows__mutmut_12`: equivalent: no `order_by`: ids sort by creation time (`ids.uuid7`, its counter keeping a millisecond's in order) and an import writes its rows in that order, so SQLite gives them in id order without one. Not a `remove:`: the order is the listing's guarantee, the plan's isn't.
- `moolakata.ui.imports.x__left_out_rows__mutmut_18`: equivalent: same (`order_by` left out).

Tried locally first against a scratch copy (note 1): the same 21 killed, 13 survived.

Stubbed at a boundary (note 6): none new; the reading-off test uses the `statement` fixture's watching worker subclass, which is never asked.

Proof: `EpiphanySoft/MoolaKata:47057149665`, killed 21, survived 13 (the standing one and the twelve queued above). Its mutate job ran 1:45 to about 2:35 AM.

Doubts:

1. The check sent with `line` past what was read is found by its date and words (pinned, kills `_6`'s `IndexError`). The dialog never sends such a line; if the owner would rather refuse it (R3.11), the test's that row changes to a refusal.
2. The reading-off test runs `_run_keep` with `reads=False` through the fixture; the route reading `readStatements` from Settings to pass it isn't what this test reaches.
3. The `sort_keys` changes are queued `equivalent:` as batch 35's were; the one visible difference would be the layout row written again unchanged after `forget_ignored_line` sorted it, which no route shows.

## Batch 45

Files: `web/server/tests/test_import_routes.py`.

Counts (41): killed 38, standing 0, queued 3, bug 0, still left 0.

New tests: `test_an_import_or_a_row_left_out_that_isnt_there_is_not_found` (S1.9.3, S13.8.11.4: `GET /imports/{id}x/left-out` answers 404 `not-found` "Not found" (`_kept_import`'s `_11`, `_12`, `_17` to `_21`); a row let go then left out again is refused 404 with the save's whole error at its record (`_left_out_record`'s `_9`, `_10`, `_15` to `_19`)); `test_a_row_left_out_is_never_made_or_changed_by_a_save_and_says_so` (S1.9.3: make and change of `ImpLO` refused with each refusal's code and words, the row unchanged: `_left_out_kept`'s and `_left_out_unchanged`'s `_2`, `_8` to `_10`); `test_leaving_out_two_loans_rows_in_one_save_ends_each_alert_and_tells_each_account` (S1.9.3, S12.11.2: the rows of two loans' imports let go in one save, each `deletedById` the saver (`_1`), both imports' alerts resolved "the rows were left out" (`_7`), the stream told `import` for each account, to the saver (`_22`, `_26` to `_37`)); `test_a_row_left_out_reads_in_its_current_form_for_whoever_reads_its_loan` (S1.9.3, S13.8.6: `_left_out_read` called directly with a read sharer's ctx answers the row as his listing shows it, not writable (`_14`); note 2/3, see doubt 1).

Queued:

- `moolakata.ui.imports.x__cleared__mutmut_5`: equivalent: unread text, the `scoping.as_server` reason.
- `moolakata.ui.imports.x__cleared__mutmut_6`: equivalent: unread text, same reason upper-cased.
- `moolakata.ui.imports.x__left_out_read__mutmut_10`: equivalent: `_kept_import(..., None)`; `access._want(None)` is `None`, exactly what `"read"` asks for.

Tried locally first against a scratch copy (note 1): the same 38 killed, 3 survived.

Stubbed at a boundary (note 6): the stream's `server.events.publish` records what it is told, as in batches 41 and 42.

Proof: `EpiphanySoft/MoolaKata:47070480261`, killed 38, survived 3 (the three queued above). Pushed to MojoKata/MoolaKata too.

Doubts:

1. `_14` (`_left_out_read` asking `"write"`) is killed only by the direct test: the save reaches `_left_out_read` only through the version check, after `_left_out_record` already checked write, so through the route a reader is refused 403 first. Also `remove:`: its `"read"` restates nothing a caller needs; it could take the account `_left_out_record` already found.
2. The two-loans test reads resolved alerts by their title's account name (`Cabin`, `Home`), since a resolved alert answers no `actPath`.
