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
