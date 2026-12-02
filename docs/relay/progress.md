# Relay progress: settling mutation survivors, lane 8

Lane 4's batches 31 to 49 (docs/relay/batch-N.txt, keeping lane 4's numbers), split off on Dec 2 to run alongside it: areas keys, gifts, whole functions of about 40 survivors, from the round's starting records (PR #704). Branched from main 53667d31 (the speed fix). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 31

Files: `web/server/tests/test_keys.py` (three tests: each `keys` command reached by its name and
a bare `keys` refused; reencrypt's three switches, valueless and one at most; the `--help` text
of `moolakata`, `keys` and `keys reencrypt`, whitespace-normalized, through `main.parser()`).

Counts (69): killed 66, standing 0, queued 3, bug 0, still left 0.

Queued:
- `moolakata.keys.cli.x_register__mutmut_14`: remove: `dest="keys_command"` is read by nothing;
  its only effect is the name in argparse's refusal of a bare `keys` ("required: keys_command"),
  where without it the refusal lists the commands ("required: {fingerprint,verify,...}").
- `moolakata.keys.cli.x_register__mutmut_16`: remove: as _14, the dest renamed (XX…XX) changes
  only that refusal's wording.
- `moolakata.keys.cli.x_register__mutmut_17`: remove: as _14, the dest upper-cased changes only
  that refusal's wording.

Proof: `dongryphon/MoolaKata:46901956112`: killed 66, survived 3 (the three queued).

Doubts:
1. The help strings (38 of the kills) are pinned: they are what the host's operator reads to
   learn the commands, so I took them as user-facing text rather than unread text. If the
   coordinator reads them as unread, the help test goes and those become `equivalent:` lines.
2. The three `dest` items could instead be killed by pinning "required: keys_command", but
   that pins an internal name in a user-facing refusal, so they are queued for the owner.

## Batch 32

Files: `web/server/tests/test_keys.py` (eleven tests: each reencrypt switch answers every copy
and none asks each; the data key id's labelled hash (S15.3.5); a keyring's times to the second;
the keyring file's exact JSON; the wrap's 12-byte nonce; a file of exactly one chunk; a file
opens only under its salt, its label and its whole last chunk; the chunk nonce's layout; a
private folder made with its parents and never looser than 0700; a private file emptied and
never looser than 0600; a failed write raises the source's error and leaves nothing).

Counts (40): killed 31, standing 0, queued 9, bug 0, still left 0.

Queued:
- `moolakata.keys.files.x_seal__mutmut_26`: equivalent: the header's chunk size, 65536, packs
  to the same bytes signed (`>i`) or unsigned.
- `moolakata.keys.files.x_seal__mutmut_42`: equivalent: `struct.pack("?", None)` is `b"\x00"`,
  the same as `False`, so a not-last chunk's nonce is unchanged.
- `moolakata.keys.files.x_open_stream__mutmut_13`: equivalent: unread text; a FileError's text
  goes to the log only (ui/receipts, S13.7.8), and a re-encryption sets the file aside by name.
- `moolakata.keys.files.x_open_stream__mutmut_69`: equivalent: unread text, as _13.
- `moolakata.keys.files.x_open_stream__mutmut_29`: shape: the header's chunk size is always
  64 KiB (seal writes nothing else); read signed it differs only for a size with its top bit
  set, which only a damaged header holds (then a one-chunk file opens unsigned, not signed).
  Refusing any size but CHUNK would make it impossible.
- `moolakata.keys.files.x_open_stream__mutmut_31`: equivalent: `head` is exactly HEADER (79)
  bytes, checked just above, so `head[75:80]` is `head[75:79]`.
- `moolakata.keys.files.x_private_folder__mutmut_12`: equivalent: the folder is then always
  set to 0700 again, which a folder already 0700 doesn't notice.
- `moolakata.keys.files.x_open_private__mutmut_13`: equivalent: `O_WRONLY` is 1 on Linux, so
  or-ing in 1 when not truncating changes nothing.
- `moolakata.keys.files.x_write__mutmut_5`: equivalent: the temporary file's name; nothing reads
  it (it is renamed or removed before `write` returns, and the receipts folder's sweep takes
  `.mkr` only).

Stand-ins: `store.reencrypt.at_once` in the switches test, as its sibling test does (the real
run takes 2.5 s and only the choices it is given matter); `os.chmod` and `os.fchmod` wrapped
(they still run) to see each mode before it is set, in the two private-file tests; the clock
fixed through `clock._fixed`.

Proof: `dongryphon/MoolaKata:46908797418`: killed 31, survived 9 (the nine queued). Its keys.n-2
and keys.n-3 jobs took about 55 minutes against keys.n-1's 3: the lines of `files.write`
and `private_folder` are run by many store and receipt tests.

Doubts:
1. The keyring test pins `to_json`'s whole text, indent included (3 kills): the keyring is a
   file on the host that an admin may read and that travels with every copy, so I took its
   layout as the format rather than unread text. If the coordinator reads the indent as
   unread, those three become `equivalent:` lines and the test keeps only the read-back.
2. `write__mutmut_22`/`_23` (`missing_ok`) are killed by a source that deletes the temporary
   file before it fails: nothing in the server removes it meanwhile, so the guard only keeps
   the source's error from being masked. Kept as killed; it could instead be `remove:`.
3. `_nonce__mutmut_9` is killed by a direct test of the nonce's layout at the top counter
   value; no caller reaches a counter past 2^31 (a 128 TiB file).
4. Seen while settling `write__mutmut_5`: a `.tmp` left in the receipts folder by a server
   killed mid-write is never swept (the receipts sweep takes `.mkr` only). Possibly a gap
   for the coordinator to weigh; nothing changed for it.
