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
