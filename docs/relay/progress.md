# Relay progress: settling mutation survivors, lane 18

Batches 1 to 17 of area links (docs/relay/batch-N.txt; the area's batches are numbered across lanes 18 to 20): `moolakata/links/changes.py`, `moolakata/links/client.py`, `moolakata/links/copies.py`, `moolakata/links/copy.py`, `moolakata/links/copydb.py`, `moolakata/links/gate.py`; whole functions of about 40 survivors, a function with more a batch of its own, 590 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed) (no module of the area is stale). Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_changes_sealed_parts.py` (new: no test file is lane 18's own for
`changes.py`; `test_link_parts.py` and `test_links.py` span the links lanes).

Counts: killed 24, standing 0, queued 8, bug 0, still left 0 (32).

Queued:

- `x_seal_part__mutmut_28`, `x_seal_part__mutmut_29`: equivalent: with the `"names"` filter
  changed, the inner dict takes `names` first and the next line sets it all the same; only the
  key order inside the sealed plaintext differs, which a JSON parser reads alike.
- `x_seal_part__mutmut_46`, `x_seal_part__mutmut_48`: equivalent: spacing of the JSON inside the
  sealed part (default `", "`/`": "`); its only reader is the copy's JSON parser. The sealed part
  grows by a byte per comma and colon, nothing more.
- `x_keep__mutmut_7`, `x_keep__mutmut_9`: equivalent: the same spacing inside the sealed inbox
  entry, read only by `apply`'s JSON parser.
- `x_verify__mutmut_13`: equivalent: a change without a signature is refused either way: `""`
  and `"XXXX"` both decode to a signature Ed25519 rejects (InvalidSignature), the same refusal.
- `x_waiting__mutmut_7`: remove: the `d.exists()` guard restates `glob`: on Python 3.14 a missing
  folder globs to nothing, so `sorted(d.glob("*.mks"))` alone gives `[]`.

Proof: `EpiphanySoft/MoolaKata:47342368388`: killed 24, survived 8 (the 8 queued above).

Doubts for the coordinator:

