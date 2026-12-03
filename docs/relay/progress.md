# Relay progress: settling mutation survivors, lane 3

Areas connector, importers: 45 batches (docs/relay/batch-N.txt), whole functions of about 40 survivors, from the round's starting records (PR #704) at main 62ab54cb. One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_connector.py` (tests `test_a_file_post_refusal_carries_its_code_and_words`, `test_a_file_post_without_a_content_type_is_refused_as_not_multipart`, `test_a_file_posts_parts_are_read_through_their_transfer_encoding`; helper `_request`).

Counts (20): killed 13, standing 0, queued 7, bug 0, still left 0.

Queued (all in `parts`, moolakata/connector/files.py; each checked by hand to give the same result):

- `x_parts__mutmut_7`: equivalent: `headers.get("CONTENT-TYPE")`; Starlette's headers are case-insensitive.
- `x_parts__mutmut_8`: equivalent: default `"XXXX"` for a missing Content-Type; neither it nor `""` starts with `multipart/`, so both are refused the same way.
- `x_parts__mutmut_24`: equivalent: `content-type: ` in the built header; the email parser reads header names case-insensitively.
- `x_parts__mutmut_25`: equivalent: `CONTENT-TYPE: ` in the built header; same reason.
- `x_parts__mutmut_28`: equivalent: `encode("LATIN-1")`; Python's codec names are case-insensitive.
- `x_parts__mutmut_37`: equivalent: `get_param("NAME", ...)`; email's `get_param` compares parameter names case-insensitively.
- `x_parts__mutmut_39`: equivalent: `header="CONTENT-DISPOSITION"`; the header lookup is case-insensitive.

Proof: `EpiphanySoft/MoolaKata:46821632462`, killed 13, survived 7 (exactly the 7 queued).

Doubts:

- `Limit.__init__` mutmut_1/5/6 (its code `"limit"`) are killed by a direct test of `Limit(...).code`, but the route (`connector/routes.py` `post_file`) never reads it: it catches `files.Limit` first and writes the literal `"limit"`. These could be counted `remove:` instead (or the route could use `e.code`). I counted them killed, since `Limit` is a `Refused` and its code is part of what one is.
- `mutate check` needs a local run first in this worktree (no `mutants/` tree), so I skipped it and relied on the proof. The worktree also had no `agents` submodule checked out; I ran `git submodule update --init agents` there (no tracked change).

## Batch 2

Files: `web/server/tests/test_connector.py` (tests `test_a_file_posts_refusals_say_the_size_the_hash_and_the_readers_words`, `test_a_posted_files_import_is_named_recorded_and_told_to_its_owner`; helper `_posting`, a transient Connection and the owner's account, so `files.post` is called directly without a pairing).

Counts (36): killed 30, standing 0, queued 6, bug 0, still left 0.

Queued (all in `post`, moolakata/connector/files.py):

- `x_post__mutmut_4`: equivalent: `db.read(unscoped=None)` for the size read; its only query, `settings.get`, is unscoped by its own statement (`scoping.unscoped`), so the session's scoping can't change it.
- `x_post__mutmut_5`: equivalent: the read's unscoped reason `"XXconnector.files: postXX"`; nothing reads the reason (`scope_server` stores it, only a non-empty check), it is for finding the way round the views in the source.
- `x_post__mutmut_6`: equivalent: the read's reason upper-cased; same reason.
- `x_post__mutmut_58`: equivalent: `sniff(data[:17])`; `receipts.sniff` reads at most the first 12 bytes, so 16 or 17 give the same type.
- `x_post__mutmut_87`: equivalent: the write's unscoped reason `"XXconnector.files: postXX"`; same as mutmut_5.
- `x_post__mutmut_88`: equivalent: the write's reason upper-cased; same as mutmut_5.

Proof: `EpiphanySoft/MoolaKata:46824958613`, killed 30, survived 6 (exactly the 6 queued).

Doubts:

- `post`'s name cut (`[:200]`, mutmut_39) is caught only through a kept statement: `repo.apply_import` cuts the name to 200 again, so on the import path the cut in `post` restates it. Not queued as `remove:` since `_keep` relies on it, but the owner may want one place for the cut.
- mutmut_4 could be read as `remove:` rather than `equivalent:`: the size read needs no unscoped session. I left it `equivalent:`, since server work names why it reads unscoped as a rule (schema.md §7.6), and the reason-text survivors (5, 6, 87, 88) are one question for the whole area: every `unscoped=` reason survives the same way.
- I tried each change before the proof as the coordinator described: a copy of `src/moolakata` in the scratchpad, with `web` and `docs` linked beside it so `paths.root_of` finds `web/VERSION`, put first on `PYTHONPATH`. Its outcomes matched the proof exactly.

## Batch 3

Files: `web/server/tests/test_connector.py` (tests `test_a_posted_file_is_read_as_its_account_owners_file`, `test_a_posted_csvs_mapping_is_its_owners_live_one_for_a_blank_institution_too`; helper `_reading`, which stands in for the reader's `parsing._call`, records each job's op, user and mapping, and answers with a refusal).

Counts (7): killed 5, standing 0, queued 2, bug 0, still left 0.

Queued (both in `_read`, moolakata/connector/files.py):

- `x__read__mutmut_8`: equivalent: unread text, the read's unscoped reason `"XXconnector.files: readXX"`.
- `x__read__mutmut_9`: equivalent: unread text, the read's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46827630055`, killed 5, survived 2 (exactly the 2 queued).

Doubts:

- The two tests call `files._read` directly with the reader faked (`parsing._call`), so they pin whose file a job is and which mapping it carries without starting the worker; the real reading of a posted CSV stays covered by `test_a_posted_csv_is_read_with_the_owners_saved_mapping`.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1); outcomes matched the proof.

## Batch 4

Files: `web/server/tests/test_connector.py` (tests `test_a_kept_statement_is_named_dated_and_covered_by_its_period`, `test_a_statement_is_kept_once_per_account_while_its_import_is_live`; helper `_text_layer`, which stands in for the reader's `parsing._call`, records each job's op and user, answers a text-layer job with `STATEMENT`'s lines and a thumbnail as one that can't be drawn; `import hashlib`).

Counts (38): killed 33, standing 0, queued 5, bug 0, still left 0.

Queued (all in `_keep`, moolakata/connector/files.py):

- `x__keep__mutmut_4`: equivalent: `lines = ""` to start; `lines` is only read for truth (`if lines:` here, in `reading.kept_unread`), where `""` and None are alike.
- `x__keep__mutmut_13`: equivalent: `lines = ""` for a PDF that won't open; same reason. The line also restates the value `lines` already holds when `text_layer` raises (a `remove:` the owner may prefer).
- `x__keep__mutmut_25`: equivalent: unread text, the write's unscoped reason `"XXconnector.files: keepXX"`.
- `x__keep__mutmut_26`: equivalent: unread text, the write's unscoped reason upper-cased.
- `x__keep__mutmut_78`: equivalent: `kept_unread(..., None)`; `kept_unread` takes None as `"text"` (`method or "text"`), so the argument restates its default (a `remove:` the owner may prefer).

Proof: `EpiphanySoft/MoolaKata:46830388142`, killed 33, survived 5 (exactly the 5 queued).

Doubts:

- The two tests call `files.post` directly (via batch 2's `_posting`) with the reader faked, so they pin the kept statement's receipt, import, activity and event without the worker; the real text layer through the route stays covered by `test_a_posted_statement_keeps_its_text_layer_read`.
- mutmut_17 (`receipts.prepared(srv, None, ...)`) is killed only by the thumbnail job's user: with no owner, `prepared` misses the owner's copy but `record` still finds it, so the receipt comes out the same; the worker's per-user isolation (S9.8.4.2) is the rule pinned.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1, copy deleted after); outcomes matched the proof.

## Batch 5

Files: `web/server/tests/test_connector.py` (tests `test_a_pairing_code_is_compact_json_carrying_t_only_for_its_own_certificate`, `test_a_replacement_code_shows_as_out_until_its_connector_pairs`, `test_an_expired_replacement_code_leaves_the_paired_connector_shown` (xfail, the bug below), `test_a_deleted_connector_is_neither_paired_nor_current_in_any_session`; batch 2's `test_a_posted_files_import_is_named_recorded_and_told_to_its_owner` now runs on `frozen_clock` and asserts both connector activity rows whole: actor, subject kind and id, owner, via, detail with `at`).

Counts (35): killed 20, standing 0, queued 15, bug 0, still left 0. One bug found beside the batch (not counted; see below).

Queued:

- `xǁConnectorErrorǁ__init____mutmut_1`: equivalent: unread text, the exception's own text (`str(e)`); the routes answer `e.code` and `e.message`, and `answer_pair` catches it, so it shows only in a traceback.
- `x_decode_code__mutmut_8`, `_12`, `_13`, `_25`, `_29`, `_30`: remove: the server's `decode_code` refusal code; its one caller, `answer_pair`, answers every `ConnectorError` from it as `code-used` with its own words, so `code-invalid` reaches no one (protocol §7: `code-invalid` is the connector's refusal on its own side). `code-invalid` in `ConnectorError.CODES` is also listed in the OpenAPI document though no route answers it.
- `x_decode_code__mutmut_9`, `_14`, `_15`, `_16`, `_26`, `_31`, `_32`, `_33`: equivalent: unread text, `decode_code`'s refusal words, dropped by `answer_pair` as above (the connector's own `decode_code` says the same words to the admin, and its tests pin them).

Bug (found while settling `x_current__mutmut_2`, which is counted killed):

- bug: `manage.current` returns the newest live connector row, and a pairing row stays `pairing` after its code expires, so an expired replacement code (Pair a Replacement…, never used) hides the paired connector in Settings › Connector for good: its lock, reports, Connections, Confirm and Accept (S16.18), until another Pair or Unpair. Test `test_an_expired_replacement_code_leaves_the_paired_connector_shown` (xfail strict).

Proof: `EpiphanySoft/MoolaKata:46833839699`, killed 20, survived 15 (exactly the 15 queued).

Doubts:

