# Relay progress: settling mutation survivors, lane 5

Areas bitcoin, receipts: 42 batches (docs/relay/batch-N.txt), whole functions of about 40 survivors, from the round's starting records (PR #704) at main 62ab54cb. One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 1

Files: `web/server/tests/test_descriptors.py`.

Counts (12): killed 9, standing 0, queued 3, bug 0, still left 0.

Killed: `x_checksum__mutmut_47` (checksum vectors of each length remainder by 3, from BIP 380's
reference code); `xǁDescriptorǁaddress__mutmut_13`, `_14` (a sorted multisig's address is the
same whichever order its keys are written); `x_taproot__mutmut_21`, `_23`, `_28`, `_29`, `_30`
(a tweak exactly on the curve's order is refused, code and words asserted);
`x__split_top__mutmut_6` (commas split only at the top level, nested two deep).

Queued:

- `moolakata.bitcoin.descriptor.x_checksum__mutmut_9`: equivalent: `INPUT_CHARSET` holds each
  character once (95 of 95 distinct), so `rfind` finds what `find` does.
- `moolakata.bitcoin.descriptor.x_taproot__mutmut_11`: equivalent: `int.from_bytes` takes
  `"big"` by default on Python 3.11 and later (the project pins 3.14).
- `moolakata.bitcoin.descriptor.x_taproot__mutmut_45`: equivalent: `int.to_bytes` takes `"big"`
  by default on Python 3.11 and later.

Proof: `dongryphon/MoolaKata:46821760661`, killed 9, survived 3 (the three queued).

Doubts:

- `_split_top`'s survivor is killed by a direct test of the private helper: through `parse` no
  output can differ (any nested argument fails `_key` the same way whole or split), so the owner
  may prefer it queued as `equivalent:` or the depth count simplified.
- The three byte-order equivalents could instead have `"big"` kept and marked, or dropped from
  the code; queued as equivalents, unmarked, per the brief.
- `web/dev.sh mutate check` needs a local run first here, so each kill was tried against a
  mutated copy of the module in the scratchpad (PYTHONPATH), never in `src/`, before the proof.
  The worktree's `agents` submodule was initialized for it (no tracked change).
