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
