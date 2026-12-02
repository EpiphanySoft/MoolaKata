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
