# Relay progress: settling mutation survivors, lane 6

Lane 2's batches 31 to 48 (docs/relay/batch-N.txt, keeping lane 2's numbers), split off on Dec 2 to run alongside it: areas prices, people, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). One agent at a time; the coordinator checks each batch before the next starts. Proofs on donclaudio777/MoolaKata.

## Batch 31

17 survivors, `moolakata/prices/quotes.py` `reference` (SPY's word on whether the market is shut, S4.4.1).

Files: `web/server/tests/test_watchlist_quotes.py`: a test source `hosted-test` (subclass of the module's `quoting-test`, with `hosts` and `limits` as CBOE has) that records each Ref it is asked and whether it was built with a client; the `market` fixture clears that record; new test `test_spy_is_asked_as_a_fund_of_a_source_built_with_the_servers_client_and_the_runs_limits` (SPY watched or not: asked with `Ref(<watched SPY's id or "">, "SPY", "etf")`, the source built with a client, the call counted against the run's `TaskContext` limits, the day's word True). The local `import threading` in `test_the_task_stops_when_the_server_does` moved to the module's imports. No stubs of the module's internals; the source is the test's own, as the file's others are.

Counts: killed 8, standing 0, queued 9, bug 0, still left 0 (17).

Killed: x_reference__mutmut_19, 21, 27, 29, 33, 35, 36, 37.

Queued:

- x_reference__mutmut_3, 7, 8: `equivalent:` `day_of("equity", now)` with None, "XXequityXX" or "EQUITY": `day_of` only tells "crypto" (UTC) from anything else (Eastern), so any other label gives the same day.
- x_reference__mutmut_38: `remove:` `later[src.id] = e.seconds` stored as None: `quotes.refresh` reads `later` only for membership (`src.id in later`), never the seconds; a set would do.
- x_reference__mutmut_56, 68 (instrumentId None / "XXXX"), 57 (price None), 59 (source None): `equivalent:` the Quote built for `shows_closed` is read only for its `fetchedAt`, `delayMinutes` and `quotedAt`; the other fields are never read (`shape:` too, if the owner prefers `shows_closed` take those three values rather than a Quote).
- x_reference__mutmut_67: `equivalent:` `fetchedAt=now` dropped: the entity's default is `clock.now()`, the same instant as the run's `now` under a fixed clock; it could differ only by the run's own elapsed milliseconds before SPY is asked.

Proof: donclaudio777/MoolaKata:46902236703, killed 8, survived 9 (the 9 queued above).

Doubts:

1. mutmut_67 is not strictly "no output can differ": with a moving clock, `fetchedAt` would be the construction instant rather than the run's start; only a ticking test clock could tell, which I judged contrived. Queued `equivalent:`; it could instead be killed by passing `now` through a test clock that advances per call.
2. ruff's SIM300 flags `ASKED == [...]` (an all-caps name read as a constant), so the assertion is written `[...] == ASKED`.

## Batch 32

36 survivors in `moolakata/prices/quotes.py` `refresh` (24) and `moolakata/prices/refresh.py` `close_history`, `held`, `on_watchlists`, `priced_seen`, `_held_by`, `priced`, `store` (12).

Files: `web/server/tests/test_watchlist_quotes.py`: new tests `test_spys_word_is_never_another_funds_quote` (a watched VT on a holiday is neither asked for the word nor given SPY's quote), `test_a_watched_spy_asked_for_the_days_word_is_quoted_once_in_the_run`, `test_a_watched_instrument_is_asked_by_its_id_and_class_of_a_source_built_for_the_run` (the `hosted-test` source: Ref by id and class, built with a client, counted in the run's limits), `test_the_dev_stub_quotes_on_a_dev_server_alone` (S4.2; `server.config` replaced through monkeypatch with `dataclasses.replace`), `test_a_failed_quote_is_logged_only_when_the_failure_is_unexpected` (counts the log's records, never their text), `test_a_quote_taken_is_dated_at_its_runs_start_however_long_its_source_takes` (a new test source `ticking-test` that moves the fixed clock 40 s per answer; new and replaced quotes alike); `import dataclasses`. `web/server/tests/test_prices.py`: `test_a_watchlists_instruments_are_priced_a_year_back_or_from_their_first_holding` (S4.4, S12.2.12; a deleted user's Watchlist prices nothing), `test_a_viewers_prices_leave_out_deleted_contracts_and_instruments` (S4.2.3; `priced_seen` in the viewer's own session). No stubs of the modules' internals; the sources are the tests' own.

Counts: killed 15, standing 2, queued 19, bug 0, still left 0 (36).

Killed: quotes x_refresh__mutmut_7, 43, 54, 55, 72, 87, 89, 101, 103, 111, 149 (54 and 55 by batch 31's test); refresh x_on_watchlists__mutmut_5, x_priced__mutmut_112, x_priced_seen__mutmut_15, 49.

Also queued for killed ones (note 3):

- x_priced_seen__mutmut_15, 49: `shape:` nothing in `src/` deletes an OptionContract or an Instrument (household tables; `options/adjust.py` deletes only transactions), so the `deleted` filters on them matter only for rows no path makes today. Killed by a direct test of the rule; keep or drop the filters with the owner.

Standing:

- x_priced_seen__mutmut_26 (`Item.accountId.in_(accounts)` dropped), 28 (`Item.deleted == false()` dropped): standing: filter. `priced_seen` runs in the viewer's session (`ui/prices.py` `_view`, `db.read(user=…)`); Item is a child of Account, so its view gives the live items of the accounts the viewer reads, the same accounts `access.accounts` lists.

Queued:

- x_refresh__mutmut_3, 4, 129, 130: `equivalent:` unread text: the `unscoped=` reason of the run's read and write.
- x_refresh__mutmut_128: `equivalent:` `db.tx(unscoped=None)`: the session then has no scope at all; it reads and writes only Quote, a household table with no access view, which the scoping guard lets an unnamed session read (it refuses only guarded tables), so nothing read or written differs. Only the reason is lost.
- x_refresh__mutmut_33, 37, 38: `equivalent:` `day_of("equity", now)` with None, "XXequityXX" or "EQUITY": `day_of` tells only "crypto" (UTC) from anything else (Eastern). As batch 31's 3, 7, 8.
- x_refresh__mutmut_109: `remove:` `later[src.id] = e.seconds` stored as None: `later` is read only for membership; a set would do. As batch 31's 38.
- x_refresh__mutmut_113, 114, 115, 120: `equivalent:` unread text: the log line's wording and its arguments (whether it is logged at all is pinned).
- x_close_history__mutmut_3: `equivalent:` `.order_by(None)`: under SQLite both indexes this query can use (the live unique (instrumentId, date) and `ix_Price_date`) give one instrument's rows by date, and the existing test's closes are written out of order and still come back sorted. It rests on the query plan, so keeping the ORDER BY is better than a mark.
- x_held__mutmut_6, 13, 14: `equivalent:` the account prefilter (an instrument's live trade, or a live statement) only spares replays: an account it leaves out (no trade of an instrument, only deleted ones, no statement) holds no open lot, so `held` is the same set.
- x__held_by__mutmut_22: `equivalent:` the cash query is narrowed to the held ids only for cost: the result subtracts cash from the held ids, so every cash instrument gives the same.
- x_store__mutmut_8: `equivalent:` `have` is read only for the days being stored, so reading every close of the instrument gives the same inserts and replacements.

Proof: donclaudio777/MoolaKata:46911309961, killed 15, survived 21 (the 2 standing and 19 queued above).

Doubts:

1. x_refresh__mutmut_149 (`fetchedAt=now` dropped) is killed here by a test source that moves the fixed clock while it answers, the alternative batch 31's doubt 1 named for its mutmut_67 (queued there as `equivalent:`). The two should go the same way: either this test stands and 67 gets the same treatment, or both are queued.
2. x_refresh__mutmut_128 could be read as "unread text" too; I queued it `equivalent:` with its own reason since the change drops the scope, not just its words.

## Batch 33

36 survivors in `moolakata/prices/refresh.py` `refresh` (11) and `status` (5), `moolakata/prices/stub.py` `Stub.intraday` (17), `moolakata/ui/prices.py` `_kind` (3).

Files: `web/server/tests/test_prices.py`: new tests `test_a_symbol_is_unknown_only_once_every_source_serving_it_was_asked_and_knew_no_close` (S4.2.2; the `keyed-test` source's window full from the start, set aside at the first ETF and not asked for the second, then `broken-test` failing, with `recorder-test` knowing no close: the ETFs stay unrecorded, the share only `recorder-test` serves is recorded), `test_the_header_judges_an_option_at_intrinsic_value_by_its_owners_price_of_the_underlying` (S12.5, S3.7, S4.10); `test_price_sources_in_settings` also asserts Tiingo's whole kind in `available` (S4.2.1). `web/server/tests/test_price_sources.py`: `test_the_stubs_quotes_through_a_day_are_the_same_every_time` (S17.7, S12.9; every minute of a day summed for a share, a fund and a coin, the clock half a second past each minute, beside the walk's own pin). `web/server/tests/test_watchlist_quotes.py`: `test_spys_word_is_as_of_its_runs_start_however_long_its_source_takes` (batch 31's follow-up, below). No stubs of the modules' internals; the sources are the tests' own.

Counts: killed 22, standing 0, queued 14, bug 0, still left 0 (36).

Killed: refresh x_refresh__mutmut_130, 186; x_status__mutmut_32; stub xǁStubǁintraday__mutmut_4, 5, 12, 16, 17, 20, 21, 22, 23, 24, 26, 27, 29, 37, 38, 39, 40; ui x__kind__mutmut_5, 7.

Queued:

- x_refresh__mutmut_4, 5, 218, 219: `equivalent:` unread text: the `unscoped=` reason of the run's read and write.
- x_refresh__mutmut_129, 149: `equivalent:` `unknown = None` for `False` (a source set aside before asking, or at it): `unknown` is only tested for truth (`unknown and ...`, `misses if unknown else unsure`), and None is false as False is.
- x_refresh__mutmut_243, 253: `equivalent:` `synchronize_session=None` for `False`: SQLAlchemy 2.1 accepts None and then synchronizes nothing, as with False; the session holds no Instrument to synchronize either way.
- x_refresh__mutmut_256: `equivalent:` the clearing update without `priceMissedAt IS NOT NULL` also sets None where it is already None; a bulk update stamps no `updatedAt` or version (`mapping._touch` runs only on an ORM flush), so only the rows touched differ, not their values.
- x_status__mutmut_10, 20, 24, 31: `equivalent:` `today` passed as None or left out: `valuation.prices` reads a None day as `clock.today()`, and `intrinsic` passes its day on to `prices` alone, so the day is the same (`remove:` too, if the owner prefers `status` not name the day it defaults to).
- x__kind__mutmut_8: `remove:` `attribution=None`: no shipped source declares an attribution (only `TickerSource`'s default None) and no screen reads one (`settings.js` reads `keyUrl` and `termsChecked`, never `attribution`); the field could go from `TickerSource` and `SourceKind`.

Batch 31 follow-up: x_reference__mutmut_67 (`fetchedAt=now` dropped from the Quote `shows_closed` reads), queued there as `equivalent:`, is now killed the way batch 32 killed `x_refresh__mutmut_149`: `test_spys_word_is_as_of_its_runs_start_however_long_its_source_takes` asks SPY of the `ticking-test` source (each answer moves the fixed clock forty seconds) at 11:59:40 PM Eastern on Thanksgiving, AAPL's quote taken that morning showing the market shut. Dated at the run's start, SPY's quote from the day before shuts the holiday; dated by the clock after the answer it would be taken past midnight, before the next day's open, and leave the holiday open. Proved in this batch's run (its names file plus `moolakata.prices.quotes.x_reference__mutmut_67`). Batch 31's counts become killed 9, queued 8.

Proof: donclaudio777/MoolaKata:46924518228, killed 23 (this batch's 22 and batch 31's 67), survived 14 (the 14 queued above). The helper's first try exited with "the run didn't appear" though it had started (the listing lagged past its five minutes); it was read with the helper's own `--run`.

Doubts:

1. The stub's intraday survivors are killed by golden day sums, as the walk already is (`test_the_stubs_walk_is_the_same_every_time`): any change to the stub's formula changes them, which is the rule (S17.7, S12.9's mockup on a fixed clock) but means a deliberate retune updates three numbers.
2. x_status__mutmut_10, 20, 24, 31 are queued `equivalent:`; strictly a clock crossing midnight between `status` reading today and `prices` reading it could differ, which no fixed-clock test can show.
3. prove.py's five-minute wait for a run to appear was too short with other lanes' runs queued (this one sat queued about that long); a longer wait would spare the next agent the retry.


## Batch 34

19 survivors in `moolakata/ui/prices.py` `_row` (6), `_view` (3) and `apply_egress` (10).

Files: `web/server/tests/test_prices.py`: new tests `test_settings_prices_neither_names_nor_counts_a_deleted_instrument` (S4.2.2, S4.2.3), `test_settings_prices_lists_each_source_in_the_order_it_was_added_with_its_key_and_last_run` (S4.2.3; four sources written out of their `createdAt` order and out of name order, each row's id, enabled, preference, key, last run, last ok and last error; a key put with no setter shows `setBy` None), `test_a_dev_server_offers_its_dev_only_sources_to_add` (S4.2.3, S17.7; `server.config` replaced through monkeypatch with `dataclasses.replace`), `test_the_guard_reaches_what_the_server_uses_and_exempts_a_named_host_for_its_client_alone` (S13.5, S11.2; the guard's whole snapshot on a server and a dev server: enabled sources' hosts, a dev-only one's on dev alone, SMTP, a Link row's address, the own link and connector addresses; `smtp` exempt for mail, `link` only on dev); `import dataclasses`. Rows written straight through the file's `Rows` and `secret_repo.put`; no stubs.

Counts: killed 13, standing 0, queued 6, bug 0, still left 0 (19).

Killed: x__row__mutmut_31, 36, 37, 38; x__view__mutmut_3, 13, 34; x_apply_egress__mutmut_34, 37, 38, 41, 42, 43.

Also queued for killed ones (note 3):

- x__row__mutmut_31: `shape:` a PriceSource key's `setById` is always the saving admin (`ui/prices.py` puts `c.id`) and users are never deleted (S10), so `by` is never None through the API; killed by a key put with no setter (`secret_repo.put` takes None). The `if info.setById` and `if by` guards could go with the owner's say.
- x__view__mutmut_13: `shape:` nothing in `src/` deletes an Instrument (as batch 32's x_priced_seen__mutmut_49), so the `Instrument.deleted` filter matters only for rows no path makes; killed by a direct test of the rule.

Queued:

- x__row__mutmut_20: `equivalent:` `s.get(User, None)` returns None (SQLAlchemy only warns of a fully NULL key), the same as the guard's None; `remove:` too with the guard (above).
- x__row__mutmut_52: `remove:` `src.preference or "{}"`: the column is NOT NULL with default `'{}'` and every save writes `exactjson.dumps` of a dict, so it is never empty (R3.11, note 7); the same fallback sits at lines 234, 285 and 315.
- x_apply_egress__mutmut_2, 3: `equivalent:` unread text: the `unscoped=` reason.
- x_apply_egress__mutmut_19: `equivalent:` `h.upper()`: `urlsplit(...).hostname` is already lower case and `guard.allow` lowers every host it keeps; `remove:` the `.lower()` too.
- x_apply_egress__mutmut_24: `equivalent:` `urlsplit("XXXX").hostname` is None, as `urlsplit("")`'s is (and `urlsplit(None)`'s); `remove:` the `or ""` too.

Proof: MojoKata/MoolaKata:46933167935 (note 10), killed 13, survived 6 (the 6 queued above). The helper's first try exited with "the run didn't appear" though the run had started: `gh run list --branch h1-29-lane-6` doesn't list it on MojoKata (the unfiltered listing does); it was read with the helper's own `--run`.

Doubts:

1. x__row__mutmut_31 is killed by a key with no recorded setter, a shape the API never makes for a PriceSource; if the owner takes the `shape:` line and drops the guards, the test's `None` setter case goes with them.
2. The source order (`order_by(PriceSource.createdAt)`) isn't written in S4.2.3; the test pins "in the order added", which `for_class`'s "oldest first" tie-break also follows. Worth a line in S4.2.3 if the owner agrees.
3. prove.py finds a new run with `gh run list --branch`, which misses runs on MojoKata; listing without `--branch` and matching `headBranch` would spare the retry.

## Batch 35

37 survivors in `moolakata/ui/prices.py` `_add` (33) and `_source_admin` (4).

Files: `web/server/tests/test_prices.py`: helper `_refusals` (a save's refusals as field, code, message) and new tests `test_add_a_source_is_refused_at_its_name_unless_shipped_and_not_already_added` (S4.2.3, S17.7; the dev-only stub on a server that isn't dev: 422 `source-unknown` at `name`; Tiingo twice: 409 `source-added` at `name`, "Tiingo is already added."; removed, it is added again), `test_a_new_source_comes_after_every_live_one_for_each_class_it_serves` (S4.2.3; live places for equity 1, 3, 2 written in that order so the highest is read neither first nor last, a live etf place of 0 and a deleted source's etf 7: Tiingo takes equity 4, etf 1, mutual-fund 1), `test_a_source_added_records_its_admin_and_says_so_to_every_admin` (S4.2.3, S10.8; the row's `createdById`, and a second admin's Activity reads "Ada Admin added the price source tiingo" while a non-admin's has nothing of it), `test_only_an_admin_changes_or_removes_a_source` (a non-admin's change and removal: 403 `admins-only`, "Only admins can do this."). Rows written through the file's `Rows`, users through `make_user`; no stubs.

Counts: killed 35, standing 1, queued 1, bug 0, still left 0 (37).

Killed: x__add__mutmut_7, 8, 9, 13, 14, 15, 16, 17, 18, 19, 28, 29, 30, 36, 37, 38, 39, 54, 58, 73, 78, 84, 85, 86, 90, 91, 92, 93, 94, 95, 96; x__source_admin__mutmut_4, 11, 12, 13.

Also queued for killed ones (note 3):

- x__add__mutmut_58: `shape:` `taken.get(k, 1)` differs only where a live source holds a place below 1 for a class, which only a direct API save can write (the screen never edits `preference`; `_add` always gives 1 or more); the order is the same either way, only the number shown differs. Killed by a stored etf place of 0; places below 1 could be refused at Save with the owner's say.

Standing:

- x__add__mutmut_24 (`PriceSource.deleted == false()` dropped from the already-added check): standing: filter. `_add` runs in the admin's save session, and PriceSource's admin view (`access_views._admin`) keeps live rows only, so a removed source is never read there. Tried on a scratch copy before the proof: survives the re-add test.

Queued:

- x__add__mutmut_48: `remove:` `r.preference or "{}"`: the column is NOT NULL with default `'{}'` and every save writes `exactjson.dumps` of a dict, so it is never empty (R3.11, note 7); as batch 34's x__row__mutmut_52, same fallback.

Proof: MojoKata/MoolaKata:46941433505 (note 10), killed 35, survived 2 (the standing and the queued above). The helper found the run on its first try this time.

Doubts:

1. x__add__mutmut_73 and 78 (`createdById` left None) are killed by reading the stored row: nothing in `src/` or `web/ui/` reads `PriceSource.createdById` today (Settings shows the key's setter, not the source's adder). If the owner thinks an unread column isn't behaviour, they turn into `remove:` (the column) instead.
2. The order a new source takes isn't spelled out in S4.2.3 ("its order of preference per class"); the test pins "last for each class it serves, first where none serves it", which `_add` does. Worth a line in S4.2.3 with batch 34's doubt 2.

## Batch 36

11 survivors in `moolakata/ui/prices.py` `_source_create` (4), `_source_editable` (5) and `_source_current` (2).

Files: `web/server/tests/test_prices.py`: new tests `test_a_source_added_that_needs_no_key_is_reached_once_saved` (S13.5, S4.2.3; Coinbase added through the save, the guard refuses its host before and lets it through after), `test_a_source_moolakata_no_longer_ships_or_one_removed_is_not_found_to_change` (S4.2.3; a live row named `retired-test`, which no source registers, and a removed Coinbase row: a change to either is refused 404 `not-found`, "Not found"), `test_turning_a_source_off_keeps_its_places` (S4.2.3; a Coinbase row at crypto 3 turned off keeps `{"crypto": 3}`). Rows written through the file's `Rows`; no stubs.

Counts: killed 7, standing 0, queued 4, bug 0, still left 0 (11).

Killed: x__source_create__mutmut_29; x__source_editable__mutmut_7, 13, 20, 21, 22; x__source_current__mutmut_11.

Queued:

- x__source_create__mutmut_23, 27, 28: `equivalent:` the `after` key renamed (None, "XXegressXX", "EGRESS"): it only decides whether a second op asking for the guard's rebuild in the same save runs it again; a create with a key (whose `_source_update` asks under "egress" first) or a create beside a Settings or wallet change then rebuilds the guard twice from the same committed rows, to the same hosts. Only a count of `apply_egress` calls tells them apart, which would mean spying on the module's own function (note 6).
- x__source_current__mutmut_12: `remove:` `src.preference or "{}"`: the column is NOT NULL with default `'{}'` and every save writes `exactjson.dumps` of a dict, so it is never empty (R3.11, note 7); as batch 34's x__row__mutmut_52 and batch 35's x__add__mutmut_48, same fallback.

Proof: MojoKata/MoolaKata:46951864320 (note 10), killed 7, survived 4 (the 4 queued above). The helper found the run on its first try.

Doubts:

1. x__source_create__mutmut_23, 27, 28 could be killed by counting `apply_egress` calls in a save that creates a keyed source (the rule `Ctx.after` states: once per key, S13.8.11.6), but that spies on the module's own function, so they're queued `equivalent:`; the same holds for the "egress" keys in `_source_update`, `_source_delete`, `ui/settings.py` and `ui/wallets.py` should their survivors come up.
2. The 404 for a source no longer shipped pins "Not found" as the refusal's text: it is the save's refusal at the record (the dialog shows it), the words 70 of the 97 `not-found` refusals in `src/` use.

## Batch 37

36 survivors in `moolakata/ui/prices.py` `_source_update`.

Files: `web/server/tests/test_prices.py`: new tests `test_a_keyed_source_is_on_only_with_its_key_and_the_guard_follows_it_on_and_off` (S4.2.3, S13.5; Tiingo turned on without its key: 422 at `enabled`, `key-needed`, "Tiingo needs its key before it can be enabled."; with its key the guard lets `api.tiingo.com` through once turned on and refuses it again once turned off), `test_a_source_changed_tells_every_admin_who_changed_which_of_its_fields` (S4.2.3, S10.8, R3.8; one change of key, switch and order: a second admin's Activity reads "Ada Admin changed the key, on or off and the order of the price source tiingo" with the actor's id, a non-admin's has nothing of it). `web/server/tests/test_prices_edges.py`: `test_a_sources_key_is_set_with_it_or_after_and_refused_when_it_cant_be_one` also refuses a 7-character key and takes an 8-character one (both bounds now pinned). No stubs.

Counts: killed 29, standing 0, queued 7, bug 0, still left 0 (36).

Killed: x__source_update__mutmut_38, 39, 77, 78, 79, 80, 99, 101, 105, 106, 110, 111, 112, 141, 142, 143, 147, 148, 149, 153, 154, 155, 156, 157, 158, 159, 160, 161, 168.

Queued:

- x__source_update__mutmut_116: `remove:` `src.preference or "{}"`: the column is NOT NULL with default `'{}'` and every save writes `exactjson.dumps` of a dict, so it is never empty (R3.11, note 7); as batch 34's x__row__mutmut_52, 35's x__add__mutmut_48, 36's x__source_current__mutmut_12.
- x__source_update__mutmut_128, 129: `equivalent:` unread text: the `class-not-served` Problem's own code and words (None for either) are never read: the save (`save._Outcome.attempt`) keeps only a Problem's `errors` when it has any, and answers `save-refused`, "Nothing was saved." (`remove:` too: `refuse_all(errors)` raises the same Problem in one line, if the owner prefers.)
- x__source_update__mutmut_144: `equivalent:` `src.updatedAt = None`: any flush that writes the row has `mapping._touch` stamp `updatedAt` with the clock and move the version, so on a running clock the record and its version come out the same. Only under a stopped clock (`clock.fix`) at the instant of the last save do they differ: tried there, a key set alone leaves the version at 1 with the code as it is, and moves it to 2 with the change (the change assigns a new value; the code's own `now` is the value already stored, which `_touch` reads as nothing changed).
- x__source_update__mutmut_162, 166, 167: `equivalent:` the `after` key renamed (None, "XXegressXX", "EGRESS"): it only decides whether a second op asking for the guard's rebuild in the same save runs it again (a create with a key, whose `_source_create` asks under "egress" after this; or a change beside a Settings or wallet change), which then rebuilds the guard twice from the same committed rows to the same hosts. Only a count of `apply_egress` calls tells them apart (spying on the module's own function, note 6). As batch 36's x__source_create__mutmut_23, 27, 28.

Proof: MojoKata/MoolaKata:46962555063 (note 10), killed 29, survived 7 (the 7 queued above). The helper found the run on its first try.

Doubts:

1. x__source_update__mutmut_144: under a stopped clock, a key set alone in the same instant as the source's last save leaves the version unmoved, against the line's own comment ("its version moves with it"). That happens only under `clock.fix` (tests, the mockup), never on a running clock, so I queued it `equivalent:` rather than `bug:`. If the owner wants the comment to hold under a stopped clock too, the fix is in how the line marks the row (and a test with a fixed clock would then kill 144); otherwise no test should pin the stopped-clock result.
2. x__source_update__mutmut_128, 129: the same unread code and words sit in every op handler that raises `Problem(422, errors[0].code, errors[0].message, errors)` through a save; they will come up the same way in other areas.

## Batch 38

36 survivors in `moolakata/ui/prices.py` `_source_delete` (15), `_held_writable` (9) and `_typed_check` (12).

Files: `web/server/tests/test_prices.py`: new test `test_a_source_removed_is_no_longer_reached_and_every_admin_is_told_who_removed_it` (S4.2.3, S13.5, S10.8; Coinbase added then removed: the row's `deletedById` is the admin, the guard lets `api.exchange.coinbase.com` through before and refuses it after, a second admin's Activity reads "Ada Admin removed the price source coinbase" with the actor's id, a non-admin's has nothing of it). `web/server/tests/test_prices_edges.py`: new test `test_a_typed_price_is_for_what_the_typer_trades_or_an_option_they_trade_rests_on` (S4.10, S4.4; Jane bought a call on AAPL (live contract) and a put on MSFT (contract removed), her one VTI trade is removed, IBM is traded by no one: AAPL's typed price is saved; MSFT, VTI, IBM and an id of no instrument are each refused 404 at `instrumentId`, `not-found`, "One of your holdings."); `OptionContract` imported. Rows written straight through a test session; no stubs.

Counts: killed 32, standing 1, queued 3, bug 0, still left 0 (36).

Killed: x__source_delete__mutmut_19, 22, 23, 24, 28, 29, 30, 31, 32, 33, 34, 41; x__held_writable__mutmut_3, 4, 5, 6, 7, 8, 9, 16; x__typed_check__mutmut_36, 45, 46, 47, 53, 54, 55, 56, 57, 58, 59, 60.

Also queued for killed ones (note 3):

- x__held_writable__mutmut_6: `shape:` nothing in `src/` deletes an OptionContract (as batch 32's x_priced_seen__mutmut_15), so the `OptionContract.deleted` filter matters only for rows no path makes; killed by a removed contract written straight to the database.

Standing:

- x__held_writable__mutmut_17 (`Transaction.deleted == false()` dropped): standing: filter. `_typed_check` runs in the typer's save session, and Transaction is a child of Account (`Seen.child("accountId")`), whose view keeps live rows only, so a removed trade is never read there. Tried on a scratch copy before the proof: survives the removed-VTI case.

Queued:

- x__source_delete__mutmut_35, 39, 40: `equivalent:` the `after` key renamed (None, "XXegressXX", "EGRESS"): it only decides whether a second op asking for the guard's rebuild in the same save runs it again, which then rebuilds the guard twice from the same committed rows to the same hosts. Only a count of `apply_egress` calls tells them apart (spying on the module's own function, note 6). As batch 36's x__source_create__mutmut_23, 27, 28 and 37's x__source_update__mutmut_162, 166, 167.

Proof: MojoKata/MoolaKata:46974351055 (note 10), killed 32, survived 4 (the standing and the 3 queued above). The helper found the run on its first try.

Doubts:

1. x__source_delete__mutmut_19 (`deletedById` left None) is killed by reading the stored row: as batch 35's doubt 1 for `createdById`, nothing in `src/` or `web/ui/` may read a PriceSource's `deletedById` today; if the owner thinks an unread column isn't behaviour, it turns into `remove:`.
2. The test of who may type a price for an instrument doesn't cover an account the typer reads but can't change (the `p.writable` part of `_held_writable`), as no survivor here asked for it.

## Batch 39

35 survivors in `moolakata/ui/prices.py` `_typed_told` (11), `_typed_create` (14), `_typed_editable` (5), `_typed_update` (1), `_typed_delete` (2) and `_typed_read` (2).

Files: `web/server/tests/test_prices_edges.py`: helper `_trades` (a user's one-share buys of some symbols, 20 days ago, in an account of their own) and new tests `test_a_typed_price_is_one_a_day_for_each_instrument_and_its_typer` (S4.10; Jane's second AAPL price for a day: 409 at `date`, `price-typed`, "You typed a price for that day: change it."; her MSFT that day, John's AAPL that day, and her MSFT again once removed are saved; the save's answer has `source` "manual"; the removed row's `deletedById` is Jane's), `test_a_typed_price_saved_changed_or_removed_tells_every_stream_its_instrument` (S12.6; one save making AAPL and MSFT prices publishes `("prices", {"instrumentId": …})` once for each, to every stream; a change and a removal each publish their own instrument's), `test_a_typed_price_is_changed_only_by_its_typer_while_it_is_live` (S4.10, S13.8.11; `_typed_editable` called directly in an unscoped session: Jane's live price is returned, her removed one, John's and an id of none are 404 `not-found`, "Not found"); `pytest`, `Problem`, `TypedPrice` and `ui.prices` imported. Stub: `server.events.publish` (the live stream, the outside boundary, as `test_watchlist_quotes.py` and `test_categories.py` do), leaving out the save's own "saved" event. Rows otherwise built through test sessions and the save; no stubs of the module's internals.

Counts: killed 33, standing 2, queued 0, bug 0, still left 0 (35).

Killed: x__typed_told__mutmut_3, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16; x__typed_create__mutmut_11, 21, 23, 27, 28, 29, 30, 33, 34, 35, 36, 49; x__typed_editable__mutmut_6, 12, 19, 20, 21 (6 as the standing access-check kind, tested unscoped); x__typed_update__mutmut_21; x__typed_delete__mutmut_1, 3; x__typed_read__mutmut_16, 17.

Standing:

- x__typed_create__mutmut_12 (`Typed.userId == ctx.caller.id` dropped), 14 (`Typed.deleted == false()` dropped): standing: filter. `_typed_create` runs in the typer's save session (`db.tx(user=c.id)`), and TypedPrice is per-user (schema.md §7), its view keeping the typer's own live rows only, so another user's price or a removed one is never read there. Tried on a scratch copy before the proof: both survive John's same-day price and the re-typed MSFT.

Proof: MojoKata/MoolaKata:46987152480 (note 10), killed 33, survived 2 (the 2 standing above). The helper found the run on its first try.

Doubts:

1. x__typed_delete__mutmut_1 (`deletedById` left None) is killed by reading the stored row: as batch 35's doubt 1 and 38's doubt 1, nothing in `src/` or `web/ui/` may read a TypedPrice's `deletedById` today; if the owner thinks an unread column isn't behaviour, it turns into `remove:`.
2. The "Not found" words of `_typed_editable` are pinned as batch 36's doubt 2 did for sources (the save's refusal at the record, which the dialog shows).

## Batch 40

40 survivors in `moolakata/people/__init__.py` `for_new_user` (5), `_bare` (25) and `may_join` (10).

Files: `web/server/tests/test_people_edges.py`: helper `_user` (a user by a name, of a linked server on a Link row of its own unless local, with its own person made by `people.make`, no creator, unless one is named) and new tests `test_a_person_is_offered_the_remote_users_of_their_name_whose_own_person_is_bare` (S10.10.1; Jane's "Bart Doe": of six users of that name she is offered only the live remote one whose own person is bare, never a removed one, one whose person her gift plan names, one joined to John's person (seen) or to John's private one (unseen, `s.get` gives None), or a local user; John, who can't change Bart, is offered no one; the admin is offered no one for the local Bart, a user; and `may_join` called in an unscoped session still leaves the removed one out), `test_a_person_is_bare_until_a_live_gift_plan_gift_or_relationship_names_them` (S10.10.1; `people._bare` direct, unscoped: a person named only by removed rows, beside another named by live ones, is bare; one named by a live gift plan, a gift, or a child relationship as either side isn't), `test_a_new_user_named_as_a_user_here_is_a_person_of_their_own_added_by_their_inviter` (S10.10.1, S10.10.2; the admin invites a second "Jane": a new person, not Jane's, its `createdBy` the admin); imports `select`, `settings`, `Gift`, `GiftPerson`, `GiftPlan`, `Link`, `User`. Rows written straight through test sessions; no stubs.

Counts: killed 38 (proof pending, below), standing 0, queued 2, bug 0, still left 0 (40).

Killed: x_for_new_user__mutmut_4, 5, 6, 26, 30; x__bare__mutmut_6, 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31; x_may_join__mutmut_1, 2, 4, 20, 21, 34, 35, 36, 41. All tried on a scratch copy before the proof (note 1): each failed the new tests, the unchanged copy passing. x_may_join__mutmut_35 (and 34, 36) fail on the remote user joined to John's private person: Jane's session reads no such person, so `own` is None and the changed condition reaches `own.ownerId` or `own.id`.

Killed though of the standing filter kind (doubt 1): x__bare__mutmut_9, 16, 23 (`deleted == false()` dropped from the gift plan, gift and relationship queries) and x_may_join__mutmut_21 (`User.deleted == false()` dropped), each by a call in an unscoped session.

Queued:

- x__bare__mutmut_4, 5: `equivalent:` `q.limit(None)` or `q.limit(2)`: `.first()` takes the first row either way, so only how many rows the database may hand back differs, never whether there is one.

Proof: proof pending (MojoKata/MoolaKata:46999598253, mutate people.n-1 (40 changes)): its one mutate job, started 6:43 PM, was still running at 7:50 PM, when the coordinator's cut-off came; the run was left running for the coordinator to read. Expected from the local tries: killed 38, survived 2 (the 2 queued above). The helper was stopped; the run was not.

Doubts:

1. x__bare__mutmut_9, 16, 23 and x_may_join__mutmut_21 are of the standing filter kind (`deleted == false()` restated by GiftPlan's, GiftPerson's, Relationship's and User's access views in the caller's session), but I killed them with calls in an unscoped session (`_bare` direct; `may_join` once more beside the API's), stating that whatever session asks, a removed row names no one and a removed user is never offered. If the coordinator prefers these listed as "standing: filter", the unscoped calls can go.
2. A wrong answer seen while building the test, not a survivor's (so not counted as `bug:`): `_bare` runs in the caller's session, so it misses rows the caller can't read. In the test's data the admin, asked for Jane's "Bart Doe", is offered both the bare remote user and the one whose own person Jane's gift plan names (the admin doesn't read her plan); joining that one would mark a person her gift plan names deleted (`join`). Jane herself is offered only the bare one. The rule (S10.10.1, `_bare`'s "nothing here names yet") reads as needing `_bare` to read as the server. Worth an issue; no test pins it here.
3. The new person of an invited user takes the inviter as its creator (`ownerId`, shown as `createdBy`); pinned as S10.10.2's "its creator", though S10.10.1 doesn't say who adds a new user's person.

## Batch 40 follow-up

1. Batch 40's kills of the standing filter kind stay killed (their unscoped calls state that whatever session asks, a removed row names no one and a removed user is never offered), and are also queued (notes item 3):
   - x__bare__mutmut_9, 16, 23: `remove:` `GiftPlan.deleted == false()`, `GiftPerson.deleted == false()`, `Relationship.deleted == false()` in `_bare`: its one caller, `may_join`, runs in the caller's session, whose access views already leave removed rows out. They become needed, not removable, if `_bare` is made to read as the server (the bug below).
   - x_may_join__mutmut_21: `remove:` `User.deleted == false()` in `may_join`: its callers (`ui/people.py` `_rows`, `join`) run in the caller's session, whose User view already leaves removed users out.
2. Batch 40's doubt 2 is a bug. S10.10.1 joins a remote user to a person by replacing the remote user's own person, which `join` then marks deleted; `may_join` and `_bare` ("a person nothing here names yet") offer only a remote user whose own person nothing here names, so the join never removes a person a gift plan, gift or relationship still names. But `_bare` asks in the caller's session, and S10.2 / S10.3 let an admin (who changes any person, S10.10.2) or a person's creator read only what is shared with them: a gift plan of Jane's naming the remote user's person is unseen, so `_bare` says bare, the remote user is offered, and joining removes a person Jane's live plan names (her plan then names a removed person; she did nothing). Whether something here names a person is an integrity question for the server, like `same_name` (S10.10.3, read as the server) and `join`'s own `as_server`; the answer must not depend on who asks. Fixing it means `_bare` reads as the server (then batch 40's `deleted == false()` filters are the only ones, see 1). The only thing an asker could learn from the fix is one bit (that something they can't read names a remote user's person), the same kind S10.10.3's clash already tells.
   - `bug:` `may_join`'s `_bare` reads in the caller's session, so an admin (or a person's creator) is offered, and can join, a remote user whose own person a gift plan they can't read names; the join removes that person. Test `test_people_edges.py::test_a_remote_user_whose_person_anything_here_names_is_offered_to_no_one` (`xfail(strict=True)`; it fails at the admin's offer, which holds both remote users).

## Batch 41

40 survivors in `moolakata/people/__init__.py` `join` (7), `birth_year` (1), `visible` (8), `names` (3), `get` (13), `same_name` (4), `ended_on` (3) and `may_confirm` (1).

Files: `web/server/tests/test_people_edges.py`: `test_a_user_not_offered_is_never_joined` also pins the refusal's words; helper `_ids` (users' ids by username) and new tests `test_a_user_reads_the_households_people_by_name_and_owns_those_they_may_change` (S10.10.2; `people.visible` direct: by name, *owner* of herself and those she added, *read* of John and his public person, his private one left out), `test_a_person_unseen_is_not_found_and_one_seen_but_not_theirs_is_read_only` (S10.10.2; `people.get` in an unscoped session: a private person of Jane's and an id of no one are 404 not-found "Not found" to John, Jane's public one 403 person-read-only with its words when he'd change it, read when he'd read it), `test_a_users_birth_year_is_their_persons_and_no_user_has_none` (S10.10.1), `test_a_joined_remote_users_own_person_is_removed_by_whoever_joined_them` (S10.10.1; the API's join, then the remote user's person is Jane's Bart and its own removed with `deletedById` Jane), `test_one_person_once_reads_everyone_of_the_name_but_the_removed_whoever_asks` (S10.10.3; `people.same_name` direct: case and spaces ignored, a private person found with whole `Named` records, a removed one left out, `exclude` honoured), `test_an_admin_confirms_a_marriage_for_people_who_arent_users` (S10.10.4; through the API: confirmed at once between two non-users, waiting for either of two users), `test_a_marriage_or_couple_ends_at_its_end_or_either_ones_death_whichever_is_first` (S10.10.4.2; `people.ended_on` with stored deaths, either side, couple and spouse, a divorce before, a friend); plus batch 40's bug test (below). Rows written straight through test sessions; no stubs.

Counts: killed 33, standing 0, queued 7, bug 0, still left 0 (40).

Killed: x_join__mutmut_10, 17, 18, 19, 37; x_birth_year__mutmut_7; x_visible__mutmut_1, 2, 3, 4, 5, 6, 10, 14; x_get__mutmut_14, 22, 23, 28, 29, 30, 31, 32, 39, 40, 45, 46, 47; x_same_name__mutmut_4, 11; x_ended_on__mutmut_7, 8, 12; x_may_confirm__mutmut_20. All tried on a scratch copy before the proof (note 1): each failed the file's tests, the unchanged copy passing. x_get__mutmut_14 is of the standing access-check kind (`if perms is not None` restating the session's scoping), killed by the unscoped call.

Also queued for killed ones (note 3):

- x_visible__mutmut_1 to 6: `remove:` (or `shape:`) the *owner* / *read* label: `visible`'s one caller, `taxes.dependents.candidates`, drops it; `visible` could return the people alone.
- x_visible__mutmut_10, 14: `remove:` `order_by=Person.name`: `candidates` sorts the whole list again (relatives first, descendants oldest first, the rest by name).
- x_birth_year__mutmut_7: `remove:` `if p`: both callers (`ui.profile` for a spouse user, `taxes.panels` for an account's owner) pass a user that exists, whose person every reader sees (a user's person is never private).
- x_same_name__mutmut_11: `remove:` `Named.ownerId`: nothing reads it; `clash`'s callers read `creator`, and `ask_to_share` reads `Person.ownerId` itself.

Queued:

- x_join__mutmut_24, 25: `equivalent:` unread text: the `as_server` reason.
- x_names__mutmut_14, 15, 16: `equivalent:` unread text: the `unscoped` reason.
- x_same_name__mutmut_32, 33: `equivalent:` unread text: the `unscoped` reason.

Proof: donclaudio777/MoolaKata:47016216145, killed 33, survived 7 (the 7 queued above).

Doubts:

1. `ended_on` ends a *couple* at a death as it does a marriage; S10.10.4.2 names only a marriage. Pinned as the code has it (the test's docstring says "a marriage, and a couple"); if a couple shouldn't end at a death, that's the owner's.
2. Batch 40's bug test went in this batch's commit (`test_a_remote_user_whose_person_anything_here_names_is_offered_to_no_one`, xfail strict), recorded under "Batch 40 follow-up" above; it isn't one of batch 41's survivors.

## Batch 42

19 survivors in `moolakata/people/__init__.py` `confirm` (3), `spouse_on` (4), `spouse_user_on` (4), `joint_filers` (7) and `_ancestors` (1).

Files: `web/server/tests/test_people_edges.py`: helper `_couple` (two local users married, the marriage confirmed by one side or not, through the file's `_user` and `_rel`) and new tests `test_a_spouse_confirms_their_own_side_and_a_relationship_that_isnt_a_marriage_none` (S10.10.4; `people.confirm` direct: the first side's user confirms only that side, `True`; again `False`; the other side `True`; a couple has no sides, `False` and both cleared), `test_the_spouse_on_a_day_counts_an_unconfirmed_marriage_only_when_asked_to` (S10.10.4; `people.spouse_on`: an unconfirmed marriage by default, not with `confirmed_only`, not before it began; the unmarried Eve has none beside two marriages), `test_a_users_spouse_on_a_day_is_a_local_user_by_a_confirmed_marriage` (S10.10.4, S3.8; `people.spouse_user_on`: confirmed both ways, unconfirmed none, married to a remote user none), `test_spouses_file_jointly_married_at_the_years_end_or_until_one_died_in_it` (S8.14.1, S10.10.4.2; `people.joint_filers`: holding at the year's end, divorced before it, a death in the year with no start, ending on the death's day, begun on the death's day, divorced before the death, a death the year before, unconfirmed, a user of no one either side, someone else's marriage (the asked spouse is its first person), and Ann's child and earlier marriage added before the marriage asked), `test_no_one_is_their_own_ancestor_however_many_generations_back` (S10.10.4.1; `people.check`: a grandchild made a grandparent's parent is refused `ancestor-loop`; a new child is fine). Batch 40's bug test now cites its issue in its xfail reason: "(See GH #737)". Rows written straight through test sessions; no stubs.

Counts: killed 18, standing 0, queued 1, bug 0, still left 0 (19).

Killed: x_confirm__mutmut_6, 9, 20; x_spouse_on__mutmut_1, 3, 5, 19; x_spouse_user_on__mutmut_11, 15, 16; x_joint_filers__mutmut_10, 15, 17, 30, 56, 58, 59; x__ancestors__mutmut_18. All tried on a scratch copy before the proof (note 1): each failed the file's tests, the unchanged copy passing (and imported from the copy).

Also queued for killed ones (note 3):

- x_confirm__mutmut_6: `equivalent:` through its callers: `confirm`'s result for a relationship that isn't a marriage is read by none (`confirm_relationship` refuses a non-marriage first with 409; `_relate` and `_relationship_update` ignore the result). Killed by the direct call, which states "whether either side changed".
- x_confirm__mutmut_9: `equivalent:` through its callers: `changed = None` reads as `False` in the one caller that reads it (`if not people.confirm(...)`); killed by the direct call's `is False`.

Queued:

- x_spouse_user_on__mutmut_19: `equivalent:` `user_of(s, sp) if sp or True`: `user_of(s, None)` asks for a user whose `personId` is null, and `User.personId` is not nullable, so it finds none either way. (Or `remove:` the `if sp` guard, which only saves that query.)

Proof: donclaudio777/MoolaKata:47036140021, killed 18, survived 1 (the 1 queued above). Its one mutate job (19 changes) ran 11:25 PM to 12:19 AM (54 minutes); the whole run, from 10:33 PM, took 106 minutes, most of it the test map, stats and plan jobs.

Doubts:

1. `joint_filers` counts a marriage begun on the very day one spouse died (`fromDate == death`) as joint, though `holds_on` says such a marriage held on no day (it holds from its start up to, not on, its end, and the death ends it that day). Pinned as the code has it (S8.14.1 "of whom one died during it"); if a marriage of no length shouldn't file jointly, that's the owner's.
2. Likewise a marriage whose end date is the day of a death in the year (`toDate == death`) files jointly: read as married until the death. Pinned as is.
3. x_joint_filers__mutmut_30 (`continue` to `break`) is killed only because the database hands Ann's relationships back in the order they were added (the child and the earlier marriage before the one asked); `live_relationships` has no `ORDER BY`. Stable in practice on the test database; noted in case a later store changes the order.

## Batch 42 follow-up

x_joint_filers__mutmut_30 (`continue` to `break`) no longer rests on the order `live_relationships` gives (it has no `ORDER BY`, so nothing promises one). The "Ann's other relationships come first" case moved out of `test_spouses_file_jointly_married_at_the_years_end_or_until_one_died_in_it` into its own test, `test_spouses_file_jointly_past_their_other_relationships_in_any_row_order` (`web/server/tests/test_people_edges.py`): it reads twice in one session, with SQLite's `PRAGMA reverse_unordered_selects` off and then on (set back off in a `finally`), asserts both reads find the joint filers, and asserts that in at least one of the two reads a relationship other than the asked marriage comes first, so the premise the kill needs is itself checked rather than assumed (lane 8's way in tests/test_gifts.py). Tried on a scratch copy (killed), then in batch 43's proof: killed. Batch 42's counts stand (killed 18, queued 1); its doubt 3 is settled.

## Batch 43

41 survivors in `moolakata/people/__init__.py` `check` (S10.10.4, S10.10.4.1, R3.7).

Files: `web/server/tests/test_people_edges.py` (imports `FieldError`): `test_no_one_is_their_own_ancestor_however_many_generations_back` now asserts the whole refusal (status, code, detail, and `errors == [FieldError("person2Id", "ancestor-loop", "No one is their own ancestor.")]`); new `test_a_relationships_refusals_are_all_given_the_first_its_problems_own` (R3.7: a relation that isn't one and the same person twice, both refusals at their fields, the problem's own code and detail the first's), `test_at_most_one_spouse_at_a_time_a_marriage_ending_the_day_the_other_begins` (S10.10.4.1/.2: Ann divorced Bo 2000-01-01..2005-01-01; marrying Cy from 2005-01-01 is fine, a marriage to Cy from 1990 ending 2000-01-01 is fine, one ending 2000-01-02 is refused with the whole `one-spouse` refusal at `fromDate`), and the bug test below. `people.check` called directly with unsaved `Relationship` rows; the people and the earlier marriage written straight through the test session; no stubs.

Counts: killed 40, standing 0, queued 0, bug 1, still left 0 (41).

Killed: x_check__mutmut_52, 53, 75, 76, 77, 81, 83, 84, 85, 86, 87, 88, 90, 94, 95, 96, 99, 100, 101, 121, 127, 128, 129, 131, 132, 133, 137, 139, 140, 141, 142, 143, 144, 146, 150, 151, 152, 155, 156, 157. All tried on a scratch copy before the proof (note 1): each failed the file's tests, the unchanged copy passing and imported from the copy.

Bug:

- x_check__mutmut_35: `bug:` a relationship whose end date is the day it begins (`toDate == fromDate`) is let through, though `holds_on` says it holds on no day (from its start up to, not on, its end) and its refusal's own words say "It ends after it begins." Test `test_a_relationship_ends_after_the_day_it_begins`, `xfail(strict=True, reason="mutation bug: ...")`: expects `dates-invalid` at `toDate`. The change (`<=`) is the fix, so the proof shows it killed (the strict xfail passes). If the owner would rather allow a same-day end, the fix is the words ("On or after the day it began.", as items use) and the test flips.

Proof: donclaudio777/MoolaKata:47050033302, 42 changes (batch 43's 41 and batch 42's x_joint_filers__mutmut_30): killed 42. Its one mutate job ran 12:45 AM to 1:43 AM (58 minutes); the whole run, from 12:26 AM, took 77 minutes.

Doubts:

1. x_check__mutmut_35 as a bug rests on the refusal's words and `holds_on`; S10.10.4 itself says only "from a date ... to a date". The owner may read it as wording instead (see above).

## Batch 44

16 survivors in `moolakata/people/__init__.py` `ordered` (1), `moolakata/people/order.py` `couple_key` (1) and `oldest_first_key` (4), and `moolakata/people/tree.py` `word` (1) and `Graph.__init__` (9).

Files: `web/server/tests/test_people_edges.py`: new tests `test_the_tree_on_a_day_counts_what_begins_that_day_and_not_what_ends_that_day` (S10.10.5 as of a day, R3.10; on the day Ann is adopted, marries Bo and befriends Pal they are her mother, husband and friend; a colleague ending that day isn't listed, a friend from the next day isn't yet; the day before only the colleague is), `test_a_marriage_a_death_ended_first_leaves_a_widow_and_one_a_divorce_did_an_ex` (S10.10.4.2, S10.10.5: on the death's day the survivor sees a husband and the one who died a widow; a marriage whose end date is after the death, or on its day, leaves a wife and widower; one ended before the death an ex-husband), `test_children_born_days_apart_in_one_month_are_listed_oldest_first` (S10.10.7, through `tree.relations`: Zed born two days before Ann comes first, Mo with no day after both), `test_a_relations_word_is_in_the_other_persons_sex_and_great_for_each_generation_past` (S10.10.5, `tree.word` direct). Batch 43's bug test now cites its issue in its xfail reason: "(See GH #744)". Rows written straight through the test session; no stubs.

Counts: killed 10, standing 0, queued 6, bug 0, still left 0 (16).

Killed: x_oldest_first_key__mutmut_6; x_word__mutmut_1; xǁGraphǁ__init____mutmut_21, 38, 69, 74, 75, 89, 92, 95. All tried on a scratch copy before the proof (note 1): each failed the new tests, the unchanged copy passing and imported from the copy.

Also queued for killed ones (note 3):

- x_word__mutmut_1: `remove:` the `depth: int = 0` default: `word`'s one caller (`Graph.relations`) always passes the depth.

Queued:

- x_ordered__mutmut_7: `equivalent:` `a <= b`: it differs only when `a == b`, where `(a, b)` and `(b, a)` are the same pair (and `check` refuses the same person twice).
- x_couple_key__mutmut_7: `equivalent:` a woman's 1 made 2: only the order the key gives is read (`ui.taxes` sorts by it), and men's 0 still comes first.
- x_oldest_first_key__mutmut_3: `equivalent:` `birthYear or 1`: it differs only for a missing year, whose `birthYear is None` already sorts it last, the same 1 for all of them (or a year 0, which no person has).
- x_oldest_first_key__mutmut_5: `equivalent:` an unknown month 14 for 13: either sorts after the known months 1 to 12.
- x_oldest_first_key__mutmut_7: `equivalent:` an unknown day 33 for 32: either sorts after the known days 1 to 31.
- xǁGraphǁ__init____mutmut_2: `remove:` `self.day`: nothing reads a graph's day (its callers pass the day in and read only the relations).

Proof: donclaudio777/MoolaKata:47061027787, killed 10, survived 6 (the 6 queued above). Its mutate jobs ran 2:08 AM to 3:07 AM (people.n-1, the one change of `ordered`, the last, 58 minutes); the whole run, from 1:48 AM, took 79 minutes.

Doubts:

1. x_oldest_first_key__mutmut_6 survived the existing `test_people_order.py::test_children_are_listed_oldest_first` because its two children born days apart in one month were in name order too; the new test, in `test_people_edges.py` as the coordinator asked, has them in the opposite order. The rule belongs in `test_people_order.py`; a later pass may move it there.
2. A marriage whose end date is the day of a spouse's death leaves a widow(er) in the tree, not an ex (xǁGraphǁ__init____mutmut_75), as batch 42's doubt 2 files it jointly: pinned as is.

## Batch 45

65 survivors in `moolakata/people/tree.py` `Graph.relations` (S10.10.5, S10.10.7: Profile's relationships, nearest first).

Files: `web/server/tests/test_people_edges.py`: helper `_listed` (ego's relations in order: name, key, word, entered, label) and new tests `test_a_persons_relations_are_listed_nearest_first_and_the_entered_ones_marked` (one 24-person tree read from Me: spouse; child, then parents by name, Dad before the older Mum; sister, half-brother; grandson, grandfather; daughter-in-law, great-granddaughter, great-grandfather, mother-in-law, stepson, stepmother; aunt (entered as family too: marked entered), great-great-grandson, great-great-grandfather, niece; both kinds of sister/brother-in-law, stepbrother; cousin; a relative; each with its key, word and entered flag), `test_a_couple_comes_before_children_and_is_entered`, `test_a_widow_lists_her_late_husband_first_and_two_who_died_the_same_day_are_spouses` (S10.10.4.2), `test_one_both_step_parent_and_parent_in_law_is_named_step_parent` (a tie of rank keeps the relation put first), `test_an_entered_relationship_names_one_the_tree_doesnt_once_in_its_own_words` (friend, colleague, family with and without a label; one the tree names keeps its word; one entered twice named once; `tree.Graph` given the rows in both orders, since `graph` reads them with no ORDER BY). Rows written straight through the test session; no stubs.

Counts: killed 48, standing 0, queued 17, bug 0, still left 0 (65).

Killed: xǁGraphǁrelations__mutmut_8, 18, 31, 51, 62, 71, 87, 88, 89, 92, 93, 94, 109, 110, 113, 126, 139, 140, 141, 160, 172, 185, 196, 208, 219, 230, 258, 266, 290, 312, 322, 323, 326, 328, 329, 335, 338, 342, 343, 346, 349, 350, 351, 352, 355, 356, 357, 358. All tried on a scratch copy before the proof (note 1): each failed the two people test files, the unchanged copy passing and imported from the copy; the 17 below survived there too.

Queued:

- xǁGraphǁrelations__mutmut_41: `equivalent:` a parent at rank 2 for 1: rank 1 then holds only "child", which sorts before "parent", and rank 2 only "sibling", which sorts after it, so the order is the same; no put of rank below 2 after it can name a parent (a child or a spouse that is also a parent is an impossible shape).
- xǁGraphǁrelations__mutmut_136: `equivalent:` a cousin at rank 9 for 8: rank 9 holds only "ex-spouse", which sorts after "cousin", and a cousin also an ex-spouse stays a cousin either way (a tie keeps the first); only an ancestor seven generations up who is also a cousin (an ancestor loop, refused by `check`) would differ.
- xǁGraphǁrelations__mutmut_147: `equivalent:` a niece or nephew at rank 7 for 6: "niece-nephew" sorts last in rank 6 and first in rank 7, and a person also put at rank 6 or 7 keeps the same relation either way.
- xǁGraphǁrelations__mutmut_153: `remove:` `if sp not in self._p(ego)`: a parent's spouse who is ego's other parent is already a parent (rank 1, kept over 5), and their children are all ego's siblings, which the step-sibling guard skips; the guard restates both.
- xǁGraphǁrelations__mutmut_165: `remove:` `if sc not in full | half`: a step-parent's child who is a sibling or half-sibling was already put at rank 2 or 3, kept over the step-sibling's 7.
- xǁGraphǁrelations__mutmut_178: `remove:` `if sc not in self._c(ego)`: ego's own child was already put as a child at rank 1, kept over the step-child's 5.
- xǁGraphǁrelations__mutmut_243: `equivalent:` an ex-spouse at rank 10 for 9: rank 10 holds only "relative", which sorts after "ex-spouse", and an ex later reached as a relative stays an ex either way (a tie keeps the first).
- xǁGraphǁrelations__mutmut_276: `equivalent:` a relative at rank 11 for 10: no other relation has rank 10 or 11 but a grandparent or grandchild six or seven generations out, and nothing sorts after a relative but the entered ones (99).
- xǁGraphǁrelations__mutmut_284, 285, 286: `equivalent:` `in_order`'s default `(99, "", 0)` is read only for the entered relations, which all take it alike (the depth `_` is never read), so they sort among themselves by name whatever its values.
- xǁGraphǁrelations__mutmut_293, 294, 295, 296: `equivalent:` the `(False, 0, 0, 0, name)` near key: it is compared only with others of the same rank and key, all of which take it, so only the name decides.
- xǁGraphǁrelations__mutmut_337, 344: `equivalent:` an entered relation's `stored` given as None or False: the loop after marks it entered by its pair, which is always in `stored_pairs` (it is made from the same rows). (`remove:` too: the `True` in the append, or the loop's work for these, restates the other.)

Proof: donclaudio777/MoolaKata:47077848457, killed 48, survived 17 (the 17 queued above). Its one mutate job (65 changes) ran 4:06 AM to 4:58 AM (52 minutes); the whole run, from 3:37 AM, took 82 minutes.

Doubts:

1. Within a rank the order is the key's alphabetical order, not a stated one: children before parents ("child" < "parent"), grandchildren before grandparents, child-in-law before step-parent. Pinned as is: S10.10.7 says only "nearest first". Worth a line there if the owner agrees with it.
2. x_8 (`<=`): where two relations are as near (Mae, Ann's stepmother and mother-in-law), the one put first stands, step-family before in-laws; S10.10.5 doesn't say. Pinned as the code has it.
3. A person entered twice (a friend and a colleague) is named once, by whichever row the database hands back first (`graph` has no ORDER BY): the test accepts either. If the owner wants a fixed choice, or both shown, that's theirs.
4. Not a survivor's, so not counted: Profile shows an ex-spouse twice, as the entered marriage's row (word "spouse", since the tree's "ex-spouse" relation isn't marked entered) and under "Worked Out from These" as ex-husband; likewise a "widowed" relation (the one who died's view). The entered tuple is ("parent", "child", "spouse", "couple") and a marriage's row is never in `stored`. Worth a look.

## Batch 45 follow-up

1. Doubt 3 is a bug. S10.10.6 shows a person's relationships, stored and worked out, on Profile, in the gift plan and on the Gifts screen (*Lisa, your granddaughter*), and S10.10.5 works them out as of a date: what a person is shown is a function of the data and the day. One entered both as a friend and as a colleague is named by whichever row `tree.graph`'s unordered `select(Relationship)` returns first, so the same page can name them differently from one load to the next with nothing changed. No requirement says which of the two words (or both), so the test asserts only that the answer doesn't depend on row order.
   - `bug:` `Graph.relations` names one entered twice (friend and colleague) by whichever row the database returns first (`graph` reads with no ORDER BY). Test `test_people_edges.py::test_one_entered_twice_is_named_alike_whatever_order_the_database_returns_the_rows` (`xfail(strict=True)`; `tree.relations` read twice in one session with SQLite's `PRAGMA reverse_unordered_selects` off, then on, set back off in a `finally`: today friend, then colleague). Which word is meant is the owner's (a fixed choice, or both shown).
2. Doubt 4 is a bug, seen through the routes. S10.10.5's table words a marriage ended by divorce *ex-wife, ex-husband* and one ended by death *widow, widower*; S10.10.6 has Profile list the user's own relationships and then those worked out from them. Jane, who divorced Bart and was married to John when she died: `/ui/api/relationships` gives both marriages' rows, and `/ui/api/profile`'s `relations` gives John as `widower` and Bart as `ex-husband`, each `stored: false`. Profile (`web/ui/screens/profile.js`) words a row by a stored relation of the same person, else by the row's relation, so each row reads "spouse", and both are listed again under "Worked Out from These". The cause: `Graph.relations` marks a relation entered when its key is parent, child, spouse or couple, or a row in `stored` joins the two, but marriages never go into `stored`, so "ex-spouse" and "widowed" are never marked. (A survivor's late husband is key "spouse", so a widow sees him once.)
   - `bug:` Profile shows an ex-spouse, and the widow(er) of a user who died, twice: the marriage's row worded "spouse", and again under "Worked Out from These" as ex-husband / widower (`Graph.relations` never marks an "ex-spouse" or "widowed" relation entered). Test `test_people_edges.py::test_profile_shows_an_ex_or_a_widower_once_worded_for_what_they_are_now` (`xfail(strict=True)`; through `/ui/api/relationships` and `/ui/api/profile`: both rows there, both relations `stored: true` with words widower and ex-husband; fails today at `stored`).

## Batch 46

24 survivors in `moolakata/people/tree.py` `relation_to` (4) and `moolakata/ui/people.py` `_rows` (14), `_rel_out` (6) (S10.10.4, S10.10.6: the people list and a person's relationships).

Files: `web/server/tests/test_people_edges.py`: `sqlalchemy.text` imported; new tests `test_each_persons_relation_to_the_viewer_is_as_of_the_day_asked_today_by_default` (`tree.relation_to` direct: Bo, married to Ann 2000 to 2018, her husband in 2010 and her ex-husband today, keyed by his id; Pal, related to no one, absent), `test_the_people_list_names_each_by_name_with_their_relation_wedding_and_who_added_them` (through `/ui/api/persons`, Zed added before Abe: by name; relation Godmother (entered family's label), none, you, husband, son; wedding on Jane and John; createdBy Jane on those she added, none on users' own persons), `test_a_relationship_reads_its_label_start_and_confirmation_and_is_changed_by_those_in_it` (through `/ui/api/relationships`: a child and a labelled, dated family, neither with a confirmation, whole `access` of those in it; an admin's friendship between two others, read only), and the follow-up's two bug tests (above). Rows through the API, and Jane's death written straight through a test session; no stubs.

Counts: killed 23, standing 0, queued 1, bug 0, still left 0 (24).

Killed: x_relation_to__mutmut_2, 3, 5, 6; x__rows__mutmut_8, 17, 21, 24, 25, 28, 31, 32, 44, 48, 68, 76, 96; x__rel_out__mutmut_19, 20, 54, 67, 70, 71. All tried on a scratch copy before the proof (note 1): each failed the new tests, the unchanged copy passing and imported from the copy; x__rows__mutmut_26 survived there too.

Queued:

- x__rows__mutmut_26: `equivalent:` `s.get(User, p.ownerId) if p.ownerId or True`: with no `ownerId` (a user's own person) `s.get(User, None)` returns None (with an SQLAlchemy warning nothing reads), so `createdBy` is None either way.

Also queued for killed ones (note 3):

- x_relation_to__mutmut_3, 6: `remove:` `relation_to`'s `day`: both callers (`ui/people.py` `_rows`, `education` at line 134) pass none, so it is always today; killed by the direct test of a past day.

Proof: donclaudio777/MoolaKata:47092971960, killed 23, survived 1 (x__rows__mutmut_26, queued above). Its two mutate jobs ran from 5:48 AM: 4 changes to 6:14 AM (26 minutes), 20 changes to 6:37 AM (49 minutes); the whole run, from 5:08 AM, took 89 minutes.

Doubts:

1. The people list's `createdBy` for a user's own person is None (made by `make_user` / the welcome with no owner); pinned as is. Batch 40's doubt 3 says an invited user's person takes the inviter as creator, so the two kinds of users' persons differ there.

## Batch 47

36 survivors in `moolakata/ui/people.py` `_apply` (20), `_rewash` (3), `_relate` (12), `_editable` (1) (S10.10.4, S3.8, S10.8: entering and changing a relationship).

Files: `web/server/tests/test_people_edges.py`: new tests `test_a_relationship_is_added_by_one_in_it_or_an_admin_and_changed_by_either_side` (John refused one between Lisa and Bart, code and words; Jane changes Lisa-mother-of-Jane, where she is the second person, then is refused when the change leaves her out), `test_only_a_family_keeps_a_label_trimmed_and_a_blank_one_is_none` (family "  Godmother " kept trimmed, blank and none give none, a friend's label dropped), `test_a_relationship_is_entered_once_per_pair_relation_and_start` (two parents of one child; friend and colleague on one pair; an undated friend twice refused 409; a couple married twice; one removed and entered again), `test_saving_a_relationship_is_in_its_makers_activity` (`/ui/api/activity`: kind, actor, "Jane saved a relationship"); the two bug tests of batch 46 now cite #748 and #749 (xfail reason and docstring). `web/server/tests/test_people.py`: helper `_losses_each_washed_by_the_others_buy` (Jane and John each sell at a loss the other buys back within 30 days) and new tests `test_a_marriage_entered_or_removed_works_out_both_spouses_wash_sales_again`, `test_a_marriage_changed_to_another_spouse_works_out_the_one_left_outs_wash_sales_too` (changed from John to Lisa, not a user: both losses stand again). All through the API; no stubs.

Counts: killed 26, standing 1, queued 9, bug 0, still left 0 (36).

Killed: x__apply__mutmut_17, 18, 23, 24, 25, 26, 27, 36, 37, 38, 39, 41, 42, 43, 44, 58, 60, 61; x__rewash__mutmut_5, 8, 12; x__relate__mutmut_31, 34, 40, 41; x__editable__mutmut_30. All tried on a scratch copy before the proof (note 1), the unchanged copy passing; the 10 below survived there too.

Standing:

- x__apply__mutmut_62: standing: filter. `Relationship.deleted == false()` in the duplicate check: `_apply` runs only in a user's session (the save), whose Relationship access view leaves out removed rows (`NOT effectiveDeleted`); the removed-then-entered-again case is pinned anyway.

Queued:

- x__apply__mutmut_68: `equivalent:` `(r.fromDate is None) and False` always takes `Relationship.fromDate == r.fromDate`, which SQLAlchemy renders `IS NULL` for None, the same as the `is_(None)` branch (`remove:` too: the conditional restates it).
- x__relate__mutmut_3, 4, 5: `remove:` the new `Relationship`'s `person1Id`, `person2Id` and `relation`: `_apply` sets all three, ordered, before anything reads them.
- x__relate__mutmut_21, 25, 26: `remove:` `fresh=True` in `_relate`: a new relationship has no confirmations to clear, so `confirm` does the same with it or without.
- x__relate__mutmut_35, 39: `equivalent:` the entry's `owner=c.id`: it is the actor too, and Activity's access view lets a user read an entry they made or own (`u.userId IN (actorId, ownerId)`); nothing else reads an Activity's ownerId (`remove:` too).

Proof: donclaudio777/MoolaKata:47109480039, killed 26, survived 10 (the 1 standing and 9 queued above). Its one mutate job (36 changes) ran 7:17 AM to 8:26 AM (69 minutes); the whole run, from 6:49 AM, took 97 minutes. Also pushed to MojoKata/MoolaKata `h1-29-lane-6`.

Doubts:

1. The two wash-sale tests take about 1.1 s each (six trades through the API; batch's peer `test_wash_sales_count_the_spouse_on_the_day_of_the_sale` takes 0.8 s). Both directions of trades are needed: each spouse's loss is stored under its own user, so only both show a skipped user. Counted killed, not `slow:`; say if the owner's one-second bar means queue them.
2. `test_a_relationship_is_entered_once_per_pair_relation_and_start` lets a couple marry twice (two spouse rows, different starts, not overlapping) and a pair be friend and colleague at once: pinned as the code has it, S10.10.4 doesn't say either way.

## Batch 48

41 survivors in `moolakata/ui/people.py` `_relationship_update` (9), `_relationship_delete` (2), `_person_create` (8), `_person_editable` (3), `_person_current` (1), `_person_update` (13), `_person_delete` (5) (S10.10.1 to S10.10.4, S3.8: a person's or relationship's draft save).

Files: `web/server/tests/test_people_edges.py`: new tests `test_a_new_person_of_a_name_here_is_added_once_both_birth_years_tell_them_apart` (Ruth Doe 1950 here: "ruth doe" 1960 added without `differentPerson`; `differentPerson` with no year refused at birthYear, code and words), `test_a_person_renamed_to_a_name_here_is_refused_unless_both_birth_years_tell_them_apart` (Lisa renamed Ruth Doe refused 409 at the name with its words; with birth year 1960, saved), `test_a_removed_person_or_relationship_names_who_removed_it` (`deletedById` of a removed person and relationship, read unscoped), `test_a_marriage_changed_is_confirmed_again_and_one_saved_unchanged_stays_confirmed` (an admin's save of Jane's marriage with its same start keeps it confirmed; a changed start waits for Jane and John). `web/server/tests/test_people.py`: `edit` imported; helper `_janes_loss_and_johns_buy` (the three trades `test_wash_sales_count_the_spouse_on_the_day_of_the_sale` had inline, which now uses it); new tests `test_a_relationship_changed_into_a_marriage_works_out_the_spouses_wash_sales` (friend changed to spouse: Jane's loss washed), `test_a_spouses_death_recorded_or_taken_back_works_out_the_wash_sales_again` (an admin records John's death before the sale: the loss stands; taken back: washed again); the words of both `person-is-user` refusals now asserted in `test_only_the_person_their_creator_or_an_admin_changes_them` and `test_a_person_who_is_a_user_is_never_made_private`. All through the API; no stubs.

Counts: killed 35, standing 0, queued 6, bug 0, still left 0 (41).

Killed: x__relationship_update__mutmut_3, 12, 13, 14, 15, 19, 23, 28, 29; x__relationship_delete__mutmut_1, 5; x__person_create__mutmut_8, 31, 32, 39, 40, 41, 42, 43; x__person_update__mutmut_9, 11, 13, 33, 41, 42, 43, 60, 61, 65, 78; x__person_delete__mutmut_7, 13, 14, 15, 18. All tried on a scratch copy before the proof (note 1), the unchanged copy passing and imported from the copy; the 6 below survived there too, against both files whole. x__relationship_update__mutmut_28 and x__relationship_delete__mutmut_5 were already caught by batch 47's wash-sale tests.

Queued:

- x__person_editable__mutmut_4, 9, 10: `equivalent:` `people.get`'s `need` is only compared with "read", so None, "XXownerXX" and "OWNER" ask for a person the caller may change just as "owner" does (`shape:` too: `need` could be a boolean).
- x__person_current__mutmut_26: `equivalent:` `differentPerson` in an update's current values: `_person_update` never reads it, it matters only to a create (`remove:` too: `PersonRecord` defaults it to False).
- x__person_update__mutmut_80, 82: `equivalent:` a death's rewash given every live relationship instead of the person's: it works out again the wash sales of other married users too, each the same as it was.

Proof: EpiphanySoft/MoolaKata:47129271248, killed 35, survived 6 (the 6 queued above). Its one mutate job (41 changes) ran 9:10 AM to 9:42 AM (32 minutes); the whole run, from 8:39 AM, took 63 minutes. Also pushed to donclaudio777/MoolaKata and MojoKata/MoolaKata `h1-29-lane-6`.

Doubts:

1. S10.10.3 reads "Adding a person whose name matches one already here … shows that person instead"; the code adds one whose birth year differs from theirs (both given) without asking for *a different person*, and lets a rename to such a name through (the clash check and `/persons/clash` both take the birth year, so it looks meant). Pinned as the code has it; the requirement's words may want "a name and birth year".
2. The death test takes about 1.4 s on the shared machine (five saves and reads of positions; its peers 1.1 to 1.5 s). Counted killed, not `slow:`.
3. A user's person's death is recorded by an admin through the Persn save; S10.10.1 doesn't say who records a user's death. Used as the code allows.
