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

## Batch 2

Files: `web/server/tests/test_descriptors.py`.

Counts (35): killed 28, standing 0, queued 7, bug 0, still left 0.

Killed: `x__key__mutmut_18`–`_23` (tprv, yprv, zprv each refused by its prefix: a parametrized
test over xprv, tprv, yprv, zprv); `_25`, `_30`–`_35` (the extended private key's refusal, code
and words); `_38`, `_44`, `_46`, `_51`–`_56` (a WIF of each kind, mainnet and testnet,
uncompressed and compressed, refused with its words); `_36`, `_42` (a key of a WIF's length whose
first character no WIF has is not taken for one: a row in `_refusals`); `_101`, `_106`–`_108`
(the ending refusal's words: a row in `_refusals`).

Queued:

- `moolakata.bitcoin.descriptor.x__key__mutmut_92`: equivalent: a key with no ending gives `""`
  or `"XXXX"`, neither an ending, so both are refused alike.
- `moolakata.bitcoin.descriptor.x__key__mutmut_93`: remove: `_key`'s `.replace("h", "'")
  .replace("H", "'")` on the ending changes nothing: no ending in `ENDINGS` holds `h`, `H` or
  `'`, so an ending with any of them is refused either way, and an accepted one is unchanged.
- `moolakata.bitcoin.descriptor.x__key__mutmut_94`: remove: the same `h`/`H` replace (`_93`).
- `moolakata.bitcoin.descriptor.x__key__mutmut_95`: remove: the same `h`/`H` replace (`_93`).
- `moolakata.bitcoin.descriptor.x__key__mutmut_96`: remove: the same `h`/`H` replace (`_93`).
- `moolakata.bitcoin.descriptor.x__key__mutmut_97`: remove: the same `h`/`H` replace (`_93`).
- `moolakata.bitcoin.descriptor.x__key__mutmut_98`: remove: the same `h`/`H` replace (`_93`).

Proof: `dongryphon/MoolaKata:46824100069`, killed 28, survived 7 (the seven queued).

Doubts:

- The `h`/`H` replace may have been meant to read a hardened ending (`/0h/*`), which
  S1.6.1.4's endings never are; removing the replace (and `or ""`, then `rest not in ENDINGS`)
  settles all seven. Queued as `remove:` for the owner rather than an equivalent.
- The extended private keys under test are a zpub's bytes under each private version: the
  refusal is by prefix alone, before any decoding, so no real private key is needed.
- Local tries: the module copy needs `web/VERSION` above it (`paths.root_of`), so the scratch
  copy is laid out as `<dir>/web/VERSION` and `<dir>/web/server/src/moolakata`.

## Batch 3

Files: `web/server/tests/test_descriptors.py`, `web/server/tests/test_bitcoin_keys.py`,
`web/server/tests/test_wallets.py`.

Counts (29): killed 20, standing 0, queued 9, bug 0, still left 0.

Killed: `x_parse__mutmut_3` (a descriptor copied across lines and spaces reads as written
whole); `_12`, `_17`–`_19` (the checksum refusal's words: a row in `_refusals`); `_49`,
`_54`–`_56` (the sh() refusal's words: a row in `_refusals`); `_87`, `_94` (a single-key
descriptor of each kind is one key of threshold 1, which the wallet lists, with its chains and
ending); `_138`, `_145` (a multisig reads the chains its keys' ending names and writes the
ending back); `_124`, `_125` (S1.6.1.4: a multisig of 15 keys is read, of 16 refused);
`xǁRefusedǁ__init____mutmut_3` (a bad key or address is refused at `walletKeys` in the key's own
words, through `ui/wallets.checked`); `x_b58check_decode__mutmut_29`, `_30` (a one-byte
Base58Check payload reads back, a checksum alone is none); `x__convert__mutmut_24` (BIP 350's
v2 vector, whose program doesn't fill its last character, written and read);
`x__convert__mutmut_31` (a segwit address whose padding bits aren't zeros is no address: a row
in `NOT_SEGWIT`).

Queued:

- `moolakata.bitcoin.keys.x__ripemd160__mutmut_5`: equivalent: an unknown digest name raises
  `ValueError`, and the Python fallback gives the same digest.
- `moolakata.bitcoin.keys.x__ripemd160__mutmut_6`: equivalent: `hashlib.new` takes
  `"RIPEMD160"` as `"ripemd160"`, and failing that the fallback gives the same digest.
- `moolakata.bitcoin.keys.x_ripemd160__mutmut_46`: equivalent: a longer slice adds only bytes
  above the word's 32 bits (little-endian), and each sum is masked to 32 bits before use
  (checked over 300 random lengths against hashlib).
- `moolakata.bitcoin.keys.x_ripemd160__mutmut_47`: equivalent: the same as `_46`.
- `moolakata.bitcoin.keys.x_ripemd160__mutmut_51`: equivalent: a 17th word is never read (the
  word tables `_RL`, `_RR` go to 15).
- `moolakata.bitcoin.keys.x_b58check_decode__mutmut_5`: equivalent: `B58` holds each character
  once, so `rfind` finds what `find` does.
- `moolakata.bitcoin.keys.x_b58check_decode__mutmut_16`: equivalent: `int.to_bytes` takes
  `"big"` by default on Python 3.11 and later.
- `moolakata.bitcoin.keys.x_b58check_encode__mutmut_9`: equivalent: `int.from_bytes` takes
  `"big"` by default on Python 3.11 and later.
- `moolakata.bitcoin.keys.x__polymod__mutmut_19`: equivalent: every value fed is 5 bits (a
  bech32 character, a version up to 16, the hrp's halves), so `chk` stays under 2^30 and `top`
  under 2^5: a sixth generator's bit is never set.

Proof: `dongryphon/MoolaKata:46828844701`, killed 20, survived 9 (the nine queued).

Doubts:

- `b58check_decode`'s `len(raw) < 5` (`_29`, `_30`) is killed by a direct test of its rule, but
  through its callers no output can differ: each needs 21, 37 or more, or 78 bytes, so a
  one-byte payload never reaches one. For the owner: shape: the length guard only refuses a
  payload of nothing, which the callers' own lengths refuse too.
- The Refused-message kill goes through `ui/wallets.checked` (in `test_wallets.py`), where the
  words reach the user; no test there needs a server.
- The three byte-order equivalents (`_16`, encode `_9`) match batch 1's; `_polymod`'s `_19`
  rests on every caller feeding 5-bit values (hrp fixed at "bc"), not on the function itself.
