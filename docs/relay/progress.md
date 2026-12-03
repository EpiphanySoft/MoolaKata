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

## Batch 4

Files: `web/server/tests/test_bitcoin_keys.py`.

Counts (38): killed 19, standing 0, queued 19, bug 0, still left 0.

Killed: `x_segwit_decode__mutmut_6`, `_7` (BIP 350's `BC1SW50QGDZ25J` reads in capitals; a
mixed-case address is a row in `NOT_SEGWIT`); `_53`, `_56`, `_57` (that vector is version 16 with
a 2-byte program); `_58` (BIP 350's 40-byte program); `_59` (a 41-byte program, a row);
`_70` (BIP 173's P2WSH, version 0 of 32 bytes); `_15` (bc's checksum under another prefix,
`bx1…`, a row); `_12`, `_14`, `_20`, `_21` (BIP 173: the separator is the last 1, and a string
is at most 90 characters: 90 read, 91 refused, through a long prefix); `x__point__mutmut_38` (a
key off the curve with x past 2^255, a row in `KEYS`: a float cube rounds to a multiple of the
field there and passed the check); `xǁExtendedKeyǁchild__mutmut_31` (BIP 32: a tweak exactly on
the order makes no child, N set to child 0's tweak); `_46`, `_47`, `_54`, `_55` (a child is one
deeper, in its parent's script, and its child's address is BIP 84's first).

Queued:

- `moolakata.bitcoin.keys.x_segwit_decode__mutmut_17`: equivalent: for prefix bc a data part
  under 6 characters fails the checksum (empty: polymod 36798531) or holds no program, so it is
  None either way; only a prefix whose own expansion checks to 1 could reach `data[0]` empty.
- `moolakata.bitcoin.keys.x_segwit_decode__mutmut_18`: equivalent: a data part of exactly 6
  characters holds an empty program, refused at its length, so refusing it earlier changes
  nothing.
- `moolakata.bitcoin.keys.x_segwit_decode__mutmut_19`: equivalent: the same as `_18`.
- `moolakata.bitcoin.keys.x_segwit_decode__mutmut_24`: equivalent: `BECH32` holds each character
  once, so `rindex` finds what `index` does.
- `moolakata.bitcoin.keys.x_segwit_decode__mutmut_39`: equivalent: `_convert` reads `pad` only
  for its truth, and None is false as False is.
- `moolakata.bitcoin.keys.x__point__mutmut_8`: equivalent: unread text: `extended()` replaces
  the error with its own refusal, and taproot's key is always a derived one, on the curve.
- `moolakata.bitcoin.keys.x__point__mutmut_9`: equivalent: unread text, as `_8`.
- `moolakata.bitcoin.keys.x__point__mutmut_10`: equivalent: unread text, as `_8`.
- `moolakata.bitcoin.keys.x__point__mutmut_42`: equivalent: unread text, as `_8`.
- `moolakata.bitcoin.keys.x__point__mutmut_43`: equivalent: unread text, as `_8`.
- `moolakata.bitcoin.keys.x__point__mutmut_44`: equivalent: unread text, as `_8`.
- `moolakata.bitcoin.keys.x__point__mutmut_15`: equivalent: `int.from_bytes` takes `"big"` by
  default on Python 3.11 and later.
- `moolakata.bitcoin.keys.x__point__mutmut_33`: equivalent: P is 3 mod 4, so `(P + 2) // 4` is
  `(P + 1) // 4`.
- `moolakata.bitcoin.keys.x__sec__mutmut_11`: equivalent: `int.to_bytes` takes `"big"` by
  default on Python 3.11 and later.
- `moolakata.bitcoin.keys.xǁExtendedKeyǁchild__mutmut_19`: equivalent: `int.to_bytes`'s
  default `"big"`, as `_sec`'s.
- `moolakata.bitcoin.keys.xǁExtendedKeyǁchild__mutmut_27`: equivalent: `int.from_bytes`'s
  default `"big"`, as `_point`'s.
- `moolakata.bitcoin.keys.xǁExtendedKeyǁchild__mutmut_6`: equivalent: unread text: no caller
  derives a hardened child (chains 0 and 1, indexes from 0), and a child's error reaches only
  the server's log (`sync`'s `log.exception`).
- `moolakata.bitcoin.keys.xǁExtendedKeyǁchild__mutmut_33`: equivalent: unread text, log only,
  as `_6`.
- `moolakata.bitcoin.keys.xǁExtendedKeyǁchild__mutmut_44`: equivalent: unread text, log only,
  as `_6`.

Proof: `dongryphon/MoolaKata:46835557801`, killed 19, survived 19 (the nineteen queued).

Doubts:

- `_12`, `_14`, `_20`, `_21` are killed through `segwit_decode`'s `hrp` parameter, which every
  caller leaves at "bc": with bc no address reaches 90 characters (a 40-byte program makes 74)
  and no prefix holds a 1. For the owner: shape: the prefix is only ever bc, so the parameter
  (and with it the last-1 and 90-character rules) could go, or be kept as BIP 173 writes it.
- `_46`, `_47`, `_54`, `_55` are killed by a direct test of the child's fields, but nothing reads
  a child's `script` or `depth` (addresses take the parent's script; `depth` is read nowhere).
  For the owner: remove: `ExtendedKey.depth` is never read, and a child's script never is.
- `child`'s `N`-on-the-bound test sets the module's constant `N` (as the existing test already
  did with `N = 1`): a real tweak meets it with a chance of about 2^-128.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked: `test_wallets.py` needs `web/ui`), deleted after.

## Batch 5

Files: `web/server/tests/test_bitcoin_keys.py`.

Counts (29): killed 28, standing 0, queued 1, bug 0, still left 0.

