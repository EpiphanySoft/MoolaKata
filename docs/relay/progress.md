# Relay progress: settling mutation survivors, lane 10

Lane 5's batches 36 to 42 (docs/relay/batch-N.txt, keeping lane 5's numbers), split off on Dec 3 to run alongside it: area receipts (`receipts/retention.py`, `receipts/worker.py`, `ui/receipts.py`), whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). Its tests go in test files of its own (lane 5 keeps `test_receipts_edges.py` and `test_reading.py`), so the two branches merge cleanly. One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 36

Files: `web/server/tests/test_receipts_retention.py` (new: lane 5's batch 35 is also on
`retention.py`, so `test_retention.py` is left to it; this file imports its helpers).

Counts (34): killed 28, standing 0, queued 6, bug 0, still left 0.

Killed: `x__link__mutmut_22`–`_24` (S14.10.2, S14.10.4: a statement of an account not there
takes Statements' period, and Settings › Storage counts it under Statements in its year);
`x__link__mutmut_87`, `_88`, `_101` (a gift received ends as one given does; one bought after its
occasion's year ends at its purchase); `x__link__mutmut_67` (a gift with no transaction is kept
for ever, its transaction not looked up by a null key: SQLAlchemy's SAWarning, which it says may
become an error, made an error in the test); `x_retention__mutmut_17` (a link taken away no longer
keeps the file: the detail reads retention as the server, unscoped, so the filter isn't the
access view's); `_62`, `_65`, `_68`, `_69` (a document on a checking account is kept while the
account is open, and its tooltip says so); `_72`, `_78`, `_84`–`_86`, `_74`, `_80`, `_112`, `_113`,
`_118`, `_119` (a loan's document, open and then expired, is set by that link, Statements, its
years and as a document: the whole `Retention` asserted, and the expired tooltip's words);
`_92`, `_94`, `_97` (the latest end and the longest period from two records: Jun 2034, "Fuel
keeps receipts 3 years"); `_107` (a period ending today has expired), `_124` (soon from exactly
90 days before; 91 not).

Queued:

- `moolakata.receipts.retention.x__link__mutmut_30`: equivalent: `_deleted` reads the session
  only for a table under a soft-deleting parent, and an account is under none
  (`views.parents` is empty), so its own `deletedAt` is read and `s` never is.
- `moolakata.receipts.retention.x__link__mutmut_54`: equivalent: a record not there (an item,
  expense, gift or donation) has no period, so `retention` returns "forever" before the
  category's name is read.
- `moolakata.receipts.retention.x__link__mutmut_60`: equivalent: an item has no period, so
  `retention` returns "forever" before its end is read; its end (sale, deletion) is worked out
  for nothing while items have no category (S14.10.2, G#675).
- `moolakata.receipts.retention.x__link__mutmut_64`: equivalent: an item's name is never read,
  as `_60`.
- `moolakata.receipts.retention.x__link__mutmut_74`: remove: `if txn is not None` restates
  `_transaction`'s own None case, which gives no period and "" too (its end is dropped here).
- `moolakata.receipts.retention.x__link__mutmut_80`: equivalent: with no transaction there is no
  period, so the name is never read, as `_54`.

Queued beside a kill (coordinator's notes, item 3; the kills stand):

- `x_retention__mutmut_72`, `_78`, `_84`–`_86`: remove: an open retention's `category` is read
  by nothing: the tooltip writes "Statements'" itself (`kept_why`), and Settings › Storage counts
  an open file under *later* without a category. Killed by asserting the whole `Retention`.

Proof: `EpiphanySoft/MoolaKata:47069641547`, run success: killed 28, survived 6 (the six queued).

Doubts:

- `x__link__mutmut_67` is killed by a test that turns SQLAlchemy's SAWarning into an error:
  today `s.get(Transaction, None)` gives None with a warning that it "may raise an error in a
  future release". If the owner reads that as no rule, it is an `equivalent:` instead.
- `x_retention__mutmut_17` isn't a standing filter: the receipt's detail works retention out as
  the server (`scoping.as_server`), so no access view hides a deleted link; the test takes a link
  away through the save and the file is kept for ever.
- `_link`'s gift branch also has `else day` (no transaction), unread for the same reason as
  `_74` (no period); not a survivor of this batch, noted for the area PR.
- No stand-ins. Real accounts, transactions, uploads and links through the routes; gifts and
  links to records not there are written to the database, as `test_retention.py` does, using its
  helpers (`cat`, `kept`, `receipt_on`, `_linked`). Local tries used a scratch copy of the
  package (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed
  first, and the import was checked to come from the copy), deleted after: 28 killed, the 6
  queued survived.
