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