1. Killed by a direct test whose effect doesn't reach `apply` (note 3): `x_open_part__mutmut_29`,
   `_30` (an extra `names` key on `open_part`'s result, which `_apply_one` ignores) and
   `x_open_part__mutmut_37`, `_39` (a name `None` for an item the sealed names leave out, which
   `_apply_one` reads as `""`); and `x_keep__mutmut_3`, `_4` (the sealed part copied into the
   inbox entry, which `apply` overrides with the `.mks` file's bytes, so only disk use differs).
   The tests pin the functions' own results (no extra key, an empty name, the entry holding the
   registry alone); nothing to remove, as the code states those rules, so no `remove:` line.
2. The canonical-JSON test pins `_canonical`'s exact bytes: link-protocol.md §4.4 names that
   form (keys sorted, no spaces, `sealed` as its SHA-256), the bytes a peer signs.

## Batch 2

Files: `web/server/tests/test_changes_inbox.py` (new: `enqueue`'s rules need the server and a
link, which batch 1's pure-unit `test_changes_sealed_parts.py` doesn't use; `test_sealed.py`
is about `sealed.py` and spans the links lanes).

Counts: killed 5, standing 0, queued 1, bug 4, still left 0 (10).

Queued:

- `x_enqueue__mutmut_100`: equivalent: `for_person=None` reads as `False` in `Copies.get`
  (`if o is not None and for_person`), so the copy's last use isn't moved either way.

Bugs (one test for all four: `test_an_inbox_past_its_cap_keeps_what_it_has`, xfail strict):

- `x_enqueue__mutmut_72`, `_73`, `_74`, `_76`: bug: `missing_ok` on the unlinks of the
  overflow's discard loop. S11.9.5.4 says an inbox at its cap takes no more data and keeps what
  it has, nothing discarded or sent twice (decided on #604, item 7); the code deletes the whole
  inbox and sets `needsFull`. **Already filed: #188** (open, its answer decided). The loop goes
  when #188 is built, so I didn't pin the discard (a stray `.mks` without its `.mke` would have
  killed 74 and 76, pinning behaviour the requirement drops; 72 and 73 can't be reached without
  a concurrent apply).

Proof: `EpiphanySoft/MoolaKata:47353632211`: killed 5, survived 5 (the 5 above).

Doubts for the coordinator:

1. `enqueue`'s return is read by no caller (`receive.py` drops it at both calls); the overflow
   sets `needsFull` itself. `x_enqueue__mutmut_26` (`return False` with no copy key) is killed
   by a direct test of the docstring's contract (note 3); a `remove:` for the return value, or
   folding it into #188's change, is the owner's.
2. `test_sealed.py::test_an_overflowing_inbox_is_discarded_for_a_full_snapshot` (not this
   lane's file) pins the discard that S11.9.5.4 and #188 drop; it changes with #188.
3. The at-cap test kills `x_enqueue__mutmut_71` (`>` to `>=`) with the cap set to exactly the
   two kept changes' sizes: S11.9.5.4 says "reaches", so after #188 the next pull at the cap
   would ask the registry alone; the test only pins that nothing at the cap is discarded, which
   holds both now and after.

## Batch 3

Files: `web/server/tests/test_changes_apply.py` (new: `apply`'s rules need an open copy and a
locked one's inbox; batch 2's `test_changes_inbox.py` is about the way in, so its `_peer` and
`_keyed` helpers are imported from there).

Counts: killed 37, standing 0, queued 3, bug 0, still left 0 (40).

Queued:

- `x_apply__mutmut_3`: equivalent: `for_person=None` reads as `False` in `Copies.get`
  (`if o is not None and for_person`), as batch 2's `x_enqueue__mutmut_100`.
- `x_apply__mutmut_229`: equivalent: `"or replace"` for `"OR REPLACE"`: SQL keywords are read
  regardless of case, so the statement is the same.
- `x_apply__mutmut_237`: remove: the `or 0` in the `Applied` row's `int(change.get("seq") or 0)`
  is never reached with a falsy sequence: a change that isn't a paused link's removals and has
  none (or 0) is refused above (`seq == last`, last being at least 0), and the removals
  `continue` before the insert; the row could take the `seq` checked above.

Proof: `EpiphanySoft/MoolaKata:47364391745`: killed 37, survived 3 (the 3 queued above).

Doubts for the coordinator:

1. Bug found on the side, not a survivor's outcome, so no test was added: **two applies at
   once apply the same change twice** (an unlock's apply and a pull's apply can overlap on one
   inbox: `receipt_files(...).busy()` counts, it doesn't exclude). The second finds its files
   gone (what `missing_ok` on lines 269-270 allows, killed by
   `test_a_second_apply_meanwhile_leaves_the_first_nothing_to_fault`), but its transaction has
   already applied the changes it opened again. For an `append` doc that doubles records:
   applying [b] onto [a] with a second apply at the `apply.opened` checkpoint leaves
   `["b", "b", "a"]` (checked in a scratch test, removed). Worth an issue (S11.4, S17.5.10):
   the apply could hold a per-link lock, or check `Applied` again inside its transaction.
2. `x_apply__mutmut_15` (`return 1` for an empty inbox) is killed by a direct test of `apply`'s
   count (note 3); neither caller reads the count (`enqueue` and `copies.unlock` drop it), so a
   `remove:` of the return value is the owner's, as batch 2's doubt 1 about `enqueue`'s.
3. The "doesn't follow" refusal quotes the last sequence, `({last})`, without `shown`: `last`
   is the peer's earlier sequence (from the same apply, any length; from `Applied`, at most
   19 digits). A 251-digit sequence sent twice is refused as
   `change (not shown) doesn't follow the last one applied (1000…0)`, the 251 digits in full.
   The test asserts only up to the `(` so it doesn't pin this; S13.7.9 may want `shown` there.
4. `x_apply__mutmut_130` (every refusal passed through `shown`) is killed only by a refusal over
   200 characters: a removals change with a 161-digit sequence (allowed by `shown`), so this
   server's message around it runs to 208. The test states that this server's own words are
   recorded whole; a contrived input, but the only way to tell them apart.
5. `_long_seq` relies on Python's `int()` error quoting 200 characters of the text (`%.200R`),
   which pushes it past `SHOWN_MAX`; it asserts only the fallback (`ValueError`), not Python's
   wording.

## Batch 4

Merged MojoKata main (eaa698f9, with #802) first, as note 17 says: merge commit `a2cf440a`;
the links modules are unchanged by it.

Files: `web/server/tests/test_changes_apply.py` (`_shape` is `apply`'s check of each opened
change, so its tests sit beside batch 3's; they test `_shape` directly, note 2, as its rule is
the helper's own: each part in its shape, or the whole change refused).

Counts: killed 60, standing 0, queued 0, bug 0, still left 0 (60).

Proof: `EpiphanySoft/MoolaKata:47376881581`: killed 60.

Doubts for the coordinator: none. One table test (20 cases, each one part of an otherwise
well-formed change out of its shape) and one test that a change with every part in its shape,
or none at all, is let through; tried against all 60 changes in memory before the proof.

## Batch 5

Files: none (no test added; all four are queued).

Counts: killed 0, standing 0, queued 4, bug 0, still left 0 (4).

Queued:

- `x__type_of__mutmut_9`, `x__type_of__mutmut_11`, `x__type_of__mutmut_22`: remove: the
  `b""` default of `next(...)` is never reached: `open_sealed` yields its first chunk (an empty
  one for an empty file: `seal` always writes a last chunk) or raises `SealError`, which
  `_type_of` catches; it never ends without yielding, so `None`, no default, or `b"XXXX"` give
  the same result. `next(sealed.open_sealed(...))` alone does the same.
- `x__type_of__mutmut_27`: equivalent: `first[:17]` for `first[:16]`: `sniff` reads at most the
  first 12 bytes (`head[8:12]`), so a 16- or 17-byte head gives the same type.

Proof: none run. With no test added there is nothing for it to show but the round's own
outcome (all four surviving), so I didn't spend 30-75 minutes of the shared runners on it.

Doubts for the coordinator:

1. The proof skipped as above: say if a batch with no killed survivor should still run one.
2. The same `[:16]` head is passed to `sniff` in five other places (`connector/files.py`,
   `receipts/__init__.py`, `ui/imports.py` twice, `ui/linked.py`); a `SNIFF_HEAD` constant (12,
   what `sniff` reads) would make the number a stated rule, if the owner wants it.

## Batch 6

Files: `web/server/tests/test_changes_apply.py` (`_apply_one` is `apply`'s step for each change;
its rules are tested directly on a copy's tables in memory, note 2, as
`test_link_parts.py`'s two item-name tests already do; nothing stubbed).

Counts: killed 78, standing 0, queued 5, bug 0, still left 0 (83).

Queued:

- `x__apply_one__mutmut_5`: equivalent: `gone = list(...)` for `gone += list(...)` in a full
  change: `gone` is `[]` there, its first use, so both give the same list.
- `x__apply_one__mutmut_42`: remove: the `or "[]"` in a narrowing's `json.loads(viewers or "[]")`
  is never reached: `Item.viewers` is NOT NULL and only ever written as `json.dumps` of a list,
  never empty text. (`ui/linked.py` has the same `or "[]"` when it reads the column.)
- `x__apply_one__mutmut_209`, `x__apply_one__mutmut_327`: equivalent: `"or replace"` for
  `"OR REPLACE"`: SQL keywords are read regardless of case (as batch 3's `x_apply__mutmut_229`).
- `x__apply_one__mutmut_258`: equivalent: `select(None)` compiles to
  `SELECT NULL FROM "File" WHERE id = ?`, which has a row exactly when the file's row is there;
  only `had.first() is None` is read, so a waiting file's row is kept or added alike.

Proof: `EpiphanySoft/MoolaKata:47388341069`: killed 78, survived 5 (the 5 queued above).

Doubts for the coordinator:

1. `x__apply_one__mutmut_227`, `_229` (a doc's body stored with JSON's default spacing) are
   killed by the appended-piece test asserting the stored body `'{"items":[3]}'`. Unlike batch
   1's sealed-part spacing, this text is what `GET /ui/api/linked/{id}/doc` serves as it is, so
   I counted the compact form as the copy's output; if the owner reads it as spacing nobody
   sees, they move to `equivalent:` and the test can compare parsed bodies instead.
2. Killed by direct tests of a default `apply` never reaches (note 3): `_347`, `_349`, `_352`,
   `_353` (an arrived file with no found type is `application/octet-stream`): `apply` builds
   `types` from every name it passes, so the default is only the helper's. A `remove:` for it
   (`types[f["id"]]`) is the owner's.
3. An item's missing `version` (0), `ownerName` (""), and `asOf` (the change's, else "") are
   pinned as the code states them: `_shape` lets them through (only `id` and `kind` are
   required), though `serve.py` always sends all three. If R3.11's refusal of a missing field
   should reach a peer's change too, `_shape` would refuse them and these defaults go.

## Batch 7

Files: `web/server/tests/test_link_client.py` (new: no file is lane 18's own for `client.py`;
`test_link_parts.py` and `test_links.py` span the links lanes). Tests:
`test_a_links_calls_are_judged_as_the_link_clients_by_the_guard`,
`test_a_hello_over_a_certificate_other_than_the_pinned_one_names_the_key_it_presented`,
`test_a_receipt_crosses_a_link_up_to_the_largest_sealed_one_not_a_json_answers_20_mb`,
`test_a_link_address_keeps_its_path_without_the_slashes_that_end_it`,
`test_a_peer_that_doesnt_answer_this_protocol_says_which_it_speaks_and_which_needs_updating`,
`test_only_a_protocol_refusal_quotes_the_protocols_a_peer_lists`. Stub: the network at
`net.network` (the sockets' edge), a `MockTransport` that makes the guard's check as the
sockets' backend does and holds pins to the key the peer presents, as `linkpair.py`'s wire does;
the guard, `net.Client`, signing and the server are real.

Counts: killed 16, standing 0, queued 5, bug 0, still left 0 (21).

Queued:

- `x__thumbnail__mutmut_3`, `x__thumbnail__mutmut_4`: mark: the 1,000,000-character cap on a
  peer's thumbnail (here `<=`, or 1,000,001) is a bound no requirement names (S11.9.6.5 and
  link-protocol.md say only "thumbnail"); a tuning value (notes 14), as lane 19's `why[:500]`.
- `x_refusal__mutmut_8`: equivalent: `shown(..., None)` for `shown(..., "")`: only `if spoken`
  reads it, and `None` and `""` are both false, so the refusal falls back to the same words.
- `x_checked_address__mutmut_4`: equivalent: a missing address read as `"XXXX"` in place of `""`
  has no scheme either, so it is refused as `address-invalid` the same way (notes 13b).
- `x__url__mutmut_7`: equivalent: `partition("XX?XX")` leaves the call's query in the path, and
  `urlunsplit` joins `path?query` into the same text either way (checked for `/link/v1/hello`
  and `/link/v1/deliver?file=Rcpt%2Fx` on a base with a path); the call paths are the code's
  own and never hold `XX?XX`. The partition could go (`u.path + path` alone gives the same URL):
  a `remove:` if the owner prefers.

Proof: `EpiphanySoft/MoolaKata:47401429297`: killed 16, survived 5 (the 5 queued above).
Tried first against all 21 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. The use test sets the guard's by-name hosts directly (`srv.guard.allow(..., {"link": ...})`)
   rather than through `apply_egress` on a dev server with a link row: it pins that a link's
   calls ask the guard as `link` (S13.5: a host named for SMTP or Bitcoin is exempt for its own
   client alone), not when `apply_egress` names hosts for links (dev servers only).
2. The receipt test sends 20 MB + 1 byte in memory (0.04 s here) to show a `file` answer isn't
   held to the 20 MB JSON ceiling (link-protocol.md §1.4); its other side, one past
   `max_receipt()`, is cut off on its stated length alone, no bytes sent.

## Batch 8

Files: `web/server/tests/test_link_client.py` (batch 7's file for `client.py`; a `linked`
fixture added beside its `wire`: the stand-in peer signs its answer with its own key to the
call it answers; the same stub, the network at `net.network`, nothing else). Tests:
`test_an_answers_time_is_held_to_when_it_arrived_not_to_when_its_body_was_read`,
`test_a_peer_that_cant_be_reached_is_named_by_its_address`,
`test_a_refusal_made_before_the_call_could_be_signed_is_said_in_this_servers_words`,
`test_an_answer_the_peers_key_didnt_sign_is_refused_saying_why`,
`test_a_signed_answer_from_400_up_is_a_refusal_quoting_a_code_this_server_doesnt_know`,
`test_a_signed_refusal_without_a_code_in_shape_is_refused_in_this_servers_words`,
`test_a_signed_answer_with_no_body_is_one_with_no_fields`. The arrival test stands a clock in
for `time.time` that moves two minutes while the body is read.

Counts: killed 19, standing 0, queued 19, bug 0, still left 0 (38).

Queued:

- `x_call__mutmut_5`, `x_call__mutmut_7`: equivalent: JSON's default spacing in the call's body;
  the signature covers the bytes sent, whatever they are, and the peer's JSON parser reads them
  alike (as batch 1's sealed-part spacing). The body grows by a byte per comma and colon.
- `x_call__mutmut_23`: equivalent: `"post"` for `"POST"` in `sign_request`: it upper-cases the
  method it signs (link-protocol.md §3.1, "method, upper case").
- `x_call__mutmut_54`: equivalent: `"post"` for `"POST"` in the request: httpx upper-cases a
  request's method (`Request.__init__`).
- `x_call__mutmut_27`, `_28`, `_30`, `_31`, `_35`, `_36`, `_39`, `_40`: equivalent: a header
  name in another case: HTTP header names are case-insensitive (RFC 9110 §5.1), and the
  receiving gate reads them so (Starlette's headers, `call.header`).
- `x_call__mutmut_68`: equivalent: `"MK-LINK-SIGNATURE" not in r.headers`: httpx's `Headers`
  match names regardless of case.
- `x_call__mutmut_33`: equivalent: `APPLICATION/JSON`: a media type's case doesn't matter
  (RFC 9110 §8.3.1), and the gate reads only whether it starts `application/octet-stream`.
- `x_call__mutmut_29`, `x_call__mutmut_32`: equivalent: no `Content-Type`, or
  `XXapplication/jsonXX`: the gate reads a call's body as JSON unless its type starts
  `application/octet-stream` (`gate.py`), so a missing or other type is read alike, and
  link-protocol.md §3.1 names no type (doubt 1).
- `x_call__mutmut_76`: equivalent: `refusal(code, None)` for an unsigned refusal: its three
  codes (limit, locked, too-large) each have their own words; the status is read only in the
  fallback for a code without any.
- `x_call__mutmut_112`, `x_call__mutmut_113`: equivalent: unread text: the address and path go
  only into `_refused`'s log line.

Proof: `EpiphanySoft/MoolaKata:47409631309`: killed 19, survived 19 (the 19 queued above).
Tried first against all 38 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `x_call__mutmut_29`, `_32`: if link-protocol.md §3.1 should name `Content-Type:
   application/json` for a JSON call (as it is sent), a test of the call's headers kills both;
   queued `equivalent:` meanwhile, since no receiver tells them apart (notes 18).
2. `x_call__mutmut_108` is killed by a peer's signed answer with no body (`{}` for a 200, this
   server's `refused` for a 409); a MoolaKata peer never sends one (the gate's `answer` always
   writes JSON), so it is the code's rule for a peer out of shape (notes 3); a `shape:` call is
   the owner's.
3. Side bug, not a survivor's outcome, so no test: `_refused` quotes any `_CODE`-shaped code
   it doesn't know, and `refusal`'s `link-` branch then words a peer's made-up `link-<x>` as
   its state: a signed 409 with code `link-hacked-call-your-bank` becomes "The link is
   hacked-call-your-bank on the other server." (checked in a shell), words a peer chose in
   this server's message, against S13.8.3/S13.7.9's intent. `told` could fall back to `refused`
   for a `link-` code that isn't a state. Worth an issue.
4. Side bug, the same kind: a signed answer whose body isn't JSON (`b"oops"`) raises
   `json.JSONDecodeError` out of `call`, not a `LinkError`, so `manage.call`'s `except LinkError`
   doesn't record it on the link. Only a linked peer's key can sign one. Worth an issue.

## Batch 9

Files: `web/server/tests/test_link_client.py` (batches 7 and 8's file for `client.py`; a `filed`
fixture added beside `linked`: the stand-in peer's `file` answer, signed by its key over the
sealed bytes' SHA-256; the same stub, the network at `net.network`, nothing else). Tests:
`test_a_receipts_call_carries_the_protocol_and_version_every_signed_call_names`,
`test_a_receipts_time_is_held_to_when_it_arrived_not_to_when_its_last_byte_was_read`,
`test_a_receipts_peer_that_cant_be_reached_is_named_by_its_address`,
`test_a_receipt_comes_only_over_the_certificate_key_the_link_was_made_with`. The arrival test
stands a clock in for `time.time` that moves two minutes while the bytes are read, as batch 8's.

Counts: killed 8, standing 0, queued 18, bug 0, still left 0 (26).

Queued:

- `x_iter_file__mutmut_8`, `x_iter_file__mutmut_10`: equivalent: JSON's default spacing in the
  `{id}` body (`{"id": "x"}`); the signature covers the bytes sent, whatever they are, and the
  peer's JSON parser reads them alike (as batch 8's `x_call__mutmut_5`, `_7`).
- `x_iter_file__mutmut_13`: equivalent: `"XX,XX"` as the item separator of a one-key object:
  no separator is written, so the bytes sent are the same.
- `x_iter_file__mutmut_27`: equivalent: `"post"` for `"POST"` in `sign_request`: it upper-cases
  the method it signs (link-protocol.md §3.1, "method, upper case").
- `x_iter_file__mutmut_62`: equivalent: `"post"` for `"POST"` in the request: httpx upper-cases
  a request's method.
- `x_iter_file__mutmut_31`, `_32`, `_34`, `_35`, `_39`, `_40`, `_43`, `_44`: equivalent: a header
  name in another case: HTTP header names are case-insensitive (RFC 9110 §5.1), and the gate
  reads them so.
- `x_iter_file__mutmut_37`: equivalent: `APPLICATION/JSON`: a media type's case doesn't matter
  (RFC 9110 §8.3.1), and the gate reads only whether it starts `application/octet-stream`.
- `x_iter_file__mutmut_33`, `x_iter_file__mutmut_36`: equivalent: no `Content-Type`, or
  `XXapplication/jsonXX`: the gate reads a call's body as JSON unless its type starts
  `application/octet-stream`, and link-protocol.md §3.1 names no type (as batch 8's `_29`, `_32`,
  and its doubt 1).
- `x_iter_file__mutmut_92`, `x_iter_file__mutmut_105`: equivalent: the body passed to
  `verify_answer` (`None`, `b"XXXX"` for `b""`) is never read: it signs `digest or
  body_hash(body)`, and `digest` is always the 64-character hex of the bytes read. The argument
  only fills the signature's place.

Proof: `EpiphanySoft/MoolaKata:47422764693`: killed 8, survived 18 (the 18 queued above).
Tried first against all 26 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `x_iter_file__mutmut_38`, `_42` are killed by a test that the `file` call carries
   `MK-Link-Protocol` and `MK-Link-Version` (link-protocol.md §3.1, §5.1: on every call). No
   receiver tells a missing one apart today: the `file` route doesn't read the version, and the
   gate's `_protocol` reads a missing `MK-Link-Protocol` as its own protocol. I counted the
   protocol document's statement as the rule (`call`'s same headers are killed by other tests);
   if the owner reads it as notes 18's "stricter than the real judge", both move to
   `equivalent:`.
2. Side observation, not a survivor's outcome, so no test: link-protocol.md §3.2 says the
   receiver refuses "a call without these headers", but `gate.py`'s `_protocol` takes a call with
   no `MK-Link-Protocol` as speaking its own (`request.headers.get(..., str(self.kind.protocol))`).
   Either §3.2 should say a missing protocol is read as the receiver's, or the gate refuses it
   (`unsigned` or `protocol-unsupported`). `gate.py` is this area's; its own batch may meet it.

## Batch 10

Files: `web/server/tests/test_link_client.py` (batches 7 to 9's file for `client.py`; the
`linked` fixture takes `heard=` as `filed` does, and a `receipt` fixture writes a 1 MiB sealed
receipt to `tmp_path`; the same stub, the network at `net.network`, which the streaming test
wraps once more to see the pieces sent), `web/server/tests/test_copies.py` (`copies.py`'s file).
Tests: `test_a_delivered_receipt_is_named_in_its_path_and_carries_the_protocol_and_version`,
`test_a_delivered_receipt_is_sent_as_it_is_read_never_whole_in_memory`,
`test_a_delivered_receipt_goes_only_over_the_certificate_key_the_link_was_made_with`,
`test_a_signed_refusal_of_a_delivered_receipt_is_read_by_its_code_not_its_status`,
`test_a_signed_answer_to_a_delivered_receipt_from_400_up_is_a_refusal`,
`test_a_paused_links_copy_gets_its_access_key_once_and_then_only_by_reset`,
`test_a_copys_folder_is_found_again_after_a_restart_by_the_name_kept_on_its_link`.

Counts: killed 16, standing 0, queued 20, bug 0, still left 0 (36).

Queued:

- `x_send_file__mutmut_7`, `x_send_file__mutmut_8`: equivalent: `quote(file_id)` (keeping `/`)
  or `safe="XXXX"` (keeping `X`, never quoted anyway): a receipt's id is letters, digits and one
  `_` (`routes.FILE_ID`, which the receiver holds it to), none of which `quote` ever escapes.
- `x_send_file__mutmut_21`: equivalent: `"post"` for `"POST"` in `sign_request_digest`: it
  upper-cases the method it signs (link-protocol.md §3.1).
- `x_send_file__mutmut_25`, `_26`, `_28`, `_29`, `_33`, `_34`, `_37`, `_38`: equivalent: a header
  name in another case: HTTP header names are case-insensitive (RFC 9110 §5.1), and the gate
  reads them so (as batches 8 and 9).
- `x_send_file__mutmut_71`: equivalent: `"MK-LINK-SIGNATURE" not in r.headers`: httpx's
  `Headers` match names regardless of case.
- `x_send_file__mutmut_79`: equivalent: `refusal(code, None)` for an unsigned refusal: its
  three codes each have their own words; the status is read only in the fallback (as batch 8's
  `x_call__mutmut_76`).
- `x_send_file__mutmut_105`, `x_send_file__mutmut_106`: equivalent: unread text: the address
  and path go only into `_refused`'s log line (as batch 8's `x_call__mutmut_112`, `_113`).
- `x_send_file__mutmut_47`, `x_send_file__mutmut_48`: mark: the 64 KiB read size of the
  delivered file (`2 << 16`, `1 << 17`) is a tuning value no requirement names (notes 14); the
  test pins only that the bytes go in pieces (§1.4, "never whole in memory"), which kills
  `read(None)` (`_45`).
- `x_named__mutmut_8`: remove: the `or "[]"` in `named`'s `json.loads(row or "[]")` is never
  reached: `LinkedItem.viewers` is NOT NULL (default `'[]'`) and only ever written as
  `json.dumps` of a list (as batch 6's `x__apply_one__mutmut_42`).
- `x_make_key__mutmut_35`, `x_make_key__mutmut_36`: remove: `Copies.create`'s `user_id` and
  `at` only fill the `Open` it makes and releases before it returns; nothing reads them (the
  key's maker and time go on the link and in Activity from `make_key`'s own `by` and
  `clock.now()`). Both parameters could go.

Proof: `EpiphanySoft/MoolaKata:47429537455`: killed 16, survived 20 (the 20 queued above).

Tried first against all 36 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `x_send_file__mutmut_32`, `_36` are killed by the `deliver` call's protocol and version
   headers, under the batch 9 ruling (link-protocol.md §3.1, §5.1: every call carries them).
2. `x_send_file__mutmut_70` is killed by a signed 429 with code `busy`, read as `busy`, not as
   the unsigned `limit`. A MoolaKata peer signs no 429 (§7 makes `limit` unsigned), so it is the
   code's rule that a signed answer is read by its code whatever its status (notes 3); a
   `shape:` call is the owner's.
3. `x_make_key__mutmut_12`, `_13`: the test pins that a paused link's copy gets its key, as the
   code says, though `link-not-active`'s words say "Only an active link's copy"; S11.9.2.1 names
   no state. If the owner holds a paused link's key back, the words stay; if not, they might say
   "an active or paused link's".

## Batch 11

Files: `web/server/tests/test_copies.py` (`copies.py`'s file, as batch 10). Tests: the no-key
refusal added to `test_a_copys_key_lock_and_unlock_are_refused_for_a_link_or_person_it_isnt_for`;
new `test_a_copy_is_shown_unlocked_at_the_time_its_words_opened_it`,
`test_wrong_words_and_a_reset_are_recorded_as_whose_about_the_link_for_admins`,
`test_a_restart_records_a_release_only_for_a_live_links_copy_with_a_key`,
`test_a_copys_sweep_keeps_a_receipt_its_copy_or_its_own_links_late_files_name`,
`test_an_unlocks_receipts_arent_swept_until_what_waited_is_applied`. Nothing stubbed: the
restart and sweep tests add hand-made `Link`, `LinkFile` and copy `File` rows (notes 22); the
last sets a hook on the `unlock.opened` checkpoint, as `test_races.py` does.

Counts: killed 29, standing 0, queued 5, bug 0, still left 0 (34).

Queued:

- `x_unlock__mutmut_52`, `x_unlock__mutmut_65`, `x_lock__mutmut_27`: equivalent: unread text:
  the `unscoped=` reason of a write session (`None` in its place leaves the session unscoped,
  which differs only for a read of a table with an access view, and these sessions only add an
  Activity row) (notes 4).
- `x_orphans__mutmut_3`: equivalent: `for_person=None` reads as `False` in `Copies.get`
  (`if o is not None and for_person`), as batch 2's `x_enqueue__mutmut_100`.
- `x_orphans__mutmut_26`: equivalent: without `LinkFile.fileName.is_not(None)` a late receipt
  not yet fetched adds `None` to the kept names, and the sweep asks only `f.name in names`, which
  a `None` never matches; `named` is `orphans`' inner function, so no direct test can see it.

Proof: `EpiphanySoft/MoolaKata:47435767266`: killed 29, survived 5 (the 5 queued above).

Tried first against all 34 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `x_unlock__mutmut_78` to `_80` (the `unlock.opened` checkpoint's name) are killed by a test
   that hooks it to sweep the copy's receipts there: nothing goes while the unlock's apply is
   under way (S11.9.5.3), and the same file goes once it is done. The hook asserts it ran, so a
   renamed point fails the test.
2. `x_orphans__mutmut_23`, `_24`, `_25` are killed by the sweep test: a `None` inside the
   `where` reaches SQL as `NULL` (no row read, so this link's late receipt is swept), and
   without the link filter another link's row named `elsewhere.mkr` keeps that file here.

## Batch 12

Files: `web/server/tests/test_copies.py` (`copies.py`'s file, as batches 10 and 11; `copy.py`'s
`Copies` is already tested there). Tests:
`test_a_sweep_clears_an_open_copys_leftovers_and_records_each_lock_as_unused`,
`test_a_copys_size_counts_every_file_in_its_folder_and_its_receipts_alone` (through Settings ›
Linked Servers' `linkedCopy`, with a hand-made folder),
`test_a_copys_keys_are_derived_apart_and_the_same_in_every_release` (known answers for a fixed
copy key, note 2). Nothing stubbed.

Counts: killed 30, standing 0, queued 7, bug 0, still left 0 (37).

Queued:

- `x_sweep__mutmut_1`, `x_sweep__mutmut_22`: equivalent: unread text: the `unscoped=` reasons
  of the sweep's read (one setting) and its write (Activity rows only) (notes 4).
- `x_size__mutmut_15`: equivalent: `... or True` on the receipts folder's `exists()`: on
  Python 3.14 a missing folder globs to nothing, so the count is 0 either way (as batch 1's
  `x_waiting__mutmut_7`). Doubt 1.
- `xǁCopyErrorǁ__init____mutmut_2`: equivalent: unread text: the exception's own text
  (`super().__init__(None)`); every catcher (`ui/links.py`, `ui/linked.py`, `copies.unlock`)
  reads `e.code`, `e.message` and `e.wait`, never `str(e)` (notes 4).
- `x__derive__mutmut_7`: equivalent: `salt=None` dropped: `None` is HKDF's default salt, the
  same key (checked: identical bytes).
- `x_new_name__mutmut_1`, `x_new_name__mutmut_2`: mark: the 12 random bytes of a copy's folder
  name (`token_hex(None)` is 32, or 13): S11.9.1 and schema.md §2 say only "named at random",
  so the length is a tuning value (notes 14).

Proof: `EpiphanySoft/MoolaKata:47441222251`: killed 30, survived 7 (the 7 queued above).

Tried first against all 37 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `x_size__mutmut_15`: the `(path / "receipts").exists()` guard restates `glob` (nothing for a
   missing folder), so no input tells `or True` apart and note 22's hand-made-row test can't
   reach it; queued `equivalent:` rather than `remove:` because of note 22. The `_25`, `_26` and
   `_27` changes on the same guard are killed (a receipts-less folder counts 0, a present one
   its `.mkr` files).
2. The key-derivation test pins the derived bytes for one copy key (the database key's hex and
   the public key): S11.9.2.2 names HKDF-SHA256 and a label per key, not the labels' text, but a
   copy on disk and its stored public key open only while the derivation is unchanged, so I
   counted the fixed answer as the rule.

## Batch 13

Files: `web/server/tests/test_copies.py` (`copy.py`'s `Copies` is tested there, as batch 12).
Tests, each on a `Copies` with a clock the test moves and a copy made in `tmp_path`:
`test_five_wrong_words_in_a_row_make_that_person_wait_15_minutes_and_then_count_afresh`,
`test_a_copys_twenty_tries_an_hour_wait_until_the_oldest_is_an_hour_old`,
`test_an_open_copy_holds_who_opened_it_when_and_its_database_key_which_a_release_wipes`,
`test_a_read_for_a_person_counts_as_a_use_and_the_lock_counts_down_from_the_last`,
`test_a_copy_unused_for_exactly_its_time_locks` (xfail strict, walk),
`test_a_new_key_or_a_reset_locks_the_copy_that_was_open`. Nothing stubbed.

Counts: killed 35, standing 0, queued 3, bug 1, still left 0 (39).

Queued:

- `xǁCopiesǁ_open__mutmut_24`: equivalent: `open_private(..., truncate=None)`: the flag is read
  only as `os.O_TRUNC if truncate else 0`, where `None` is `False`.
- `xǁCopiesǁcreate__mutmut_16`, `xǁCopiesǁcreate__mutmut_17`: equivalent: `create`'s `user_id`
  and `at` fill only the `Open` it releases two lines later, under the lock; nothing reads its
  `by` or `at`. Doubt 2.

Bug:

- `xǁCopiesǁsweep__mutmut_4`: bug: walk (notes 9, 18): a copy unused for exactly
  `linkReleaseMinutes` is past its time (an expiry counts from its instant on), but the sweep
  locks only when unused for longer (`>`); `test_a_copy_unused_for_exactly_its_time_locks`
  (xfail strict, reason "walk: ..."). The change (`>=`) is the decided answer, so the proof
  shows it killed (the xfail passes, strict).

Proof: `EpiphanySoft/MoolaKata:47446948589`: killed 36 (the 35 killed and the bug's change),
survived 3 (the 3 queued above).

Tried first against all 39 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `xǁCopiesǁrelease__mutmut_10` (the copy key's bytes set to 1, not 0, at a release) is killed
   by asserting the key is all zeros: S11.9.4 says only "overwrites the key's bytes", but
   `HeldKey.release` zeros the database key the same way, so I took zeros as the rule.
2. `create__mutmut_16`, `_17`: queued `equivalent:` rather than `remove:`; dropping the two
   parameters from `create` (and its callers' arguments) is the owner's if wanted.
3. `xǁCopiesǁ_check_limits__mutmut_7` (no wait read as until 1, not 0) is killed with a clock
   reading 0: a monotonic clock's origin is arbitrary, so no wait may come from the default.
4. `locks_in` agrees with the walk already (0 left at the instant); only the sweep differs.

Filed as MojoKata/MoolaKata#818 (`Copies.sweep` locks only past `linkReleaseMinutes`); the xfail
reason names it.

## Batch 14

Checked first (notes 25): `copydb.py` and `gate.py` are the same at 849031dd and MojoKata main
242f5840, so nothing is stale.

Files: `web/server/tests/test_gate.py` (`gate.py`'s file), `web/server/tests/test_copies.py`
(`copydb.upgrade` is run as a copy opens, `copy.py`'s, tested there; no file is `copydb.py`'s).
Tests: `test_a_body_that_isnt_a_json_object_reads_as_one_with_no_fields` (through the real
`file` route), `test_a_call_naming_no_body_hash_is_refused_signed_as_one_with_an_empty_body`,
`test_a_gate_signs_an_answer_streamed_later_in_its_own_protocols_words` (a `Gate` made for the
connector's kind), `test_a_refusal_only_for_now_says_when_to_ask_again_in_whole_seconds`
(`refusal` on a plain Starlette `Request`), `test_a_copy_records_each_schema_revision_it_ran_numbered_from_one`
(an in-memory engine; a later release stood in by one more step appended to `REVISIONS`).
Nothing stubbed but that list.

Counts: killed 8, standing 0, queued 17, bug 0, still left 0 (25).

Queued:

- `x_upgrade__mutmut_10`, `x_upgrade__mutmut_11`: equivalent: `select max(n) from "revision"`
  or `SELECT MAX(N) FROM "REVISION"`: SQLite reads keywords, function names and identifiers
  (quoted ones too) regardless of case; checked: the same value before and after rows.
- `x_upgrade__mutmut_21`: equivalent: `values(n=None)`: `n` is the table's single `INTEGER`
  primary key, so SQLite's rowid, and a NULL there takes the largest plus one, the very `n`
  `enumerate` gives (`have` is the largest); checked: rows 1, 2, 3 either way.
- `xǁGateǁanswer__mutmut_4`, `xǁGateǁanswer__mutmut_6`: equivalent: JSON's default spacing in
  an answer's body; the signature covers the bytes sent, whatever they are, and the caller's
  JSON parser reads them alike (as batch 8's `x_call__mutmut_5`, `_7`).
- `xǁGateǁanswer__mutmut_30`: equivalent: `APPLICATION/JSON`: a media type's case doesn't
  matter (RFC 9110 §8.3.1).
- `xǁGateǁanswer__mutmut_23`, `xǁGateǁanswer__mutmut_27`, `xǁGateǁanswer__mutmut_29`:
  equivalent: no `Content-Type`, or `XXapplication/jsonXX`, on a signed answer: this server's
  link client reads every answer with `r.json()` whatever its type, and neither protocol
  document names the answer's type (doubt 1; as batch 8's `x_call__mutmut_29`, `_32`).
- `xǁGateǁsigned_headers__mutmut_4`, `xǁGateǁsigned_headers__mutmut_15`: equivalent: the body
  passed to `sign_answer` (`None`, `b"XXXX"` for `b""`) is never read: it signs `digest or
  body_hash(body)`, and its one caller (`routes.file`) always passes the sealed bytes'
  64-character digest (as batch 9's `x_iter_file__mutmut_92`, `_105`).
- `xǁGateǁrefusal__mutmut_23`, `xǁGateǁrefusal__mutmut_24`: equivalent: `retry-after` or
  `RETRY-AFTER`: header names are case-insensitive (RFC 9110 §5.1), and Starlette writes them
  lower case anyway, so the bytes sent are the same.
- `xǁGateǁ_protocol__mutmut_9`: equivalent: `scheme.lower("PROTOCOL")` lower-cases the whole
  name, so it is the same header name (and Starlette's headers match names regardless of case).
- `xǁGateǁ_protocol__mutmut_22`, `xǁGateǁ_protocol__mutmut_27`, `xǁGateǁ_protocol__mutmut_28`:
  equivalent: unread text: the `protocol-unsupported` refusal's message is for the caller's log
  (link-protocol.md §7); this server's client words the refusal from the code and the
  `protocols` list alone (`client.refusal`), and the connector acts by code. `_22` (the list's
  separator) also differs only with two protocols supported; each side supports `(1,)`.

Proof: `EpiphanySoft/MoolaKata:47452197386`: killed 8, survived 17 (the 17 queued above).

Tried first against the 8 killed in a scratch copy (notes 1): each failed one of the new tests;
`xǁGateǁ__init____mutmut_1` by reasoning only (in a scratch copy it also breaks the routes'
gates made at import, which mutmut's forked workers don't see): the connector-gate test makes
its own `Gate` and reads `self.kind`.

Doubts for the coordinator:

1. `xǁGateǁanswer__mutmut_23`, `_27`, `_29`: if the protocol documents should name
   `Content-Type: application/json` for a JSON answer (as it is sent), a test of an answer's
   headers kills all three; queued `equivalent:` meanwhile (notes 18), with batch 8's doubt 1
   for the call side.
2. `xǁGateǁ__init____mutmut_1` is killed by a test that makes a `Gate` itself, not settled as
   import-time code (the routes' two gates are made at import, which mutmut can't change):
   `Gate.__init__` is a function a test can call, so no mark was needed.
3. `xǁGateǁsigned_headers__mutmut_13` (the scheme dropped, so `LINK`'s) is killed by a gate made
   for the connector (notes 3): its one caller today is the link `file` route, where the
   default is the same; dropping the argument would make a connector's streamed answer
   unverifiable, so the rule is the gate's, kept.
4. `xǁGateǁasked__mutmut_12`: a call with a nonce but no `Body-SHA256` is refused `unsigned`,
   signed over the empty body's hash; the test pins that a caller that sent an empty body can
   check it. A caller that sent a body without the header can't check the refusal either way;
   the protocol documents don't say what such a refusal names.
5. `x_upgrade__mutmut_18`: the test appends a step to `copydb.REVISIONS` (monkeypatched) to
   stand in for a later release's revision; the module's own list, not a boundary, but the only
   way to state that a copy runs only the revisions after its last.

## Batch 15

Checked first (notes 25): `gate.py` is the same at 849031dd and MojoKata main 242f5840, so
nothing is stale.

Files: `web/server/tests/test_gate.py` (`gate.py`'s file). Changed:
`test_an_address_past_its_limit_is_refused_unsigned_and_a_key_past_its_own_signed` (each
`limit` carries `Retry-After`, on windows with a clock that stands),
`test_a_body_past_a_routes_cap_is_refused_by_its_length_or_as_it_is_read` (refused on its
length before a byte is read; the streamed case now goes through `httpx.ASGITransport` so its
two pieces reach the gate as two messages: the test client joins a streamed body into one, so
the old test never had pieces counted together),
`test_a_length_that_isnt_a_number_is_read_as_none_and_the_body_held_to_its_hash` (also on the
join, a capped route). New: `test_a_body_of_exactly_a_routes_cap_is_taken_by_its_length_or_as_it_is_read`,
`test_a_call_that_fails_its_checks_or_is_a_strangers_counts_against_its_address` (one call from
no address, through `ASGITransport(client=None)`),
`test_a_connectors_calls_record_the_protocol_they_spoke`,
`test_a_delivery_not_sent_as_sealed_bytes_is_read_as_a_change_never_kept_as_a_file`,
`test_a_receipts_sealed_bytes_are_held_in_its_file_and_none_in_the_calls_body` (calls
`gate.admit` on a hand-made Starlette `Request` with the real link and finder, notes 2).
Nothing stubbed.

Counts: killed 18, standing 0, queued 20, bug 0, still left 0 (38).

Queued:

- `xǁGateǁadmit__mutmut_29`: equivalent: a missing `Body-SHA256` read as `"XXXX"` in place of
  `""` fails the 64-character check the same way, the same `unsigned` refusal (the refusal's
  signature reads the header itself, in `asked`).
- `xǁGateǁadmit__mutmut_34`: equivalent: `strip("XX0123456789abcdef")` differs only for a digest
  holding the placeholder's letter `X` (notes 13b). Doubt 1.
- `xǁGateǁadmit__mutmut_37`, `_42`, `_43`, `_44`, `_45`, `xǁGateǁadmit__mutmut_181`, `_186`,
  `_187`, `_188`: equivalent: unread text: the `unsigned` and `bad-signature` refusals' messages
  (or `null` in their place) are for the caller's log (link-protocol.md §7); this server's
  client words a refusal by its code and logs the message only (`str(out.get("message"))`), and
  the connector acts by code (connector-protocol.md §7) (notes 4; as batch 14's `_protocol`).
- `xǁGateǁadmit__mutmut_55`, `xǁGateǁadmit__mutmut_68`: equivalent: the body passed to
  `verify_request` (`None`, `b"XXXX"` for `b""`) is never read: it signs `digest or
  body_hash(body)`, and `digest` here is always the call's 64-character hex (as batch 14's
  `signed_headers__mutmut_4`, `_15`).
- `xǁGateǁadmit__mutmut_102`, `xǁGateǁadmit__mutmut_147`: equivalent: `"CONTENT-LENGTH"`,
  `"CONTENT-TYPE"`: Starlette's `Headers.get` lower-cases the name it is asked for (RFC 9110
  §5.1), so the same header is read.
- `xǁGateǁadmit__mutmut_103`, `xǁGateǁadmit__mutmut_105`: equivalent: a missing or
  non-number length read as 1 in place of 0 differs only against a cap under 1 byte; the caps
  are 16 KB (join), 64 KB (pair) or none.
- `xǁGateǁadmit__mutmut_148`: equivalent: a missing `Content-Type` read as `"XXXX"` doesn't start
  `application/octet-stream` either, the same as `""` (notes 13b).
- `xǁGateǁadmit__mutmut_178`, `xǁGateǁadmit__mutmut_179`: remove: the `missing_ok=True` on the
  unlink of a receipt whose bytes don't match their hash is never needed: `_to_file` has just
  written and closed that file under a random name nothing else knows, and nothing sweeps
  `links-in/`, so it is always there; `unlink()` alone does the same.

Proof: `EpiphanySoft/MoolaKata:47463319511`: killed 18, survived 20 (the 20 queued above).

Tried first against all 38 in a scratch copy (notes 1): the same outcome.

Doubts for the coordinator:

1. `xǁGateǁadmit__mutmut_34`: a test with a 64-character digest holding an `X` (63 hex digits
   and one `X`) kills it: refused `unsigned` today, `bad-signature` after the change, counted
   against the link rather than the address. Queued under notes 13b (data holding the
   placeholder's text); if 13b is only for data *equal to* the placeholder, it is a one-line
   test.
2. `xǁGateǁadmit__mutmut_129` is killed by the `Connector` row's `protocol` (1 after pairing
   and after a report): nothing reads that column (no route, UI or task; Settings › Connector
   shows the version, not the protocol). A `remove:` of the column and of `call.protocol`'s
   passing to `connector/manage.py`, or showing it, is the owner's.
3. `xǁGateǁadmit__mutmut_128`, `_138` (a receipt call's body `None` or `b"XXXX"`) are killed by
   a direct test of `admit` (notes 3): `deliver`, the one `files=True` route, never reads the
   body of a call whose bytes went to a file. The test pins the gate's step 4 (the bytes in the
   file, none in memory); nothing to remove, as `Call` needs a body.
4. The old streamed test of the join's cap went through the test client, which joins a
   streamed body into one ASGI message (starlette `testclient`, `request.read()`), so it never
   showed pieces counted together (`xǁGateǁadmit__mutmut_160` survived). `test_gate.py`'s
   `test_a_body_that_takes_longer_than_the_clocks_allow_is_taken` streams the same way; it still
   holds (the clock moves while `request.read()` consumes the generator, after the headers are
   checked), so I left it.

## Batch 16

Checked first (notes 25): `gate.py` is the same at 849031dd and MojoKata main 242f5840, so
nothing is stale.

Files: `web/server/tests/test_gate.py`. `Gate.route` runs only as the routers are imported
(their `@gate.route(...)` decorators), so no test reached a change to it; the new tests make
routes through the real link gate as they run, on a FastAPI app of their own
(`_made_now`, the server's own state, real link and finder), and call them signed. New:
`test_a_route_through_the_gate_takes_its_paths_parameters_and_answers_its_work_signed` (the
route's signature as FastAPI reads it, its name, doc and `gate`, the call given to the
function, the answer signed to the call),
`test_a_routes_sealed_bytes_go_to_a_file_only_where_it_takes_files_and_go_once_answered`,
`test_a_route_through_the_gate_answers_its_refusals_and_its_faults_signed` (a gate refusal on
`max_body`, the route's own refusal, a fault as `server-error` 500, each signed). Nothing
stubbed. No pragma: the route-making is tested where it runs, so it isn't the import-time kind.

Counts: killed 56, standing 0, queued 5, bug 0, still left 0 (61).

Queued:

- `xǁGateǁroute__mutmut_41`, `_46`, `_47`, `_48`: equivalent: unread text: the `server-error`
  refusal's message (or `null` in its place) is for the caller's log; the client and the
  connector act by its code (as batch 15's `admit__mutmut_37` and the rest).
- `xǁGateǁroute__mutmut_50`: remove: `missing_ok=True` on the unlink of a call's file once
  answered is never needed: no route removes or moves its file (`deliver` reads and copies it),
  so it is always there; `unlink()` alone does the same (as batch 15's `admit__mutmut_178`).

Proof: `EpiphanySoft/MoolaKata:47470328952`: killed 56, survived 5 (the 5 queued above).

Tried first against all 61 in a scratch copy (notes 1, 30; a broken copy failed first): the
same outcome.

Doubts for the coordinator:

1. `xǁGateǁroute__mutmut_50`: a direct test of a route that moves its file away to keep it
   (answered as usual, no fault) kills it (notes 3). No route does that today, so I queued it
   `remove:` as batch 15's like case; it is one short test if the owner keeps it as a rule.

## Batch 17

Checked first (notes 25): `gate.py` is the same at 849031dd and MojoKata main 242f5840, so
nothing is stale.

Files: none (no test added; every change is queued).

Counts: killed 0, standing 0, queued 6, bug 0, still left 0 (6).

Queued:

- `x__to_file__mutmut_9`, `x__to_file__mutmut_10`: mark: the 12 random bytes of a received
  file's temporary name (`token_hex(None)` is 32, or 13): nothing names its length, so it is a
  tuning value (notes 14; as batch 12's `new_name__mutmut_1`, `_2`).
- `x__to_file__mutmut_11`, `x__to_file__mutmut_12`: equivalent: the `.tmp` suffix (`XX.tmpXX`,
  `.TMP`) of a file in `links-in/`: nothing reads a name there (no sweep, glob or suffix check;
  the route is handed the path, opens it and the gate unlinks it by that path), so no output
  differs. Doubt 1.
- `x__to_file__mutmut_28`, `x__to_file__mutmut_29`: remove: `missing_ok=True` on the unlink
  when the stream fails is never needed: `open_private` has just made the file under a random
  name nothing else knows, before the `try`, and nothing sweeps `links-in/`, so it is always
  there; `unlink()` alone does the same (as batch 15's `admit__mutmut_178`, batch 16's
  `route__mutmut_50`).

Proof: none run (notes 20): nothing counted killed, and the round's records already show all 6
surviving.

Lane totals, batches 1 to 17: killed 439, standing 0, queued 146, bug 5, still left 0 (590).

Doubts for the coordinator:

1. `links-in/` is never swept: a server stopped while a receipt streams in (between
   `open_private` and the gate's unlink) leaves its `.tmp` file there for good, where
   `receipts/` sweeps such files (S14.10.5, `retention.SWEPT`). If the owner wants `links-in/`
   cleared at start or swept like `receipts/`, the suffix becomes a rule and
   `x__to_file__mutmut_11`, `_12` are one short test each; today it is a gap, not a wrong answer
   these changes show.
