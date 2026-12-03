# Relay progress: settling mutation survivors, lane 10

Lane 5's batches 36 to 42 (docs/relay/batch-N.txt, keeping lane 5's numbers), split off on Dec 3 to run alongside it: area receipts (`receipts/retention.py`, `receipts/worker.py`, `ui/receipts.py`), whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). Its tests go in test files of its own (lane 5 keeps `test_receipts_edges.py` and `test_reading.py`), so the two branches merge cleanly. One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 36

Files: `web/server/tests/test_receipts_retention.py` (new: lane 5's batch 35 is also on
`retention.py`, so `test_retention.py` is left to it; this file imports its helpers).

Counts (34): killed 27, standing 0, queued 7, bug 0, still left 0.

Killed: `x__link__mutmut_22`–`_24` (S14.10.2, S14.10.4: a statement of an account not there
takes Statements' period, and Settings › Storage counts it under Statements in its year);
`x__link__mutmut_87`, `_88`, `_101` (a gift received ends as one given does; one bought after its
occasion's year ends at its purchase); `x_retention__mutmut_17` (a link taken away no longer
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
- `moolakata.receipts.retention.x__link__mutmut_67`: equivalent: `if x.transactionId` before
  `s.get(Transaction, x.transactionId)` gives what `s.get` gives for a null key itself (None,
  with SQLAlchemy's warning, which is no rule the code states), so no output differs.
- `moolakata.receipts.retention.x__link__mutmut_74`: remove: `if txn is not None` restates
  `_transaction`'s own None case, which gives no period and "" too (its end is dropped here).
- `moolakata.receipts.retention.x__link__mutmut_80`: equivalent: with no transaction there is no
  period, so the name is never read, as `_54`.

Queued beside a kill (coordinator's notes, item 3; the kills stand):

- `x_retention__mutmut_72`, `_78`, `_84`–`_86`: remove: an open retention's `category` is read
  by nothing: the tooltip writes "Statements'" itself (`kept_why`), and Settings › Storage counts
  an open file under *later* without a category. Killed by asserting the whole `Retention`.

Proof: `EpiphanySoft/MoolaKata:47069641547`, run success: killed 28, survived 6 (the six queued).
`_67` showed killed there by the warning made an error; that test is gone since (below).

Doubts:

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

Follow-up (the coordinator, Dec 3, settled by batch 37's agent): `x__link__mutmut_67` was killed
only by SQLAlchemy's SAWarning made an error, a library's warning and no rule the code states, so
it moved from killed to queued `equivalent:` and the counts above are corrected. The test written
for it, `test_a_gift_with_no_purchase_is_kept_for_ever_without_asking_the_store_for_none`, is
removed whole: without the warning part it said only that a gift with no transaction is kept for
ever, which `test_retention.py`'s `test_a_gifts_receipt_is_kept_while_it_is_not_given_then_from_its_occasion`
already states.

## Batch 37

Files: `web/server/tests/test_receipts_retention.py` (three tests added; batch 36's gift test
removed, above).

Counts (39): killed 27, standing 0, queued 12, bug 0, still left 0.

Killed: `x_storage__mutmut_31`, `_42`–`_44`, `_46`, `_48`, `_54`, `_64`, `_67`, `_81`–`_85`,
`_94`, `_97`, `_103`, `_106`, `_108`, `_110`, `_116`, `_121`, `_124` (Settings › Storage, whole:
two files in each part, category and year; a file two live receipts share and one two deleted
receipts share count once; a pruned receipt, the first read, counts in no part and the files
pruned before go from 0 to 1; two orphans; the parts add up to the folder);
`x_storage__mutmut_3`, `_5` (counted as of the day asked, a direct call with a later day);
`x_deleted_only__mutmut_6` (a file a pruned live receipt and a deleted one name, once no
unpruned live receipt needs it, is the deleted part's and Prune removes it);
`x_remove_orphans__mutmut_3` (*Remove orphans*, with every file older than the grace, removes
only the file no receipt names, a deleted one's kept).

Queued:

- `moolakata.receipts.retention.x_storage__mutmut_11`: equivalent: `Storage(..., 0)`'s
  `pruned` is overwritten by the count (line 289) before anything reads it.
- `moolakata.receipts.retention.x_storage__mutmut_18`: equivalent: as `_11`.
- `moolakata.receipts.retention.x_storage__mutmut_78`, `_79`, `_80`: remove: `rt.category or
  "Other"` (expired, by category) is never reached: an expired file's period always comes with
  the category that sets it, a category's name (NOT NULL) or Statements (`prunable` has the
  same fallback).
- `moolakata.receipts.retention.x_storage__mutmut_91`, `_92`, `_93`: remove: as `_78`, for a
  file kept until a coming year.
- `moolakata.receipts.retention.x_deleted_only__mutmut_7`: remove: `Receipt.fileId.is_not(None)`
  in `needed` filters nothing: `fileId` is NOT NULL (tables/receipts.py).
- `moolakata.receipts.retention.x_deleted_only__mutmut_19`: remove: as `_7`, in the outer query.
- `moolakata.receipts.retention.x_deleted_only__mutmut_17`: remove: `Receipt.deleted == true()`
  restates `fileId not in needed`: a receipt not pruned, with its file, that isn't deleted is
  one of `needed`.
- `moolakata.receipts.retention.x_deleted_only__mutmut_12`: equivalent: nothing reads
  `deleted_only`'s order: Storage sums it, Prune counts the rows and marks a set of files.

Queued beside a kill (coordinator's notes, item 3; the kills stand):

- `x_storage__mutmut_3`, `_5`: remove: no caller passes `storage`'s `today` (Settings ›
  Storage calls `storage(s, dir)`, and `Context` reads the clock itself); killed by a direct
  call with a later day.

Proof: `EpiphanySoft/MoolaKata:47079141115`, run success: killed 27, survived 12 (the twelve
queued).

Doubts:

- `_3`, `_5` are killed by a direct call passing `today`, a parameter no caller passes (queued
  `remove:` beside); if the owner removes it, that last assertion goes with it.
- `storage`'s `s.scalar(pruned) or 0`: a count is never None, so `or 0` is dead too (not a
  survivor of this batch: `or 1` was, and is killed by the 0 before any prune).
- The pruned receipt is made first so the count reads it first (ids sort by creation; the table
  is WITHOUT ROWID, so a scan is by id); the test asserts that it is the smallest id, so the
  `break` change stays caught.
- No stand-ins: real users, accounts, transactions, uploads and deletes through the routes;
  `mark_pruned`/`remove_pruned` called directly as `test_retention.py` does; stray files and
  file ages (`os.utime`) written on disk. Local tries on a scratch copy of the package
  (PYTHONPATH, `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first and
  the import came from the copy), deleted after: 27 killed, the 12 queued survived.