Killed: `x_extended__mutmut_8`, `_13`–`_15` (a key not copied whole is refused in its words: a
row in `KEYS`); `_20`, `_25`–`_30` (`extended()`'s own private-key refusal, code and words);
`_71` (an account zpub is at depth 3, already pinned by batch 4's child test);
`x_address_script__mutmut_8`, `_13`, `_14` (each kind of mainnet address reads as its script,
BIP 173's P2WSH among them); `_15` (taproot is version 1 of 32 bytes: version 1 of 20 and
version 2 of 32 are refused, rows of the unread-version test); `_52`, `_55`, `_60`, `_61`, `_63`,
`_68`–`_70` (a testnet address starting m, n or 2, and tb1, bcrt1 and BCRT1, refused as testnet
in its words, through `parse`); `_54` (another coin's Base58Check, a Dash `X…`, is no address);
`x__seed_phrase__mutmut_22`, `_27`, `_30` (eleven words, or eleven with one mistyped, are no seed
phrase; a word not on the list before twelve doesn't use up their one mistyped word).

Queued:

- `moolakata.bitcoin.keys.x__seed_phrase__mutmut_28`: equivalent: `misses` is read only for its
  truth (`not misses`), and 2 is true as 1 is.

Proof: `dongryphon/MoolaKata:46840085459`, killed 28, survived 1 (the one queued).

Doubts:

- Bug beside the batch (no survivor's outcome, so not counted): a seed phrase whose first word is
  mistyped isn't seen, though `_seed_phrase`'s rule says one of the twelve may be: a miss with
  no run yet resets rather than starting one, so `abandonn abandon×10 about` passes the secret
  check (it is then refused as no address, so nothing is saved, but not as a seed phrase). The
  same holds for a window of twelve that starts right after a run's second miss. Test:
  `test_a_seed_phrase_whose_first_word_is_mistyped_is_one`, xfail strict. For the coordinator to
  file, or drop if the owner reads the rule otherwise. `_30` (`run = misses = 1`) happens to fix
  the first-word case and so also fails that xfail test; it is killed by a test of its own too
  (tried without the xfail test).
- `extended()`'s private-key words (`_20`, `_25`–`_30`) are killed by a direct test, but no
  caller reaches them: `parse`'s secret check refuses every private prefix first, a descriptor's
  `_key` refuses xprv/tprv/yprv/zprv by prefix and any other non-xpub as not an xpub, and a
  stored key was parsed before it was stored. For the owner: shape: the branch is a second guard
  that no input reaches; kept, its words pinned as a refusal's.
- `_71` (depth) is killed, but `depth` is still never read (batch 4's `remove:` doubt).
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after.

## Batch 6

Files: `web/server/tests/test_bitcoin_keys.py`.

Counts (40): killed 29, standing 0, queued 11, bug 0, still left 0.

Killed: `x_secret_kind__mutmut_8`–`_10` (an xprv run into a word, `mykeyxprv…`, is still a
secret: only the pattern search finds it, not the word-by-word check); `_26` (64 characters, one
not a hex digit, are no key); `_27` (64 hex digits in capitals are a key); `_35`–`_44` (an
extended private key of each prefix, x, y, z, t, u, v, cut short of the whole pattern, is a
secret by its prefix); `_55`, `_63` (a WIF of each network, compressed or not: 5, K, 9, c);
`x_parse__mutmut_38` (a wallet's text reads on past a repeated entry); `_40`, `_46`, `_47`
(text with `pub` after its first character is a key from 101 characters, refused in a key's
words, and at 100 an address, refused in an address's); `x_address_of_script__mutmut_1`, `_2`,
`_18`, `_19` (an OP_RETURN of P2PKH's or P2SH's length and ending has no address); `_36`, `_37`,
`_45` (BIP 350's version 16 of 2 bytes, a 4-byte script, reads back as its address); `_46` (a
segwit version past 16 has no address).

Queued:

- `moolakata.bitcoin.keys.x_secret_kind__mutmut_53`: equivalent: no 51- or 52-character token
  starting `X` decodes with a WIF's version: its first byte is 0x03 (51) or 0xCA–0xD1 (52),
  never 0x80 or 0xEF.
- `moolakata.bitcoin.keys.x_script_of__mutmut_19`: equivalent: unread text: `script_of`'s
  refusal reaches only `sources._reads`, which replaces it with "couldn't be read (Refused)", and
  it is called only on stored addresses, already read by `address_script`.
- `moolakata.bitcoin.keys.x_script_of__mutmut_24`: equivalent: unread text, as `_19`.
- `moolakata.bitcoin.keys.x_script_of__mutmut_25`: equivalent: unread text, as `_19`.
- `moolakata.bitcoin.keys.x_script_of__mutmut_26`: equivalent: unread text, as `_19`.
- `moolakata.bitcoin.keys.x_script_of__mutmut_33`: equivalent: `b"\xA9"` is the same byte as
  `b"\xa9"` (a hex escape's case).
- `moolakata.bitcoin.keys.x_script_of__mutmut_36`: equivalent: `b"\xAC"` is `b"\xac"`, as `_33`.
- `moolakata.bitcoin.keys.x_script_of__mutmut_40`: equivalent: `b"\xA9"` is `b"\xa9"`, as `_33`.
- `moolakata.bitcoin.keys.x_address_of_script__mutmut_8`: equivalent: `b"\xA9"` is `b"\xa9"`,
  as `_33`.
- `moolakata.bitcoin.keys.x_address_of_script__mutmut_12`: equivalent: `b"\xAC"` is `b"\xac"`,
  as `_33`.
- `moolakata.bitcoin.keys.x_address_of_script__mutmut_25`: equivalent: `b"\xA9"` is `b"\xa9"`,
  as `_33`.

Proof: `dongryphon/MoolaKata:46844675351`, killed 29, survived 11 (the eleven queued).

Doubts:

- `address_of_script` is read only by `dev/mocks.py` (the mock explorer), which feeds it scripts
  of its own addresses; its eight kills are by direct tests of its rule. For the owner: shape:
  no OP_RETURN or unknown version reaches it from its one caller.
- `parse`'s 100-character bound (`_46`, `_47`) is pinned as written: any bound from 91 to 110
  separates an address (at most 90) from a key (111); a key cut to 91–100 characters is refused
  as no address rather than as a key not copied whole. Both say "check it was copied whole".
- `secret_kind` treats any 64-hex-digit token as a private key, so a transaction id pasted into
  the form is refused as a secret; existing behaviour, unchanged, noted for the owner.
- The pattern search in `secret_kind` is what finds a key inside a word; the word-by-word prefix
  check finds one cut short. Each is needed for its own case.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after.

## Batch 7

Files: `web/server/tests/test_bitcoin_sources.py`.

Counts (29): killed 21, standing 0, queued 8, bug 0, still left 0.

Killed: `xǁConfigǁhosts__mutmut_16` (S13.5: a public explorer or any subdomain of one, in any
case, is no named host; `mymempool.space` is another host, named); `xǁEsploraǁ__init____mutmut_2`,
`_3`, `_4` (an explorer's address is asked without its trailing slashes, one or two, and keeps a
path's last letter, `…/BOX/`); `xǁEsploraǁ_get__mutmut_9`, `_10` (an answer of 400 is refused in
its words: a row in the explorer-failure test); `_16`, `_18` (an answer without a content type is
read as text); `x__esplora_tx__mutmut_1` (read without the tip, a transaction's depth isn't
known); `_16` (a transaction is dated only when confirmed with its block's time: unconfirmed with
a time, or confirmed without one, has no date); `_44`, `_46`, `_69`, `_71` (a transaction listed
without inputs or outputs touches nothing); `_92` (a transaction paid from the addresses has the
explorer's fee, 0 when it is 0); `x__varint__mutmut_14`–`_17` (each Bitcoin varint form, 0xFC,
0xFD, 0xFE, 0xFF, reads its count and leaves what follows); `x_parse_tx__mutmut_24` (a spend of an
output past the first is read by its little-endian index, through an Electrum history);
`xǁElectrumǁ__init____mutmut_3` (the existing no-host test now asserts the whole refusal, and the
node's too).

Queued:

- `moolakata.bitcoin.sources.xǁEsploraǁ_get__mutmut_20`: equivalent: httpx's headers are read
  without regard to case, so `CONTENT-TYPE` finds `content-type`.
- `moolakata.bitcoin.sources.xǁEsploraǁ_get__mutmut_21`: equivalent: a default of `"XXXX"` holds
  no `json`, as `""` doesn't.
- `moolakata.bitcoin.sources.xǁEsploraǁ_get__mutmut_23`: equivalent: every number an Esplora
  answer carries (sats, fees, heights) is an integer read through `int()`, which gives the same
  from a float as from a Decimal below 2^53, past any amount of bitcoin (2.1e15 sats).
- `moolakata.bitcoin.sources.xǁEsploraǁ_get__mutmut_25`: equivalent: as `_23`.
- `moolakata.bitcoin.sources.x__esplora_tx__mutmut_41`: equivalent: `paid` is read only for its
  truth, and None is false as False is.
- `moolakata.bitcoin.sources.xǁElectrumǁ__init____mutmut_12`: equivalent: request ids are only
  matched to their own answers on a connection of its own; numbering from 2 rather than 1
  changes no answer.
- `moolakata.bitcoin.sources.xǁElectrumǁ__init____mutmut_14`: equivalent: `seen` is read only in
  `test()` behind `cfg.tls`, and `_connect` sets it under TLS before then; `""` is false as None
  is.
- `moolakata.bitcoin.sources.xǁElectrumǁ__init____mutmut_15`: equivalent: `testing` is read only
  for its truth (`not self.testing`), and None is false as False is.

Proof: `dongryphon/MoolaKata:46848378953`, killed 21, survived 8 (the eight queued).

Doubts:

- `_esplora_tx`'s `tip = 0` default (`_1`) is killed by a direct call, but its one caller,
  `history`, always passes the tip. For the owner: remove: the default is never used.
- `_16`, `_44`–`_71` are killed through `history` with answers Esplora doesn't send (a status
  with a time but not confirmed, or confirmed without a time; a transaction without `vin` or
  `vout`). For the owner: shape: the guards are kept against a malformed answer, their rule
  pinned.
- `_varint`'s 0xFE and 0xFF forms (`_14`–`_17`) are killed by a direct test of the varint, but
  `parse_tx` reads varints only for input and output counts and script lengths, which consensus
  keeps under 65,536 (scripts at most 10,000 bytes, a block's inputs about 24,000; witness data
  is never read). For the owner: shape: kept as Bitcoin writes the varint.
- `parse_float=Decimal` in `Esplora._get` (`_23`, `_25`) could be dropped (remove:) since no
  Esplora number is a float; queued as an equivalent, unmarked.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after. No stubs beyond the existing ones (HTTP client and socket, outside
  boundaries).

## Batch 8

Files: `web/server/tests/test_bitcoin_sources.py`.

Counts (32): killed 28, standing 0, queued 4, bug 0, still left 0.

Killed: `xǁElectrumǁ_connect__mutmut_3` (the guard is asked of the host and port an admin named:
the test's stand-in guard asserts both); `_12`, `_15` (a connection is given 20 seconds: the
stand-in connection asserts its timeout); `_22`, `_24` (over TLS the host's name goes in the
handshake, while the connection is to the guard's address); `_43`, `_44`, `_45`, `_47`–`_54`
(S1.6.2.4: a server with no certificate confirmed, or another one, is refused in its own words,
with the fingerprint it showed, and never read); `_57`, `_58`, `_60`, `_61`, `_64`–`_67` (the
handshake names MoolaKata and protocol 1.4); `xǁElectrumǁ_line__mutmut_13` (an answer exactly
the size allowed is read, one byte more refused); `_23`, `_24`, `_26` (notices and an answer
that arrive in one read are taken a line at a time).

Queued:

- `moolakata.bitcoin.sources.xǁElectrumǁ_connect__mutmut_17`: equivalent: `SSLContext`'s
  `check_hostname` setter takes None as False (checked: it reads back False, and `CERT_NONE` is
  then accepted).
- `moolakata.bitcoin.sources.xǁElectrumǁ_connect__mutmut_30`: shape: a TLS server presenting no
  certificate never happens under the default context (no anonymous ciphers), so `or b""` only
  picks which arbitrary fingerprint such a server would show.
- `moolakata.bitcoin.sources.xǁElectrumǁ_connect__mutmut_37`: equivalent: `seen` is a SHA-256
  hex digest, 64 characters, never `""` nor `"xxxx"`, so with none confirmed it differs either
  way.
- `moolakata.bitcoin.sources.xǁElectrumǁ_line__mutmut_5`: equivalent: `recv`'s size only bounds
  each read; the buffer and the lines taken from it are the same.

Proof: `dongryphon/MoolaKata:46851539834`, killed 28, survived 4 (the four queued).

Doubts:

- `_3` is killed by the test's stand-in guard asserting the port it is asked of; through
  `net.Guard` the port reaches only the resolver (`getaddrinfo(host, port)`), whose addresses
  don't depend on it, and the guard judges by host alone. For the owner: the port is kept as the
  guard's signature asks.
- `_15` (21 seconds) is killed by pinning the 20-second timeout, a value no requirement names;
  `_12` (no timeout, a read that could wait forever) is the one that matters.
- The TLS tests stand in for the handshake only: a real `ssl.SSLContext` subclass whose
  `wrap_socket` records how it was called and gives the server's certificate as DER bytes; the
  real-socket check stays in `test_mocks.py`. `_connected` now takes `tls` (and any field) from
  its caller.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after.

## Batch 9

Files: `web/server/tests/test_bitcoin_sources.py`, `web/server/tests/test_wallets.py`.

Counts (38): killed 26, standing 0, queued 12, bug 0, still left 0.

Killed: `xǁElectrumǁcall__mutmut_2`, `_7`, `_8`, `_9` (each request is JSON-RPC 2.0, its keys
exactly `jsonrpc`, `id`, `method`, `params`, with an id of its own); `_30`, `_31`, `_32` (only a
line without an id is a notice: one with another request's id that names a method is refused,
a row in `test_wallets.py`'s answer-not-to-the-request test); `xǁElectrumǁ_tx__mutmut_6`, `_14`
(a raw transaction is asked for as hex: a stand-in server that, as Electrum servers do, refuses
a `verbose` that isn't a boolean and gives a dict for true); `xǁElectrumǁ_history__mutmut_10`,
`_13`, `_26`, `_28`, `_43`, `_46` (a history, tip or header answer of another kind than asked is
refused naming its request, exact words); `_24` (a wallet without transactions asks only its
histories, never the tip); `_35`, `_36`, `_37`, `_57`, `_58`, `_59`, `_71`, `_73` (a transaction
is dated by its block's header, read little-endian at bytes 68 to 72 of Bitcoin's real genesis
header, whose bits follow and aren't zero; each block's header asked once, none for height 0 or
-1; block 1 is dated and 10 deep at tip 10); `_92`, `_97` (a spend from three inputs, two ours
and one another's, has the whole fee and touches each of our addresses an input or output
names).

Queued:

- `moolakata.bitcoin.sources.xǁElectrumǁcall__mutmut_3`: equivalent: ids counting down (-1, -2,
  …) are still each request's own, as batch 7's `__init__` `_12`.
- `moolakata.bitcoin.sources.xǁElectrumǁcall__mutmut_4`: equivalent: ids counting by 2 are still
  each request's own, as `_3`.
- `moolakata.bitcoin.sources.xǁElectrumǁcall__mutmut_23`: equivalent: no Electrum answer read
  carries a float (heights, hex, version strings), as batch 7's Esplora `_get` `_23`.
- `moolakata.bitcoin.sources.xǁElectrumǁcall__mutmut_25`: equivalent: as `_23`.
- `moolakata.bitcoin.sources.xǁElectrumǁcall__mutmut_26`: equivalent: `""` is no dict, as None
  isn't, so an unreadable line is refused alike.
- `moolakata.bitcoin.sources.xǁElectrumǁ_tx__mutmut_10`: equivalent: the protocol's `verbose`
  defaults to false, so leaving it out asks for the same hex.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_33`: equivalent: the tip is read only
  for a transaction, and with no transactions there is none.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_68`: equivalent: `times` holds only
  heights above 0, so `times.get` of 0 or below is None either way.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_70`: equivalent: as `_68`.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_87`: equivalent: only a coinbase spends
  the null txid, and a coinbase has exactly one input (consensus), so `break` after it is
  `continue`.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_102`: equivalent: unread value: at net 0
  the only reader, `sync`, skips the transaction (`not t.net`), and reads a fee only when net is
  below 0.
- `moolakata.bitcoin.sources.xǁElectrumǁ_history__mutmut_103`: equivalent: as `_102`.

Proof: `dongryphon/MoolaKata:46854955190`, killed 26, survived 12 (the twelve queued).

Doubts:

- `_102`/`_103`: Esplora gives a fee whenever an input is ours (`paid`), Electrum only when net is
  below 0; the two differ only at net 0 or above with an input of ours (a coinjoin), where
  `sync` reads no fee. Not pinned either way; the owner may want one rule for both sources.
- `_30`–`_32` pin that a line with an id and a method is refused as another request's answer; the
  Electrum protocol has no server-to-client requests, so that is today's reading, not a
  protocol rule.
- `_24` and `_35`/`_36` are killed by the requests asked (no tip for an empty wallet, no header
  for height 0 or -1, one per block); through `sync` only a failing extra request would differ
  (a real server has no header for -1).
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after; the local tries matched the proof exactly. No stubs beyond the
  existing ones (the socket and the server's answers, outside boundaries).

## Batch 10

Files: `web/server/tests/test_bitcoin_sources.py`, `web/server/tests/test_wallets.py`.

Counts (26): killed 21, standing 0, queued 5, bug 0, still left 0.

Killed: `xǁBitcoinNodeǁ__init____mutmut_3` (already pinned by batch 7's whole-refusal test of a
node with no host); `_7`, `_9`, `_10` (a node over TLS is asked at its `https://` address, which
its failure names); `_16`–`_19` (the RPC user and password are sent as Basic auth, a blank one
blank, never as `None`: both set, both blank, password blank); `xǁBitcoinNodeǁcall__mutmut_7`–`_13`
(each request is JSON-RPC 1.0, exactly `jsonrpc` "1.0", `id` "mk", `method`, `params`);
`call__mutmut_25` (a node that can't be reached names the error's kind, `(ConnectError)`: the
existing row now asserts the whole words); `x_descriptors__mutmut_24`, `_25`, `_36` (an xpub,
ypub or zpub is given as its script's descriptor, pkh, sh(wpkh) or wpkh, of both chains, ranged
to 0 when nothing is derived yet); `xǁStubǁtest__mutmut_1`, `_2` (dev mode's Settings › Bitcoin
Test shows the stub's answer whole: the existing settings test now asserts it exactly).

Queued:

- `moolakata.bitcoin.sources.xǁBitcoinNodeǁ__init____mutmut_30`: equivalent: HTTP header names
  are read without regard to case (httpx's headers and RFC 9110), so `authorization` is
  `Authorization`.
- `moolakata.bitcoin.sources.xǁBitcoinNodeǁ__init____mutmut_31`: equivalent: `AUTHORIZATION`, as
  `_30`.
- `moolakata.bitcoin.sources.xǁBitcoinNodeǁcall__mutmut_34`: equivalent: each amount is rounded
  to sats at once (`round(amount * SAT)`), and a float's error there stays under half a satoshi
  up to 21 million BTC (relative error at most about 2^-52, times 2.1e15 sats is under 0.47;
  checked over 2 million random amounts), so a float reads the same sats as a Decimal.
- `moolakata.bitcoin.sources.xǁBitcoinNodeǁcall__mutmut_36`: equivalent: as `_34`.
- `moolakata.bitcoin.sources.x_descriptors__mutmut_19`: equivalent: `bytes.fromhex` reads hex
  digits in either case.

Proof: `dongryphon/MoolaKata:46858432774`, killed 21, survived 5 (the five queued).

Doubts:

- `parse_float=Decimal` in `BitcoinNode.call` (`_34`, `_36`) carries a comment citing S14.3 ("a
  float would lose a satoshi"), which the rounding to sats makes untrue here; as batch 7's
  Esplora `_get`, it could be dropped (remove:) or kept as a guard. Queued as equivalents,
  unmarked.
- The request's `id` value "mk" (`_12`, `_13`) is pinned with the whole body, as batch 9 pinned
  Electrum's; nothing reads the answer's id, so through a real node only the `jsonrpc` version
  matters (Bitcoin Core refuses any version but "1.0" and "2.0").
- The blank-user and blank-password cases (`_17`, `_19`) are reachable: the RPC user is optional
  in Settings and a new host clears the password (S16.7); a node refuses either way, so the rule
  pinned is what is sent, not what the node answers.
- `_node` in `test_bitcoin_sources.py` now takes config fields, and `Http` records each posted
  body; no new stubs. Local tries used a scratch copy of the package (with `web/VERSION`,
  `web/ui` and `docs` linked), deleted after; they matched the proof exactly.

## Batch 11

Files: `web/server/tests/test_bitcoin_sources.py`.

Counts (55): killed 55, standing 0, queued 0, bug 0, still left 0.

Killed: every survivor of `Stub.history` (`xǁStubǁhistory__mutmut_6`–`_86`), by two tests that pin
dev mode's stub wallet source as the price stub's walks are pinned (S17.7: "a made-up history,
the same for an address every time"), read with the clock fixed mid-afternoon
(15:37:12.345678 UTC): the whole history of an address that received and spent (`addr27`), one
that only received (`addr0`), one that received nothing (`addr1`), one whose hash's first byte
is exactly 42 (`addr264`, nothing: `_18`, `_19`) and one whose fifth byte is exactly 64
(`addr5367`, received and never spent: `_56`, `_57`), each transaction whole (txid, date at
noon UTC, net, fee, address); and the counts, net, fees and days back of a thousand addresses'
histories (197 received, 34 spent), in whole sats.

Proof: `dongryphon/MoolaKata:46861574088`, killed 55, survived 0.

Doubts:

- `_85` (`sats / 2`) is killed only by asserting each net is an `int`: every stub amount is even
  (`* 700 + 1_000_000`), so the float half equals the whole one; `Tx.net` is declared `int` sats,
  so the type is pinned as "whole sats".
- The test addresses are plain strings (`addr<n>`), not real addresses: the stub hashes whatever
  it is given, and these are found to sit on its hash bounds.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after: all 55 killed locally. No stubs; the clock is fixed through
  `clock._fixed` (monkeypatch).

## Batch 12

Files: `web/server/tests/test_bitcoin_sync.py`.

Counts (9): killed 9, standing 0, queued 0, bug 0, still left 0.

Killed: `x_config__mutmut_20`, `_28` (a node is asked with every Bitcoin setting: the whole
`Config` read, its RPC user among them); `x_source__mutmut_3` (the node's password is unsealed
with the server's key and sent: the Basic auth header the made node carries is `user:password`);
`x_config__mutmut_9` (the egress guard's hosts are read without the secrets key, so a sealed
password is never opened for them: with one saved, `hosts` still answers); `x_hosts__mutmut_5`,
`_6` (the node's host is opened only once a wallet exists: not for no account, nor for an account
of another type, nor once the wallet is deleted); `x_source__mutmut_10`, `_11` (the stub source's
refusal outside dev mode, its words whole: the existing test now asserts them exactly);
`x__scan__mutmut_35` (each round reads the history of the wallet the node was given: the
existing stand-in node now records the name each read asks).

Proof: `dongryphon/MoolaKata:46864179164`, killed 9, survived 0.

Doubts:

- `hosts`' `Account.deleted == false()` (`_6`) is killed rather than listed as "standing:
  filter": its one caller, `ui/prices.apply_egress`, reads unscoped, so the filter is the only
  one and a deleted wallet would otherwise keep the node's host open.
- The stub refusal's words (`_10`, `_11`) are pinned as a read's failure the wallet shows
  (S1.6.2.5). Saving the stub is refused outside dev mode (422), so it is reached only by a
  server that saved it in dev mode and runs without stubs now.
- No new stubs: settings and the sealed password are written through `settings.put` and the
  secrets repository, the wallet and its deletion through the API; the stand-in node is the
  existing one (the RPC boundary). Local tries used a scratch copy of the package (with
  `web/VERSION`, `web/ui` and `docs` linked), deleted after: all 9 killed locally.

## Batch 13

Files: `web/server/tests/test_bitcoin_sync.py`.

Counts (38): killed 26, standing 0, queued 12, bug 0, still left 0.

Killed: `x_sync_account__mutmut_10` (the not-saved refusal's words: the existing test now asserts
them exactly); `_37`, `_38`, `_42`, `_43`, `_52`, `_56` (an address's count is of the read's
transactions that touched it, each once: two for the first receive address, one for the second,
none for every other shown); `_101` (a read of the second wallet proposes the owner's coins moved
from the first as a pair, S1.7.1); `_104`–`_106`, `_108`–`_111`, `_117`–`_126` (S4.4: a read
that records the first coins while bitcoin has no stored price runs the `prices` task now; not
when bitcoin is priced, nor when nothing is recorded; another coin's price (ETH) or a fund listed
as BTC (class etf, S2.1) isn't bitcoin's); `x__price__mutmut_6` (a fee's sats are sold at the
price the wallet's owner typed for the day).

Queued:

- `moolakata.bitcoin.sync.x_sync_account__mutmut_1`: equivalent: the first read's session scope is
  never used: `chosen` and `config` read Setting through statements unscoped on their own
  (`settings.saved`, `settings.get`), and Secret has no access view, so no query differs.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_2`: equivalent: unread text (an `unscoped=` reason).
- `moolakata.bitcoin.sync.x_sync_account__mutmut_3`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_21`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_22`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_32`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_33`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_71`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_72`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_5`: remove: `chosen`'s `server` parameter is
  never read (it reads only the setting), so `chosen(None, s)` is the same.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_113`: equivalent: the join's ON restates
  Price's one foreign key to Instrument, which SQLAlchemy infers when it is `None`.
- `moolakata.bitcoin.sync.x_sync_account__mutmut_115`: equivalent: the ON left out, inferred the
  same, as `_113`.

Proof: `dongryphon/MoolaKata:46871065181`, killed 26, survived 12 (the twelve queued).

Doubts:

- `_10`'s refusal is killed by a direct call, but no caller reaches it: the read-now route
  (`ui/wallets.sync_wallet`) and the hourly `sync_all` both check `chosen` first, with their own
  words (the route's "No wallet is read…", capitalised; the hourly read returns quietly). For the
  owner: remove: `sync_account`'s own `chosen` guard restates its callers', reached only if the
  setting were removed between the two reads.
- The price task is observed by replacing `server.tasks.run_now` with a recorder (as
  `test_watchlist.py` and `test_prices_edges.py` do): the test server registers no tasks, and the
  task is the boundary (a background run). The explorer is a stand-in source (`sync.source`
  monkeypatched, as the file's existing tests do); records and prices are real rows.
- `unpriced` looks only at stored closes (`Price`), not a price the owner typed: with a typed
  BTC price and no close, the first coins still run the price task. Pinned as written (the
  parametrized rows store closes only); noted in case the owner reads S4.4 otherwise.
- `_1` holds only while every read in that block is of Setting through `settings.*` or of
  Secret; a guarded read added there later would fail loudly (Unscoped), not read wrongly.
- Local tries used a scratch copy of the package (with `web/VERSION`, `web/ui` and `docs`
  linked), deleted after; they matched the proof exactly.

## Batch 14

Files: `web/server/tests/test_bitcoin_sync.py`.

Counts (30): killed 26, standing 0, queued 4, bug 0, still left 0.

Killed: `x__fee__mutmut_8`, `_17`, `_25`–`_27`, `_30`–`_33`, `_40`, `_44`, `_52`, `_56`, `_64`,
`_74`, `_78`–`_82` (S8.19: a fee's two records read whole: the sale of its sats at the owner's
typed price for the day over an older close, by the wallet's own lot method (`hifo`), named
"Network fee: its sats sold", beside the cash fee "Bitcoin network fee" of minus the same amount
with no instrument, quantity, price or lot method, both tied to the transfer; a second row, a fee
of 0.01 BTC at July 2010's $0.06, is worth $0.00, which `qty / price` would make $0.17);
`x_revalue_fees__mutmut_11`, `_24`, `_25`, `_35`, `_57` (three fees waiting at 0: a day still
without a price leaves its fee waiting but not the ones after it, each valued at its own day's
price, not the latest, a price the owner typed among them, the count is of those valued, and a
fee once valued keeps its value when a close for its own day comes later); `_12` (a waiting fee's
sale its owner deleted through the save is not valued, nor its cash moved).

Queued:

- `moolakata.bitcoin.sync.x__fee__mutmut_4`: equivalent: `record` runs `revalue_fees` after every
  `_fee` in the same session, which values any sale left at 0 at the same `_price(s, btc, day,
  owner)` and writes its amount, price and cash; a sale `_fee` left unpriced is valued there.
- `moolakata.bitcoin.sync.x__fee__mutmut_6`: equivalent: no price for `None`, so valued by
  `revalue_fees` after, as `_4`.
- `moolakata.bitcoin.sync.x__fee__mutmut_14`: equivalent: a value of 0 always is valued by
  `revalue_fees` after, as `_4` (a value that rounds to $0.00 is valued again to $0.00 there).
- `moolakata.bitcoin.sync.x_revalue_fees__mutmut_17`: equivalent: SQLite's LIKE ignores ASCII
  case, so `BTCFEE:%` matches what `btcfee:%` does (as `mark_gone`'s `btc:%` already marked).

Proof: `dongryphon/MoolaKata:46876602300`, killed 26, survived 4 (the four queued).

Doubts:

- For the owner, beside `_4`, `_6`, `_14`: remove: `_fee`'s own valuing restates `revalue_fees`,
  which `record` runs right after on the same rows; `_fee` could write every fee at 0 and leave
  the valuing to it (one place for the rule), or keep it as is.
- `revalue_fees`'s count (`_57`) is read by no caller (`record` and `user_zones` ignore it); killed
  by the direct test as its stated result. remove: the return value could go.
- `_11` is killed by pinning that a fee once valued keeps its value when a close for its own day
  arrives later (it was valued at the latest close before it). That is the code's rule as
  written ("Fees recorded before bitcoin had a price"); the owner may read S8.19 as "the day's
  price" once known, in which case a backfilled close would revalue it, and this test would change.
- A fee valued at $0.00 (a tiny fee at an early price) stays at amount 0, so every later read's
  `revalue_fees` values it again to $0.00: harmless, noted only.
- `_12`'s rule (a deleted waiting sale is left, its cash too) is pinned as written; the cash
  row stays live at 0 beside a deleted sale. The deletion goes through the save (`edits.remove`),
  which allows it with no question.
- The new tests call `refresh.install()` as the file's other fee test does (stored closes are read
  through it). No stubs. Local tries used a scratch copy of the package (with `web/VERSION`,
  `web/ui` and `docs` linked), deleted after; they matched the proof exactly.

## Batch 15

Files: `web/server/tests/test_bitcoin_sync.py`, `web/server/tests/test_bitcoin_dates.py`.

Counts (35): killed 28, standing 0, queued 7, bug 0, still left 0.

Killed: `x_record__mutmut_26`, `_34`–`_36`, `_75`, `_76`, `_78`, `_79`, `_90`, `_102`, `_117`,
`_119`, `_120`, `_122`–`_124`, `_128`–`_130`, `_133`, `_134`, `_137`, `_138` (S1.6.2.6: a read's
transfers recorded whole: the first read makes the coin BTC, "Bitcoin", crypto; coins received
a transfer in at 0, "Received bitcoin", memo the txid alone though the sender paid a fee, no lot
method; coins sent a transfer out at 0, "Sent bitcoin", by the wallet's own lot method (`hifo`),
memo "txid … · network fee 12,000 sats"; a coinjoin's send of nothing but the wallet's share
"Network fee", quantity 0, memo ending "1,500 sats (this wallet's share)"); `_56`, `_57` (a
transaction is recorded exactly 6 deep, one of unknown depth too, and one 5 deep waits without
holding back the others, though dated earlier: block times aren't in order); `_162` (the same
transaction read again once bitcoin has a price values its fee that waited);
`x__keep_moments__mutmut_7`, `_9` (in test_bitcoin_dates: a recorded moment stays, with its
date, when a later read has another, the transaction mined again in another block; a read gives
a moment only to its own wallet's record, not to another user's wallet in the same transaction).

Queued:

- `moolakata.bitcoin.sync.x_record__mutmut_12`: equivalent: `have` is only asked for
  `btc:<txid>`, which `like("btc:%")` always matches; without the filter the set holds the
  account's other fitIds too, none of which can equal one.
- `moolakata.bitcoin.sync.x_record__mutmut_17`: equivalent: SQLite's LIKE ignores ASCII case,
  so `BTC:%` matches what `btc:%` does (as batch 14's `revalue_fees` `_17`).
- `moolakata.bitcoin.sync.x_record__mutmut_33`: equivalent: `repo.instrument` upper-cases the
  symbol both to find the coin and to make it, so `"btc"` finds and makes `BTC` the same.
- `moolakata.bitcoin.sync.x_record__mutmut_59`: equivalent: a net of 0 is skipped above
  (`not t.net`), so `<= 0` and `< 0` never differ.
- `moolakata.bitcoin.sync.x_record__mutmut_60`: equivalent: `net` is whole sats (an `int` from
  every source), so `< 1` is `<= 0`, and 0 is skipped above, as `_59`.
- `moolakata.bitcoin.sync.x_record__mutmut_92`: equivalent: `record` runs `_keep_moments` on the
  same read right after, which gives every row recorded without its moment the read's own
  (`confirmedAt` is never None for a recorded one), so the row ends with the same moment.
- `moolakata.bitcoin.sync.x_record__mutmut_104`: equivalent: the moment left out, given by
  `_keep_moments` the same, as `_92`.

Proof: `dongryphon/MoolaKata:46883450687`, killed 28, survived 7 (the seven queued).

Doubts:

- `_92`/`_104` for the owner: remove: `record` could leave `confirmedAt` to `_keep_moments` (or
  keep both; setting it where the row is made reads plainer).
- `_57` (`break` for `continue`) differs only when a shallower transaction sorts first, which
  needs block times out of order (allowed: a block's time need only pass the median of the 11
  before it). The test pins that case; a reader may count it as near-equivalent, but a `break`
  there would hold back a deep transaction for an hour.
- `_keep_moments__mutmut_9`: pinned as the code's rule, the first moment kept with its date. A
  reorganisation that mines the transaction again in another block is the only way a read has a
  different moment; the owner may prefer the latest moment kept (the date would still stay).
- `_keep_moments__mutmut_7`: killed with another user's wallet in the same transaction: `record`
  runs in an unscoped session (`sync_account`), so the account filter is the only one; without
  it a read would write another user's rows (the same true moment, but not its wallet's read).
- No stubs: records are made by `sync.record` on real rows, the price as a stored close with
  `refresh.install()` as the file's other fee tests do. Local tries used a scratch copy of the
  package (with `web/VERSION`, `web/ui` and `docs` linked), deleted after: 28 killed, the 7
  queued survived.

## Batch 16

Files: `web/server/tests/test_bitcoin_sync.py`, `web/server/tests/test_bitcoin_transfers.py`.

Counts (32): killed 14, standing 0, queued 18, bug 0, still left 0.

Killed: `x_sync_all__mutmut_15`–`_17` (the hourly read asks the explorer for each live, open
wallet's addresses and nothing else: not a deleted wallet, a closed one, nor a checking
account); `_70`, `_71` (one wallet's unexpected failure doesn't stop the others being read, and
the task then fails in the words "a wallet couldn't be read; the server's log says why");
`_26` (a wallet's failure met before the server stops is still reported: `return` for `break`
dropped it); `x__taken__mutmut_6`–`_8`, `_13`, `_14` (a side is taken only by its owner's own
live pairs proposed or confirmed, not by one turned down or deleted, nor by another owner's; and
through `propose`, a pair turned down frees its sides to pair with another: coins sent to an
exchange pair with its next line of the same amount); `x__chain__mutmut_4`–`_6` (a wallet's row's
transaction on the chain is its txid; a fee's rows (`btcfee:`, `btcfeecash:`), an import's line
and a typed one have none).

Queued:

- `moolakata.bitcoin.sync.x_sync_all__mutmut_2`: equivalent: unread text (an `unscoped=` reason).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_3`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_32`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_33`: equivalent: unread text, as `_2`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_5`: remove: `chosen`'s `server` parameter is never
  read (as batch 13's `sync_account` `_5`), so `chosen(None, s)` is the same.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_23`: equivalent: `error` is only tested for truth
  (`error or …`, `if error`) and never returned, so `""` acts as `None` throughout.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_48`: equivalent: unread text (a log line's argument).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_49`: equivalent: unread text (a log line's wording).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_50`: equivalent: unread text (a log line's argument).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_51`: equivalent: unread text (a log line's wording).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_57`: equivalent: unread text, as `_48`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_58`: equivalent: unread text, as `_49`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_59`: equivalent: unread text, as `_50`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_60`: equivalent: unread text, as `_51`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_63`: equivalent: unread text (a log line's argument;
  `log.exception` still logs the traceback).
- `moolakata.bitcoin.sync.x_sync_all__mutmut_64`: equivalent: unread text, as `_63`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_65`: equivalent: unread text, as `_63`.
- `moolakata.bitcoin.sync.x_sync_all__mutmut_66`: equivalent: unread text, as `_63`.

Proof: `dongryphon/MoolaKata:46890652605`, killed 14, survived 18 (the eighteen queued).

Doubts:

- `_taken__mutmut_6` is killed by a direct test of `_taken`; through `propose` it can't matter:
  a match only ever holds its owner's transactions (`propose` makes it from the owner's
  accounts, and no account changes owner). shape: the owner filter is redundant for the result
  (it is the index's lead column, so it stays cheaper to keep).
- `_taken__mutmut_7` is killed with a match marked deleted directly (`mark_deleted`): no code
  deletes a match on its own. A match whose transaction is deleted is deleted only through its
  Effective view (`TransferMatchEffective`), while `_taken` reads the match's own column, so in
  an unscoped `propose` (the hourly read) a pair whose one side was deleted may still take the
  other side and keep it from pairing again. Not tried; may be worth a look by the owner.
- `_chain__mutmut_4`–`_6` are killed by a direct test of `_chain`'s stated result; its callers
  only compare `_chain` values for equality and truth, so through them stripping the prefix
  can't matter (remove: `_chain` could return the fitId as is).
- The log lines are queued as unread text per the notes, though the task's error words send an
  admin to the server's log; the traceback `log.exception` writes stays under every change.
- Stand-ins: the explorer only (`sync.source` monkeypatched, the network boundary), as the file's
  other tests; a `RuntimeError` it raises stands for any unexpected failure, and it sets
  `ctx.stop` to stand for the server stopping during a read. Wallets are made, deleted and closed
  through the API; pairs by `sync.record` and `propose` on real rows. Local tries used a scratch
  copy of the package (with `web/VERSION`, `web/ui` and `docs` linked), deleted after; they
  matched the proof exactly.

## Batch 17

Files: `web/server/tests/test_bitcoin_transfers.py`.

Counts (40): killed 33, standing 1, queued 6, bug 0, still left 0.

Killed: `x_propose__mutmut_6`, `_22` (a side deleted, or in a wallet deleted, is never
proposed: an account's rows are deleted with it, not marked); `_19` (cash moved, a file's send
and receive of its account's own currency, no instrument and no quantity, is never proposed);
`_21`, `_42` (a pair deleted frees its sides to be proposed again, but a side linked by a pair
confirmed never is); `_51` (a side in a pair proposed is never proposed with another, an
exchange's line of the same amount); `_73` (coins sent pair with their own transaction's
receipt before an exchange's line of the same amount nearer in days); `_79`, `_80`, `_81`,
`_87`, `_91` (a line with no transaction pairs only the same amount of the same coin in another
account: not half the amount, not its own account's, not a line of no quantity either way);
`_112`–`_114` (three sends, two receipts: two pairs, each receipt once, the count 2;
`_81` too);
`_98` (by batch 16's test of a pair turned down freeing its sides); `x_pending__mutmut_8` (by
the deleted-pair test, which reads `pending` unscoped); `x_confirm__mutmut_17`, `_26`, `_27`,
`_29`, `_32`, `_33`, `_35`, `_43`, `_44`, `_51`, `_52`, `_57`–`_60` (S1.7.1, S2.2: confirmed,
the shares arrive as the two lots they left with, day, quantity and basis, the one without a
basis still `basisMissing`; returns 2; the receipt's own lot deleted by the one who confirmed,
a lot it lost before keeps its deletion's moment, the source account's lots untouched);
`x_describe__mutmut_38` (a pair of 1.5 BTC shows 150,000,000 sats).

Standing:

- `moolakata.bitcoin.transfers.x_pending__mutmut_6`: standing: filter: `pending` runs only in
  the caller's session (`/transfers/bitcoin`, its answer), whose `TransferMatch` view shows a
  user only their own pairs.

Queued:

- `moolakata.bitcoin.transfers.x_propose__mutmut_20`: equivalent: `outs` and `ins` take only
  `transfer-out` and `transfer-in` rows below, so the kind filter in the query changes nothing.
- `moolakata.bitcoin.transfers.x_propose__mutmut_41`: equivalent: another owner's pairs turned
  down hold only that owner's transactions (each pair is made from its owner's accounts, and no
  account changes owner), never one of `rows`.
- `moolakata.bitcoin.wallet.x_keys_of__mutmut_3`: equivalent: ids are UUIDv7 and sort by
  creation time (schema.md §2), as `createdAt` does; with the clock fixed (the mockup's build)
  `createdAt` ties and the id orders, the same.
- `moolakata.bitcoin.wallet.x_keys_of__mutmut_5`: equivalent: ordering by the id alone, as `_3`.
- `moolakata.bitcoin.wallet.x_keys_of__mutmut_4`: equivalent: `WalletKey` is WITHOUT ROWID, so
  keys of the same `createdAt` come back in key (id) order with or without the tie-break.
- `moolakata.bitcoin.wallet.x_keys_of__mutmut_6`: equivalent: as `_4`.

Proof: `dongryphon/MoolaKata:46900933199`, killed 33, survived 7 (the standing one and the six queued).

Doubts:

- `_21` and `_42` are killed with matches marked deleted directly (`mark_deleted`), as batch
  16's `_taken__mutmut_7`: no code deletes a match's own row, though its partial unique index
  (`NOT deleted`) allows a deleted pair's twin. Without that state both filters are equivalent:
  a linked side is always in a confirmed pair (taken), and a deleted pair can't exist.
- `x_pending__mutmut_8` is killed only because that test reads `pending` unscoped with a
  deleted pair present; in the caller's session the view hides deleted pairs (standing: filter,
  as `_6`).
- `_87`/`_91`: a transfer line of no quantity is reachable (a CSV with no quantity column:
  `_add_row` keeps `row.quantity` None). Two such lines, both of no quantity, in different
  accounts within days still pair (`0 == 0`); the owner may want them never proposed.
- `confirm`'s return (`_35`, `_58`–`_60`) is unread by its caller (`answer_transfer`); killed by
  a direct test of the stated return. remove: the count could go.
- `confirm`'s stored lots: figures replay the source account (`_carried_in`), so they matter
  where the stored lots are read: the move's basis on the transactions list, its typed lots
  (`_lots_of`), the dashboard's lots without a basis, and once the source is deleted. `confirm`
  doesn't copy `acquiredMissing`: a lot moved in whose day bought was missing arrives in the
  stored rows with its stand-in day as if known (`_lots_of` then shows it). Not tried; may be
  worth a look.
- No stand-ins: rows by `sync.record`, typed trades and moves through the API, edits on real
  rows (`fitId`, `instrumentId`, `quantity`, `date`) standing for an exchange's or a file's
  line, as the file's other tests do. The clock is set with `clock.fix` (released after) so the
  deletions' moments are told apart. Local tries used a scratch copy of the package (with
  `web/VERSION`, `web/ui` and `docs` linked), deleted after: 33 killed, the 7 others survived.
- Merged main's 53667d31 first (notes item 8), a signed merge commit.

## Batch 18

Files: `web/server/tests/test_wallets.py`, `web/server/tests/test_bitcoin_transfers.py` (the
batch 17 follow-up's test only).

Counts (34): killed 23, standing 0, queued 11, bug 0, still left 0.

Killed: `x_replace__mutmut_1`, `_19`, `_21` (keys taken out in one save are deleted at that
save's one moment: with a moment per key, two keys taken out together differ), `_18` (deleted
by the one who saved); `x_extend__mutmut_17` (an address typed in a later save, which the
wallet's key already watches, adds no second row); `_51` (S1.6.1: a ypub's and an xpub's
addresses are wrapped segwit and legacy, the published BIP49 and BIP44 ones); `_72`, `_75` (a
zpub, a ypub and an xpub in one wallet each watch their own 40 addresses: a key never reads
another key's rows as its own); `_61` (an address used in another of the owner's wallets never
moves this wallet's gap); `_37`, `_38`, `_113`–`_115` (`extend` returns how many it added: 0
with nothing new, 2 past a used receive 1, a typed address 1 then 0);
`x__wallet_account__mutmut_5`, `_9` (S10.4: one who reads a wallet shared at Read sees it but
can't sync it: 403 `share-read-only`, "You can read this account but not change it.");
`_13`, `_14`, `_18`–`_22` (a non-wallet's wallet read or sync is refused, 422 `not-a-wallet`,
"Only a self-custody wallet holds keys and addresses.", at no field).

Queued:

- `moolakata.bitcoin.wallet.x_addresses_of__mutmut_3`: equivalent: no caller reads the rows'
  order: the wallet view regroups them by key and chain (each still in index order), the scan
  asks the source about the set of addresses, and `link_keys` makes a dict by address. remove:
  the `order_by` could go, or be marked.
- `moolakata.bitcoin.wallet.x_addresses_of__mutmut_4`: equivalent: as `_3` (by key then index:
  each chain still in index order).
- `moolakata.bitcoin.wallet.x_addresses_of__mutmut_6`: equivalent: as `_3`.
- `moolakata.bitcoin.wallet.x_addresses_of__mutmut_7`: equivalent: as `_4`.
- `moolakata.bitcoin.wallet.x_extend__mutmut_11`: remove: a typed address's `have` count
  restates `k.value not in taken`: its one row holds its own value in its own account, so any
  row it has is in `taken`. The count query could go.
- `moolakata.bitcoin.wallet.x_extend__mutmut_13`: remove: as `_11` (`WHERE NULL` counts 0).
- `moolakata.bitcoin.wallet.x_extend__mutmut_15`: remove: as `_11`.
- `moolakata.bitcoin.wallet.x_extend__mutmut_70`: equivalent: `mine` only spares deriving again
  (a key's row at an index always holds the address derived there); `WHERE NULL AND …` makes it
  empty, so every address is derived, the same ones.
- `moolakata.bitcoin.wallet.x_extend__mutmut_71`: equivalent: as `_70`.
- `moolakata.bitcoin.wallet.x_extend__mutmut_85`: equivalent: as `_70` (`mine.get(None)` is
  never there, so each address is derived).
- `moolakata.bitcoin.wallet.x_extend__mutmut_93`: equivalent: within one call a key never
  derives one address twice (distinct chains and indexes), and the next call reads `taken`
  again from the rows, so the `taken.add` changes nothing. remove: it could go.

Batch 17 follow-up (`confirm` and `acquiredMissing`): a bug. `transfers.confirm` builds the
receiving account's lots without `acquiredMissing`, so a lot whose day bought was missing
(shares moved in with no lots, then moved on in a pair) is stored with its stand-in day (the
day it first arrived) as if known; `_lots_of` then gives it as a typed lot, where it should give
none (S2.2: what is known of a lot goes with it wherever it goes; S1.7.1: a pair confirmed
arrives with the lots it left with). The replayed figures are right (`_carried_in` replays the
source, whose `moved` lots keep the mark); the stored rows, and what reads them (the transfer's
lots as an edit reads them, a date edit's "a lot whose day bought is missing follows the day",
the source deleted), are not. Test:
`test_bitcoin_transfers.py::test_a_lot_moved_on_whose_day_bought_is_missing_arrives_still_missing_it`,
`xfail(strict=True)`. bug: `confirm` drops `acquiredMissing` from the lots it stores
(`acquiredMissing=lot.acquiredMissing` would carry it).

Proof: `dongryphon/MoolaKata:46914999589`, killed 23, survived 11 (the eleven queued). The run took
about an hour: one mutate job (9 changes) ran some 40 minutes.

Doubts:

- `x_replace__mutmut_1`, `_19`, `_21` are killed by "every key one save takes out shares the
  save's one moment", asserted with the real clock (the moment per key differs by microseconds;
  three local tries all killed). Under a fixed clock they would be equivalent. The owner may
  prefer the one-moment rule not be pinned; then they are `equivalent:`.
- `test_extend_returns_how_many_addresses_it_added` calls `wallet.extend` directly, with a typed
  key's `WalletKey` row made in the session as `replace` makes it and a receive address's `used`
  set as a sync's read sets it (no stand-ins). Its caller `sync_account` reads the count only as
  nonzero; remove: the count could be a yes/no (notes item 3).
- A possible issue beyond this batch, not tried: `_txn_current`'s `transferLots` for a confirmed
  pair's receipt (known days) is the stored lots, while the transaction as read shows
  `transferLots: null`; if an edit's `sent` compares a body carrying null against that, an edit
  of such a receipt might rewrite its carried lots. Worth a look by whoever takes the bug.
- Local tries used a scratch copy of the package (with `web/VERSION`, `docs` and `web/ui`
  linked), deleted after: 23 killed, the 11 queued survived.

## Batch 19

Files: `web/server/tests/test_wallets.py`.

Counts (37): killed 35, standing 0, queued 2, bug 0, still left 0.

Killed: `x__held_sats__mutmut_1`, `_3`–`_14`, `_17`, `_27`, `_28` (S1.6.4: a wallet holding
2.5 BTC shows 250,000,000 sats: a whole BTC or more, so `* 100000001` shows; an ADA coin and a
"BTC" ETF made first, the Grayscale Bitcoin Mini Trust's ticker (S2.1), are never read as its
bitcoin); `_15` (no bitcoin known at all: 0 sats); `x__key_out__mutmut_1`, `_2`, `_6`, `_7`,
`_12`, `_13`, `_26`, `_28`, `_31`, `_32`, `_34`–`_36` (S1.6.1.4: a zpub, a 2-of-3 sortedmulti
descriptor and a typed address in one wallet, after a sync using receive 0 and 3: each key's own
addresses and used ones, 44/2, 40/0, 1/0; the descriptor's threshold 2 and 3 keys, the others
null); `x__view__mutmut_24`, `_68` (a chain shows its used addresses and up to ten past its last
used one, receive 0 to 13 with receive 3 used; each address's `checkedAt` is the read's);
`_52`, `_55`, `_56` (S13.8.6: a wallet's version goes up with a key added and never with another
wallet's keys).

Queued:

- `moolakata.ui.wallets.x__view__mutmut_30`: equivalent: `r.used and r.chain is None` in place
  of `r.used or r.chain is None` shows the same rows: a used address is at or below its chain's
  last used index, so the index test shows it anyway, and a typed address (chain null, index
  null) meets `0 <= -1 + SHOWN`. remove: `r.used or r.chain is None` restates the index test.
- `moolakata.ui.wallets.x__view__mutmut_33`: equivalent: `(r.idx or 1)` differs from
  `(r.idx or 0)` only at index 0 (1 against 0, both within `last + SHOWN` >= 9) or a null index
  (a typed address, shown first by `r.chain is None`). remove/shape: an address on a chain always
  has an index, so the `or 0` could go.

Proof: `dongryphon/MoolaKata:46927788546`, killed 35, survived 2 (the two queued). prove.py
didn't see the run appear within its 5 minutes (it was queued behind lane 8's run); attached
with `--run`. One mutate job (37 changes) took about 70 minutes.

Doubts:

- Found beyond the batch: a wallet's `version` doesn't go up when one key replaces another
  (ZPUB saved, then XPUB alone: 1 both times). `version_of`'s sum counts deleted keys only in an
  unscoped read (3 there); the view's scoped read doesn't see the deleted ZPUB, so it sums 1.
  Nothing in the UI reads the wallet view's version today, so no stale save slips through. The
  test pins the case that holds (a key added). Fix or drop the field: the owner's call.
- The holdings test relies on `.first()` with no order: `_5` and `_6` are killed because the
  ADA coin and the "BTC" ETF are made first (rowid order, and the symbol index puts the ETF
  before the coin). Correct today, but order-dependent; a `shape:` note for the owner: only one
  live BTC coin exists (`ux_Instrument_symbol`), yet `_held_sats` doesn't exclude deleted
  instruments (its query has no `NOT deleted`), unlike `repo.instrument`.
- Local tries used a scratch copy of the package (with `web/VERSION`, `docs` and `web/ui`
  linked), deleted after: 35 killed, the 2 queued survived.

## Batch 20

Files: `web/server/tests/test_wallets.py`.

Counts (39): killed 38, standing 0, queued 1, bug 0, still left 0.

Killed: `x_checked__mutmut_1`, `_2`, `_4`, `_8`–`_10`, `_13`–`_15` (S1.6.1: 200,000 characters
are taken, 200,001 refused at `walletKeys`, `too-long`, "At most 200,000 characters of keys and
addresses."); `_20`, `_29` (S1.6.3: a seed phrase refused at `walletKeys`, `secret-refused`,
"That looks like a seed phrase. MoolaKata never accepts one, …", naming what it looked like);
`_32`, `_34`, `_38`–`_40` (a bad address refused at `walletKeys` in the parser's own words:
batch 3's `test_a_bad_key_or_address_is_refused_at_the_field_in_its_own_words`, already on the
branch, catches them); `_41`, `_42`, `_44`, `_48`–`_50` (1,000 addresses taken, 1,001 refused at
`walletKeys`, `too-many`, "At most 1,000 keys and addresses a wallet."); `_56`–`_71` (S1.6.1.2:
a gap limit of 1 and of 200 taken, 0 and 201 refused at `gapLimit`, `gap-invalid`, "From 1 to
200 unused addresses: 20 is usual.").

Queued:

- `moolakata.ui.wallets.x_checked__mutmut_16`: equivalent: with `what = None` the text goes on
  to `bk.parse`, whose first step is the same `secret_kind` check raising `Refused("secret-refused",
  REFUSAL.format(what=what))`, which `checked` turns into the same refusal at `walletKeys` with the
  same code and words. remove: `checked`'s own secret check restates `parse`'s (one of the two
  could go; `parse` is also what other callers of the keys use).

Proof: `dongryphon/MoolaKata:46940446383`, killed 38, survived 1 (the one queued). One mutate job
(39 changes) ran about 50 minutes.

Doubts:

- The tests call `wallets.checked` directly (a public function, the form's whole check), with
  addresses made by encoding (as `test_a_wallets_keys_are_bounded` does) rather than derived; no
  stand-ins.
- Found beyond the batch: the table's check allows a gap limit of 1 to 1000
  (`ck_WalletKey_gapLimit`, `BETWEEN 1 AND 1000`), where S1.6.1.2 and `checked` say 1 to 200. Not
  wrong (the API refuses first), but the two bounds differ; the owner may want them the same.
- Local tries used a scratch copy of the package (with `web/VERSION`, `docs` and `web/ui`
  linked), deleted after: 38 killed, `_16` survived.

## Batch 21

Files: `web/server/tests/test_wallets.py`.

Counts (25): killed 22, standing 0, queued 3, bug 0, still left 0.

Killed: `x_replace__mutmut_4`, `_6`, `_10`–`_12`, `_15`–`_17` (S1.6.1, R3.7: keys sent for a
brokerage are refused at `walletKeys`, `not-a-wallet`, "Only a self-custody wallet holds keys and
addresses."; `test_only_a_wallet_holds_keys` now asserts the field and words, not only the code:
`_view`'s refusal has the same code and words at no field, so the field is what tells them apart);
`_24` (a wallet's keys' field emptied leaves no keys and nothing watched, never "XXXX" read as
keys); `_29` (batch 18's `test_keys_taken_out_in_one_save_are_deleted_at_its_one_moment_by_its_saver`,
already on the branch); `_37`–`_40`, `_44`–`_50` (S10.8: one `wallet.changed` entry a save, its
actor the saver, about the `account` with the wallet's id, its owner the wallet's, not for admins);
`_59` (S13.5: the save that gives a wallet its keys lets the explorer's host, mempool.space,
through the egress guard).

Queued:

- `moolakata.ui.wallets.x_replace__mutmut_53`: equivalent: `ctx.after(None, …)` in place of
  `"egress"`: the key only merges this refresh with other ops' egress refresh in one save, and
  `apply_egress` sets the whole allow list from what is saved, so running it twice ends the same.
- `moolakata.ui.wallets.x_replace__mutmut_57`: equivalent: `"XXegressXX"`, as `_53`.
- `moolakata.ui.wallets.x_replace__mutmut_58`: equivalent: `"EGRESS"`, as `_53`.

Proof: `dongryphon/MoolaKata:46956120453`, killed 22, survived 3 (the three queued). The run took
about 95 minutes end to end: stats 6 of 12 alone ran about 26 minutes, then the one mutate job
(25 changes) about 65.

Doubts:

- `_53`, `_57`, `_58` could be killed by counting the guard's `allow` calls in one save holding
  both a wallet's keys and a Settings › Bitcoin change (S13.8.11.6: the work after a commit runs
  once however many ops ask for it). That pins how often idempotent work runs, not an outcome,
  so I queued them as equivalent; the owner may want the once-a-save rule pinned instead.
- The egress test's first check (the explorer's host not yet allowed while the wallet has no
  keys) holds because making a wallet without keys doesn't refresh the guard: `sync.hosts`
  counts any wallet account, keys or none, so a keyless wallet made in the same save as some
  other egress refresh would open it too. Harmless (nothing is read without keys), noted only
  because the rule is "once a wallet exists" in code and "once it has keys" in effect.
- No stand-ins: the tests save through `/ui/api/save` and read the `Activity` row and
  `server.guard.snapshot()` directly.
- Local tries used a scratch copy of the package (with `web/VERSION`, `docs` and `web/ui`
  linked), deleted after: 22 killed, `_53`, `_57`, `_58` survived.

## Batch 22

Files: `web/server/tests/test_receipts_edges.py`.

Counts (39): killed 19 (proof pending), standing 0, queued 20, bug 0, still left 0.

Killed: `x_sniff__mutmut_32`, `_33`, `_35`–`_37`, `_40`, `_41` (each HEIF brand, heic, heix,
heim, heis, mif1 and msf1, is read as HEIC: the existing parametrized sniff test takes the four
it lacked); `x__open_image__mutmut_7`, `_8`, `_14`, `_15` (S9.8.4.3: an 8,000 × 5,000 image,
exactly the cap, gets its 360 × 225 thumbnail; 40,000,001 pixels refused at `file`,
`image-too-large`, "The image is larger than 40 million pixels."); `x_thumbnail__mutmut_18`,
`_23` (S9.5: a letter page, 612 × 792 points, drawn straight at 360 high is 279 wide, pdfium
rounding its 278.2 up; drawn larger and shrunk it would be 278); `_24`, `_25`, `_30`, `_32`
(S9.8.4.3: a page claiming 1,000,000 points a side gets a 360 × 360 thumbnail: drawn within the
cap; the changes draw it far smaller, or past pdfium's own 2 GiB bitmap limit, which it refuses
whatever the memory, so no thumbnail); `_38`, `x_as_jpeg__mutmut_2` (a transparent PNG's
thumbnail decodes as RGB, and `as_jpeg` of it is an RGB JPEG; with `convert(None)` JPEG can't
write RGBA).

Queued:

- `moolakata.receipts.x_sniff__mutmut_8`: equivalent: `b"\xFF\xD8\xFF"` is the same bytes as
  `b"\xff\xd8\xff"` (a hex escape's case doesn't matter).
- `moolakata.receipts.x_sniff__mutmut_14`: equivalent: `\x1A` is the same byte as `\x1a`.
- `moolakata.receipts.x_thumbnail__mutmut_31`: remove: `max(w * h, 1)` guards no zero: pdfium
  reads a zero-size page as letter (612 × 792), so the guard acts only on a page under one
  square point (0.01 points a side: a 64-pixel thumbnail, 45 with `2`). It could go, the cap
  being `(MAX_PIXELS / (w * h)) ** 0.5`.
- `moolakata.receipts.x_thumbnail__mutmut_42`: mark: `thumbnail(…, None)` resamples with Pillow's
  default BICUBIC in place of LANCZOS: same size, pixels a little different; no rule names the
  filter, and a test could only compare it with Pillow's own LANCZOS output.
- `moolakata.receipts.x_thumbnail__mutmut_44`: mark: as `_42` (the argument left out: BICUBIC).
- `moolakata.receipts.x_thumbnail__mutmut_51`: equivalent: Pillow's WebP quality is 80 when none
  is given (`encoderinfo.get("quality", 80)`, Pillow 12.3).
- `moolakata.receipts.x_thumbnail__mutmut_53`: equivalent: `Image.save` upper-cases the format,
  so `"webp"` is `"WEBP"`.
- `moolakata.receipts.x_thumbnail__mutmut_54`: mark: WebP quality 81 in place of 80: a tuning
  value no requirement names (S9.5 says "small WebP images"); WebP's output doesn't say its
  quality, so only the encoder's bytes could pin it.
- `moolakata.receipts.x_thumbnail__mutmut_55`: equivalent: unread text: the log line of a picture
  that can't be drawn. (`None` as the message, like `_58` and `_59`, makes logging report a
  formatting error to stderr when a handler formats it; `thumbnail` still gives None.)
- `moolakata.receipts.x_thumbnail__mutmut_56`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_57`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_58`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_59`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_60`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_61`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_62`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_thumbnail__mutmut_63`: equivalent: unread text, as `_55`.
- `moolakata.receipts.x_as_jpeg__mutmut_12`: mark: JPEG quality left to Pillow's 75 in place of
  88: a tuning value no requirement names (S9.1 says "converted to JPEG").
- `moolakata.receipts.x_as_jpeg__mutmut_14`: equivalent: `Image.save` upper-cases the format, so
  `"jpeg"` is `"JPEG"`.
- `moolakata.receipts.x_as_jpeg__mutmut_15`: mark: JPEG quality 89 in place of 88, as `_12`.

Proof: proof pending (dongryphon/MoolaKata:46975376017, `mutate receipts.n-1 (39 changes)`): every
other job had finished; the one mutate job, holding all 39 changes, was still running at 5:50 PM
(started 4:21 PM; the run itself at 3:32 PM), so no outcome is read yet. Local tries expect
killed 19, survived 20 (the 20 queued). The run was left running, not cancelled.

Doubts:

- `_18` and `_23` are killed by a size one pixel apart (279 drawn straight, 278 drawn larger and
  shrunk), which rests on pdfium rounding a part pixel up and Pillow's `thumbnail` rounding to
  the nearest; both are pinned by the lock file. What it states is S9.8.4.5's cost: a page is
  drawn at the size it's shown, not drawn at up to 40 million pixels and shrunk. The owner may
  prefer these queued `mark:`.
- Found beyond the batch: the 0.1 floor in `max(THUMB / max(w, h), 0.1)` only makes a page over
  3,600 points (50 inches) draw at a tenth of its size, larger than 360, to be shrunk after: a
  `remove:` candidate for the owner (the thumbnail would be the same size without it).
- `_12`, `_15`, `_54`: the JPEG's quality could be pinned through its quantization tables (Pillow
  reads them); I queued all three quality values alike, as `mark:`, since no requirement names
  either number. If the owner names them (S9.1, S9.5), the JPEG's two are a short test.
- `as_jpeg` is tested on a PNG with transparency: pi_heif here only decodes, so no HEIC with an
  alpha channel can be made in a test; `as_jpeg` opens whatever Pillow opens.
- No stand-ins: the tests call `receipts.thumbnail` and `receipts.as_jpeg` on real files (a PDF
  written by hand with the page size it claims, PNGs made by Pillow, `huge_png`'s head).
- Local tries used a scratch copy of the package (with `web/VERSION`, `docs` and `web/ui`
  linked; under `ulimit -v`), deleted after: 19 killed, the 20 queued survived. pdfium's own
  limit (a 23,000-pixel square bitmap made, 23,200 refused, with memory to spare) is why `_25`
  and `_30` fail in CI the same as here.

## Batch 23

Files: `web/server/tests/test_receipts_edges.py`.

Counts (35): killed 28 (proof pending), standing 2, queued 5, bug 0, still left 0.

Killed: `x__media__mutmut_6`, `_7`, `_15`, `_16` (S9.1, S9.4: a file of no receipt's type is
refused at `file`, `type-not-allowed`, 415, naming the file: "receipt.pdf: only PDF, JPEG, PNG,
WebP and HEIC files can be receipts."); `x_record__mutmut_56`, `_57`, `_58` (S9.2: the name is
the file's own without its folders, cut at 200; an upload named `/` is "receipt");
`x_record__mutmut_9`, `_74` (recorded in an unscoped session, as the connector's keep does: the
owner's live receipt of the file is given back with `existing` True; once deleted, the file again
is a new receipt with `existing` False, a bool); `x_record__mutmut_24`, `_28` (S9.7, S14.6: a
recorded file is held from the sweep past the block that wrote it until its row commits; after,
the sweep takes it unless a row names it); `x_whole__mutmut_2` (a file of three 64 KiB chunks is
given back whole); `x_on_tax_documents__mutmut_5` (S9.3: a receipt is on only the tax documents
naming it: its neighbour lists none and is deleted, it is refused `receipt-linked` with the
words); `x_kept_with__mutmut_10`–`_19`, `_26`, `_30`, `_31`, `_32`, `_40` (S9.3: the receipt's
dialog test now counts `kept_with` too: 9 with a live link of every kind, an expense added to
the kinds it had; 1 once the records are deleted; 0 once the last one's account is).

Standing:

- `moolakata.receipts.x_links__mutmut_6`: standing: filter: `ReceiptLink.deleted == false()`;
  ReceiptLinkAccess reads only live links, and both callers (`delete`, the dialog's `_links`)
  run in the user's session.
- `moolakata.receipts.x_on_tax_documents__mutmut_6`: standing: filter:
  `TaxDocument.deleted == false()`; TaxDocumentAccess reads only live documents, same callers.

Queued:

- `moolakata.receipts.x__media__mutmut_3`: equivalent: `sniff` reads at most the first 12 bytes,
  so the head cut at 17 in place of 16 gives the same type.
- `moolakata.receipts.x_read_file__mutmut_16`: equivalent: unread text: the `FileError`'s words
  reach no user: the file route logs them with an error id and answers "The receipt's file
  can't be read."; the reader keeps only the error's type name; a link's sealed copy
  (`links/serve.py`) passes it up uncaught. The existing test's `match=` finds them inside the
  changed text.
- `moolakata.receipts.x_kept_with__mutmut_25`: remove: `rl.c.kind == kind` restates the
  itemId's table: ids carry their table's prefix and a link whose itemId isn't its kind's table
  is refused at the field, so the `exists` on the right table alone tells; no count can differ.
- `moolakata.receipts.x_kept_with__mutmut_55`: equivalent: unread text: the `unscoped=` reason.
- `moolakata.receipts.x_kept_with__mutmut_56`: equivalent: unread text, as `_55`.

Proof: proof pending (EpiphanySoft/MoolaKata:47000506756, `mutate receipts.n-1 (35 changes)`):
every other job had finished; the one mutate job, holding all 35 changes, was still running at
7:50 PM (started 6:56 PM; the run itself at 6:06 PM), so no outcome is read yet. Local tries
expect killed 28, survived 7 (the 2 standing and the 5 queued). The run was left running, not
cancelled.

Doubts:

- `record_24`/`_28`: through its three callers record's hold can't matter: each opens its
  transaction inside `prepared`, whose own hold outlasts the commit. Killed by a direct test of
  the rule `prepared`'s docstring states (the transaction outliving the block); a `remove:`
  candidate for the owner if the callers' nesting is to be the rule instead.
- `record_9`: through the upload route the user's session already hides a deleted receipt; the
  connector's keep (`connector/files.py`) records in an unscoped session, where the filter is
  what stands, so the test records unscoped, as it does.
- `record_74`: `None` in place of `False` reads the same to every caller (`if not existing`);
  pinned as `is False` since `Stored.existing` is a bool.
- `_57`/`_58`: the route passes `file.filename or "receipt"`, so only a name whose last part is
  empty (`/`) reaches the `or "receipt"`; the test uploads one named `/`.
- No stand-ins: real uploads through the routes; tax documents, an expense and links made in
  the database, as the existing dialog test does. Local tries used a scratch copy of the package
  (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui` linked), deleted after: 28 killed, the 7
  settled otherwise survived.
- Proof on EpiphanySoft/MoolaKata, as the coordinator asked; the branch is pushed to
  dongryphon too.

## Batch 24

Files: `web/server/tests/test_receipts_edges.py`.

Counts (31): killed 29 (proof pending), standing 0, queued 2, bug 0, still left 0.

Killed: `x_get__mutmut_14` (S9.6: a receipt John doesn't read is not found to him, and in the
server's own session too, where only the access view tells: `get` called unscoped);
`_22`, `_23`, `_28`–`_32` (the route's 404, code and words, "not-found", "Not found");
`_35`–`_37`, `_52`, `_53`, `_58`–`_62` (S9.6: only the owner deletes: John with Jane's account
shared to write changes the receipt and is refused deleting it, 403 `owner-only`, "Only the
receipt's owner can do this.", where the changes let it through to the 409 `receipt-linked`; to a
reader the same 403); `x_to_attach__mutmut_1`–`_3` (S9.6: a receipt shared to read made John's
own tax document's file is refused at `receiptId`, `receipt-read-only`, with the words);
`x__account_of__mutmut_8`, `_13`, `_17`, `_18` (a link's account is the live one its live
transaction is in: none for a transaction deleted, one in an account deleted, or no
transaction); `x_target__mutmut_6`, `_7`, `_12`, `_13` (S9.3: a link to an item and one to a
donation are taken away by their owner through the link's delete).

Queued:

- `moolakata.receipts.x_visible__mutmut_4`: remove: `visible`'s `order_by=Receipt.createdAt`
  restates its one caller's sort: `list_receipts` sorts the rows by `uploadedAt`, which is
  `createdAt`, newest first, so the query's order (ties too, left to the database either way)
  never shows.
- `moolakata.receipts.x_visible__mutmut_8`: remove: the same `order_by` (`_4`).

Queued beside a kill (coordinator's notes, item 3; the kills stand, the counts are unchanged):

- `moolakata.receipts.x__account_of__mutmut_8`, `_13`, `_17`, `_18`: remove: `_account_of`'s
  checks for a transaction missing or deleted and an account deleted: its one caller
  (`_link_create`, kind transaction) runs after the save's creation rule has refused a
  transaction missing or not the user's to change and `link` has just made the link to it, so
  both are live; `_account_of` could be `s.get(Account, s.get(Transaction, ln.itemId).accountId)`.

Proof: proof pending (dongryphon/MoolaKata:47016097439, `mutate receipts.n-1 (31 changes)`):
every other job had finished; the one mutate job, holding all 31 changes, was still running at
9:35 PM (started 9:14 PM; the run itself at 7:59 PM, its test map and stats taking until 9:09
PM), so no outcome is read yet. Local tries expect killed 29, survived 2 (the 2 queued). The run
was left running, not cancelled.

Doubts:

- `_account_of`: through its one caller (`_link_create`, kind transaction) none of its guards can
  matter: the save's creation rule has refused a transaction missing or not the user's to
  change, and `link` just made the link to it, so the transaction and its account are live.
  Killed by a direct test of the helper's docstring rule; a `remove:` candidate for the owner
  (`_account_of` could be `s.get(Account, s.get(Transaction, ln.itemId).accountId)`).
- `to_attach`'s default field: on a link (`RcLnk`) the table's creation rule (`Via("receiptId",
  refused=…)`) refuses a read-shared receipt first, with the same field, code and words, so
  `to_attach`'s own refusal is reached there only by a tax document (`_doc_values`); the test
  takes both. On a link, `to_attach`'s check restates the creation rule: a `remove:` candidate
  there, not here (no survivor of this batch sits on it).
- `get_14`: in a user's session the receipt row itself is hidden, so the `p is not None` guard
  restates the session's scoping; tested unscoped (no caller calls `get` unscoped today), so
  counted killed as the brief's standing kind says.
- No stand-ins: real uploads, shares, an item, a donation and a tax book through the routes; the
  deleted transaction and account marked in the database, as the existing tests do. Local
  tries used a scratch copy of the package (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui`
  linked), deleted after: 29 killed, the 2 queued survived.

## Batch 25

Files: `web/server/tests/test_receipts_edges.py`.

Counts (39): killed 29 (proof pending), standing 0, queued 10, bug 0, still left 0.

Killed: `x_link__mutmut_28`, `_30`, `_36`, `_37`, `_38`, `_41`, `_42`, `_43` (S9.3: a receipt
attached to the same thing again is refused at `itemId`, `already-attached`, 409, "The receipt is
attached to that already."); `x_link__mutmut_7`, `_13` and `x_attach_item__mutmut_18`, `_23` (a
link, a transaction's or an item's document, names who made it: `linkedById`);
`x_unlink__mutmut_11`, `_12`, `_17`–`_21` (S9.6: a reader of the transaction a link names is
refused taking it away, 403, `read-only`, "Only who can change it can take its receipt away.");
`x_unlink__mutmut_22`, `x_detach_item__mutmut_24` (a link taken away names who took it:
`deletedById`); `x_detach_item__mutmut_21`, `_23` (S1.10.1: two receipts on two items, one taken
off each in turn: only that receipt's link to that item is taken away, whichever order the
database lists them in); `x_attach_account__mutmut_4`, `_8`, `x_attach_item__mutmut_6`, `_10`,
`x_detach_item__mutmut_6`, `_10` (S9.6: in John's session, reading Jane's collectables account,
his receipt is neither kept on it as a statement nor put on or taken off its item: 403
`share-read-only`, "You can read this account but not change it."; called directly).

Queued:

- `moolakata.receipts.x_link__mutmut_12`: equivalent: `createdAt=clock.now()` restates the
  field's default (`Kept.createdAt`'s `_now` is `clock.now()`); the argument could go.
- `moolakata.receipts.x_attach_account__mutmut_34`: equivalent: the same `createdAt` (`_12`).
- `moolakata.receipts.x_attach_item__mutmut_22`: equivalent: the same `createdAt` (`_12`).
- `moolakata.receipts.x_unlink__mutmut_23`: equivalent: `mark_deleted`'s `at` defaults to
  `clock.now()`, so passing `clock.now()` restates it; the argument could go.
- `moolakata.receipts.x_unlink__mutmut_25`: equivalent: the same default (`_23`).
- `moolakata.receipts.x_detach_item__mutmut_25`: equivalent: the same default (`_23`).
- `moolakata.receipts.x_detach_item__mutmut_27`: equivalent: the same default (`_23`).
- `moolakata.receipts.x_link__mutmut_23`: remove: `kind=kind` in the repeat check restates the
  itemId's table: ids carry their table's prefix and `_link_create` refuses an itemId not of its
  kind's table at the field, so receipt and itemId alone find the same link.
- `moolakata.receipts.x_attach_account__mutmut_19`: remove: `kind="account"` restates an
  account id's table, as `_23`.
- `moolakata.receipts.x_detach_item__mutmut_22`: remove: `kind=kind` restates the item's table,
  as `_23` (its one caller passes the default, "item", for an `Item`).

Queued beside a kill (coordinator's notes, item 3; the kills stand):

- `x_attach_account__mutmut_4`, `_8`: remove: `attach_account`'s write check restates its
  callers': each of the four import transactions that run `_keep_file` asks
  `access.account(..., "write")` on its accounts first, and the connector keeps a file only on
  an account its connection's owner owns (`connector/routes.py`), as that owner.
- `x_attach_item__mutmut_6`, `_10`, `x_detach_item__mutmut_6`, `_10`: remove: their write check
  restates the item save's, in the same transaction: a new item's account is asked for write
  by the save's creation rule (`may_create`), a changed item's by `_item_editable`, before
  `_documents` runs.

Proof: proof pending (MojoKata/MoolaKata:47029989360, `mutate receipts.n-1 (39 changes)`):
every other job had finished; the one mutate job, holding all 39 changes, was still running at
11:10 PM (started 10:28 PM; the run itself at 9:44 PM, its test map and stats taking until 10:28
PM), so no outcome is read yet. Local tries expect killed 29, survived 10 (the 10 queued). The
run was left running, not cancelled.

Doubts:

- `linkedById` and `deletedById` are read by nothing in the app (stored only, as schema.md's
  soft-delete and who-did-it fields); pinned as the record's own fields, as
  `test_statements.py` already pins an import's `linkedById`. The owner may prefer these
  queued as unread.
- The write checks of `attach_account`, `attach_item` and `detach_item` are killed by direct
  calls in a reader's session; through the routes the save or the import has refused first.
- `detach_item`'s two key changes are killed by taking a receipt off in both orders (A off the
  ring, B off the watch), so the test kills them whatever order the database returns ties in.
- No stand-ins: real accounts, items, uploads and shares through the routes; the direct calls
  run in John's own scoped session. Local tries used a scratch copy of the package (PYTHONPATH,
  with `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first), deleted
  after: 29 killed, the 10 queued survived.

## Batch 26

Files: `web/server/tests/test_receipts_edges.py`.

Counts (27): killed 18, standing 2, queued 7, bug 0, still left 0.

Killed: `x_keep_set__mutmut_9`, `_13`–`_16` (S9.6: a receipt shared to read is kept with none
of the reader's gifts or donations: 403 `receipt-read-only` at `receiptIds`, with the words; a
gift's change and a donation's creation); `x_detach_kept__mutmut_9`, `_11`, `_12`,
`x_keep_set__mutmut_22`, `_27`, `_40`, `x_of_item__mutmut_11` (S7.8.1, S9.6: two receipts on two
gifts, one taken off each in turn: only that receipt's link to that gift is taken away, each
gift lists its own, and each link names who kept it there and who took it off:
`linkedById`, `deletedById`); `x_of_item__mutmut_5` (a gift's documents are listed oldest
upload first: three receipts kept in another order than uploaded, their rows written in a
third); `x_delete__mutmut_11`, `_19`–`_21` (already killed by batch 23's
`test_a_receipt_is_on_only_the_tax_documents_that_name_it`, which pins the refusal's words);
`x_delete__mutmut_23` (that test now also checks the deleted receipt names who deleted it).

Standing:

- `moolakata.receipts.x_of_item__mutmut_12`: standing: filter: `ReceiptLink.deleted == false()`;
  ReceiptLinkAccess reads only live links, and every caller (an item's, a gift's, a donation's
  and a qualified expense's documents, their saves' current sets) runs in the user's session.
- `moolakata.receipts.x_of_item__mutmut_13`: standing: filter: `Receipt.deleted == false()`;
  ReceiptAccess reads only live receipts, same callers (and a receipt is deleted only once
  nothing links to it).

Queued:

- `moolakata.receipts.x_of_item__mutmut_15`: equivalent: the join's `ReceiptLink.receiptId ==
  Receipt.id` restates ReceiptLink's one foreign key to Receipt, which the join follows without
  it; the onclause could go.
- `moolakata.receipts.x_of_item__mutmut_17`: equivalent: the same onclause (`_15`).
- `moolakata.receipts.x_of_item__mutmut_10`: remove: `ReceiptLink.kind == kind` restates the
  itemId's table: ids carry their table's prefix and a link's itemId is refused unless of its
  kind's table, so the itemId alone finds the same links (as batch 25's `x_link__mutmut_23`).
- `moolakata.receipts.x_detach_kept__mutmut_10`: remove: `kind=kind` in the lookup restates the
  itemId's table, as `x_of_item__mutmut_10`.
- `moolakata.receipts.x_detach_kept__mutmut_13`: equivalent: `mark_deleted`'s `at` falls back to
  `clock.now()` on None, so passing `clock.now()` restates it; the argument could go.
- `moolakata.receipts.x_detach_kept__mutmut_15`: equivalent: the same default (`_13`).
- `moolakata.receipts.x_keep_set__mutmut_26`: equivalent: `createdAt=clock.now()` restates the
  field's default (`Kept.createdAt`'s `_now` is `clock.now()`), as batch 25's
  `x_link__mutmut_12`.

Proof: proof pending (dongryphon/MoolaKata:47041947387, `mutate receipts.n-1 (27 changes)`):
every other job had finished; the one mutate job, holding all 27 changes, was still running at
12:35 AM (started 11:49 PM; the run itself at 11:21 PM, its test map and stats taking until
11:49 PM), so no outcome is read yet. Local tries expect killed 18, survived 9 (the 2 standing
and 7 queued). The run was left running, not cancelled.

Doubts:

- `linkedById` and `deletedById` (a gift's links, a deleted receipt) are pinned as the record's
  own fields, as batch 25 did; nothing in the app reads them, so the owner may prefer them
  queued as unread.
- `x_of_item__mutmut_5`: the order test sets the three receipts' `createdAt` in the database
  (unscoped), so the upload order differs from both the rows' order and the order they were
  kept in; it is SQLite's plan that would show the unordered result, so a different plan could
  in principle let the change through. Locally it was killed.
- `x_delete__mutmut_11`, `_19`–`_21`: no new test; batch 23's tax-documents test already pins
  the refusal's words (the survivors predate it). The proof covers them.
- No stand-ins: real gifts, a donation, uploads and shares through the routes. Local tries used
  a scratch copy of the package (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui` linked; the
  unchanged copy passed first), deleted after.

Follow-up (coordinator, after batch 27's start): `x_of_item__mutmut_5`'s kill rested on the
order SQLite gives unordered rows in. The test now reads the gift's documents twice, once with
`PRAGMA reverse_unordered_selects` on (set on each transaction's begin) and once off, and
wants c, a, b in both: whatever order the store gives three rows in, its reverse is another,
so the upload order can't come from the store's in both. Local try: killed. Proof:
killed in batch 27's proof (MojoKata/MoolaKata:47052536519, which named it with batch 27's 34).
The counts above stand.

## Batch 27

Files: `web/server/tests/test_receipts_edges.py`, `web/server/tests/test_reading.py`.

Counts (34): killed 28, standing 1, queued 5, bug 0, still left 0.

Killed: `x_matches__mutmut_23`, `_31`, `_26`, `_34`, `_39`, `_45`, `_49`, `_51` (S9.8.2.6:
its amount from 5 days before its date to 5 after, those days taken, the 6th either side not;
a tip of exactly 25% offered, a cent more or less not; not one it is attached to, nor one in
John's account Jane only reads); `x_matches__mutmut_1`, `_56`, `_58`, `_59`, `_60`, `_62`,
`_63`, `_64` (S9.8.2.6: the best three, by days apart, a tipped amount two more, less how alike
the payees are: four candidates with one left out, and an exact amount 2 days off with a half
alike payee ahead of a tip on the day); `x__alike__mutmut_7`, `_8`, `_11`, `_12` (a payee's
two-letter word passed over, a three-letter one counted, either side: "Mr Pho" and "Pho Noodle
House" alike 1.0); `ocr.x_engine__mutmut_4` (S9.8.3, S9.8.4.2: RapidOCR is given each checked
model's path and ONNX Runtime 2 threads, read from the engine's config); `ocr.x__prepare__mutmut_2`,
`_8`, `_14`, `_17`, `_19`, `_21`, `_23` (S9.8.2: grey; 4000 × 1000 drawn to 2000 × 500 with
Lanczos, its pixels compared on stripes; 1000 × 1500 and 2000 × 1200 kept as they are).

Every suggestion read is made twice, with SQLite's unordered rows turned round
(`reverse_unordered_selects`) and as given, and must be the same: a tie or a `break` that
leans on the store's order differs in one of them (`_51`, `_58`, `_59`, `_63`, `_64`).

Standing:

- `moolakata.receipts.x_matches__mutmut_24`: standing: filter: `Transaction.deleted ==
  false()`; TransactionAccess reads only live transactions, and `matches`' one caller (a
  receipt's detail) runs in the user's session.

Queued:

- `moolakata.receipts.ocr.x_engine__mutmut_9`: equivalent: RapidOCR upper-cases the log level
  (`logger.setLevel(cfg.Global.log_level.upper())`), so "ERROR" is "error".
- `moolakata.receipts.ocr.x_engine__mutmut_34`: equivalent: ONNX Runtime uses inter-op threads
  only in its parallel execution mode, which RapidOCR never sets (sessions run sequential), so
  2 makes no thread and no output differ; the setting could go.
- `moolakata.receipts.ocr.x_engine_name__mutmut_3`: equivalent: `importlib.metadata.version`
  normalises a distribution's name, so `version('RAPIDOCR')` is `version('rapidocr')`.
- `moolakata.receipts.ocr.x_engine_name__mutmut_6`: equivalent: the same for `ONNXRUNTIME`.
- `moolakata.receipts.ocr.x__prepare__mutmut_13`: equivalent: at a long side of exactly 2,000
  the scale is 1, and Pillow's resize to an image's own size gives back a copy, the same pixels.

Proof: MojoKata/MoolaKata:47052536519 (pushed there and to dongryphon, so batch 26's run on
dongryphon went on): run success; killed 29, survived 6 over the 35 named (batch 27's 34 and
batch 26's `x_of_item__mutmut_5`): every change counted killed shows killed, the 6 that
survived are the standing one and the 5 queued.

Doubts:

- `x_engine__mutmut_4` is killed through the engine's config (`cfg`), which is RapidOCR's
  own record of what it loads; the sessions are made only at the first read, so the test reads
  what it was given rather than make them (0.3 s).
- The `_prepare` test compares the drawn-down pixels with Pillow's own Lanczos resize: it pins
  the filter, which no requirement names (S9.8.2 says greyscale and 2,000 pixels). The owner may
  prefer `_17` and `_19` queued as a choice of filter.
- The two suggestion tests go through the routes (about 1.7 s each, most of it the server
  and its records), as the file's other route tests do.
- No stand-ins: real accounts, transactions, uploads and a share through the routes. Local
  tries used a scratch copy of the package (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui`
  linked; the unchanged copy passed first), deleted after: 28 killed, the 6 settled otherwise
  survived, and batch 26's `x_of_item__mutmut_5` killed.

### Batch 27 follow-up (with batch 28)

For consistency with batch 22, which queued the thumbnail's resize filter as `mark:` (no
requirement names a filter), `x__prepare__mutmut_17` and `_19` move from killed to queued, and
`test_an_image_is_read_grey_its_long_side_drawn_down_to_2000_never_up` no longer pins Lanczos:
its picture is one colour throughout, so drawn down it is that colour's grey whichever way it
is resampled (mode, size and every pixel asserted; the stripes and the comparison with
Pillow's own Lanczos resize are gone). Its other kills (`_2`, `_8`, `_14`, `_21`, `_23`) stand
on the mode and the sizes.

Counts corrected (34): killed 26, standing 1, queued 7, bug 0, still left 0.

Queued (added):

- `moolakata.receipts.ocr.x__prepare__mutmut_17`: mark: `resize(…, None)` resamples with
  Pillow's default BICUBIC in place of LANCZOS: same size, pixels a little different; no rule
  names the filter (S9.8.2 says greyscale and 2,000 pixels).
- `moolakata.receipts.ocr.x__prepare__mutmut_19`: mark: as `_17` (the argument left out:
  BICUBIC).

Proof: dongryphon/MoolaKata:47064900566 (batch 28's first run, both named there): run success;
`_17` and `_19` survived.

## Batch 28

Files: `web/server/tests/test_reading.py`.

Counts (39): killed 31, standing 0, queued 8, bug 0, still left 0.

Killed: `x_in_order__mutmut_12`, `_14`, `_22`, `_26`, `_29`, `_41`, `_42`, `_47` (S9.8.2: four
words given out of reading order make two lines, top to bottom, each read left to right and
joined by a space: a taller word above, a line's left word sitting lower than its right one);
`x_in_order__mutmut_30`, `_31`, `_39` (a word whose middle is exactly half the line's height
from its first word's is on that line, a pixel further starts the next); `x__ocr__mutmut_12`,
`_13` (images read in turn: a blank one, then two written, gives both written ones' lines);
`x_text_layer__mutmut_11`, `x__page_text__mutmut_2` (S9.8.2.1, S1.3.3.6: a text layer of exactly
20 characters is read, with no OCR; 19 is none, and the page is read by OCR);
`x__rendered__mutmut_3`, `_4` (S9.8.2: a real letter page drawn at 300 DPI, 2550 × 3300);
`x__rendered__mutmut_5`, `_6`, `_10`, `_18` (S9.8.4.3: a page 2000 points square, and one
14,400, the largest, drawn at the 40-million-pixel cap, 6,325 a side: the file's existing
stand-in page, which keeps its scale, now takes both sizes and the side); `x__checked__mutmut_5`, `_11`, `_12` (S9.8.2.1.1: an earlier page naming the
total's amount, not as its own total, is not the page read again by OCR); `x__checked__mutmut_13`,
`_35`, `x__read_pdf__mutmut_40`, `_44` (a total whose label ends one page and whose amount starts
the next is checked on the amount's page; where OCR finds no total there, the check says so, and
it is kept when another page was read by OCR, the method `both`); `x__read_pdf__mutmut_19`, `_21`,
`_61` (S9.8.2.2: three scanned pages with a cap of 2 read two; a PDF read by OCR alone names the
engine).

Queued:

- `moolakata.receipts.ocr.x_in_order__mutmut_4`: equivalent: `zip(strict=None)` is read for its
  truth, so it is `strict=False`.
- `moolakata.receipts.ocr.x_in_order__mutmut_7`: equivalent: `strict` left out is `False`.
- `moolakata.receipts.ocr.x_in_order__mutmut_8`: equivalent: `strict=True` raises only on boxes
  and texts of different lengths, and RapidOCR never gives those: it drops a box and its text
  together (empty text, low score). `strict=True` would be the stricter way to say so.
- `moolakata.receipts.ocr.x_in_order__mutmut_20`: mark: sorting on the whole item in place of
  its middle differs only for words whose middles tie exactly: then the shorter one comes first
  in place of the engine's own order, and the line's first word's height sets how far the line
  reaches. Neither order is a rule; the owner may mark the key, or make a line reach half its
  tallest word's height.
- `moolakata.receipts.ocr.x__ocr__mutmut_5`: equivalent: `_prepare` gives a grey ("L") image;
  `convert(None)` keeps it one channel, and RapidOCR turns a one-channel array to three of the
  same grey (`cv2.COLOR_GRAY2BGR`), the array `convert("RGB")` gives: the same pixels reach the
  models.
- `moolakata.receipts.ocr.x__ocr__mutmut_9`: remove: RapidOCR's result has boxes and texts both
  or neither (a stage that fails gives back its detection result, which has no texts at all and
  fails the same both ways), so one of the two `is None` checks restates the other.
- `moolakata.receipts.ocr.x__rendered__mutmut_8`: equivalent: at the bound, where 300 DPI draws
  exactly 40 million pixels, the cap's scale `(MAX_PIXELS / (w * h)) ** 0.5` is 300/72 itself
  (1536 × 1500 points: 40,000,000.0 and 4.166666666666667 both ways), so `>=` draws the same.
- `moolakata.receipts.ocr.x__rendered__mutmut_17`: remove: the cap's branch is reached only past
  2,304,000 square points (40 million pixels at 300 DPI), so `max(w * h, 1)` guards no zero and
  `max(w * h, 2)` is the same; `MAX_PIXELS / (w * h)` would do.

Proof: two runs.

1. dongryphon/MoolaKata:47064900566 (batch 28's 39 and batch 27's `_prepare__mutmut_17`, `_19`):
   run success; killed 30, survived 10, not run 1. Every change counted killed but one shows
   killed; the 10 that survived are the 8 queued and batch 27's two; `x__rendered__mutmut_18`
   was not run (stopped for memory: the test then drew the capped page for real).
2. A second run on dongryphon (47069837867, the 8 `_rendered` changes after the cap's test moved
   to the stand-in page) was cancelled when dongryphon's runners filled with the rest round, and
   the 8 proved on EpiphanySoft/MoolaKata:47069909316 instead: run success; killed 6
   (`_3`, `_4`, `_5`, `_6`, `_10`, `_18`), survived 2 (the queued `_8`, `_17`). The first run had
   finished before that dispatch, so it was not cancelled.

Doubts:

- `_ocr` is only ever given one image (`read` and `_read_pdf` each pass `[img]`), so
  `_ocr__mutmut_12` and `_13` are killed by a direct test of its rule for several images that
  no caller reaches: a `remove:` candidate for the owner (`_ocr` could take one image; the loop,
  `continue` and `+=` go). That test is the slowest of the batch's (about 1 s warm: two images
  with words on them; most of its 2.8 s in a whole-file run is the engine's first load in its
  worker).
- The first proof drew the capped page for real (2000 points square): `_18` (scale 31.6, a
  63,246-pixel square) came back `not run`, stopped for memory in CI. The cap's cases moved to
  the file's existing stand-in for pdfium's page (`test_a_pdf_page_past_the_cap_is_drawn_at_40_million_pixels`,
  which records the scale it is drawn at); the letter page stays a real one. Stand-in: pdfium's
  page object, an outside boundary, as that test already had it.
- Found beyond the batch, not reached by any test: when RapidOCR's classifier or recognizer
  fails (it logs a warning), it returns its detection result, which has no `txts`, so `_ocr`
  would fail with an `AttributeError` in place of reading no lines. Whether that can happen
  with the pinned models isn't shown; noted for the owner only.
- Otherwise no stand-ins: real PDFs (pages written by hand, as the file's other tests do; text drawn
  invisible where the OCR of the page should find nothing, which keeps those tests to a blank
  page's OCR), real pdfium pages, and drawn images. Local tries used a scratch copy of the
  package (PYTHONPATH, with `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy
  passed first and was the one imported), deleted after: 31 killed, the 8 queued survived; of batch 27's `_prepare` changes, `_2`, `_8`, `_14`, `_21` and `_23` still killed, `_13`, `_17` and `_19` survived.

## Split

On Dec 3 the coordinator split this lane: batches 33 to 35 (reading, retention) moved to lane 13 (branch `h1-29-lane-13`, proofs on donclaudio777) and batches 36 to 42 (retention, worker, ui/receipts) to lane 10 (branch `h1-29-lane-10`, proofs on EpiphanySoft). This lane does 29 to 32, proving on EpiphanySoft (dongryphon's runners are held by the rest round).

## Batch 28 follow-up

Its doubt 3 (when RapidOCR's classifier or recognizer fails, `_ocr` would raise
`AttributeError` on a result with no `txts`): **not reachable** with the pinned rapidocr 3.10.0,
so no test. RapidOCR returns the detection result (a `TextDetOutput`, no `txts`) only when it
catches its own `RapidOCRError` from the classifier or the recognizer, and those are raised
only when the classifier's `img_list` or the recognizer's `txts` is `None`. Neither can be:
detection raises (and RapidOCR answers an empty `RapidOCROutput`) when it finds no box, so the
later stages always get at least one crop; the classifier always answers the deep copy of the
list it was given, and the recognizer always answers `txts` as a tuple, one per crop. A real
failure in either stage (an ONNX Runtime error, an OpenCV error) is not a `RapidOCRError`: it
leaves `engine()(...)` as its own exception, which the worker's `handle` turns into
`{"error": "the reader failed (<type>)"}`, so the receipt is marked unreadable with a reason
(S9.8.4.4), as it would be with the `AttributeError` too. A later rapidocr that answered `None`
there would show up as "the reader failed (AttributeError)", not a wrong reading.

## Batch 29

Files: `web/server/tests/test_reading.py`.

Counts (40): killed 30, standing 0, queued 10, bug 0, still left 0.

Killed: `x_read__mutmut_18` (S9.8.4.3: an image of exactly 40 million pixels is opened, one
more is refused for its size; PNG heads with no pixels behind them, so nothing is decoded);
`x_read__mutmut_26` (S9.8.5: an image's read names its engine); `x_join_split_amounts__mutmut_8`
(S9.8.2.4: `TOTAL 14 2.18` is `TOTAL 142.18`, a line with nothing split is kept);
`x_find_total__mutmut_12`, `_14` (a total label on the last line, nothing after it, falls back
to the largest amount); `x_find_tax__mutmut_9`, `_10`, `_15`, `_20` (a line naming a total or
pre-tax, in capitals, is never the tax; the tax's confidence is 85); `x_find_date__mutmut_23`,
`_41`, `_46`, `_52` (a date passed over, for no such month, no such day, the future, or over
three years back, leaves the next one on its line, in the same format); `_43`, `_45` (S9.8.2.5.2:
today's date and the account's opening day are read); `_48`, `_50`, `_51` (1,098 days back is
read, 1,099 is not); `_57` to `_66` (a date with its month named or a four-digit year has
confidence 90, one all in numbers with a two-digit year 75: the existing format table, now with
each one's confidence); `x_find_card__mutmut_4`, `_9` (the card's confidence is 88).

Queued:

- `moolakata.receipts.parser.x_find_total__mutmut_1`: equivalent: `best` starts as `""` in
  place of `None`; it is read only for its truth before a `Field` is set, and both are false.
- `moolakata.receipts.parser.x_find_tax__mutmut_11`: equivalent: the pattern in capitals is
  searched with `re.I`, so it matches the same.
- `moolakata.receipts.parser.x__year__mutmut_7`: equivalent: every date pattern gives the year
  as two digits or `20xx`, so 100 never reaches `_year` and `<= 100` is `< 100`.
- `moolakata.receipts.parser.x__year__mutmut_8`: equivalent: as `_7`, `< 101`.
- `moolakata.receipts.parser.x_find_date__mutmut_6`: equivalent: every pattern has three groups
  and its order three names, so `zip(strict=None)` gives the same.
- `moolakata.receipts.parser.x_find_date__mutmut_9`: equivalent: as `_6`, `strict` left out.
- `moolakata.receipts.parser.x_find_date__mutmut_10`: equivalent: as `_6`, `strict=False`.
- `moolakata.receipts.parser.x_find_date__mutmut_16`: remove: the month's group is
  `[A-Za-z]{3,9}`, letters only (the `\.?` after it takes a dot), so `.rstrip(".")` never strips
  anything; `rstrip(None)` (whitespace) neither.
- `moolakata.receipts.parser.x_find_date__mutmut_17`: remove: as `_16`, `lstrip(".")`.
- `moolakata.receipts.parser.x_find_date__mutmut_21`: remove: as `_16`, `rstrip("XX.XX")`
  (after `lower()` there is no `X` to strip either).

Proof: EpiphanySoft/MoolaKata:47077726372, run success: killed 30, survived 10 (the 10 queued).
Local tries first, on a scratch copy of the package (PYTHONPATH, `web/VERSION`, `docs` and
`web/ui` linked; the unchanged copy passed first and was the one imported), deleted after: the
same 30 killed, 10 survived.

Doubts:

- The 40-million-pixel test uses header-only PNGs (the existing `huge_png` helper), so the one
  at the cap is "opened and found broken" (`the image can't be opened (OSError)`), not read: a
  real 40-million-pixel image read whole takes about 0.8 s, mostly decoding. The rule it pins is
  the cap's bound, which the size check decides before any decoding.
- No stand-ins: the parser on plain lines, and the real engine on a blank image.

## Batch 30

Files: `web/server/tests/test_reading.py`, `web/server/tests/test_reading_edges.py`.

Counts (34): killed 25, standing 0, queued 8, bug 1, still left 0.

Killed: `x_find_merchant__mutmut_1`, `_11` (S9.8.2.5.3: the merchant is the first name of the
top six lines, lines that aren't one passed over; a seventh is too far down); `_5`, `_6`, `_7`
(a name has three letters or more and at least half its characters: `AB` is not one, `ABC` is,
`ACME 1234` is not, `ACME 123` is); `_21`, `_27`, `_28` (a line with an amount, or with a phone
number and no amount, is passed over for the next); `_30`, `_38`, `_42`, `_48`, `_49` (a name
loses the marks around it and a store number whatever its case, keeps its own letters (`XEROX`),
is title-cased only when all capitals (`McDonald's` stays), confidence 70);
`x__words__mutmut_9` (S9.8.2.5.3: a word of two letters is left out, so `Kroger` is `KROGER TX`);
`x_parse__mutmut_16`, `_19` (a date this year before the account opened is passed over);
`x_resident__mutmut_6`, `_9` (/proc's VmRSS is in kB of 1024 bytes); `xǁWorkerǁ_start__mutmut_15`,
`_20`, `_22`, `_11`, `_7`, `_23` (S9.8.4.2: the worker is this Python with `-I`, its module, and
the data directory or `""`; stdin and stdout piped, stderr thrown away, no environment, file
descriptors closed); `_29` (a worker has 120 seconds to say it's ready, the 120th included).

Queued:

- `moolakata.receipts.parser.x_find_merchant__mutmut_19`: equivalent: the address pattern in
  capitals is searched with `re.I`, so it matches the same.
- `moolakata.receipts.parser.x_find_merchant__mutmut_40`: equivalent: as `_19`, `STORE` under
  `re.I`.
- `moolakata.receipts.reading.xǁWorkerǁ__init____mutmut_3`: equivalent: `state` is read only for
  its truth (`parsing.py`) until `_start` sets it, and `""` and `None` are both false.
- `moolakata.receipts.reading.xǁWorkerǁ__init____mutmut_4`: equivalent: `user` is compared with
  a user's id, which is never `""`, so `""` and `None` both differ from every one.
- `moolakata.receipts.reading.xǁWorkerǁ__init____mutmut_5`: equivalent: `_start` sets `_buf` to
  `b""` before anything reads it, so `__init__`'s value is never read.
- `moolakata.receipts.reading.xǁWorkerǁ__init____mutmut_6`: equivalent: as `_5`, `b"XXXX"`.
- `moolakata.receipts.reading.xǁWorkerǁ_start__mutmut_13`: equivalent: `close_fds=True` is
  Popen's default, so leaving it out closes them too (the test allows either).
- `moolakata.receipts.reading.xǁWorkerǁ_start__mutmut_39`: equivalent: unread text: `call`
  catches the `OSError` and answers "the reader couldn't start"; its message reaches no one.

Bug:

- `moolakata.receipts.parser.x__words__mutmut_7`: bug: `_words` lower-cases, so a word with ß
  (`Straße`) isn't the same word as itself printed in capitals (`STRASSE`), against "the same
  words whatever the case" (S9.8.2.5.3); `casefold()` would match them. Test:
  `test_reading.py::test_a_word_is_the_same_word_in_capitals_whatever_its_letters` (xfail,
  strict); the change to `upper()` passes it, so the proof shows it killed.

Proof: EpiphanySoft/MoolaKata:47086068410, run success: killed 26 (the 25 killed and the bug's
`_words__mutmut_7`), survived 8 (the 8 queued). Its `reading.py` job (15 changes) took 57 minutes
on the shared runners, the parser's (19) 6. Local tries first, on a scratch copy of the package
(PYTHONPATH, `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first and was
the one imported), deleted after: the same outcomes.

Doubts:

- The command line and Popen's arguments are checked on a stand-in for `subprocess.Popen` (the
  file's existing `started` fixture, an outside boundary), and the 120-second wait on a stand-in
  clock (`reading.time`); `resident`'s kB on a stand-in `/proc` file (`reading.open`, as the
  existing test there does). No other stand-ins: the parser on plain lines.
- Found beyond the batch, no survivor: the phone pattern `\d{3}[-. )]\d{3}[-. ]\d{4}` doesn't
  match `(510) 555-0142` (the `)` and the space are two characters), so a line like
  `Reservations call (510) 555-0142`, half letters or more and before the name, would be read
  as the merchant. Noted for the owner; no test written.

## Batch 30 follow-up

1. Its casefold bug is [#747](https://github.com/MojoKata/MoolaKata/issues/747), now cited in
   `test_reading.py::test_a_word_is_the_same_word_in_capitals_whatever_its_letters`.
2. Its doubt 2 **misreads**, so it is a bug: through `find_merchant`, a receipt whose top line
   is `Reservations call (510) 555-0142` above `Acme Market` gives the phone line as the merchant,
   where the same line written `510-555-0142` is passed over and gives `Acme Market` (so does
   `Catering & Reservations (510) 555-0142` above `BLUE BOTTLE COFFEE`). The pattern
   `\d{3}[-. )]\d{3}[-. ]\d{4}` takes one character after the area code, and `(510) 555` has two.
   A receipt in the common order (name, address, then the phone on a line of its own) isn't
   misread: a bare `(510) 555-0142` has no letters and is passed over anyway; the misreading
   needs a phone line with words enough to be half letters, above the name.
   - bug: a US phone number written with its area code in brackets isn't seen as a phone
     number, so a line holding one can be read as the merchant. Test:
     `test_reading.py::test_a_us_phone_number_with_its_area_code_in_brackets_is_never_the_merchant`
     (xfail, strict). For the coordinator to file.

## Batch 31

Files: `web/server/tests/test_reading_edges.py`, `web/server/tests/test_reading.py` (batch 30
follow-up only).

Counts (39), as corrected in its follow-up: killed 29, standing 0, queued 10, bug 0, still left 0.

Killed: `xǁWorkerǁcall__mutmut_1`, `_17` (S9.8.4.2.1: a job is its head, naming the job, its
fields and its file's length, then its file, each after its length; a job with no file sends an
empty one); `xǁWorkerǁread__mutmut_1`, `_3` to `_10`, `_22` (a statement's read asks for its 30
pages and no check, a receipt's for the check and no pages: the head each sends, read off the
pipe); `_47`, `_48`, `_51`, `_53`, `_57`, `_66`, `_67` (S9.8.4.2.1: an answer is kept with
exactly 20,000 lines, a line of exactly 2,000 characters, an engine named in exactly 200, and
refused, its worker stopped, one past each, for a method it doesn't know, or with no lines or
no engine); `xǁWorkerǁ_exactly__mutmut_8`, `xǁWorkerǁ_send__mutmut_14` (a job is sent and its
answer read up to its deadline's last instant, and times out after it); `_exactly__mutmut_9`,
`_10`, `_send__mutmut_15`, `_16` (S9.8.4.2: the worker's own resident memory is watched while
sending and while awaiting, and it goes on at its 1.5 GB cap, stopped one byte past);
`_send__mutmut_10` (each pipe is watched for its own direction); `_send__mutmut_19` (a write the pipe can't take yet is tried again);
`_exactly__mutmut_22` (an answer of about 200 KB, longer than one read, is put together whole);
`xǁWorkerǁ_recv__mutmut_13` (an answer's length of exactly 64 MiB is awaited, one more refused
before any of it is read).

Queued:

- `moolakata.receipts.reading.xǁWorkerǁ_exactly__mutmut_12`: mark: a poll of 251 ms in place of
  250: a tuning value no requirement names (how soon a worker past its time or memory is
  stopped), as batch 22's resize filter.
- `moolakata.receipts.reading.xǁWorkerǁ_send__mutmut_18`: mark: as `_exactly__mutmut_12`, while
  sending.
- `moolakata.receipts.reading.xǁWorkerǁ_exactly__mutmut_19`: equivalent: reading up to 128 KiB
  at a time in place of 64 KiB changes only how many reads fill the buffer, never what is read
  (the test of an answer longer than one read passes either way).
- `moolakata.receipts.reading.xǁWorkerǁ_exactly__mutmut_20`: equivalent: as `_19`, `1 << 17`.
- `moolakata.receipts.reading.xǁWorkerǁ_send__mutmut_26`: equivalent: writing up to 128 KiB at
  a time in place of 64 KiB: the pipe takes what it has room for and the rest is written after,
  so the same bytes arrive in the same order.
- `moolakata.receipts.reading.xǁWorkerǁ_send__mutmut_27`: equivalent: as `_26`, `1 << 17`.
- `moolakata.receipts.reading.xǁWorkerǁ_recv__mutmut_5`: equivalent: `int.from_bytes` takes
  `"big"` by default on Python 3.11 and later (the project pins 3.14), as batch 1's `_11`.
- `moolakata.receipts.reading.xǁWorkerǁ_recv__mutmut_14`: equivalent: unread text: `call`
  catches the `ValueError` and answers "the reader stopped while reading it"; its message reaches
  no one.
- `moolakata.receipts.reading.xǁWorkerǁ_recv__mutmut_15`: equivalent: unread text, as `_14`.
- `moolakata.receipts.reading.xǁWorkerǁ_recv__mutmut_16`: equivalent: unread text, as `_14`.

Proof: **proof pending (MojoKata/MoolaKata:47100655765, `mutate receipts.n-1 (39 changes)`)**.
The run was started at 5:55 AM and sat queued behind the rest round. Its tooling, test map and
stats jobs and its plan all passed; its one mutate job, which holds all 39 changes, started at
7:00 AM and was still running at 7:29 AM. It was left running, not cancelled. Expected from the
local tries: killed 31, survived 8 (the 8 queued). Local tries were run on a scratch copy of the
package (PYTHONPATH, `web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first
and was the one imported), deleted after. Read it later with
`prove.py MojoKata/MoolaKata h1-29-lane-5 docs/relay/batch-31.names --run 47100655765`.

Doubts:

- The deadline (`_exactly__mutmut_8`, `_send__mutmut_14`) is pinned as it is: a job is stopped
  only once it has taken longer than its limit, which matches the user-facing "it took longer
  than 60 seconds" and batch 30's "the 120th second included". If the owner reads the walk's
  "every expiry counts from its instant on" as covering a job's time limit too, these two
  tests and batch 30's `_start` `_29` should be xfail tests.
- `_exactly__mutmut_12` and `_send__mutmut_18` are killed by pinning the 250 ms poll, a value
  no requirement names. It sets how soon a worker past its time or memory is stopped. It could
  instead be queued as an equivalent.
- `call`'s `data=b""` default (`_1`) is killed by a direct call with no file, but every caller
  passes data (parsing's self-test passes `b""`). For the owner: remove: the default is never
  used.
- Stand-ins, all outside boundaries: the existing `started` fixture (Popen gives real pipes);
  `select.poll` wrapped to record what it watches and its waits, then passing each call to a real
  poll; `os.write` raising `BlockingIOError` once, as a full non-blocking pipe does; a stand-in clock;
  `resident` answering only for the worker's pid; and `w.call` giving the worker's answer for
  the bounds test, as the existing out-of-shape test does. `Piped` now enlarges its pipe
  (`F_SETPIPE_SZ`, Linux) for an answer of more than 64 KiB written ahead (about 200 KB here,
  under the default 1 MiB pipe-max-size).
- The 64 MiB answer length at the cap is tested with its length alone (it waits for the body,
  then meets the end of the output: `EOFError`), not a real 64 MiB answer, as batch 29's
  header-only PNG was.
- The bracketed-phone test (batch 30 follow-up) comes from no survivor. Its reason still starts
  "mutation bug:", the brief's form.

## Batch 31 follow-up

1. The bracketed-phone bug is [#750](https://github.com/MojoKata/MoolaKata/issues/750), now cited
   in `test_reading.py::test_a_us_phone_number_with_its_area_code_in_brackets_is_never_the_merchant`.
2. Time limits stay "stopped only after taking longer than its limit": the walk's expiry rule is
   about expiries, not run-time limits, so `_exactly__mutmut_8`, `_send__mutmut_14` (and batch
   30's `_start` `_29`) and their tests stand.
3. The 250 ms poll is a tuning value no requirement names: `_exactly__mutmut_12` and
   `_send__mutmut_18` move from killed to queued `mark:` (as batch 22's resize filter). Their test
   is now `test_reading_edges.py::test_a_job_is_sent_and_awaited_on_its_own_pipe`: it still pins
   which pipe each wait watches and for which direction (`_send__mutmut_10` and the like), and no
   longer records or pins the waits' length. Batch 31's counts are corrected above: killed 29,
   standing 0, queued 10, bug 0, still left 0. Its pending proof (MojoKata/MoolaKata:47100655765)
   ran the earlier tests, so it will show those two killed; they are counted queued all the same.
   Its other kills are counted killed, proof pending, for the coordinator to confirm.

Commit: `ea9bf92e`.

## Batch 32

Files: `web/server/tests/test_reading_edges.py`.

Counts (23): killed 11, standing 0, queued 12, bug 0, still left 0.

Killed: `xǁReaderǁstart__mutmut_6`, `_9`, `_10`, `_15`, `_16` (S9.8.4.1: on start, the receipts
waiting or being read when the server stopped are queued, oldest upload first; none read, failed,
off or deleted: seven receipts whose rows' order and states' order both differ from the order
they came in); `xǁReaderǁresize__mutmut_7`, `_11`, `_15`, `_17` (S9.8.4.2.2: each worker is given
the data directory its sandbox refuses; each thread is a daemon, so one waiting for a receipt
never keeps the server's process from ending); `xǁReaderǁ_loop__mutmut_7`, `_8` (the loop reads
each receipt it takes, with its own worker).

Queued:

- `moolakata.receipts.reading.xǁWorkerǁstop__mutmut_5`: mark: waiting 6 seconds for a killed
  worker in place of 5: a tuning value no requirement names (a killed process is reaped at once).
- `moolakata.receipts.reading.xǁWorkerǁstop__mutmut_9`: equivalent: `_start` sets `_buf` to `b""`
  before anything reads it, so the value `stop` leaves is never read (as batch 30's `__init__`
  `_5`); `None` lets the stopped worker's bytes go as `b""` does.
- `moolakata.receipts.reading.xǁReaderǁ__init____mutmut_11`: remove: `last_run` is set by
  `read_one` and never read; Settings › Receipts' last run (S9.8.7) is the latest `readAt`
  (`ui/settings.py`), so the attribute and its starting value can go.
- `moolakata.receipts.reading.xǁReaderǁ_jobs_at_a_time__mutmut_1`: equivalent: the session's
  scope is never used: `settings.get` reads Setting through a statement unscoped on its own, as
  batch 13's `sync_account__mutmut_1`.
- `moolakata.receipts.reading.xǁReaderǁ_jobs_at_a_time__mutmut_2`: equivalent: unread text (an
  `unscoped=` reason).
- `moolakata.receipts.reading.xǁReaderǁ_jobs_at_a_time__mutmut_3`: equivalent: unread text, as `_2`.
- `moolakata.receipts.reading.xǁReaderǁstart__mutmut_2`: equivalent: unread text (an `unscoped=`
  reason).
- `moolakata.receipts.reading.xǁReaderǁstart__mutmut_3`: equivalent: unread text, as `_2`.
- `moolakata.receipts.reading.xǁReaderǁresize__mutmut_12`: equivalent: unread text: the thread's
  name `mk-read`, which nothing reads (debug text).
- `moolakata.receipts.reading.xǁReaderǁresize__mutmut_16`: equivalent: unread text, as `_12`.
- `moolakata.receipts.reading.xǁReaderǁresize__mutmut_18`: equivalent: unread text, as `_12`.
- `moolakata.receipts.reading.xǁReaderǁresize__mutmut_19`: equivalent: unread text, as `_12`.

Proof: **proof pending (donclaudio777/MoolaKata:47117671679, `mutate receipts.n-1 (23 changes)`)**.
The run started at 7:37 AM; its tooling, test map, stats and plan jobs all passed, and its one
mutate job, holding all 23 changes, started at 8:19 AM and was still running at 9:35 AM (past
75 minutes). It was left running, not cancelled. Expected from the local tries: killed 11,
survived 12 (the 12 queued). Local tries were run on a scratch copy of the package (PYTHONPATH,
`web/VERSION`, `docs` and `web/ui` linked; the unchanged copy passed first and was the one
imported), deleted after; two kills (`start` `_6`, `_10`) were checked to fail on the order and
the deleted receipt, not on import. Read it later with
`prove.py donclaudio777/MoolaKata h1-29-lane-5 docs/relay/batch-32.names --run 47117671679`.

Commit: `5da6d15d`.

Doubts:

- The loop's test hands `_loop` a plain FIFO `queue.Queue` in place of the reader's priority
  queue, so its stop is taken after the receipt (the priority queue always gives a stop first);
  the receipt, `read_one` and the database are real, the worker a stand-in read (the file's
  `reads`, an outside boundary). The start test stops `resize` from starting threads, as the
  existing start test does. The daemon test starts two real threads (no worker process: none is
  started until a job) and stops them.
- `last_run` (`remove:`) is the only thing S9.8.7's "last run" might have been meant to come
  from; Settings reads `max(readAt)` instead, which also counts a run of an earlier start.
