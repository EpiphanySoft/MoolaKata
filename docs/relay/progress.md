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

## Batch 33

Files: `web/server/tests/test_keys.py` (seven tests: a keyring written 0600 under the usual
umask; a new keyring's data directory made 0700, or one already there used; a wrong word named
by its place from 1, and the failed checksum's text, both exact (the unlock page and `keys`
show them, "Not a recovery phrase: …"); a secret sealed as stored (known associated data)
opens under its record and field only; a secret's two 96-bit nonces (S15.3.3); a welcome
phrase's token of 256 bits; a welcome phrase gone at the hour's instant, xfail),
`web/server/tests/test_unlock.py` (two tests: the locked screen's whole state with a
re-encryption's progress and the last unlock's error, and without them; an open store not
yet serving is locked and asks for no admin, then serving asks for the first admin).

Counts (31): killed 16, standing 0, queued 5, bug 0, still left 10 (proof pending; expected:
7 killed, 1 queued, 1 bug, 1 killed, as below).

Queued:
- `moolakata.keys.phrase.x_to_words__mutmut_4`: equivalent: unread text; `to_words` is only
  ever given a 16-byte key (new_master, the welcome's and a copy's keys, the dev keys), so
  the ValueError's text is never shown.
- `moolakata.keys.secrets.x__aad__mutmut_3`: equivalent: `"\x1F"` and `"\x1f"` are the same
  string.
- `moolakata.keys.secrets.x_open_sealed__mutmut_25`: equivalent: unread text; every caller
  that catches a SecretError drops its text (startup check, re-encryption, Settings' key
  test), and one that doesn't (a price source's key) logs it with `%r` only.
- `moolakata.ui.unlock.x_state__mutmut_13`: equivalent: unread text (an `unscoped=` reason).
- `moolakata.ui.unlock.x_state__mutmut_14`: equivalent: unread text, as _13.

Still left, proof pending (`dongryphon/MoolaKata:46924878474`; the jobs ran past 115 minutes
and were still running at 12:35 PM; the run was not cancelled). Each was tried locally against
both touched test files with the change applied to a scratch copy:
- `moolakata.keys.master.x_write_keyring__mutmut_12`, `_15`; `moolakata.keys.master.x_create_keyring__mutmut_5`,
  `_6`, `_8`, `_9`, `_11`: proof pending (dongryphon/MoolaKata:46924878474, mutate keys.n-1);
  all seven killed locally, expected killed.
- `moolakata.keys.welcome.xǁPhrasesǁoffer__mutmut_3`: proof pending (dongryphon/MoolaKata:46924878474,
  mutate keys.n-4); killed locally, expected killed.
- `moolakata.keys.welcome.xǁPhrasesǁoffer__mutmut_2`: proof pending (as _3); survived locally,
  expected queued: equivalent: `token_urlsafe(None)` takes the default, 32 bytes, the same
  as 32.
- `moolakata.keys.welcome.xǁPhrasesǁ_expire__mutmut_3`: proof pending (as _3); killed locally
  (the strict xfail passes under it), expected bug: a welcome phrase is still on offer at
  exactly an hour (`> LIFE`); S15.4.4 holds the phrases "as the connector's welcome holds
  its own", and the walk decided a connector's expiry counts from its instant on (`<=`), so
  the phrase should be gone then (`>=`). The same `Phrases` holds a rotation's new phrases
  (S15.7.1). Test: `test_keys.py::test_a_welcome_phrase_is_gone_at_the_hours_instant`
  (xfail, reason "walk: an expiry counts from its instant on").

Proof: `dongryphon/MoolaKata:46924878474`, finished jobs keys.n-2, n-3, n-5 (21 changes):
killed 16, survived 5 (the five queued). Jobs keys.n-1 (7) and keys.n-4 (3) still running.
The helper first exited "the run didn't appear" (the run, started at once, was not listed within its 5-minute look);
it was then followed with `--run`.

Doubts:
1. `_expire_3` as a bug extends the walk's connector expiry decision to the welcome's phrases
   on the strength of S15.4.4's "as the connector's welcome holds its own". If the owner reads
   the connector decision as the connector's alone, the xfail test goes and a plain test pins
   `>` (alive at exactly the hour), killing it.
2. `offer__mutmut_3` (a 33-byte token) is killed by pinning the token's length, 256 bits; a
   longer token is not weaker, so it could instead be read as `shape:`.
3. `to_words__mutmut_4`: the existing test already matched that ValueError's text with
   `match=`, which a wrapped text still passes; queued as unread text (no caller gives a key
   that isn't 16 bytes) rather than pinned exactly.
4. The keys.n-1 and keys.n-4 jobs ran far longer than their change counts suggest (n-3's 6
   took 44 minutes); the master.py and welcome.py lines are run by many store, welcome and
   unlock tests, as batch 32 saw with files.py.
