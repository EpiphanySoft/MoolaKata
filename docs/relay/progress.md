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

Follow-up (the coordinator, Dec 3, settled by batch 38's agent): doubt 3's test leaned on the
count reading the pruned receipt first, and `storage`'s query has no ORDER BY, so no order is
promised. The test now reads Settings › Storage twice, once with SQLite's
`reverse_unordered_selects` on (`in_both_row_orders`, in this lane's file), asserts the two
reads met the receipts in different orders and gave the same result, and no longer asserts the
pruned receipt has the smallest id. Turned round, the pruned receipt is last in one order if
first in the other, so `break` drops files in at least one. Re-tried: `x_storage__mutmut_44`
killed locally and in batch 38's proof (`EpiphanySoft/MoolaKata:47090085264`). The kill stands;
counts unchanged.

## Batch 38

Files: `web/server/tests/test_receipts_retention.py` (four tests added, batch 37's storage
test read in both row orders, above); `web/server/tests/test_receipts_worker.py` (new: the
worker's lock down; `test_reader_worker.py` left alone so no other lane's branch meets it).

Counts (37): killed 27, standing 0, queued 10, bug 0, still left 0.

Killed: `x_prunable__mutmut_17`, `_22` (Prune with Groceries ticked takes its expired files,
not Fuel's expired one nor a Groceries one not yet expired: the count typed matches);
`x_prunable__mutmut_1`, `_4`, `_6` (a direct call: with no category every expired file, the
deleted receipts' only when asked, and one expiring by the day asked on that day);
`x_file_sizes__mutmut_2`, `_3`, `_4`, `_5`, `_7` (Activity's detail holds the bytes of two
files of different sizes, a third file lost from the folder counting none);
`x_remove_pruned__mutmut_15` (the bytes freed are both files', in the same test and the next);
`x_mark_pruned__mutmut_8`, `x_remove_pruned__mutmut_14` (of 16 files, 8 a live receipt still
needs and 8 not, every one not needed is returned and removed whatever order the set gives them;
the first in the removal's sorted order, named again, stays and the rest are freed);
`x_mark_pruned__mutmut_13` (a receipt pruned while another still needed its file keeps that
day and who pruned it when the file goes with a later prune); `x__lock_down__mutmut_6`–`_17`,
`_24` (S9.8.4.2: the roots are the system's seven folders, Python's prefixes and the path's
folders that are there; an empty entry, the current folder, and one not there are none).

Queued:

- `moolakata.receipts.retention.x_prunable__mutmut_24`, `_25`, `_26`: remove: `rt.category or
  "Other"` is never reached: an expired file's period always comes with the category that sets
  it (as batch 37's `x_storage__mutmut_78`).
- `moolakata.receipts.retention.x_remove_pruned__mutmut_8`, `_9`: equivalent: unread text (the
  `unscoped=` reason).
- `moolakata.receipts.retention.x_remove_pruned__mutmut_23`: equivalent: unread text (a log
  line).
- `moolakata.receipts.worker.x_read_frame__mutmut_10`: equivalent: `int.from_bytes`'s byte
  order is "big" when none is given (Python 3.11 on; the project needs 3.14), so no output
  differs.
- `moolakata.receipts.worker.x_write_frame__mutmut_6`: equivalent: as `_10`, for `to_bytes`.
- `moolakata.receipts.worker.x_read_frame__mutmut_15`, `_21`: equivalent: unread text: the
  worker's `main` takes any ValueError as the end (exit 1) and reads no message.

Queued beside a kill (coordinator's notes, item 3; the kills stand):

- `x_prunable__mutmut_1`: remove: no caller uses `deleted`'s default (the prune route always
  passes the body's `deleted`).
- `x_prunable__mutmut_4`, `_6`: remove: no caller passes `today` (as batch 37's `storage`).

Proof: `EpiphanySoft/MoolaKata:47090085264`, run success: killed 28 (the 27 above and batch
37's `x_storage__mutmut_44`), survived 10 (the ten queued).

Doubts:

- `x_mark_pruned__mutmut_8` (`continue` to `break`) shows only when a needed file comes before
  one that isn't in the set `mark_pruned` makes, and string hashing varies by process. With 8 of
  each the change escapes only if all 8 not needed come first: 1 in 12,870 per run. The test
  says so in a comment. A deterministic kill would need the code to go in a set order. The test
  takes about 3 s (24 uploads); fewer files would make it faster but miss more often.
- `prunable`'s `categories is None` ("all when none are") is reached by no caller: the route's
  `categories` is a required list. Not a survivor of this batch; `x_prunable__mutmut_17` is
  killed by the route test as well as the direct one.
- `in_both_row_orders` sets the pragma on each connection that begins a transaction while it
  runs; one pooled connection the OFF pass doesn't use would keep ON, but the server is the
  test's own.
- Stand-ins: the worker test stands in for `sandbox` (Landlock, seccomp, the kernel's), as
  `test_reader_worker.py` does, and sets `sys.path`. Otherwise real users, accounts,
  transactions, uploads and deletes through the routes; `mark_pruned`/`remove_pruned` called
  directly as `test_retention.py` does; a file removed from disk to stand for one lost. Local
  tries on a scratch copy of the package (PYTHONPATH, `web/VERSION`, `docs` and `web/ui`
  linked; the unchanged copy passed first and the import came from the copy), deleted after:
  28 killed (with `x_storage__mutmut_44`), the 10 queued survived.

## Batch 39

Files: `web/server/tests/test_receipts_worker.py` (four tests added: the CSV proposal's trade
columns, the self-test's sockets, the loop on real pipes); `web/server/tests/test_receipts_ui.py`
(new, for `ui/receipts.py`: lane 5 keeps `test_receipts_edges.py`, and batches 40 to 42, on the
same module, can add to it).

Counts (26): killed 21, standing 0, queued 5, bug 0, still left 0.

Killed: `x_handle__mutmut_90`, `_92`–`_96` (S1.3.2: a CSV proposal guesses the action, symbol,
quantity, price and fees only when the job says the account holds instruments, `trades`);
`x_selftest__mutmut_8`, `_10`, `_42` (S9.8.4.2: the self-test's network socket is an internet
one, and a local one is a Unix socket or a pair, either doing: four refusals stood in);
`x_main__mutmut_17`, `_21`, `_22`, `_24`, `_28`, `_29` (the loop opens its two pipes in binary
read and write: real pipe and file descriptors, opened in the mode it asks), `_39`, `_40` (it
lowers its priority by 10 once ready), `_52`, `_57`, `_65` (each job is done on the bytes of the
file sent after it; an empty file and one that never came are both empty: "The file is empty.");
`x__own__mutmut_20` (S9.3: a link the reader doesn't read carries no access; the access check
restating the session's scoping, so tested with the server's session, where a link of Jane's
account is listed for the admin, who reads none of it).

Queued:

- `moolakata.receipts.worker.x_handle__mutmut_69`: equivalent: a thumbnail's media type is only
  told apart as `application/pdf`; "" and "XXXX" both take the image path, and differ only in a
  log line nobody reads.
- `moolakata.receipts.worker.x_selftest__mutmut_9`: equivalent: `socket.socket(AF_INET)` is a
  stream socket already (`SOCK_STREAM` is the type's default).
- `moolakata.receipts.worker.x_selftest__mutmut_16`: equivalent: as `_9`, for `AF_UNIX`.
- `moolakata.receipts.worker.x_selftest__mutmut_15`: equivalent: `socket.socket(SOCK_STREAM)`
  makes the same socket: `SOCK_STREAM` and `AF_UNIX` are both 1 on Linux, so the family it
  passes is `AF_UNIX` and the type its default.
- `moolakata.ui.receipts.x__own__mutmut_3`: remove: `if user_id is not None` guards a None no
  caller passes (`row` and `_links` default `user_id` to None; every caller gives the reader's
  id), and with none `access.perms` finds no row anyway (an access view's `userId` is never
  null), so no output differs.

Proof: `EpiphanySoft/MoolaKata:47096472167`, run success: killed 21, survived 4, timeout 1
(`x_selftest__mutmut_9`, queued: see the doubts).

Doubts:

- `x__own__mutmut_20` is counted killed under the standing access-check kind: in a user's session
  every link listed has a row in `ReceiptLinkAccess` (the session is scoped by that view), so
  `held` is never None there; only the server's session reaches it. If the coordinator reads it
  instead as a guard restating another, it would be `remove:`, but the brief says the access
  check is kept as a second guard.
- `x_selftest__mutmut_9` showed timeout in the proof, not survived. It makes the same socket as
  the code (a stream socket is `socket.socket`'s default type), and it survived locally in seconds,
  so the timeout looks like the shared runner's load, not a catch. It stays queued `equivalent:`.
- Stand-ins: the self-test's kernel refusals (a socket of a refused family, or a pair, raises
  PermissionError; a socket wrapping a descriptor already made is never refused, as
  `socket.socketpair` wraps its two through `socket.socket`); the loop's `_preload` and
  `_lock_down` (as `test_reader_worker.py` does) and `os.nice` (recorded: a real nice can't be
  undone in the test's process); `os.fdopen` maps the fd numbers 0 and 1 to a real pipe and a
  real file and opens them with the real `os.fdopen` in the mode asked. The link test writes its
  Receipt and ReceiptLink rows directly (as `test_access.py` does), with a real user, account and
  transaction through the routes (0.8 s). Local tries on a scratch copy of the package
  (PYTHONPATH, `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first and the
  import came from the copy), deleted after: 21 killed, the 5 queued survived.

## Batch 40

Files: `web/server/tests/test_receipts_ui.py` (four tests added, with a helper writing a
receipt's links).

Counts (34): killed 31, standing 0, queued 3, bug 0, still left 0.

Killed: `x__links__mutmut_40`–`_43`, `_47`, `_48`, `_63`, `_83`, `_100`, `_104`, `_105`, `_154`,
`_155`, `_189`–`_191`, `_210`, `_211`, `_213`–`_215`, `_228` (S9.3: the receipt's dialog, every
field of each link of every kind, as its owner reads it: two transactions, one with no payee
(*Transaction*), an item, two expenses, one with no description (*Expense*), a statement and a
loan's document, a gift, a donation, a tax document named by its issuer; each saved link
carries what its reader may do, the tax document's none); `x__links__mutmut_23`, `_28`, `_31`,
`_76` (a link to a deleted item or expense, to an item in a deleted account, or a deleted
account's statement is left out: the access check restating the session's scoping, so tested
with the server's session, where every link is read); `x_row__mutmut_94`, `_95` (John, reading
Jane's tax book alone, sees its document and is told the receipt is kept with one thing more:
the tax document isn't one of its links counted), `_79`, `_80` (once Jane is deactivated he no
longer reads her user, and its owner is named as ""); `x_row__mutmut_51` (a pruned receipt
says when its file was pruned).

Queued:

- `moolakata.ui.receipts.x__links__mutmut_139`: equivalent: a donation with no organisation
  asks the store for `Organisation` None, which gives None (with SQLAlchemy's warning, no rule
  the code states), as batch 36's `x__link__mutmut_67`.
- `moolakata.ui.receipts.x_row__mutmut_8`: remove: `if user_id` guards a None no caller passes
  (every caller of `row` gives the reader's id), and with None `tags.of` finds none (a tag's
  `ownerId` is never null), so no output differs.
- `moolakata.ui.receipts.x_row__mutmut_99`: remove: `r.filled or "[]"` is never reached:
  `Receipt.filled` is NOT NULL with a default of '[]' (tables/receipts.py).

Proof: `EpiphanySoft/MoolaKata:47105251531`, run success: killed 31, survived 3 (the three
queued).

Doubts:

- `_79`, `_80` lean on a deactivated owner's receipt staying readable to John through the tax
  book she shared (S10.1.7: an inactive user holds nothing, but her grants to others stand);
  the owner's id is still given, only the name is "". If the owner means a deactivated owner
  to be named, that is a rule for the walk, not a kill.
- The four tests take 1.3 to 1.9 s each, mostly setup (accounts, an item and uploads through
  the routes).
- Stand-ins: none. Real users, accounts, transactions, an item and uploads through the routes;
  expenses, an organisation, a gift, a donation, a tax book and its document, and the links are
  written to the database (as `test_receipts_edges.py` does), the share made through the route;
  `mark_pruned` called directly with the clock fixed; the deactivation set on the user's row.
  Local tries on a scratch copy of the package (PYTHONPATH, `web/VERSION`, `docs` and `web/ui`
  linked; the unchanged copy passed first and the import came from the copy), deleted after:
  31 killed, the 3 queued survived.

Follow-up (the coordinator, Dec 3, settled by batch 41's agent): doubt 1 is a bug under R3.14,
#741 (a user made inactive stays named where a record already names them).
`test_a_receipts_owner_made_inactive_is_still_named_where_it_is_read`, in
`test_receipts_ui.py`, is marked `xfail(strict=True)` citing #741: John, reading Jane's receipt
through the tax book she shared after she is made inactive, sees her named as its owner (it
fails on `ownerName` "" today). `x_row__mutmut_79`, `_80` stay killed by batch 40's test, whose
`""` now carries a comment that it goes with #741's fix.

## Batch 41

Files: `web/server/tests/test_receipts_ui.py` (three tests added, batch 40's pruned test
extended, batch 40's follow-up test above, a `frozen` fixture).

Counts (33): killed 26, standing 0, queued 7, bug 0, still left 0.

Killed: `x_detail__mutmut_53`, `_54` (S9.8.1: the dialog says how the receipt was read, by what
engine and when: `reading.save_reading` called directly with the clock fixed); `_80` (a match
names its transaction's payee); `_57`, `_122` (a file kept until Oct 2033, more than 90 days off,
gives that day and no warning); `x__years__mutmut_2`, `_6`, `_7` (a one-year period in the
singular: "Doctor keeps receipts 1 year"); `x_detail__mutmut_104`, `_106`, `_107`,
`x_kept_why__mutmut_2`, `_3` (S14.10.5: a pruned file says "File pruned Mar 1, 2033", with no
tooltip); `x__receipt_current__mutmut_10`, `_11`, `_20` (a save naming only the notes leaves
the tags and Keep as they are; a set of tags changed by what it adds keeps the others);
`x__receipt_update__mutmut_71`, `_72` (an amount typed with a sign is kept unsigned);
`_129`, `_131` (a tag taken away is gone, its row naming the saver as who took it away:
schema.md §4.1); `x__receipt_delete__mutmut_5`, `_9` (S9.7: John, who writes Jane's account
the receipt is kept in, is refused as not its owner, 403 *owner-only*, before the 409 for its
link); `_13` (its row names Jane as who deleted it, schema.md §4.1); `_20`, `_26`, `_27`
(Activity's newest entry: kind `receipt.deleted`, actor Jane, "Jane deleted a receipt").

Queued:

- `moolakata.ui.receipts.x_detail__mutmut_14`: equivalent: unread text (the `as_server`
  reason).
- `moolakata.ui.receipts.x_detail__mutmut_15`: equivalent: unread text, as `_14`.
- `moolakata.ui.receipts.x_detail__mutmut_102`: remove: `r.suggested or "{}"` is never reached:
  `Receipt.suggested` is NOT NULL with a default of '{}' (tables/receipts.py), as batch 40's
  `x_row__mutmut_99`.
- `moolakata.ui.receipts.x_kept_why__mutmut_15`: remove: `or not rt.years` restates the state:
  an until or expired retention always has a period (one of None makes it forever, and periods
  are 1 or more by the category's CHECK and Settings' 1 to 100), and every other state reaching
  that line (forever, open without a document) has none, so `and` gives the same everywhere.
- `moolakata.ui.receipts.x__receipt_update__mutmut_61`: remove: `r.filled or "[]"` is never
  reached: `Receipt.filled` is NOT NULL with a default of '[]'.
- `moolakata.ui.receipts.x__receipt_delete__mutmut_21`: equivalent: an Activity entry's owner is
  read only by Activity's access view, beside its actor (`IN (actorId, ownerId)`), and the one
  deleting a receipt is always its owner, so no one's Activity differs.
- `moolakata.ui.receipts.x__receipt_delete__mutmut_25`: equivalent: as `_21` (the owner left
  out is None).

Proof: `donclaudio777/MoolaKata:47117895217` (the coordinator's instruction, in place of
EpiphanySoft), run success: killed 26, survived 7 (the seven queued).

Doubts:

- `x__receipt_update__mutmut_131` and `x__receipt_delete__mutmut_13` are killed by reading the
  row's `deletedById`, which nothing on screen shows; the rule is schema.md §4.1's ("who; null
  when the server deleted it"), as batch 38 read `filePrunedById`.
- The detail test reads with `reading.save_reading` directly (the reader's own writing of what
  it read), not through a worker process.
- Stand-ins: none. Real users, accounts, transactions, tags, uploads, links, a share and
  deletes through the routes; the category's period set on its row (`test_retention.cat`), the
  tax book and document and the deactivation written to the database as batch 40 did. Local
  tries on a scratch copy of the package (PYTHONPATH, `web/VERSION`, `docs` and `web/ui`
  linked; the unchanged copy passed first and the import came from the copy), deleted after:
  26 killed, the 7 queued survived.

## Batch 42

Files: `web/server/tests/test_receipts_ui.py` (three tests added).

Counts (35): killed 34, standing 0, queued 1, bug 0, still left 0.

Killed: `x__link_create__mutmut_27` (the link names John, who attached it: `linkedById`, a
who-column, notes item 13a); `_39`, `_40`, `_48`–`_51`, `_55`–`_61` (S10.8: John attaching his
receipt to a transaction of Jane's account, shared with him to write, puts "John attached a
receipt to a transaction in Checking" in both their Activity, kind `receipt.attached`, about the
account; once Jane deletes the account, the entry is still hers, which only its owner gives: she
no longer reads the account); `_64`, `_68`–`_78` (one save attaching two receipts tells the
saver's screens of each, `receipt` with its id, to the saver alone); `_8`, `_9`, `_16`, `_17`
(a link of kind item naming a transaction's id: 422 at `itemId`, `id-invalid`, "Not an id of
Item."); `x__link_update__mutmut_2`, `_8`–`_10` (a link changed: 422, no field,
`link-unchanged`, "A link is made or taken away, never changed.").

Queued:

- `moolakata.ui.receipts.x__disposition__mutmut_3`: equivalent: `filename*=utf-8''` for
  `UTF-8''`: an RFC 8187 charset name is read without regard to case, so no browser names
  the file differently.

Proof: `donclaudio777/MoolaKata:47131880081` (the coordinator's instruction, in place of
EpiphanySoft), run success: killed 34, survived 1 (the one queued).

Doubts:

- The owner's kills (`_51`, `_57`) rest on Activity keeping an entry for the account's owner
  after the account is deleted: while it is there she reads it, and the view's subject arm
  shows her the entry anyway. S10.8 names the owner among the people concerned; if the owner
  means an entry about a deleted account to go with it, those two become `equivalent:`.
- The `link-unchanged` message is one no screen sends for (the dialog only makes and takes
  links away); pinned as a refusal's words per the brief's hint.
- Stand-in: the live stream's `publish` recorded (`monkeypatch`, as `test_categories.py`
  does), the save's own `saved` event left out of the assertion as the save's rule. Otherwise
  real users, an account, a share, transactions, uploads, links and the account's delete
  through the routes. Local tries on a scratch copy of the package (PYTHONPATH, `web/VERSION`,
  `docs` and `web/ui` linked; the unchanged copy passed first and the import came from the
  copy), deleted after: 34 killed, the queued one survived.
