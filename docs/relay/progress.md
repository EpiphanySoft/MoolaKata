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