- `x_current__mutmut_2` is killed by `test_a_replacement_code_shows_as_out_until_its_connector_pairs`, which pins what the code does: while a fresh replacement code is out, Settings shows the pairing ("code out") over the paired connector. That also hides the paired connector's state for up to 24 hours (S16.18); the owner may want the paired connector shown whatever code is out, which would flip this test and settle the bug too.
- `x_current__mutmut_5` and `x_paired__mutmut_4` (`Connector.deleted == false()`) are the brief's "standing: filter" kind, but I counted them killed: `confirm`, the connector routes and the alerts read these lookups unscoped, where no access view applies, and an unscoped test tells them apart. No code deletes a Connector (pairings end by state), so the test sets `deletedAt` itself.
- `x_encode_code__mutmut_14`/`_16` (JSON with spaces) are killed by pinning the exact code; the protocol says "as a link code is" without naming compact JSON. A code with spaces still decodes on both sides, so the owner may read these as `equivalent:` instead.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; `web/ui` also linked, which the app reads at start; copy deleted after); outcomes matched the proof.

## Batch 6

Files: `web/server/tests/test_connector.py` (tests `test_a_new_pairing_code_withdraws_the_one_out_and_no_other_connector`, `test_the_first_pairing_code_makes_the_link_key_set_by_its_admin`; helper `_admin_id`; `test_a_pairing_code_needs_the_address_and_expires` now asserts the no-address refusal's words).

Counts (31): killed 29, standing 0, queued 2, bug 0, still left 0.

Queued (both in `pair_code`, moolakata/connector/manage.py):

- `x_pair_code__mutmut_15`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: pair codeXX"`.
- `x_pair_code__mutmut_16`: equivalent: unread text, the transaction's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46840959797`, killed 29, survived 2 (exactly the 2 queued).

Doubts:

- `x_pair_code__mutmut_58`/`_59` (`token_urlsafe(None)`, `(25)`) are killed by pinning the secret as 24 random bytes (32 characters); neither protocol document names the secret's size (`links/manage.py` uses 24 too). A longer secret is no less correct, so the owner may read these as `equivalent:` or want the size written into connector-protocol.md §4.1.
- `x_pair_code__mutmut_35`/`_38` (`private_key(..., None)`) are killed only on a server without a link key yet: `by` is read only when the key is first made (protocol §2.2, "makes it at the first pairing"), where it becomes the sealed key's `setById`. `FakeConnector` makes the key unscoped with no one first, so most tests never reach it.
- `x_pair_code__mutmut_45`/`_48` (the `deleted` filter on withdrawn codes) counted killed, as batch 5 did: the transaction is unscoped, so no access view applies; the test sets `deletedAt` itself, since no code deletes a Connector.
- The test calls `manage.pair_code` directly (not the route) to run on `frozen_clock`; the route stays covered by `pair_code(admin)` everywhere else. No stubs.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 7

Files: `web/server/tests/test_connector.py` (test `test_an_ended_pairing_ends_its_own_connections_when_and_by_whom_it_ended`, on `frozen_clock`: a Connection removed through jane's own Remove, a replacement paired by `FakeConnector` from `manage.pair_code`, then `manage.unpair` by the admin; no stubs).

Counts (13): killed 11, standing 0, queued 2, bug 0, still left 0.

Queued (both in `_key_field`, moolakata/connector/manage.py):

- `x__key_field__mutmut_6`: equivalent: default `"XXXX"` for a missing key field; it decodes to 3 bytes and `""` to none, and both callers want 32, so either is refused as `keys-invalid` the same way.
- `x__key_field__mutmut_8`: equivalent: unread text, `ValueError(None)` for the field's name; `answer_pair` catches every `ValueError` from it and answers `keys-invalid` in its own words.

Proof: `EpiphanySoft/MoolaKata:46847564991`, killed 11, survived 2 (exactly the 2 queued).

Doubts:

- `x__end__mutmut_18` (`sealedCredential = ""`) is counted killed by asserting the credential is None after the end, as Remove leaves it (`ui/connections.py` `_connection_remove`). Every reader takes it for truth (`credentialWaiting`, the report's `credential`), so only the stored value differs; the owner may read it as `equivalent:` instead. `x__end__mutmut_25` (`syncAccount = ""`) differs on screen: the accounts API answers `syncAccount` as stored.
- `x__end__mutmut_10` (the `deleted` filter) is killed through the real Remove, which marks the Connection deleted: unfiltered, an end would move its `removedAt`. The transaction is unscoped, so no access view applies (not the standing filter kind).
- Beside the batch: `_end` ends every not-deleted Connection of the connector whatever its state, so a Connection already `removed` but not deleted would get a new `removedAt`. No code makes one today (Remove deletes; only `_end` removes without deleting, and it ends the connector too), so nothing is queued.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 8

Files: `web/server/tests/test_connector.py` (tests `test_a_pairing_records_its_keys_and_when_for_admins_and_answers_with_this_server` (on `frozen_clock`), `test_a_pairing_code_pairs_only_by_its_own_secret_while_its_pairing_is_live`, `test_a_pairing_code_is_refused_from_its_expiry_on` (xfail, the bug below), `test_a_replacement_ends_the_live_paired_connector_and_not_a_deleted_one`; `test_a_pairing_whose_keys_dont_sign_each_other_is_refused` and `test_a_sealing_key_its_identity_key_didnt_sign_is_refused` now assert their refusal's words). No stubs.

Counts (40): killed 34, standing 0, queued 5, bug 1, still left 0.

Queued (all in `answer_pair`, moolakata/connector/manage.py):

- `x_answer_pair__mutmut_8`: equivalent: default `"XXXX"` for a missing code; neither it nor `""` starts `mkp1.`, so both are refused `code-used` in the same words.
- `x_answer_pair__mutmut_60`: equivalent: default `"XXXX"` for a missing signature; it decodes to 3 bytes and `""` to none, neither an Ed25519 signature, so both are refused the same way.
- `x_answer_pair__mutmut_62`: equivalent: `b"XXXX"` for a signature that isn't base64url; like `b""` it verifies nothing.
- `x_answer_pair__mutmut_117`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: answer pairXX"`.
- `x_answer_pair__mutmut_118`: equivalent: unread text, the transaction's unscoped reason upper-cased.

Bug:

- `x_answer_pair__mutmut_140`: bug: `answer_pair` refuses a pairing code only once `codeExpiresAt < now`, so a code still pairs at its expiry instant; a link code (`links/manage.py`), sign-in links, invitations, two-step codes and sessions are all expired from that instant on (`<=`). Test `test_a_pairing_code_is_refused_from_its_expiry_on` (xfail strict). The proof shows this change killed, since the xfail test passes on it (strict XPASS fails).

Proof: `EpiphanySoft/MoolaKata:46856569918`, killed 35, survived 5 (exactly the 5 queued; the 35 are the 34 killed and the bug's).

Doubts:

- `x_answer_pair__mutmut_140` is a one-instant difference (a microsecond window); the owner may prefer to read it as the connector's own rule rather than a bug, which would flip the xfail test to a plain one pinning `<`.
- `x_answer_pair__mutmut_160`, `_161`, `_166`, `_167` (the replaced connector's `_end` by whom and why) were already killed by batch 7's `test_an_ended_pairing_ends_its_own_connections_when_and_by_whom_it_ended`, which postdates the records; no new test for them.
- `x_answer_pair__mutmut_124` and `_151` (the `deleted` filters on the pairing and on the replaced connector) counted killed, as batches 5 to 7 did: the transaction is unscoped, so no access view applies; the tests set `deletedAt` themselves, since no code deletes a Connector.
- The refusal words pinned (`sealing-unsigned`, `keys-unsigned`, `code-used`) are what the connector shows its admin from the server's answer; protocol §7 lists the codes with a gloss but not the words.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 9

Files: `web/server/tests/test_connector.py` (tests `test_a_deleted_connector_is_neither_heard_nor_unpaired`, `test_a_paired_connectors_key_is_found_as_its_action_or_its_status_key`, `test_a_reports_answer_lists_each_connections_own_live_accounts`, `test_unpair_ends_every_live_pairing_and_drops_the_address_awaiting_accept`, `test_confirm_and_accept_are_recorded_for_admins_by_the_admin_who_did_them`). No stubs.

Counts (31): killed 25, standing 0, queued 6, bug 0, still left 0.

Queued (all in moolakata/connector/manage.py):

- `x_confirm__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: confirmXX"`.
- `x_confirm__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.
- `x_accept_address__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: accept addressXX"`.
- `x_accept_address__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.
- `x_unpair__mutmut_4`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: unpairXX"`.
- `x_unpair__mutmut_5`: equivalent: unread text, the transaction's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46869758987`, killed 25, survived 6 (exactly the 6 queued).

Doubts:

- `x_unpair__mutmut_1`, `_2`, `_25`, `_26` (Unpair's default reason, and `_end` by whom and why) were already killed by batch 7's `test_an_ended_pairing_ends_its_own_connections_when_and_by_whom_it_ended`, which postdates the records; no new test for them.
- `x_by_key__mutmut_22`/`_23` (`"XXactionXX"`, `"ACTION"`) are killed by a direct test of `by_key` (notes item 3), but no caller can tell: the one reader, `routes.paired`'s finder and the report route, compares the second value only to `"status"`. shape: the second value could be a `status` boolean, or the routes could test `== "action"` for the action key's calls.
- `x_unpair__mutmut_22` (`newAddress = ""`) is killed by asserting the ended row's stored `newAddress` is None, as batch 7 did for `sealedCredential`. No reader sees it: the view and the alerts read only the live connector (`current`, `paired`), and an ended one never returns. remove: the clearing could go (or stay as tidiness); the owner may read it as `equivalent:` instead.
- `x_unpair__mutmut_11` and `x_by_key__mutmut_8` (the `deleted` filters) counted killed, as batches 5 to 8 did: both lookups run unscoped (the Unpair transaction; the connector routes' finder), where no access view applies; the test sets `deletedAt` itself, since no code deletes a Connector.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 10

Files: `web/server/tests/test_connector.py` (tests `test_a_report_under_either_key_records_what_the_connector_runs_and_where_from`, `test_a_reports_entries_are_each_read_on_their_own_and_each_live_one_answered_whole`, `test_a_reported_message_keeps_200_characters_and_a_sign_in_address_under_2000`). No stubs.

Counts (37): killed 28, standing 0, queued 9, bug 0, still left 0.

Queued (all in moolakata/connector/manage.py):

- `x_apply_report__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: apply reportXX"`.
- `x_apply_report__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.
- `x_apply_report__mutmut_50`: equivalent: default `"XXXX"` for an entry without an id; like `""` it is no Connection's id (ids are `Conn_…`), so both entries are passed over.
- `x_apply_report__mutmut_150`: remove: the `else "?"` for an owner not found; `Connection.ownerId` is a NOT NULL foreign key to User with ON DELETE CASCADE, so `owner` is never None.
- `x_apply_report__mutmut_151`: remove: the `"?"` itself; same reason.
- `x_apply_report__mutmut_160`: remove: `c.settings or "{}"`; settings is NOT NULL with default `'{}'` (and `"{}"` in the entity), and is only written as `json.dumps(...)`, so it is never empty.
- `x__heard__mutmut_6`: shape: `lastAddress is None or knownAddress is None`; the first heard address sets both, and nothing clears either after, so exactly one None never occurs. A CHECK that they are null together would make the shape impossible.
- `x_apply_locked__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: apply lockedXX"`.
- `x_apply_locked__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46878041694`, killed 28, survived 9 (exactly the 9 queued).

Doubts:

- `x_apply_report__mutmut_12`, `x__heard__mutmut_3`, `x_apply_locked__mutmut_12` (protocol recorded as None) are killed by asserting the stored `Connector.protocol`, but no code reads that column (it is not in Settings › Connector's view, and `answer_pair` only writes it too). remove: the column and its writes could go, or the view could show it; the owner may read these as `equivalent:` instead.
- `x_apply_report__mutmut_55`, `_56`, `_134`, `_135` (`state == "removed"`) are killed with a Connection the test sets to `removed` without deleting it. No code makes that shape under a live pairing: Remove (`ui/connections.py` `_connection_remove`) also deletes, and `_end` removes without deleting but ends the connector too. shape: the `state == "removed"` checks restate `c.deleted` for every row code makes; the rule pinned (S18.6.4: a removed Connection is unchanged by a report and named removed) holds either way.
- The first test calls `manage.apply_report` and `manage.apply_locked` directly (as batch 9's tests did) to set the version, protocol and address, including a report from no address (`call.address` is None when the request has no client); the routes stay covered by the existing report tests.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 11

Files: `web/server/tests/test_connector.py` (tests `test_credentials_taken_drop_the_box_and_a_connection_waiting_on_them_is_ok`, `test_a_connector_reaches_only_its_own_live_connections`, `test_only_a_paired_connector_heard_from_is_silent_and_only_past_15_minutes`, `test_a_runs_time_is_kept_in_utc_whatever_the_hosts_time_zone`; fixture `host_in_chicago` (TZ set and `time.tzset()`, as `test_price_sources.py`'s `chicago`); `import time`; `test_a_report_names_its_page_and_the_answer_says_whether_confirmed` now refuses a user name without a password and a 301-character page, and reads a root path and a 300-character page; `test_a_report_keeps_only_what_each_field_can_hold` now asserts last four digits from `"12"`, `"abcd"`, `" 51234 "`). No stubs.

Counts (34): killed 29, standing 0, queued 5, bug 0, still left 0.

Queued (all in moolakata/connector/manage.py):

- `x__last4__mutmut_4`: equivalent: default `"XXXX"` for a missing number; like `""` it isn't digits, so both give None.
- `x_credential_taken__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: credential takenXX"`.
- `x_credential_taken__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.
- `x_sign_in_address__mutmut_2`: equivalent: unread text, the transaction's unscoped reason `"XXconnector.manage: sign in addressXX"`.
- `x_sign_in_address__mutmut_3`: equivalent: unread text, the transaction's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46885232496`, killed 29, survived 5 (exactly the 5 queued).

Doubts:

- `x_silent_for__mutmut_11` (`gap >= 15 minutes`) is killed by pinning the code's own rule, "past the 15 minutes allowed": at exactly 15:00 a connector is not yet silent. S18.5.2 and protocol §4.2 say "hasn't been heard from for 15 minutes", which could be read as silent from 15:00 on (`>=`); a one-instant difference, so I didn't call it a bug as batch 8 did for the pairing code's expiry (there every like check used `<=`; here `ui/deps.py`'s reauth uses `>` too). The owner may flip it.
- `x_silent_for__mutmut_1` (`!= "paired" and lastReportAt is None`) is killed by a direct test (notes item 3), but no caller can tell: the alert reads only `manage.paired`, Settings › Connector only `current` (paired, or a pairing row never heard from), and pairing sets `lastReportAt`, so a paired row always has one. shape: the `lastReportAt is None` check restates that for every row code makes.
- `x__when__mutmut_5` (`astimezone(None)`) is killed only by a direct test of `_when` under a non-UTC host time zone (its docstring: "A run's time in UTC"); through the report it stores the same moment. `_when__mutmut_7`/`_8` (a time without an offset read in the host's time zone) are a real difference on a host not on UTC; CI and this machine run on UTC, which is why they survived.
- `x_connection_of__mutmut_6` (another connector's Connection) is killed by calling `connection_of` with a transient Connector: no code leaves a live Connection under another connector (`_end` removes them all), so through the routes it can't differ. `_7` (deleted, not removed) and `_12`/`_13` (removed, not deleted) are killed through the routes with rows the test sets (`mark_deleted`, `state = "removed"`), as batches 9 and 10 did; Remove does both, so for rows code makes either check restates the other (shape).
- `_page`'s 300-character limit is in no document (S18.11.1 names only an https host and port); pinned as the code has it.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 12

Files: `web/server/tests/test_connector.py` (test `test_a_paired_only_calls_finder_takes_the_status_key_only_where_its_route_allows`), `web/server/tests/test_connections.py` (test `test_a_sealed_box_is_the_protocols_construction_both_ways`). No stubs.

Counts (37): killed 35, standing 0, queued 2, bug 0, still left 0.

Queued (both in moolakata/connector/routes.py):

- `x_paired__mutmut_3`: equivalent: unread text, the finder's unscoped reason `"XXconnector.routes: findXX"`.
- `x_paired__mutmut_4`: equivalent: unread text, the finder's unscoped reason upper-cased.

Proof: `EpiphanySoft/MoolaKata:46892157935`, killed 35, survived 2 (exactly the 2 queued).

Doubts:

- `routes.paired` is called only at import (each route's `@gate.route(paired(...))`), so its records' survivors all survived for that reason: the HTTP tests already pinned the refusals, but the finders they reach were made before any change was in force. I killed them by calling the factory in the test, as each route makes it (`paired()`, `paired(status=True)`), with `signing.Caller` built by hand, rather than taking the standing import-time kind (a `# pragma: no mutate` over the factory). The factory can be run in force, so a direct test is a real kill; the owner may prefer the mark instead.
- `x_paired__mutmut_2` (`unscoped=None`) is killed: a session that neither names a user nor a reason refuses `by_key`'s query (`scoping.Unscoped`).
- `sealed._key`'s label (`_5`, `_9`) is killed by building the box by hand from protocol §4.3 with the label written out, both ways; `seal`/`open_box` round trips alone can't tell, and the browser-made box in `test_app.py` is a browser test, outside the run's fast tests.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 13

Files: `web/server/tests/test_connections.py` (tests `test_a_sealed_box_is_at_least_its_key_its_nonce_and_its_tag`, `test_an_ofx_connections_days_are_1_to_90_and_its_settings_refused_all_at_once`, `test_a_blank_number_of_days_is_refused_not_read_as_the_default` (xfail, the bug below), `test_a_connection_is_its_callers_own_only_while_it_is_live`; `test_anyone_can_see_whether_a_connector_is_paired` and `test_a_connection_needs_a_paired_connector` now assert the connector info whole, paired and not). No stubs.

Counts (40): killed 34, standing 0, queued 5, bug 1, still left 0.

Queued:

- `x_open_box__mutmut_10`: equivalent: unread text, `open_box`'s `ValueError` words; the server's `open_box` is called only by tests (the connector has its own copy, `connector/moolakata_connector/sealed.py`, with its own words).
- `x__check_settings__mutmut_9`: equivalent: `break` for a `days` not given; `days` is the last key of the only shape with a number (`SETTINGS["ofx-direct"]`), so `break` ends the loop where `continue` would.
- `x__check_settings__mutmut_31`: equivalent: `break` after `days` is refused; same reason.
- `x__check_settings__mutmut_34`: equivalent: `break` after `days` is kept; same reason.
- `x__check_settings__mutmut_38`: equivalent: `v not in (None, "XXXX")` for optional text; `""` is a str, so `not isinstance(v, str)` decides alone and the `""` restates it (a `remove:` the owner may prefer).

Bug:

- `x__check_settings__mutmut_8`: bug: `_check_settings` reads a blank `days` (`""`) as not set, so the connector asks for its default 45; R3.11 refuses a blank, never taking it to mean the default (a `days` not given at all stays the default, protocol §6). Test `test_a_blank_number_of_days_is_refused_not_read_as_the_default` (xfail strict). The browser's form sends no `days`, so only an API caller reaches it.

Proof: `EpiphanySoft/MoolaKata:46896655216`, killed 35, survived 5 (exactly the 5 queued; the 35 are the 34 killed and the bug's).

Doubts:

- `x__check_settings__mutmut_119`/`_120` (the problem's own code and words) are killed by a direct test of `_check_settings` (notes item 3): its only callers go through the save, which reads only the refusals (`save.attempt` takes `p.errors` whenever there are any) and answers `save-refused`. remove: the `raise Problem(422, errors[0].code, ...)` restates `errors.refuse_all(errors)`, which could stand in for it.
- `x__mine__mutmut_6`/`_7` (the owner check) are the standing access-check kind, tested in an unscoped session, so counted killed: every caller (`put_credential`, the save's `editable`) reads in the caller's own scope, where `Connection` is per-user (schema.md §7) and another's row is never found.
- `x__mine__mutmut_12`/`_13` (`state == "removed"`) are killed with a row the test sets to `removed` without deleting it, as batches 10 and 11 did; Remove does both, so for rows code makes the two checks restate each other (shape).
- The bug's xfail test asserts only `""`; a `days` of `None` (null) is kept as not set, since the key left out reads the same and protocol §6 gives it the default. The owner may want `null` refused too.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched what I expected: the 5 queued survived, the rest killed.

## Batch 14

Files: `web/server/tests/test_connections.py` (tests `test_a_connection_is_made_with_a_known_driver_a_name_of_1_to_60_letters_and_recorded`, `test_a_connections_name_is_taken_only_by_its_owners_live_connection`; `test_a_connection_needs_a_paired_connector` now asserts the no-connector refusal's field, code and words). No stubs. Merged main's 53667d31 first (notes item 8).

Counts (40): killed 35, standing 2, queued 3, bug 0, still left 0.

Standing (both in moolakata/ui/connections.py, `_make`):

- `x__make__mutmut_61`: standing: filter, `Connection.ownerId == c.id` in the name-taken query; `_make` runs only in the save's transaction, in the caller's own scope, where `Connection` is per-user (schema.md §7) and another's is never found.
- `x__make__mutmut_63`: standing: filter, `Connection.deleted == false()` in the same query; the access view leaves deleted rows out.

Queued (all in moolakata/ui/connections.py, `_make`):

- `x__make__mutmut_64`: remove: the name-taken query's `Connection.state != "removed"` restates `deleted == false()` for every row code makes (Remove does both); on the only shape that tells them apart (removed but not deleted) the table's `unique_live(ownerId, label)` still holds the name, so the save fails as `reference-missing` where the change answers `label-taken`. Removing the clause makes the query match the constraint.
- `x__make__mutmut_70`: remove: `state != "XXremovedXX"`; same reason.
- `x__make__mutmut_71`: remove: `state != "REMOVED"`; same reason.

Proof: `EpiphanySoft/MoolaKata:46903565463`, killed 35, survived 5 (exactly the 2 standing and 3 queued).

Doubts:

- `_mine`'s owner check (batch 13) was an access check in Python, killed in an unscoped session; here the owner and `deleted` terms are filters in a query run in the caller's session, so I took the brief's standing filter kind and wrote no unscoped direct test of `_make` (one would kill both; the owner may prefer that). The new route test still states the rule: another user's name and a deleted Connection's name are free to take.
- `_make`'s "1 to 60 letters" counts characters after trimming (`" J "` is `J`, one letter), as the code has it.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched what I expected: the 5 above survived, the rest killed.

## Batch 15

Files: `web/server/tests/test_connections.py` (test `test_a_connections_change_keeps_its_driver_and_settings_and_records_the_fields_it_changed`, through the save routes; a stale session (`conftest.stale`) for the password-again part). No stubs.

Counts (35): killed 33, standing 0, queued 2, bug 0, still left 0.

Queued (both in moolakata/ui/connections.py):

- `x__connection_current__mutmut_9`: remove: `row.settings or "{}"` in `_connection_current`; settings is NOT NULL with default `'{}'` and only written as `json.dumps(...)`, so it is never empty (as batch 10's `x_apply_report__mutmut_160`).
- `x__connection_update__mutmut_60`: remove: the same `row.settings or "{}"` in `_connection_update`'s address comparison; same reason.

Proof: `EpiphanySoft/MoolaKata:46914654932`, killed 33, survived 2 (exactly the 2 queued).

Doubts:

- `x__connection_current__mutmut_8` and `x__connection_update__mutmut_59` (`row.settings and "{}"`) are real differences, killed: a change that leaves its settings out would merge onto none and be refused, and an OFX change with its address unchanged would ask for the password again.
- The Activity entries are compared as a sorted list (each with actor, subject kind, owner and fields), since four changes in one test may share a millisecond and their ids' order isn't the order they were made; the subject id is the query's filter.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 16

Files: `web/server/tests/test_connections.py` (tests `test_a_removed_connection_ends_then_its_credential_and_its_accounts_sync_gone_and_recorded`, through the save route's delete, with the clock fixed around the Remove; `test_a_connections_sign_in_host_is_its_sign_in_addresss_and_none_without_one`, through the connector's sign-in route and Profile › Connections). No stubs.

Counts (22): killed 21, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.ui.connector.x__host__mutmut_2`: equivalent: `_host`'s `if address` guard; `urlsplit(None).hostname` and `urlsplit("").hostname` are both None, so the guard on its own changes nothing (a `remove:` the owner may prefer, though leaning on `urlsplit(None)` is the less clear code).

Proof: `EpiphanySoft/MoolaKata:46923984326`, killed 21, survived 1 (exactly the 1 queued).

Doubts:

- `x__connection_remove__mutmut_5` (`removedAt = None`) was already caught by test_connector.py's `test_an_ended_pairing_ends_its_own_connections_when_and_by_whom_it_ended` (an earlier batch of this lane, written after the records); the new test states the removal time again, as part of Remove's whole rule.
- `sealedCredential = ""` and `syncAccount = ""` are killed by asserting None in the rows; through the API alone `""` reads the same (`credentialWaiting` false, no sync account shown), so these pin the stored shape, not something a user sees.
- The first proof helper call failed with "the run didn't appear", although the run had started (46923984326, on 5d0e851c): the helper's run list missed it for its 5 minutes. I waited on it with `prove.py ... --run 46923984326` instead. Two "completed" notices for the background wait came early, while the helper was still running; I went by the helper's own exit.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after); outcomes matched the proof.

## Batch 17

Files: `web/server/tests/test_connector.py` (tests `test_settings_connector_without_one_shows_none_locked_and_this_servers_fingerprint`, the whole view with no connector; `test_settings_connector_shows_who_paired_it_and_its_live_connections_whole_in_order_made`, through the pairing, a report and Settings › Connector, with rows set in the test for the order made (`createdAt`), a removed-not-deleted Connection, a live Connection on an ended connector, a deleted account and a second sync account). No stubs.

Counts (40): killed 23, standing 1, queued 16, bug 0, still left 0.

Standing:

- `moolakata.ui.connector.x_view__mutmut_59`: standing: filter, `Connection.deleted == false()` in `view`'s list; it runs in the admin's session, whose access view for `Connection` (access_views `_connection`, admins: `NOT effectiveDeleted`) leaves deleted rows out.

Queued (all in moolakata/ui/connector.py):

- `x_connection_out__mutmut_10`: remove: `c.settings or "{}"`; settings is NOT NULL with default `'{}'` and only written as `json.dumps(...)` (as batch 15's).
- `x_connection_out__mutmut_75`: remove: `c.institutionAccounts or "[]"`; NOT NULL with default `'[]'`, only written as `json.dumps(...)` by the report.
- `x_connection_out__mutmut_64`: remove: `x.get("name", "")`'s default; the report stores every institution account with a `name` (`_short(...) or ""`), so the default is never read.
- `x_connection_out__mutmut_66`: remove: same default; same reason.
- `x_connection_out__mutmut_69`: remove: same default; same reason.
- `x_connection_out__mutmut_14`: equivalent: `manage.ADDRESS.get(c.driver, None)`; for a driver naming no server both look up a key no settings hold (`_check_settings` keeps only its driver's own fields), so `address` is None either way.
- `x_connection_out__mutmut_16`: equivalent: `ADDRESS.get(c.driver, )`; same reason.
- `x_connection_out__mutmut_17`: equivalent: `ADDRESS.get(c.driver, "XXXX")`; same reason.
- `x_connection_out__mutmut_57`: remove: `ownerName`'s `if owner else "?"`; a Connection's owner is always found: a user is never deleted (`_user_delete` refuses), its Connections go with it (`ownerId` CASCADE), and both callers' sessions read the owner (admins read every user, an owner itself).
- `x_connection_out__mutmut_58`: remove: the `"?"` text of that fallback; same reason.
- `x_connection_out__mutmut_100`: equivalent: unread text, the `unscoped=` reason.
- `x_connection_out__mutmut_101`: equivalent: unread text, the same reason upper-cased.
- `x_view__mutmut_38`: remove: `if row.pairedById` guard; every pairing is made by an admin (`manage.pair_code` sets `pairedById=by`), and even without one `s.get(User, None)` finds none (with a warning).
- `x_view__mutmut_109`: remove: `pairedBy`'s `if by`; `by` is always found (pairedById always set, users never deleted, admins read every user).
- `x_view__mutmut_45`: equivalent: `if row.confirmedById` guard; for an unconfirmed pairing `s.get(User, None)` finds none (SQLAlchemy warns, no error), so `confirmedBy` is None either way. A `remove:` the owner may prefer, though leaning on that warning is the less clear code.
- `x_view__mutmut_116`: remove: `codeExpiresAt`'s `if row.state == "pairing"`; `current` returns only a paired or pairing row and pairing clears `codeExpiresAt` (`answer_pair`), so a paired row never has one.

Proof: `EpiphanySoft/MoolaKata:46932659008`, killed 23, survived 17 (exactly the 1 standing and 16 queued).

Doubts:

- `x_view__mutmut_60`, `_65`, `_66` (`Connection.state != "removed"`) are killed with a Connection on the paired connector set to `removed` without deleting it, as batch 13 did; `_end` leaves exactly that shape but only on an ended connector, and Remove does both, so on the shown connector the term restates `deleted == false()` for rows code makes (shape; notes item 3).
- `x_view__mutmut_58` (`Connection.connectorId == row.id`) is killed with a live Connection set onto an ended connector in the test. Code makes that shape only while a replacement code is out (the view shows the pairing row, the live Connections are the paired one's); I didn't use that case since the walk's "Settings › Connector always shows the paired connector" may change what it shows then (the existing `test_a_replacement_code_shows_as_out_until_its_connector_pairs` still asserts `pairing`).
- The order tests set `createdAt` and a second `syncAccount` in the test, so that the order made differs from the order inserted and the two accounts read apart.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 17 above survived, the rest killed.
- The proof helper again printed "the run didn't appear" though the run had started (46932659008, on 1edf9b6b); I waited on it with `prove.py ... --run 46932659008`.

## Batch 18

Files: `web/server/tests/test_brokerage.py` (tests `test_a_positions_figures_start_at_its_whole_shares_and_a_leading_cusip_is_its_name`, through `parse` with a statement `FIGURES` of whole shares before a priced figure, a comma quantity with four figures, a CUSIP-named row of whole figures and a fund of its value alone, plus two direct `_figures_start` checks; `test_a_summary_reads_a_labels_first_figure_signed_from_its_first_150_lines`; `test_a_heading_is_a_line_of_60_characters_at_most_with_no_figures`, direct on `_heading`). No stubs.

Counts (27): killed 22, standing 0, queued 5, bug 0, still left 0.

Queued (all in moolakata/importers/brokerage.py):

- `x__figures_start__mutmut_15`: equivalent: `NUMBER.finditer(line)` from the start, not after a leading CUSIP; the CUSIP is 9 letters or digits then spaces, so no number written with a point or a comma can lie before `after`, and the marks are the same.
- `x__numbers__mutmut_20`: equivalent: `strip("XX()$-XX")`; a raw `NUMBER` matched holds no `X`, so the strip set adds nothing.
- `x__numbers__mutmut_21`: remove: `.replace("$", "")`; `NUMBER` allows a `$` only in the lead (`\(?-?\$?` before the digits), which `strip("()$-")` already takes off, so no `$` is ever left to replace.
- `x__numbers__mutmut_22`: remove: same `.replace("$", ...)`; same reason.
- `x__position__mutmut_1`: equivalent: `group`'s default `"XXXX"`; like `""` it names no cash word, and the one caller (`parse`) always passes `group` (a `remove:` of the default the owner may prefer).

Proof: `EpiphanySoft/MoolaKata:46938355003`, killed 22, survived 5 (exactly the 5 queued).

Doubts:

- `x__heading__mutmut_12`/`_13` (`"XXotherXX"`, `"OTHER"`) are killed only by the direct test of `_heading` (notes item 3): `parse` compares a section only to `"positions"` and `"activity"`, so any other non-None value ends a section the same way. remove/shape: `"other"` could be any marker; the rule pinned is that these headings end the positions or activity.
- The 150-line summary window and the 60-character heading limit are in no requirement (S1.3.3.8 says "the labelled lines near the top"); pinned at their bounds as the code has them.
- `_figures`' rule drops a bare whole quantity on a row of fewer than three numbers (a `12 1,200` row reads as value 1,200 and no quantity), as its docstring says; the test pins that with a value-only row, not with a dropped quantity.
- The first proof helper call again printed "the run didn't appear" though the run had started (46938355003, on aecab295); I waited on it with `prove.py ... --run 46938355003`.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 5 above survived, the rest killed.

## Batch 19

Files: `web/server/tests/test_brokerage.py` (test `test_an_activity_line_is_its_words_before_its_figures_its_kind_its_sign_and_its_symbol`, through `parse` with a statement `CROSSING` whose period runs from December into January, asserting each `Activity` whole: a dividend's starred, dotted, wide-spaced description and its symbol, an interest line's none, lines of no known words read by their sign (negative, exactly 1.00, 0.00), a trade of one figure and no symbol, and a trade's and a read line's descriptions past 200 characters). No stubs.

Counts (31): killed 30, standing 0, queued 1, bug 0, still left 0.

Queued (in moolakata/importers/brokerage.py, `_activity`):

- `x__activity__mutmut_17`: remove: `description`'s `if first else rest`; `figures` is `_numbers(rest)`, the same `NUMBER` over the same text, and the line before returns None when it is empty, so `NUMBER.search(rest)` always finds a figure and the `else rest` is never taken.

Proof: `EpiphanySoft/MoolaKata:46944563140`, killed 30, survived 1 (exactly the 1 queued).

Doubts:

- `x__activity__mutmut_86` (`amount >= 0`) is killed by a 0.00 line of no known words, which reads as a `withdrawal` of `-0.00` (equal to 0, so the totals don't move). I pinned it as the importers' shared rule: OFX (`ofx.py` `BANK_KINDS.get(..., "deposit" if t.trnamt > 0 else "withdrawal")`) and CSV (`csvfile.py`) read a 0 the same way. The owner may rather a 0.00 line be no line (as "a row of 0.00 is no payment" for loans, S1.9, and the walk's zero-amount transfer that counts nowhere); then the test's 0.00 row changes, and it's a `bug:` across all three importers.
- The year rule (mutmut_3: a December line on a January statement is the year before) is `statements._year_for`'s, shown through this importer's own `period_end`; no requirement states it beyond S1.3.3.8's dated lines.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_17` survived, the rest killed, as the proof shows.

## Batch 18 follow-up

`_figures` dropping a bare whole quantity on a row of fewer than three numbers is a **bug**: `bug:` `Bond Fund 12 1,200.00` reads as value 1,200.00 with no quantity, where it should be quantity 12 and value 1,200.00. Against the importer's own rule: `_figures_start` puts "the whole numbers just before" the first point-or-comma figure among the figures on purpose ("a quantity of whole shares"), and they are read so on a row of three (`ABC ACME CORP 10 230.00 2,300.00`, quantity 10) and with a point on a row of two (`Bond Fund 12.000 1,200.00`, quantity 12.000); `_figures`' filter, meant for a fund's name (*2045*), then drops them on a row of two. Against S1.3.3.8.2: a position's quantity is read and checked against what MoolaKata holds, so a dropped quantity leaves the holdings check without one. A name's own number never reaches the filter by that path (`_figures_start` keeps a number with words after it in the name: `Target 2045 Fund 1,200` still reads value alone); the filter is still needed for a name line with no point-or-comma figure (`Vanguard Target Retirement 2045 Trust`, the first line of a two-line row). Test: `test_a_rows_whole_shares_beside_its_value_alone_are_its_quantity` in `web/server/tests/test_brokerage.py`, `xfail(strict=True, reason="mutation bug: ...")`, failing today on the quantity (None for 12).

## Batch 20

Files: `web/server/tests/test_brokerage.py` (the Schwab test also asserts `institution`; tests `test_a_positions_name_its_line_above_and_the_heading_over_it_are_read_with_its_figures`, through `parse` with a statement `NAMES`: a CUSIP alone and a symbol alone over their figures, a CUSIP over a name line, a 130-character name, a cash heading over rows of their own symbols, and a 121-character heading whose *Cash* falls past its 120th character; `test_the_cash_lines_totals_add_every_line_of_each_kind`), `web/server/tests/test_importers.py` (`test_a_csv_that_cant_be_read_says_why` now asserts both refusals' whole text; tests `test_a_file_with_a_nul_in_its_first_4096_bytes_is_not_text`, `test_a_file_looks_like_a_csv_when_the_last_two_of_its_tables_first_ten_lines_are_split`, `test_a_csvs_delimiter_is_a_comma_a_semicolon_or_a_tab_from_its_first_8192_characters`, the last direct on `_table`). No stubs.

Counts (40): killed 30, standing 0, queued 10, bug 0, still left 0.

Queued:

- `brokerage.x_parse__mutmut_23`: equivalent: `section = ""` to start; `section` is only compared to `"positions"` and `"activity"`, so `""` and None both read no section.
- `brokerage.x_parse__mutmut_24`: equivalent: `pending = ""` to start; `pending` is only tested for truth before it is set, and the heading that opens the positions resets it to None anyway.
- `brokerage.x_parse__mutmut_25`: equivalent: `group = None` to start; no row is read before a heading opens the positions, and that heading sets `group = ""`, so the first value is never read.
- `brokerage.x_parse__mutmut_26`: equivalent: `group = "XXXX"` to start; same reason.
- `brokerage.x_parse__mutmut_34`: equivalent: a heading resets `group` to `"XXXX"`; `group` is only searched for a cash word (`CASH`), which `"XXXX"` holds no more than `""`.
- `brokerage.x_parse__mutmut_40`: equivalent: a total line sets `pending = ""` for None; `pending` is only tested for truth.
- `brokerage.x_parse__mutmut_48`: remove: `label`'s `if figures else line`; a line of no figures sets `pending` and continues before `label` is read, so the `else line` is never used.
- `brokerage.x_parse__mutmut_70`: equivalent: a row sets `pending = ""` for None; same as `_40`.
- `csvfile.x_decode__mutmut_9`: equivalent: `"UTF-8-SIG"`; Python's codec names are case-insensitive.
- `csvfile.x_decode__mutmut_11`: equivalent: `"CP1252"`; same reason.

Proof: `EpiphanySoft/MoolaKata:46951953463`, killed 30, survived 10 (exactly the 10 queued).

Doubts:

- `x_parse__mutmut_51` (`pending = line[:120]`) is killed only through a heading: a name taken from `pending` is cut to 120 again at `_position(label[:120], ...)`, so only `group` (a heading over rows of their own symbols) reads the uncut `pending`. The test pins that a heading of 121 characters whose *Cash* lies past the 120th is not a cash heading. The owner may rather call the cut on `pending` a restatement for names (shape: one cut for names and headings).
- `x_parse__mutmut_93` (`_activity(..., None, ...)`) was already killed by batch 19's December-into-January test; counted killed here.
- The bounds pinned (a NUL in the first 4096 bytes, the first 64 KiB looked at, the first ten lines of the table, the delimiter guessed from the first 8192 characters) are the code's; no requirement states them. The CSV requirement is cited as S1.3.2, as the file's other tests do.
- A file split by a pipe reads as one column (the delimiter is a comma, a semicolon or a tab, a comma when none is found); pinned as the code has it.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 10 above survived, the rest killed.

## Batch 21

Files: `web/server/tests/test_importers.py` (tests `test_a_csvs_header_is_the_first_of_its_first_15_rows_of_two_cells_one_naming_a_date`, direct on `header_row`; `test_a_proposal_guesses_trade_columns_only_for_an_account_that_holds_instruments`, the whole mapping with and without `trades`; `test_a_proposals_preview_is_its_first_eight_rows`; `test_a_proposals_date_format_is_read_from_the_rows_that_reach_the_date_column`; `test_a_semicolon_csv_is_read_by_its_own_delimiter`, through `propose` and `read`; `test_a_blank_line_after_a_csvs_first_row_ends_its_rows`; `test_an_amount_with_anything_but_its_figure_left_is_refused`; `test_amounts_as_banks_write_them` gains `12.00 USD`, `1 234.56`, `-` and `--`; `test_a_csv_that_cant_be_read_says_why` pins the empty file's whole text; `test_a_mapping_names_each_column_it_lacks_at_its_field` gains a credit column alone; `test_a_csv_proposal_with_an_amount_column_drops_debit_and_credit` gains an amount beside a debit alone and a credit alone). No stubs.

Counts (29): killed 28, standing 0, queued 1, bug 0, still left 0.

Queued (in moolakata/importers/csvfile.py, `amount`):

- `x_amount__mutmut_35`: shape: `(t.startswith("(") or t.endswith(")"))`; only a lone bracket (`(12.00` or `12.00)`) tells the two apart, and the code reads it as +12.00 (the strip takes the bracket off, the sign stays). No file is known to write one; the owner may rather refuse a lone bracket as not an amount (then today's +12.00 is a `bug:`), which makes the shape impossible.

Proof: `EpiphanySoft/MoolaKata:46959044316`, killed 28, survived 1 (exactly the 1 queued).

Doubts:

- `x__rows__mutmut_2` and `_11` (`blank` starting True, or set to None after a row) were already killed by batch 20's `test_a_csvs_delimiter_is_a_comma_a_semicolon_or_a_tab_from_its_first_8192_characters` (`_table(...)`'s gaps `[False, False]`); counted killed here. Through the callers they can't matter: `_body_end` reads gaps from `header + 2` on, so the first row's gap is never read (shape/remove: the starting value is unread).
- `x_propose__mutmut_1` (`trades=True` by default) is killed by calling `propose(data)` in the test (notes item 3); its one caller, `receipts/worker.py`, always passes `trades`, so the default is read only by tests (remove: the default).
- `check_mapping` accepts a debit or a credit column alone, though its message reads "or the debit and credit columns"; pinned as the code has it.
- Not a survivor of this batch, but seen: `amount("4,50")` reads 450, a European decimal comma without a thousands group (only `1.234,56` is read that way). A semicolon-split European file would read its small amounts 100 times too big. Possibly a bug for the coordinator to weigh.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_35` survived, the rest killed, as the proof shows.

## Batch 22

Files: `web/server/tests/test_importers.py` (`test_csv_option_rows_are_contracts` now asserts the option refusal's whole text; `test_a_csv_that_cant_be_read_says_why` pins "The file has no rows below its header." whole; tests `test_a_csvs_rows_are_read_oldest_first_by_their_first_and_last_dates_then_their_balances`, `test_a_bank_csvs_rows_are_read_whole`, `test_a_trade_historys_rows_are_read_whole`, each asserting `read`'s `Row`s whole (and the trade history's `Security`s); `test_an_action_column_names_a_rows_kind_without_a_symbol_column` and `test_a_comma_that_cant_group_thousands_is_the_decimal_point`, both `xfail(strict=True)`). No stubs.

Counts (88): killed 84, standing 0, queued 3, bug 1, still left 0.

Queued (in moolakata/importers/csvfile.py, `read`):

- `x_read__mutmut_175`: equivalent: `symbol = ""` for the account's own currency; after it `symbol` is only tested for truth and looked up in `out.securities` (which never holds `""`), and `occ_symbol("")` is None, so `""` and None read the same.
- `x_read__mutmut_178`: remove: the `if mapping.get("symbol")` on `option`; without a symbol column `cell` gives None, and `occ_symbol(None)` is None.
- `x_read__mutmut_336`: equivalent: `len(out.rows) >= 1`; a single row is its own first and last (equal dates) and `_newest_first` finds no pairs, so it is never reversed. The guard is still needed against an empty file.

Bug:

- `x_read__mutmut_187`: bug: a mapped action column is ignored unless a symbol column is mapped too; an account that holds instruments, its file mapped with an action (Type) and no symbol column, reads `Interest` as a deposit and `Foreign Tax Paid` 3.10 as a deposit of +3.10, where the same rows in a file with a symbol column (its cells blank) read as interest and as foreign tax of -3.10 (`test_a_cash_foreign_tax_row_is_money_out`). S1.3.2 asks the owner for the action column for such an account; a column they named shouldn't be dropped by whether another was. Test: `test_an_action_column_names_a_rows_kind_without_a_symbol_column` (the mutant is killed by it: the strict xfail passes on the mutant). The UI offers the action only for an account that holds instruments, so a bank account's mapping never carries one.

Proof: `EpiphanySoft/MoolaKata:46966003034`, killed 85, survived 3 (exactly the 3 queued; the 85 include `_187`, counted as the bug).

Doubts:

- `x_read__mutmut_16` (`or "XX,XX"`) is killed by reading with a mapping whose delimiter is None or missing (it reads by commas). The UI always sends the proposal's delimiter back, but the mapping route takes any dict (`MappingIn.mapping: Loose`) and saved mappings are read as stored, so the default is reachable through the API; pinned. The owner may rather refuse a mapping without one (R3.11), then it's a `remove:`.
- A blank amount cell (and a short row's missing one) reads as a $0 row, kind `withdrawal`, as a 0.00 line does (notes item 11); the option test's `Assigned` row relies on it. A row's memo is `""` for a blank cell and None past a short row's end; pinned as the code has it.
- `x_read__mutmut_12` to `_15` were already killed by batch 21's semicolon test; counted killed here.
- The order test's fourth file (dates 09-02, 09-01, 09-02) is out of date order; it is the only shape that tells `rows[0]` from `rows[1]`/`rows[-2]` (`_346`, `_347`). A file sorted by posting date while showing the transaction date can be so.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_175`, `_178` and `_336` survived, as the proof shows.

## Batch 21 follow-up

`amount("4,50")` reading 450 is a **bug**: `bug:` a comma that can't group thousands (not followed by exactly three digits) is dropped, so `4,50` reads 450 and `-1234,5` reads -12345, where each can only be a decimal comma: 4.50 and -1234.5. Against the importer's own rule: `amount` reads a decimal comma (`1.234,56` is 1234.56, its docstring and `test_amounts_as_banks_write_them`), and `_table` reads semicolon-split files, the form a decimal-comma locale writes; such a file's amounts under 1,000 then read 100 times too big (or 10 times, for one decimal), while its larger ones read right. Against S12.18.2 (amounts as typed): commas are dropped only "where they group thousands", and anything else refuses the whole value, never a part; so even read as a US amount, `4,50` is not 450. Either 4.50 or a refusal is right; the test states 4.50, the reading `1.234,56` already implies. `1,234` (a comma before exactly three digits) stays 1234. Test: `test_a_comma_that_cant_group_thousands_is_the_decimal_point` in `web/server/tests/test_importers.py`, `xfail(strict=True, reason="mutation bug: ...")`, failing today on 450.

## Batch 23

Files: `web/server/tests/test_importers.py` (tests `test_an_option_rows_action_names_its_trade_or_its_end_in_any_brokers_words`, a file of option rows written as Schwab and Fidelity write them: `Buy to Open`, `YOU BOUGHT OPENING TRANSACTION`, `Sell to Close`, `YOU SOLD CLOSING TRANSACTION`, `Bought To Close`, `Expired`, `Exercised`; `test_an_option_rows_action_that_names_no_side_is_refused` (`Closing Transaction`); `test_a_single_days_rows_whose_balances_chain_both_ways_keep_their_order` (a +5.00 and a -5.00 whose balances chain up and down alike); `test_only_neighbouring_rows_that_both_have_a_balance_chain` (a last row without a balance); and the Batch 22 follow-up's `test_a_bank_row_without_an_amount_is_refused_naming_it`, `xfail(strict=True)`, below). No stubs.

Counts (40): killed 36, standing 0, queued 4, bug 0, still left 0.

Queued (all in `_option_kind`, moolakata/importers/csvfile.py, line 383, `a = " ".join((action or "").lower().replace("-", " ").split())`):

- `x__option_kind__mutmut_3`: equivalent: `"XX XX".join(...)`; `a` is only searched for lower-case words with no space, hyphen or upper-case X in them, so what joins the words can't make or break a match.
- `x__option_kind__mutmut_10`: equivalent: `action or "XXXX"`; a missing action (no action column, or past a short row's end) reads `xxxx`, which holds none of the words, as `""` doesn't: refused the same way.
- `x__option_kind__mutmut_11`: equivalent: `.replace("XX-XX", " ")`; after `lower()` it never matches, so hyphens stay, and a hyphen, like a space, is in none of the words; same reason as `_3`.
- `x__option_kind__mutmut_12`: equivalent: `.replace("-", "XX XX")`; same reason as `_3`. (The whole normalising could be `(action or "").lower()`: a `remove:` for the owner, if wanted.)

Proof: `EpiphanySoft/MoolaKata:46975507835`, killed 36, survived 4 (exactly the 4 queued).

Doubts:

- `x__newest_first__mutmut_1`, `_6`, `_10`, `_12`, `_14` and `_17` are killed by batch 22's `test_a_csvs_rows_are_read_oldest_first_by_their_first_and_last_dates_then_their_balances` (its same-day pair that chains up); counted killed here. `_3`, `_4`, `_5` (which neighbours are chained) take the balance-less row, `_8` and `_11` (`down`) the both-ways pair.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_3`, `_10`, `_11` and `_12` survived, the rest killed.

## Batch 22 follow-up

A blank amount on a bank row reading as a $0 withdrawal is a **bug**: `bug:` a CSV row of an account's cash (a bank file, no symbol column) whose amount cell is blank, past a short row's end, or whose debit and credit are both blank, is read as a $0 transaction of kind `withdrawal`. R3.11: a blank is never taken to mean none or the default, and is refused; the owner's ruling (notes item 11) keeps a **written** 0.00 as a $0 transaction, which a blank is not. S1.3.2 reads a bank row's kind from its amount's sign (a deposit above 0, a withdrawal otherwise), and a blank has no sign, so the `withdrawal` is invented. Right: the file is refused naming the row (`Row n: ...`), as an amount that doesn't read already is; passing the row over, as a row without a date is, is the owner's alternative (a bank's dated balance-only line, *Beginning balance*, would then read without refusing the file). Not a bug for an instrument's row: an option's end (`Assigned`, `Expired`, `Exercised`, S3.2.1) and shares or coins moved write no amount and move no cash (S1.3.2), so `test_csv_option_rows_are_contracts`' blank `Assigned` stays right; a blank buy's or sale's amount may want the same refusal (not pinned). Test: `test_a_bank_row_without_an_amount_is_refused_naming_it` in `web/server/tests/test_importers.py` (three files: blank, missing, debit and credit blank), `xfail(strict=True, reason="mutation bug: ...")`, each failing today on the $0 withdrawal. The fix also changes `test_a_bank_csvs_rows_are_read_whole` (batch 22), which pins the `Pending` (blank) and `Short` (missing) rows as $0 withdrawals: those two rows go to the new test's side, and whatever mutants they killed there need the fix's own check.

## Batch 24

Files: `web/server/tests/test_importers.py` (test `test_a_trade_rows_action_that_names_no_kind_reads_as_cash_by_its_amounts_sign`: a trade history whose rows' actions are `Journal` (1.00, 0.00, and -0.01 with a symbol) or blank (25.00), asserting `read`'s `Row`s whole: deposits above 0, withdrawals at 0 and below, no security). No stubs.

Counts (9): killed 8, standing 0, queued 1, bug 0, still left 0.

Queued (in `_kind`, moolakata/importers/csvfile.py, line 395, `a = (action or "").lower()`):

- `x__kind__mutmut_4`: equivalent: `action or "XXXX"`; a missing action reads `xxxx`, which holds none of `ACTIONS`' words, as `""` doesn't, so both fall to the amount's sign (same as batch 23's `x__option_kind__mutmut_10`).

Proof: `EpiphanySoft/MoolaKata:46984169735`, killed 8, survived 1 (exactly the 1 queued).

Doubts:

- A row of an instrument whose action names no known word (`Journal` of shares, `Cash in Lieu`, a broker's own word) reads as a cash deposit or withdrawal with no security (its quantity is kept on the row, its symbol dropped); shares moved by such a row are lost without a word. Pinned only for a row with no quantity; whether such a row should be refused naming its action is the owner's to weigh, not a survivor of this batch.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_4` survived, as the proof shows.

## Batch 25

Files: `web/server/tests/test_importers.py` (helpers `_broker`, a broker's OFX file of the rows given, and `_sec`; tests `test_an_ofx_brokers_cash_rows_are_read_whole` (an `INT` row with payee, memo and a late-evening time, and `OTHER` rows of 0.50, 0.00 and -3.00), `test_an_ofx_brokers_trades_are_read_whole` (a buy to open with commission and fees, a buy with fees alone, a sale with commission alone, a sale with neither; rows whole), `test_an_ofx_brokers_income_and_other_actions_name_their_security` (a short-term gain, a reinvested long-term gain, shares moved in, a 3-for-2 split, a split of denominator 0, a return of capital, an expense; rows whole), `test_a_rows_date_is_the_one_written_whatever_its_fitid_holds` (`xfail(strict=True)`, the bug below); and the Batch 24 follow-up's `test_a_row_moving_shares_whose_action_names_no_kind_is_refused_naming_it`, `xfail(strict=True)`). No stubs.

Counts (77): killed 75, standing 0, queued 0, bug 2, still left 0.

Bug (in `RawDates`, moolakata/importers/ofx.py, reached by `_inv_row` lines 244 and 252):

- `x__inv_row__mutmut_20`, `x__inv_row__mutmut_38`: bug: a FITID written with an entity (`C&amp;1`) misses its raw date, so the row's date is ofxtools' UTC one, moved to the next day for an evening time (S14.9.3: never moved by a time zone). `RawDates` keys the raw dates by the tree's text (`C&amp;1`), the row looks them up by ofxtools' converted FITID (`C&1`), and only then falls back to `_day(converted)`; the mutants pass None for that fallback, and only this case reaches it. Right: the date as written. Test: `test_a_rows_date_is_the_one_written_whatever_its_fitid_holds` (a cash row and a buy), `xfail(strict=True, reason="mutation bug: ...")`, failing today on Jan 3 and Jan 6. The same lookup serves bank and card statements (`_bank`). Once fixed (the tree's FITID unescaped as ofxtools does), the fallback is never reached for a row, and these two mutants become `remove:` (the `converted` argument for rows).

Proof: `EpiphanySoft/MoolaKata:46991936614`, killed 75, survived 2 (exactly `_20` and `_38`, the bug's).

Doubts:

- The split of denominator 0 (`_251`) is pinned as read with no ratio rather than refusing the file, as the code has it; the owner may rather refuse it (R3.11: a ratio that can't be is not read as none), which would make it a `bug:`.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_20` and `_38` survived, the rest killed.

## Batch 24 follow-up

A row of a trade history that names an instrument and a quantity, whose action names none of `ACTIONS`' words (`Journal`, `Cash in Lieu`, a broker's own word) or is blank, is a **bug**: `bug:` it is read as a cash deposit or withdrawal by its amount's sign, its symbol dropped (`security=None`), so the shares it moved never reach the account's lots, without a word. S1.3.2: for an account that holds instruments the action is the column that says what a row does, and shares moved in or out move no cash; here the shares are dropped and any amount is taken as cash moved. R3.11's spirit: nothing is guessed silently; the importer already refuses, naming the row, an option's row whose action doesn't say whether it opens or closes (S3.2.1), and a share's row is the same case. Right: the file is refused, naming the row and its action (for example "Row 2: XYZ's action Journal doesn't say what it does with the shares ... Record it on Positions, or fix the file's action"). Scoped to rows with a quantity: a row naming an instrument with no quantity (batch 24's `Journal,XYZ,-0.01`, a `Cash in Lieu` written without one) moves only cash, which the sign reads right, though its symbol is still dropped; refusing those too is the owner's alternative (then batch 24's test's third row moves to this test's side). Test: `test_a_row_moving_shares_whose_action_names_no_kind_is_refused_naming_it` in `web/server/tests/test_importers.py`, parametrized over `Journal` of 10 shares, `Cash in Lieu` of 0.5 for 12.34, and a blank action of 5 shares, `xfail(strict=True, reason="mutation bug: ...")`, each failing today (read as a $0 withdrawal or a 12.34 deposit, no security). Worth checking with the fix: Schwab's `Spin-off`, `Stock Merger`, `Mandatory Reorg` and `Long Term Cap Gain` name none of the words either.

## Batch 26

Files: `web/server/tests/test_importers.py` (tests `test_a_file_is_ofx_by_its_header_or_its_ofx_tag_in_its_first_2048_bytes`, `test_an_ofx_dates_day_is_its_first_eight_digits_as_written`, `test_an_ofxtools_time_is_read_as_its_day`, `test_an_ofx_statements_period_and_balance_are_on_the_days_written` (evening DTSTART, DTEND and DTASOF), `test_rows_sharing_a_fitid_are_each_on_their_own_day` (two rows of one FITID, evening times), `test_an_ofx_card_statement_is_read_as_a_cards` (bank.ofx rewritten as a CCSTMTRS); `test_an_ofx_file_of_no_statement_or_of_several_is_refused` now asserts both refusals' whole text). No stubs.

Counts (38): killed 30, standing 0, queued 7, bug 1, still left 0. Every outcome here is **proof pending** (see Proof): the counts are from local tries.

Queued (moolakata/importers/ofx.py):

- `x_looks_like_ofx__mutmut_6`: equivalent: `decode("latin-1")` without `"replace"`; latin-1 decodes every byte, so no error handler is ever used.
- `x_looks_like_ofx__mutmut_9`: equivalent: `"LATIN-1"`; codec names are looked up case-blind, the same codec.
- `x_looks_like_ofx__mutmut_10`: equivalent: `"XXreplaceXX"`; the error handler is looked up only on an error, and latin-1 never has one (same as `_6`).
- `x_looks_like_ofx__mutmut_11`: equivalent: `"REPLACE"`; same reason as `_10`.
- `x__raw__mutmut_3`: equivalent: `text or "XXXX"`; a missing text reads `XXXX`, four characters and no digits, refused as no date as `""` is.
- `xǁRawDatesǁat__mutmut_4`: remove: `_day(None)` for the fallback; ofxtools refuses a file whose date at each of these paths (period, balance's day, as-of) is missing or doesn't start with YYYYMMDD (its `DT_REGEX`), so `_raw` always reads it and `at`'s fallback to ofxtools' date is reached by nothing.
- `x_read__mutmut_35`: remove: `getattr(st.account, "acctid", )`; every statement's account aggregate (BANKACCTFROM, CCACCTFROM, INVACCTFROM) has `acctid` (ofxtools requires it), so the default None is never used.

Bug:

- `xǁRawDatesǁrow__mutmut_11`: bug: the batch 25 bug (a FITID written with an entity, `C&amp;1`, misses its raw date and falls back to ofxtools' UTC day, S14.9.3); `_day(None)` in `row`'s fallback has the effect of batch 25's `x__inv_row__mutmut_20`/`_38` (None as `converted`), and only that case reaches it. Test: `test_a_rows_date_is_the_one_written_whatever_its_fitid_holds` (batch 25, `xfail(strict=True)`). Once fixed, the fallback is never reached for a row: a `remove:`.

Also for the owner (counted killed, notes item 3): `x__day__mutmut_1` and `_2` are killed by the direct test of `_day` (a datetime's day; a day or None kept), but `_day`'s `else value` is reached by nothing: every caller passes ofxtools' datetime (`_occ_of` returns before a missing expiry, and the fallbacks are as above). `remove:` the `else` branch, if wanted. Through `_occ_of`, `_day` changes nothing either: `occ` formats `%y%m%d`, the same for the datetime.

Proof: `EpiphanySoft/MoolaKata:47000623397`, unfinished at 7:50 PM (the coordinator's limit): every job but one done; `mutate importers.n-1 (38 changes)` still in its `mutmut over moolakata/importers/ofx.py` step, so all 38 are **proof pending (EpiphanySoft/MoolaKata:47000623397, mutate importers.n-1)**. Expected: 30 killed, 8 surviving (exactly the 7 queued and the bug's `row__mutmut_11`). The run is left running for the coordinator to read.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `looks_like_ofx` `_6`, `_9`, `_10`, `_11`, `_raw` `_3`, `RawDates.row` `_11`, `RawDates.at` `_4` and `read` `_35` survived, the rest killed. `RawDates.__init__` `_7`, `_8`, `_29`, `_30` (INVTRAN, DTTRADE) are killed by batch 25's `test_an_ofx_brokers_trades_are_read_whole` (its evening DTTRADE), counted killed here.
- `looks_like_ofx`'s 2048-byte bound is pinned (a tag ending at byte 2048 counts, one ending at 2049 doesn't), as batch 21's CSV sniffing bounds were.
- An option's expiry in `_occ_of` is ofxtools' UTC day (`_day(s.dtexpire)`), not the day written: an OPTINFO whose DTEXPIRE has an evening time and a zone west of UTC names the next day's contract. Not a survivor of this batch; the owner may count it with batch 25's bug (S14.9.3), since `RawDates` covers transactions and the statement's own dates only.
- The existing tests cite S1.3.1 for OFX reading (`test_an_ofx_file_of_no_statement_or_of_several_is_refused` and others); the file import is S1.3.2 (S1.3's item 2). Mine cite S1.3.2; the old ones are left as they were.

## Batch 26 follow-up

Per the coordinator: `x__day__mutmut_1` and `_2` stay **killed** (the direct test of `_day`, `test_an_ofxtools_time_is_read_as_its_day`), and also queued (notes item 3):

- `x__day__mutmut_1`, `x__day__mutmut_2`: remove: `_day`'s `else value`; every caller passes ofxtools' datetime (`_occ_of` returns before a missing expiry, and `RawDates`' fallbacks are reached by nothing, or by the FITID bug only, for which a datetime is passed), so the branch that keeps a day or None is reached by nothing.

## Batch 27

Files: `web/server/tests/test_importers.py` (helpers `_bank`, a bank's OFX file of the rows and period given, and `_stmttrn`; tests `test_an_ofx_bank_statements_period_is_the_one_written_beyond_its_rows` (DTSTART and DTEND outside its one row's day), `test_an_ofx_bank_statements_rows_are_read_whole` (an `INT` row with name, memo and an evening time; `OTHER` rows of 0.50, 0.00 and -3.00 with a memo; rows whole), and two `xfail(strict=True)` bug tests below: `test_a_bank_rows_date_is_the_one_written_whatever_its_fitid_holds`, `test_a_bank_rows_payee_is_its_payees_name_when_it_has_no_name`). No stubs. `x__bank__mutmut_8`, `_9`, `_15`, `_16`, `_54`, `_55` (the paths of DTSTART, DTEND, DTASOF) are also killed by batch 26's `test_an_ofx_statements_period_and_balance_are_on_the_days_written`.

Counts (29): killed 24, standing 0, queued 3, bug 2, still left 0.

Queued (in `_bank`, moolakata/importers/ofx.py):

- `x__bank__mutmut_5` (line 138), `x__bank__mutmut_12` (line 139), `x__bank__mutmut_51` (line 152): remove: the `converted` argument of `dates.at` for DTSTART, DTEND and DTASOF (None in its place); ofxtools refuses a file whose date at each is missing or doesn't start with YYYYMMDD, so `_raw` always reads it and the fallback is reached by nothing (as batch 26's `xǁRawDatesǁat__mutmut_4`).

Bug:

- `x__bank__mutmut_31` (line 143, `dates.row(t.fitid, None)`): bug: batch 25's (a FITID written with an entity, `R&amp;1`, misses its raw date and falls back to ofxtools' UTC day, S14.9.3), here on a bank's statement: a row posted `20260902230000[-5:EST]` reads Sep 3. Only that case reaches the fallback the mutant empties. Test: `test_a_bank_rows_date_is_the_one_written_whatever_its_fitid_holds`, `xfail(strict=True, reason="mutation bug: ...")`, failing today on Sep 3. Once fixed, a `remove:` (the `converted` argument for rows).
- `x__bank__mutmut_46` (line 147, `... or (t.payee and t.payee.name) and None`): bug: a row's PAYEE aggregate (a row names its payee by NAME or, in its place, by a PAYEE aggregate with its own NAME, OFX 11.4.3; ofxtools allows one or the other) is never read: ofxtools' aggregates are lists, and PAYEE holds no list items, so `t.payee` is always false and such a row's payee is None. Right: the PAYEE's name (S1.3.2; the payee is what a row is matched and reconciled by, S1.3, S1.11). Test: `test_a_bank_rows_payee_is_its_payees_name_when_it_has_no_name`, `xfail(strict=True, reason="mutation bug: ...")`, failing today on None. The mutant gives the empty PAYEE object, so the test kills it once fixed (`t.payee is not None and t.payee.name`). `_48` (`t.payee or t.payee.name`), which reads it right by accident, is killed by a row with neither (AttributeError).

Proof: `dongryphon/MoolaKata:47015467152`, killed 24, survived 5 (exactly the 3 queued and the 2 bugs'), in about an hour.

Doubts:

- An investment statement's cash row (`_inv_row`, line 248, `payee=s.name`) reads only NAME, never a PAYEE aggregate; the bug's fix may want it there too.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `_5`, `_12`, `_31`, `_46` and `_51` survived, the rest killed.

## Batch 28

Files: `web/server/tests/test_importers.py` (helpers `_seclist`, a broker's OFX file of the securities given, `_secinfo` and `_optinfo`; tests `test_an_ofx_brokers_securities_are_read_whole_by_their_kind_id_name_and_ticker` (a stock with a padded lower-case ticker, a stock with an ISIN id, no ticker and "Money Market" in its name, a money market fund named in capitals, a plain fund, a bond, an other; each `Security` whole), `test_an_ofx_option_is_named_by_its_occ_ticker_its_name_or_its_terms_in_that_order` (an OCC ticker with no underlying, an OCC dated name with no underlying, a put by its terms, terms on an underlying without a ticker, a strike of 0), `test_an_ofx_contract_of_0_shares_gives_no_shares_a_contract`, `test_an_ofx_brokers_period_balance_and_positions_are_on_the_days_written` (evening DTASOF, DTSTART and DTEND beyond the rows, a position priced the day before, a second position; `Position`s whole)). No stubs.

Counts (39): killed 28, standing 0, queued 10, bug 1, still left 0 (`_55` moved from killed to bug: see Batch 28 follow-up).

Queued (moolakata/importers/ofx.py):

- `x__securities__mutmut_10`, `_12`, `_14`, `_15` (line 165): remove: `SEC_CLASSES.get`'s default `"other"`; ofxtools' SECLIST holds only STOCKINFO, MFINFO, DEBTINFO, OPTINFO and OTHERINFO, each in `SEC_CLASSES`, so the default is reached by nothing (`SEC_CLASSES[type(s).__name__]` would do).
- `x__securities__mutmut_61` (line 175): remove: `getattr(s, "shperctrct", None)`'s default; only an OPTINFO reaches it, and ofxtools gives every OPTINFO its `shperctrct` (required), so `s.shperctrct` would do.
- `x__occ_of__mutmut_6` (line 187): remove: `getattr(s, "secid", None)`'s default; only an OPTINFO reaches `_occ_of`, and ofxtools gives it a `secid` attribute (None when the file names no underlying), so `s.secid` would do.
- `x__investment__mutmut_4` (line 196), `_12` (line 198), `_19` (line 199): remove: the `converted` argument of `dates.at` for INVSTMTRS DTASOF, INVTRANLIST DTSTART and DTEND; ofxtools requires each and refuses one that doesn't start with YYYYMMDD, so `_raw` always reads it and the fallback is reached by nothing (as batch 27's).
- `x__investment__mutmut_42` (line 209): remove: `or _day(pos.dtpriceasof)`; `asof` is always a day (DTASOF required, as above), so a position's price day is reached by nothing.

Proof: `MojoKata/MoolaKata:47026415097` (moved there from `EpiphanySoft/MoolaKata:47024555325`, cancelled while queued, per the coordinator), killed 29, survived 10 (exactly the 10 queued).

Doubts:

- `x__securities__mutmut_55` is killed by pinning a SHPERCTRCT of 0 as no multiplier (the contract then takes 100, `ledger.py`'s `sec.multiplier or 100`), as the code has it. R3.11's spirit may rather refuse the file (a 0 read as the default), which would make this a `bug:`; the mutant's 0 is refused by the reader's pipe check (`a count`), so the code and the mutant differ only in that. A negative SHPERCTRCT already reaches the pipe and is refused there.
- Reached by nothing, not survivors of this batch (`remove:` candidates for the area PR): `_occ_of`'s `s.opttype not in ("CALL", "PUT")` and `not s.dtexpire` (ofxtools requires OPTTYPE, one of the two, and DTEXPIRE), and line 166's `info.secname and` (SECNAME required).
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 10 queued survived, the rest killed.

## Batch 28 follow-up

Per the coordinator, batch 28's doubt 1 is decided as a bug (R3.11: a 0 is refused, never read as a default), issue [#736](https://github.com/MojoKata/MoolaKata/issues/736):

- `x__securities__mutmut_55` (line 175): bug: an option whose SHPERCTRCT is 0 is read with no multiplier, so the ledger gives its contract 100 shares (`sec.multiplier or 100`); right: the file is refused, naming the security (#736). Test: `test_an_ofx_contract_of_0_shares_is_refused_naming_its_security` (batch 28's `test_an_ofx_contract_of_0_shares_gives_no_shares_a_contract`, turned to `xfail(strict=True, reason="mutation bug: ... (#736)")`), failing today on no refusal; the mutant (0 kept, refused only at the pipe's count check) fails it too, so it survives until the fix. Batch 28's counts: killed 28, bug 1.

Batch 28's doubt 2, reached by nothing (not survivors of batch 28; for the area PR):

- `_occ_of` (line 189): remove: `s.opttype not in ("CALL", "PUT")`; ofxtools requires OPTINFO's OPTTYPE and refuses any value but CALL or PUT.
- `_occ_of` (line 189): remove: `not s.dtexpire`; ofxtools requires OPTINFO's DTEXPIRE.
- `_securities` (line 166): remove: `info.secname and`; ofxtools requires SECINFO's SECNAME.

## Batch 29

Files: `web/server/tests/test_importers.py` (tests `test_a_reinvestments_income_row_is_its_dividend_on_its_day_security_and_memo` (a DIV and an INTEREST reinvestment with memos, on two days; rows whole), `test_a_parsed_files_every_field_crosses_the_pipe_as_it_was` (every field of a `ParsedFile` set, the account number and kind included; `from_json(to_json(p)) == p`), `test_a_field_exactly_at_its_bound_crosses_the_pipe` (a kind of 30, a memo of 500, an amount of 40 characters, a multiplier of 1 and of 10,000); `test_an_option_is_named_by_its_occ_ticker_however_written` gains `02/29/00` (2000, a leap year), `01/21/2000`, and `01/21/0000` (no year 0, so none); the refusals' table gains a memo of 501; and the Batch 28 follow-up's xfail test). No stubs.

Counts (26): killed 25, standing 0, queued 1, bug 0, still left 0.

Queued (moolakata/importers/parsed.py):

- `x_occ_symbol__mutmut_6` (line 26): equivalent: `text or "XXXX"`; a missing text reads `XXXX`, which none of the three forms matches (no digits, no space, no `-`), so it is no option as `""` is.

Proof: `EpiphanySoft/MoolaKata:47035676802`, killed 25, survived 1 (exactly the 1 queued), in about an hour.

Doubts:

- `occ_symbol`'s `+ 2000` only matters for whether the day exists: the OCC ticker writes the year as two digits, and 2000 is a multiple of 400, so leap years agree; only year 0 tells the forms apart (`00` is 2000, `0000` is none). Pinned as that rule.
- A reinvestment whose income type is INTEREST or MISC reads as an ordinary dividend (`dividendType or "ordinary"`), pinned as the code has it (S2.5: a reinvestment is a dividend plus a buy). A reinvested interest (a sweep or money market) the broker calls interest may rather be income of kind `interest`; the owner's to weigh, not a survivor.
- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly `x_occ_symbol__mutmut_6` survived, the rest killed; batch 28's `x__securities__mutmut_55` survives the new xfail test, as a bug's mutant should.
