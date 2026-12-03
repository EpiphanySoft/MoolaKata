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

## Batch 34

Files: `web/server/tests/test_unlock.py` (three new tests: words that aren't a phrase are
refused with why and count toward the address's lockout, and the locked-out answer's code,
words and Retry-After to the second, on a guard with a set clock; a phrase that keeps failing
is slowed from any address (0.5 s, the fourth past the third); every attempt is logged with
the caller's address and its outcome, a wrong phrase's line naming the key it would have been.
Two existing tests take more: the wrong phrase's and the already-unlocked answer's exact words
and code; a pending re-encryption's unlock is answered at once, still locked, with its
progress).

Counts (44): killed 37, standing 0, queued 7, bug 0, still left 0.

Queued:
- `moolakata.ui.unlock.x_try_unlock__mutmut_32`: equivalent: header names are
  case-insensitive, and Starlette sends them lowercased (`init_headers`), so `retry-after`
  goes out the same.
- `moolakata.ui.unlock.x_try_unlock__mutmut_33`: equivalent: as _32 (`RETRY-AFTER`).
- `moolakata.ui.unlock.x_try_unlock__mutmut_41`: remove: `SignInGuard.delay` never reads its
  `address` parameter (a username is slowed from anywhere, S13.7.5.1), so `delay(LOGIN, None)`
  is the same call; the parameter could go from `delay` and its callers.
- `moolakata.ui.unlock.x_try_unlock__mutmut_55`: equivalent: unread text, the log line's
  wording ("XX…XX"); its address and outcome are pinned.
- `moolakata.ui.unlock.x_try_unlock__mutmut_68`: equivalent: `wait=None` is as falsy as
  `wait=False` in `runtime.unlock`'s `if wait:`.
- `moolakata.ui.unlock.x_try_unlock__mutmut_95`: equivalent: unread text, as _55.
- `moolakata.ui.unlock.x_try_unlock__mutmut_162`: equivalent: unread text, as _55.

Proof: `donclaudio777/MoolaKata:46943362886` (success): killed 37, survived 7 (the seven
queued). All 44 were also tried locally first against a scratch copy, with the same result.

Doubts:
1. The log lines are pinned for their address and outcome ("refused", "unlocked"), not their
   wording, since S15.4.3 says every attempt is logged with the caller's address; that kills
   _52-_54, _90, _158-_161 and _163. The wrong phrase's fingerprint in its line (_91) is
   pinned too, though no requirement names it: if the coordinator reads it as unread text,
   _91 becomes `equivalent:` and the test's last line goes.
2. The lockout test counts the address's first nine failures through the guard itself
   (`sign_in.failed("someone", ...)`) rather than through the page, since ten phrases through
   the page would be slowed past the third (about 10.5 s); the tenth, the one under test,
   goes through the page. The guard is the real one, given a set clock.
3. The slowing test waits a real half second (it asserts at least 0.5 s passed); nothing in
   `try_unlock` takes a clock for its sleep.
4. `int(wait) + 1` gives 901 when the lock has exactly 900 s left (a second more than
   `ratelimit.too_many`'s `ceil`); harmless, not a bug, but the two Retry-After roundings
   differ (also in `ui/linked.py` and `ui/settings.py`).

## Batch 35

Files: `web/server/tests/test_welcome.py` (one new test: words typed back that aren't the ones
shown, one wrong and one left out, are refused each under its own field, the right one not,
with the field errors' code and words and the refusal's detail exact; one existing test takes
more: a server with its key refuses a new phrase with its code and detail exact, the text the
welcome's Show My Recovery Phrase shows), `web/server/tests/test_unlock.py` (batch 34's
slowing test no longer waits: the guard gets a set clock and the pause steps that clock, so
the test asserts the pause asked for is exactly 0.5 s, names unchanged).

Counts (16): killed 15, standing 0, queued 1, bug 0, still left 0.

Queued:
- `moolakata.ui.welcome.x_words_wrong__mutmut_17`: equivalent: a word number left out reads
  as "xxxx" in place of "", and no BIP39 word starts with "xxxx", so it is refused the same.

Stand-in: `moolakata.ui.unlock.asyncio` replaced (in the slowing test) by one whose `sleep`
records the pause and steps the guard's set clock by it: the wall clock is the boundary.

Proof: `donclaudio777/MoolaKata:46951718316` (success): killed 15, survived 1 (the one queued).

Doubts:
1. The field errors' words ("Not the word shown: check your sheet.") are pinned as user-facing:
   the welcome and a rotation show them under each word field (S15.6.1).
2. `test_unlock.py::test_ten_wrong_phrases_lock_the_unlock_out` (not this lane's) still waits
   about 10.5 s on the real pauses of the fifth to tenth wrong phrase (its run here: 10.53 s);
   the same set-clock stand-in would make it instant. Left as it is, outside this batch.

## Batch 33, proved

Batch 33's run `dongryphon/MoolaKata:46924878474` finished: of its 10 pending changes, the
seven `master.py` ones and `offer__mutmut_3` killed, `offer__mutmut_2` survived (queued
`equivalent:`, as expected), and `_expire__mutmut_3` survived. Why: the test was in that run's
commit (c4b19338), but mutmut's clean run in `mutants/` failed it with XPASS(strict), so the
job dropped it ("fails in mutants/ and passes on the tree") and ran the change without it.
It failed there because the offer's `made` came from the real clock (`Offer`'s
`default_factory=time.monotonic` is bound at import, so patching `time.monotonic` didn't
reach it), and `(m + 3600) - m` isn't always 3600 in floats: on some instants the hour's
end fell a rounding past it. The change does what was assumed (`>` to `>=`), and the test
reaches the line. Fix (commit 6ccc92f0): the test gives `Offer` the set clock too
(`functools.partial(welcome.Offer, made=1000.0)`) and steps from 1000.0, so the hour's end
is exact. Proved in batch 36's run `dongryphon/MoolaKata:46963537465`: `_expire__mutmut_3`
killed (the strict xfail passes under the change). It stays queued `bug:` as batch 33 has it.

Batch 33's final counts (31): killed 24, standing 0, queued 6, bug 1, still left 0.

## Batch 36

Files: `web/server/tests/test_gifts.py` (two new tests: a gift plan read on an unscoped
session is found by its owner with her perms, its person whole and their wedding only when she
sees them (a private person's plan gives the name alone and no wedding), by someone it isn't
shared with not at all (404 `not-found`, "Not found", exact), and by a user it is shared with
to change never for `deletable` (403 `read-only`); a wedding is the person's own marriage
while it holds, none once ended, nor from another's marriage or a `family` relation),
`web/server/tests/test_keys.py` (batch 33's expiry test, above), `web/server/tests/test_unlock.py`
(`test_ten_wrong_phrases_lock_the_unlock_out` takes batch 35's stand-in: the guard on a set
clock and `unlock.asyncio.sleep` stepping it, so the fifth to tenth pauses no longer wait;
same assertions; its call 10.5 s to 0.03 s).

Counts (19): killed 18, standing 0, queued 1, bug 0, still left 0. `plan_by_id__mutmut_14`
(the access check restating the session's scoping) is killed by the unscoped session.

Queued:
- `moolakata.gifts.x__whom__mutmut_15`: equivalent: `people.names(s, [pid])[pid]` reads the
  same row's `name` as the `p` already loaded, so the name is the same either way.

Stand-in: `moolakata.ui.unlock.asyncio` (the wall clock's pause) in the lockout test, as batch 35.

Proof: `dongryphon/MoolaKata:46963537465` (success; names: batch 36's 19 and batch 33's
`_expire__mutmut_3`): killed 19, survived 1 (the one queued). All were also tried locally first
against a scratch copy, with the same result.

Doubts:
1. Seen while writing the plan test, not this batch's: sharing a gift plan whose person its
   owner no longer sees (made private by their creator) crashes, `sharing.name_of` doing
   `s.get(Person, obj.personId).name` on a scoped session that returns None (an
   AttributeError, a 500). The test shares before the person goes private to avoid it.
   Possibly a bug for the coordinator to file; nothing changed for it.
2. `plan_by_id(..., "deletable")` refused for a write share says "This gift plan is shared with
   you to read.", which is wrong words for a share to change; only the 403 and its code are
   pinned. Possibly worth a look with doubt 1.

## Batch 37

Files: `web/server/tests/test_gifts.py` (two new tests: a person's dates in a year, read
through `dates_in` on records made by the API, are their birthday, their wedding anniversary
from the year after the wedding on (none in the wedding's own year), and the plan's own
occasions, each whole: key, label, date, budget, kind and count (an unnamed anniversary is
"Anniversary", a holiday by its name, a count only where the start year is known); and a plan
with no yearly budget and no budget on any date has none for the year in spending, not 0.00).

Counts (30): killed 25, standing 0, queued 5, bug 0, still left 0.

Queued:
- `moolakata.gifts.x_dates_in__mutmut_97`: remove: the "Occasion" fallback is for a custom
  occasion with no name, which Save refuses (`name-missing`); an anniversary is labelled
  "Anniversary" either way, so always "Anniversary" differs only on that unreachable shape.
- `moolakata.gifts.x_dates_in__mutmut_104`: remove: as _97, the "Occasion" text is never shown.
- `moolakata.gifts.x_dates_in__mutmut_105`: remove: as _97.
- `moolakata.gifts.x_dates_in__mutmut_106`: remove: as _97.
- `moolakata.gifts.x_year_budget__mutmut_19`: equivalent: `sum(each)` from int 0 over a
  non-empty list of Decimals gives the same Decimal (value, exponent and type) as from `ZERO`;
  the empty list never reaches it.

Stand-ins: none.

Proof: `dongryphon/MoolaKata:46980616566` (success): killed 25, survived 5 (the five queued).
All were also tried locally first against a scratch copy, with the same result.

Doubts:
1. The kind of the wedding's date (`_46`, `_67`, `_68`) and of a holiday's (`_85`, `_92`,
   `_93`) is read by nothing but `alerts.occasion_title`, which lowers only a plain
   "Birthday"/"Anniversary" label; those dates' labels never are, so through callers their
   kind never shows. Killed by the direct test of `dates_in`'s whole result (note 3); they
   could instead be read as `shape:`.
2. Seen while writing the test, not this batch's: an occasion's start year isn't checked at
   Save (`_occasion_values` takes any `year`), so an anniversary starting in a later year is
   listed this year with a negative count (`turns`), before it began. Possibly a gap or bug
   for the coordinator; nothing changed for it.
3. Neither gift-plan bug batch 36 raised is reached by `dates_in` or `year_budget`.

## Batch 38

Files: `web/server/tests/test_gifts.py` (four new tests: a gift's occasion label for every
kind of key, read through the API (none an idea, birthday, wedding, a holiday by its name, a
holiday not on the list and an occasion not in the plan "An occasion", an unnamed anniversary
"Anniversary", a named occasion by its name); the upcoming dates of a user's plans, read
through `upcoming` on records made by the API, from today's (0 days) to the sixtieth day's,
the sixty-first's left out, an earlier date out of the window not stopping the rest, the user's
own plan (sorted between the others) giving none, each with its person whole (`Named`, not
deleted), inside its lead on the lead's last day, the gifts for that person, occasion and year
not received, and their cost without ideas, a `Decimal` even when 0; what is missing counted,
"2 ideas", "1 planned", "2 bought" for one bought and one given; and a bought gift with no
occasion whose purchase was deleted counts in no year), plus the batch 37 follow-up below.

Counts (40): killed 37, standing 0, queued 3, bug 0, still left 0.

Queued:
- `moolakata.gifts.x_label_of__mutmut_19`: shape: `rpartition` differs from `partition` only
  on a key with no colon or two (`occasion:x:<id>`, a bare occasion id); keys the app writes
  have one colon at most, and ids have none. Save takes any text as a gift's occasion,
  though: refusing a key that names no date of the plan would make it impossible.
- `moolakata.gifts.x__named__mutmut_17`: equivalent: unread text (the `unscoped=` reason).
- `moolakata.gifts.x__named__mutmut_18`: equivalent: unread text, as _17.

Note 3: `upcoming__mutmut_72` and `_76` (the person's `deleted`, `False` to `None`/`True`)
are killed by the direct test of `upcoming`'s result, but nothing reads an upcoming date's
`person.deleted` (the API gives `PersonRef`, id and name), and a deleted person has no plan:
`remove:` the field from what `upcoming` gives, or keep it as `Named` for its shape.

Stand-ins: none.

### Batch 37 follow-up

Bug. S7.7.1 gives an anniversary or other occasion its own date, with "the year it began
when known", and the wedding anniversary is dated from the year after the wedding on: a date
that hasn't begun has no anniversary. Today an occasion saved with a later start year is
listed this year with a negative count (on Oct 11, 2026, one beginning Oct 20, 2027 shows
as upcoming in 9 days with `turns` -1), on the dashboard and as an alert too. Refusing a
later year at Save would be the wrong cure: a custom occasion may well be dated ahead (a
graduation next year), and planning for it is the point. Test:
`test_gifts.py::test_an_occasion_isnt_dated_before_the_year_it_begins`, xfail(strict=True),
"mutation bug: an occasion beginning in a later year is listed before it begins": an
anniversary and a custom occasion beginning next year aren't upcoming this year. Whether the
start year itself (a count of 0) is a date, as the wedding's isn't, is left open: the test
asserts only the years before it.

Proof: `dongryphon/MoolaKata:46995775439` (success): killed 37, survived 3 (the three queued).
All were also tried locally first against a scratch copy, with the same result. The run took
about 90 minutes, its one mutate job most of it.

Doubts:
1. Seen while settling `gift_day__mutmut_7`, not this batch's to change: a bought gift with
   no occasion, in a plan shared with a reader who can't see the account it was paid from,
   counts in no year for that reader (`gift_day` reads the transaction on the reader's
   session, so gets None), though the gift's `paid` shows them its date (read as the server).
   The owner's spending counts it, the reader's doesn't. Possibly a bug for the coordinator;
   nothing tested or changed for it. The test here uses a deleted purchase instead, where
   counting in no year is the only answer.
2. A gift's `occasion` is free text at Save (`_check_gift` checks only that a year comes
   with it), so a key naming no date (`holiday:festivus`) saves and reads "An occasion".
   The label test pins that reading (it kills `label_of__mutmut_21`, which crashes on it);
   refusing such a key at Save may be the better rule, with _19 above.
3. The coordinator's message cited the gifts requirements as S8; they're S7.7 and S7.8
   (S8 is taxes).

## Batch 39

Files: `web/server/tests/test_gifts.py` (four new tests: a year's spending, read through the
API, counts gifts bought or given with a cost (never planned, idea or received ones, nor one
bought with no cost), a gift for two people split between them, and by occasion birthdays,
the wedding with a plan's occasions ("Anniversaries and other dates"), a holiday by its name,
a holiday not on the list "An occasion" and a purchase with no occasion "Other", exact; money
given is the user's own cash gifts to a person added together, never a gift that isn't cash
nor another user's cash gift in a plan shared with them; a 529 counts for its owner alone,
never for a user it is shared with, and not once its account is deleted, also read as the
server as the tax panels read it (S8.11); a gift's occasion is one of its owner's dates for its
people: a key naming another person's occasion, or another user's plan's for the same
person, reads "An occasion"), plus the batch 38 follow-up below.

Counts (36): killed 30, standing 1, queued 5, bug 0, still left 0.

Standing:
- `moolakata.gifts.x_label_for_occasion__mutmut_8`: standing: filter: its one caller
  (`ui/gifts._gift_out`) reads in the user's session, whose GiftPlanAccess leaves out a
  deleted plan (and OccasionAccess, its child, the plan's occasions).

Queued:
- `moolakata.gifts.x_spending__mutmut_59`: equivalent: "other" is no key of the table, so any
  text that isn't one falls to "Other" the same.
- `moolakata.gifts.x_spending__mutmut_60`: equivalent: as _59.
- `moolakata.gifts.x_spending__mutmut_102`: equivalent: SQLAlchemy infers the join from the one
  foreign key between them; the SQL is identical (compiled and compared).
- `moolakata.gifts.x_spending__mutmut_104`: equivalent: as _102.
- `moolakata.gifts.x_spending__mutmut_100`: remove: no EducationPlan is ever marked deleted (its
  delete is refused, `plan-delete`; deleting the account marks the account alone), so
  `EducationPlan.deleted == false()` never drops a row; the account's filter does the work.

Note: `spending__mutmut_99` (the account's `deleted`) is a filter the access view also applies
in a user's session, but the tax panels call `spending` as the server (S8.11), where only it
keeps a deleted 529 out: killed by the unscoped read, not standing.

Stand-ins: none.

### Batch 38 follow-up

Bug. A gift plan is shared "with its gifts" (S7.8.5), and a gift with no occasion counts in its
purchase's year (S7.8.4). The year is the gift's, not the reader's: the gift already shows a
reader who can't see the account it was paid from its purchase's date and amount, the account
named *an account not shared* (`_paid`, read as the server; S11.3.1), as a shared budget counts
the owner's accounts its receivers can't see (S7.1.1). Today `gift_day` reads the transaction
on the reader's session, gets None, and the gift counts in no year for them: the owner's
spending has it, the reader's doesn't, though the reader's gift list shows it bought for
that person. No privacy is kept by leaving it out. Test:
`test_gifts.py::test_a_shared_plans_gift_counts_in_its_purchases_year_for_every_reader`,
xfail(strict=True), "mutation bug: a shared plan's gift paid from an account its reader can't
see counts in no year for that reader": a reader sees the date with *an account not shared*,
and both the owner's and the reader's 2026 spending count it.

Proof: `dongryphon/MoolaKata:47010537027` (success): killed 30, survived 6 (the five queued and
the one standing). All were also tried locally first against a scratch copy, with the same
result. The run took about 90 minutes, its one mutate job about 60 of them.

Doubts:
1. `spending`'s test takes about 1.9 s, past the second the brief allows, all of it in making
   its ten gifts: each Gift save answers with `_gift_for`, which builds every gift the user
   reads (`gifts_view`, each with its receipts and label) to return the one made, so a save
   grows with the gifts held (0.05 s for the first, 0.27 s by the thirteenth here; one save of
   thirteen took 3.6 s). Fewer gifts can't tell the changes apart; a fix to `_gift_for`
   (build the one gift) would make it, and every gift test, fast. Possibly worth an issue.
2. `spending__mutmut_81` is killed by a holiday key not on the list (`holiday:festivus`),
   which reads "An occasion" in spending as in a gift's label; it rests on Save taking any
   text as an occasion (batch 38 doubt 2).
3. `label_for_occasion__mutmut_6`/`_7` are killed by gifts whose occasion key names another
   person's or another user's occasion: Save allows it (free text), and a gift moved from one
   person to another keeps its key. If Save is made to refuse a key naming no date of the
   gift's owner's plans for its people (batch 38 doubt 2), these become `shape:`.

## Batch 40

Files: `web/server/tests/test_gifts.py` (three new tests: the nth weekday of a month counts
from one and -1 is the last, read directly from `holidays._nth`; a plan's next date is the
nearest from today on, today's own (0 days), one already past this year next year's, and the
wedding anniversary among them, each whole; deleting a person marks what goes with them (their
plans, whoever's; ideas and planned gifts for them alone; their place in a shared idea) as
deleted by whoever deleted them at the person's one instant, a plan's `updatedAt` and version
with it, and leaves a plan, gift or place already deleted with its own when and who, a given
gift coming first not stopping the ideas after it).

Counts (25): killed 23, standing 0, queued 2, bug 0, still left 0.

Queued:
- `moolakata.gifts.x_delete_person__mutmut_7`: equivalent: SQLAlchemy 2.1 skips its check for
  `synchronize_session=None` and syncs only for "auto", "evaluate" or "fetch", so None does
  what False does (tried: a loaded row stays stale under both).
- `moolakata.gifts.holidays.x__nth__mutmut_13`: shape: `_nth` is never given 0 (the holidays
  give 2, 3 and 4, and 0 names no weekday); refusing 0 would make it impossible.

Note 3: `_nth__mutmut_10` (the last, -1) and `_14` (the first) are killed by the direct test of
`_nth`'s rule, but no holiday asks for a first or last weekday (Mother's Day the 2nd, Father's
Day the 3rd, Thanksgiving the 4th): `remove:` the -1 branch (`else days[n]`) and the docstring's
"n = -1 for the last", or keep it for a holiday dated by its last weekday. `_14` is the general
rule's own bound, with nothing to remove.

Stand-in: `clock.now` replaced in the delete test, during the delete alone, by a clock a
microsecond on at each reading (the wall clock is the boundary), so the one instant is the
code's and not a frozen clock's.

Proof: `dongryphon/MoolaKata:47023779760` (success): killed 23, survived 2 (the two queued).
All 25 were also tried locally first against a scratch copy, with the same result.

Doubts:
1. `_3`, `_5`, `_52`, `_54`, `_56` and `_58` (the delete's `now` dropped, so `mark_deleted`
   reads the clock again) differ only by microseconds on a moving clock. They are killed by
   pinning that everything deleted with the person carries the person's `deletedAt` (one
   delete, one "when", schema.md §4.1). If the coordinator reads that as no rule, they become
   `equivalent:` lines and the clock stand-in goes.
2. Seen while settling `_46`, not this batch's to change: another user's idea or planned gift
   for the person alone stays when the person is deleted (a probe: John's idea for Sam, Jane
   deletes Sam, John's idea isn't deleted and reads "Sam Lee (deleted)"). `delete_person`
   finds every link (GiftPersons has no view), but `s.get(Gift, ...)` on the deleter's session
   gives None for a gift she can't read, and the gift is skipped. S7.8.6 doesn't limit this to
   the deleter's gifts, and the plans for the person go whoever's. A shared idea of John's
   keeps Sam the same way. Possibly a bug for the coordinator to file. Nothing was tested or
   changed for it.
3. The delete test takes about 1.4 s, more than the second the brief allows. Each of its five
   gifts tells a change apart, and each gift save answers with every gift held (batch 39,
   doubt 1).
4. `_49` (`continue` to `break`) is killed because the given gift's link is read before the
   idea's. The links query has no order, so this rests on rows coming back in the order they
   were inserted (they did in both runs).

## Batch 41

Files: `web/server/tests/test_gifts.py` (two new tests for the batch: a plan's occasions read
whole, every saved field with its label (a holiday by its name, an unnamed anniversary
"Anniversary", any other by its name) and its next date from today on (today's own, one past
this year next year's, none for a holiday once its shipped table runs out, read in December
2030); a linked server's user offered as a person (`sameAs`) shows under its server's name, or
its link address when the server sent none (S10.3.3.1, S10.10.1), the remote users made
through `apply_directory`; plus the batch 40 follow-up below).

Counts (25): killed 22, standing 0, queued 3, bug 0, still left 0.

Queued:
- `moolakata.ui.gifts.x__remote__mutmut_13`: remove: `if link else ""` is never reached: a
  remote user offered by `may_join` is live, and every way a link ends (end-here, link-ended,
  link-again) removes its users (`end_users`, S10.3.3) before the row is put aside, so the
  user's link is always there to a local user (Link reads for every local user).
- `moolakata.ui.gifts.x__remote__mutmut_17`: remove: as _13, the text when there is no link.
- `moolakata.ui.gifts.x__remote__mutmut_16`: remove: the last `or ""`: a link with users always
  has its address (both sides set it at the join, `checked_address`, never cleared); only its
  peer's server name can be missing (a directory with no household).

Proof: `dongryphon/MoolaKata:47033030871` (success, with batch 40's `_49`): killed 23,
survived 3 (the three queued). All were also tried locally first against a scratch copy, with
the same result.

### Batch 40 follow-up

1. Doubt 2 is a bug. S7.8.6 says ideas and planned gifts for a deleted person alone are deleted
   with them and a shared idea loses only that person, with no limit to the deleter's own
   gifts, and `delete_person` already deletes every plan for the person whoever's (the
   server's bookkeeping, since the deleter's session sees only what it may). Gifts are their
   owner's alone (S7.8.5), but deleting another user's idea for a person who is gone shows the
   deleter nothing of it; leaving it leaves that user an idea for "Sam Lee (deleted)" that
   nothing can act on. Today `s.get(Gift, ...)` on the deleter's session gives None for a gift
   she can't read, and it is skipped. Test:
   `test_gifts.py::test_deleting_a_person_deletes_every_users_ideas_for_them_alone`,
   xfail(strict=True), "mutation bug: deleting a person leaves another user's ideas and planned
   gifts for them alone, and their place in another user's shared idea": John's idea and
   planned gift for Sam, and his idea for Sam and Ann; Jane deletes Sam; the two go and the
   shared idea loses Sam, each stamped with Sam's instant and Jane. It fails at exactly that
   (all three unstamped) and nowhere else.
   - `bug:` `moolakata.gifts.delete_person` leaves other users' ideas and planned gifts for the
     deleted person alone, and their place in other users' shared ideas; test above.
2. Doubt 4: no test can kill `_49` (`continue` to `break`) for every row order: in an order with
   every skipped gift last, the two do the same. So the new
   `test_deleting_a_person_goes_on_past_a_gift_that_stays_in_any_row_order` runs the delete
   (a given gift and an idea, each for Sam alone) twice, in the order the database gives and
   in its reverse (SQLite's `PRAGMA reverse_unordered_selects`, set on the server's engine for
   the delete alone): whatever the first order, the change fails one of the two (tried: it
   fails `as-stored` and passes `reversed`). The batch 40 test is unchanged; its assertions
   rest on no order, only its kill of `_49` did. `_49` stays killed: batch 40's counts stand
   (killed 23, queued 2). Proved in the run above.

Stand-ins: none (the pragma is the database's own setting).

Doubts:
1. Seen, not this batch's: an anniversary or custom occasion is saved with any day 1 to 31 in
   any month, and `gifts._safe` reads a day its month doesn't have as the 28th (meant for 29
   February): 31 April shows as 28 April. Possibly Save should refuse a day past the month's
   last (29 February allowed), or `_safe` take the month's last day. Nothing tested or changed.
2. The occasions test reads its plan in December 2030 signed in afresh, as the first session
   has run out by then.

## Batch 42

Files: `web/server/tests/test_gifts.py` (a new test for the batch: each plan's row on the Gifts
screen read whole (its own fields, this year's spending, a gift for several shared out equally
and one paid by a purchase counted in the purchase's year, the latest gift given with its
year; ideas and planned gifts count for neither, bought ones not for the last gift given); a
bug test (below); plus the batch 41 follow-up below).

Counts (34): killed 26, standing 3, queued 2, bug 3, still left 0.

Standing:
- `moolakata.ui.gifts.x_plans_view__mutmut_17`: standing: filter: `lastGift` None for the
  reader's own person; GiftAccess never gives a reader a gift for themselves until it is
  received (S7.8.5), and a received gift is never spent, so `last` never holds their person.
- `moolakata.ui.gifts.x_plans_view__mutmut_19`: standing: filter: as _17 (`s.get(User, None)`
  is None, with a warning).
- `moolakata.ui.gifts.x_plans_view__mutmut_119`: standing: filter: as _17.

Queued:
- `moolakata.ui.gifts.x_plans_view__mutmut_59`: equivalent: the default's text (`(0, "")[1]`)
  is never read, only its year.
- `moolakata.ui.gifts.x_plans_view__mutmut_127`: equivalent: the default's year
  (`(0, None)[0]`) is never read, only its text (None).

Bug:
- `moolakata.ui.gifts.x_plans_view__mutmut_32`: bug: a gift given with no occasion and no
  purchase (Save allows it) has no year, and `gift_day(...) or 0` makes it one: the plan's row
  names it "Book, 0". Test:
  `test_gifts.py::test_a_gift_given_with_no_year_is_named_without_one`, xfail(strict=True),
  "mutation bug: a gift given with no year shows as given in year 0", stating "Book" alone.
- `moolakata.ui.gifts.x_plans_view__mutmut_58`: bug: as _32 (the default's year 1 drops the
  undated gift, None in place of "Book, 0"); same test.
- `moolakata.ui.gifts.x_plans_view__mutmut_53`: bug: as _32 (`>` drops the undated gift when
  nothing else was given); same test. Between two gifts given in the same year `>=` keeps the
  one read last and `>` the first, with no rule between them (the read has no order).

Stand-ins: none. The row test moves the frozen clock a second on before each gift, so their
ids (made from the clock, schema.md §2), and so the order they are read in, follow the order
they were made: with an idea first and last and the latest gift given between gifts of other
years, `_25` (`continue` to `break`) and `_54` (the last read wins) fail read either way round
(tried both, the second with SQLite's `reverse_unordered_selects` on). Under one frozen
instant the ids' order was random, and `_54` survived a first try.

Proof: `dongryphon/MoolaKata:47044359388` (success): killed 26, survived 8 (the three standing,
the two queued and the three bugs). All were also tried locally first against a scratch copy,
with the same result.

### Batch 41 follow-up

1. Batch 40's delete-person bug is #738: its test's reason ends "(See GH #738)".
2. Batch 41's doubt 1 is #739:
   `test_gifts.py::test_an_occasions_day_is_one_its_month_has[anniversary|custom]`,
   xfail(strict=True), "mutation bug: an occasion saves with a day its month doesn't have, and
   shows it as the 28th (See GH #739)": 29 February and 30 April save, 31 April is refused at
   Save (422) at the field `day`. S7.7.1 says nothing of what 29 February does in other years,
   so it isn't tested; nor the refusal's code or text, which aren't decided. It fails at the
   31 April save (200, shown as 2027-04-28) and nowhere else.

Doubts:
1. The bug's right answer is a choice: the test names an undated given gift alone ("Book"); the
   other answers are leaving it out of the last gift given, or Save refusing a gift given or
   bought with neither an occasion nor a purchase. If the choice differs, the test changes with
   it. `_53` may stay a survivor after the fix (ties in a year).
2. The row test takes about 1.4 s, more than the second the brief allows: six gift saves, each
   answered with every gift held (batch 39, doubt 1). Each gift tells changes apart.
3. The 31 April test refuses at `day`; today the month-and-day check reports at `month`
   (`date-invalid`, "A month and a day."). If the fix keeps one error for both, the field in
   the test changes with it.

## Batch 43

Files: `web/server/tests/test_people_edges.py` (two new cases in the refused-at-its-field table:
an empty name, and a name with a tab refused with `people.ONE_LINE`; a direct test of
`check_person_fields` with two fields refused at once: each at its field in order, and the
refusal's own code and words the first's; the edges test gains a person born 1 January this
year who died the same year), `web/server/tests/test_gifts.py` (batch 42's year-0 bug test cites
its issue, below).

Counts (13): killed 11, standing 0, queued 2, bug 0, still left 0.

Queued:
- `moolakata.ui.gifts.x_check_person_fields__mutmut_140`: remove: `getattr(body, "diedOn",
  None)`'s default is never read: both callers (`_person_create`, `_person_update`) pass a
  `PersonRecord`, which always has `diedOn`; `body.diedOn` would do.
- `moolakata.ui.gifts.x_check_person_fields__mutmut_197`: remove: as _140, the returned
  `diedOn`'s `getattr` default.

Note 3: `_167` and `_168` (the refusal's own code and words) are killed by the direct test, but
through both callers the save (`ui/save.py`, `attempt`) reads only a Problem's `errors` when it
has any and answers `save-refused`, "Nothing was saved."; the top-level code and words of
`check_person_fields`'s refusal are read by nothing: `remove:` them (raise with the errors
alone), or keep them for the Problem's shape.

Stand-ins: none. All 13 were tried locally first against a scratch copy, with the same result.

Proof: `dongryphon/MoolaKata:47054057672` (success): killed 11, survived 2 (the two queued).

### Batch 42 follow-up

Batch 42's year-0 bug is #743: its test's reason ends "(See GH #743)".

Doubts:
1. `_4` (`or ""` to `or "XXXX"`) is killed by the empty name, which is falsy; `None` never
   comes (`PersonRecord.name` is a required `str`), so the `or ""` itself could go
   (`body.name.strip()`): not queued, since the change is killed, but the owner may want it
   in the area PR.

## Batch 44

Files: `web/server/tests/test_people_saves.py` (new, kept apart from lane 6's
`test_people_edges.py`: a person added under a name already here, ignoring case, is refused
at the name with its code and words, the same birth year included, and a different birth year
saves unasked; a direct test of `refuse_clash` reading its Problem whole for a person the caller
sees and one kept private from them: status, code, words, the error at `name`, and the person it
carries).

Counts (36): killed 36, standing 0, queued 0, bug 0, still left 0.

Note 3: through its only callers (`_person_create`, `_person_update`, by the draft save) only
the refusal's status (409) and its `errors` are read: the save (`ui/save.py`, `attempt`) answers
`save-refused`, "Nothing was saved." with the errors, and the dialog reads who it would be from
`/persons/clash` (gifts.js), never the Problem's `extra`. The save test alone kills 7 (`_4`,
`_24`, `_29`, `_41`, `_43`, `_47`, `_48`); the other 29 (the top-level code `_22` `_32` `_33`,
words `_23` `_35`-`_40`, `seen` `_11` `_14` `_15` `_20`, and `extra` `_25` `_30` `_51`-`_63`)
are killed by the direct test only. `remove:` them (raise `refuse("name", "person-exists",
f"{other.name} is already here.", 409)`, dropping `seen` and `extra`, the clash route saying the
rest), or keep them for the Problem's shape.

Stand-ins: none (the direct test's `Caller` is John's real user with no session, as
`test_giving.py` builds one). All 36 were tried locally first against a scratch copy, with the
same result.

Proof: `dongryphon/MoolaKata:47060072626` (success): killed 36, survived 0.

Doubts:
1. S10.10.3 says a name already here "shows that person instead", and **A different person**
   adds the new one once both birth years differ; the code (and the dialog's `/persons/clash`
   query, which sends the birth year) refuses only a person not told apart, so a different
   birth year saves without **A different person**. The test pins that, as code and dialog
   agree; if the owner reads S10.10.3 as refusing every name match unless the box is ticked,
   the test's last save becomes a 409 and `_4` is the fix.

## Batch 45

Files: `web/server/tests/test_gifts.py` (two new tests: a gift as the Gifts list reads it,
whole, with its fields, what paid for it (the purchase it links, a second gift linking another
of the card's, and none once its purchase is deleted) and its receipt (the owner's access to
it and to its link to the gift, and her tag on it); the Gifts list by status, then the latest
year first with a gift of no occasion first of all, then description, and a status or a person
picked listing every gift that has it, with a gift not picked read first and last).

Counts (28): killed 19, standing 0, queued 9, bug 0, still left 0.

Queued:
- `moolakata.ui.gifts.x__paid__mutmut_20`: equivalent: unread text: the `unscoped=` reason
  "what paid for a gift".
- `moolakata.ui.gifts.x__paid__mutmut_21`: equivalent: unread text: as _20.
- `moolakata.ui.gifts.x__gift_out__mutmut_24`: equivalent: unread text: the `unscoped=` reason
  "the people a gift is for".
- `moolakata.ui.gifts.x__gift_out__mutmut_25`: equivalent: unread text: as _24.
- `moolakata.ui.gifts.x__paid__mutmut_3`: equivalent: `if t_id` only spares a read: with no
  purchase the query looks for a transaction whose id is null, and there is none, so `t` is
  None either way.
- `moolakata.ui.gifts.x__paid__mutmut_30`: equivalent: `if a is not None` only spares a read:
  with the account unseen the next line answers "an account not shared" whatever `full` is.
- `moolakata.ui.gifts.x__paid__mutmut_36`: remove: `a is None or` restates `full is None`: a
  transaction is seen as its account is (schema.md §7, child) and goes with it when it is
  deleted, so the account and the transaction are unseen together (tried: a deleted account's
  purchase reads both None), and `and` answers the same; `full = s.get(Transaction, t_id)`
  first, then its account, would do.
- `moolakata.ui.gifts.x__gift_out__mutmut_76`: remove: `_paid`'s `viewer` parameter is never
  read: the session's scoping decides what the viewer sees.
- `moolakata.ui.gifts.x_gifts_view__mutmut_30`: shape: `x.occasionYear or 9999` (to 10000)
  differs only beside a gift in year 9999 or later, which Save takes (`occasionYear` has no
  bound, only "not 0" with an occasion): bounding the year makes it equivalent. As it is, a gift
  of no occasion ties with year 9999 and sorts after years 10000 on, though the order means it
  to come first of all.

Stand-ins: none. All 28 were tried locally first against a scratch copy, with the same result.

Proof: `donclaudio777/MoolaKata:47068026129` (success; moved there from dongryphon at the
coordinator's word, nothing dispatched on dongryphon, though the branch is pushed there too):
killed 19, survived 9 (the nine queued).

### Batch 44 follow-up

- `moolakata.ui.gifts.x_refuse_clash__mutmut_11`, `_14`, `_15`, `_20`, `_22`, `_23`, `_25`,
  `_30`, `_32`, `_33`, `_35`, `_36`, `_37`, `_38`, `_39`, `_40`, `_51` to `_63` (29, killed by
  the direct `refuse_clash` test only, and staying killed): remove: through its callers
  (`_person_create`, `_person_update`) only the refusal's status (409) and its `errors` are
  read (the save answers `save-refused`, "Nothing was saved."; the dialog asks
  `/persons/clash` who it is): its own code, words, `seen` and `extra` could go, raising
  `refuse("name", "person-exists", f"{other.name} is already here.", 409)`.

Doubts:
1. The whole-gift test's receipt is checked by its id, access, tags and link (the fields the
   changes touch), not its every field: the receipt's own row is `ui/receipts.py`'s, tested
   there.
2. `_30` (gifts_view) is a real if far edge: a gift of no occasion sorts with year-9999 gifts
   and after any later year. If the owner bounds the year at Save, it is equivalent; else the
   sort key could put no occasion first outright (`x.occasionYear is not None`, then the year).

## Batch 46

Files: `web/server/tests/test_gifts.py` (six new tests: whose plan a new gift goes in, read
from the gift's row (John's for his own plan's person, a plan shared to read, a person with no
plan, and people not all planned through one plan to change; Jane's for her plan shared with
him to change, though he has a plan of his own for another); a cost of 0 kept and below it
refused at `cost`, code and words exact; a direct test of `_check_gift` refusing six fields at
once, each at its field in order, the refusal's own code and words the first's; linking a
purchase refused on an account shared to read (403 `share-read-only`, its words) and taken on
one shared to change, and unlinking it again with read alone; a gift keeps a year only with an
occasion, a store trimmed, a blank store or note as none, a thank-you only once received; a
person left out of a gift is deleted by whoever saved at the save's one instant, the one a
person added then is linked at, a later save keeps that when and who, named again they are back).

Counts (31): killed 23, standing 1, queued 7, bug 0, still left 0.

Standing:
- `moolakata.ui.gifts.x__owner_for__mutmut_9`: standing: filter: `GiftPlan.deleted == false()`;
  the save's session is the caller's (`db.tx(user=…)`), whose GiftPlanAccess leaves out a
  deleted plan (tried: John's own deleted plan for Lisa, the gift still goes in Jane's).

Queued:
- `moolakata.ui.gifts.x__owner_for__mutmut_2`: remove: the early query for the caller's own
  plan restates the loop: `visible_plans` gives the caller's own plan for a person whenever they
  have one (it ranks theirs first), `not x.perms.mine` leaves it out, so that person's `here` is
  empty, the intersection too, and the answer `c.id` either way; with `mine` always None
  (this change) every answer is the same.
- `moolakata.ui.gifts.x__owner_for__mutmut_4`: remove: as _2 (`where(None, …)` is `WHERE
  NULL`, so `mine` is always None).
- `moolakata.ui.gifts.x__owner_for__mutmut_5`: remove: as _4.
- `moolakata.ui.gifts.x__owner_for__mutmut_6`: remove: as _4.
- `moolakata.ui.gifts.x__owner_for__mutmut_10`: remove: as _2 (`select(None)` reads a NULL
  column, so `mine` is always None).
- `moolakata.ui.gifts.x__owner_for__mutmut_13`: remove: as _2 (`deleted != false()` finds only
  a deleted plan, which the session's view never gives, so `mine` is always None).
- `moolakata.ui.gifts.x__categorise__mutmut_3`: remove: `if t_id else None` is never reached
  falsy: the only caller, `_linked`, returns first when there is no purchase (`if not after`),
  so `_categorise` is always given an id; `s.get(Transaction, t_id)` would do.

Note 3: `_check_gift__mutmut_100` and `_101` (the refusal's own code and words) are killed by
the direct test only: through its callers the save (`ui/save.py`, `attempt`) reads only a
Problem's `errors` when it has any and answers `save-refused`, "Nothing was saved.", as batch
43 found for `check_person_fields`: `remove:` them (raise with the errors alone), or keep them
for the Problem's shape.

Stand-ins: `clock.now` replaced in the people test, during one save, by a clock a microsecond
on at each reading (as batch 40's delete test), so the one instant is the code's.

Proof: `donclaudio777/MoolaKata:47081181958` (success; branch pushed to dongryphon too, nothing
dispatched there): killed 23, survived 8 (the one standing and the seven queued). All 31 were
also tried locally first against a scratch copy, with the same result.

Doubts:
1. The whose-plan test takes about 1.8 s on a loaded machine, past the second the brief
   allows: two users, five people and five gift saves, each answered with every gift held
   (batch 39, doubt 1). Trimmed already (no third user, no deleted plan, one order per pair);
   each save left tells changes apart.
2. With two people planned through two different users' plans shared to change, the gift is
   the caller's (the owners' intersection is empty); with one person planned through two
   users' plans to change, it goes in the lowest owner id's (`sorted(owners)`), an arbitrary
   choice no requirement names. Not pinned.
3. `_set_people__mutmut_11`/`_13` are killed by the one-instant rule (a person left out and one
   added in the same save share it), as batch 40's doubt 1: if that is read as no rule, they
   become `equivalent:` lines and the clock stand-in goes.
4. The tests are gift tests and went in `test_gifts.py`; nothing in this batch was about
   persons, so `test_people_saves.py` is untouched.

## Batch 47

Files: `web/server/tests/test_gifts.py` (four new tests: a purchase newly linked to a gift is
one Activity entry, its kind, actor (whoever linked it), subject (the purchase's account) and
owner (the account's owner) exact, read as the server, and shown to both the account's owner
and the linker as "John linked a purchase in Card to a gift"; saving the gift again with the
same purchase, or unlinking it, records nothing more; a plan's lead of 0 days, a 0 budget and a
note kept, a blank note none, three negative budgets and a lead of 121 each refused at its field
with code and words, in order; a direct test of `_plan_values` refusing two fields at once, the
refusal's own code and words the first's; a plan shared to change is never deleted by whom it
is shared with (403 `read-only`), its owner deletes it (`deletedAt`, `deletedById` hers), then
makes a new plan for the person).

Counts (25): killed 24, standing 1, queued 0, bug 0, still left 0.

Standing:
- `moolakata.ui.gifts.x__plan_create__mutmut_18`: standing: filter: `GiftPlan.deleted ==
  false()`; the save's session is the caller's, whose GiftPlanAccess leaves out a deleted plan
  (tried: Jane deletes her plan for Lisa and makes a new one; it saves under the change too).

Note 3: `_plan_values__mutmut_46` and `_47` (the refusal's own code and words) are killed by
the direct test only: through its callers the save (`ui/save.py`, `attempt`) reads only the
Problem's `errors` and answers `save-refused`, "Nothing was saved.", as batches 43 and 46
found: `remove:` them (raise with the errors alone), or keep them for the Problem's shape.

Stand-ins: none. All 25 were tried locally first against a scratch copy, with the same result.

Proof: `donclaudio777/MoolaKata:47093248849` (success; branch pushed to dongryphon too, nothing
dispatched there): killed 24, survived 1 (the one standing). Its one mutate job (25 changes)
took about 85 minutes.

Doubts:
1. The delete refusal for a plan shared to change says "This gift plan is shared with you to
   read." (batch 36, doubt 2): wrong words for that share; only the 403 and its code are pinned.
2. The Activity entry's text is pinned as user-facing (the Activity screen, S10.8).
3. The link test's call takes about 1.2 s, a little past the second the brief allows: two users,
   a share, a gift and three gift saves (each answered with every gift held, batch 39, doubt 1),
   plus two Activity reads. Each save tells changes apart (the re-save and the unlink kill `_1`).

## Batch 48

Files: `web/server/tests/test_gift_edges.py` (two cases added to the occasion refusals, an
unknown holiday at `holiday` and a custom occasion with no name at `name`, code and words
exact; four new tests: an occasion on 1 January and on 31 December, each with a budget of 0
kept as 0; an occasion keeps only its kind's fields (a holiday sent with a name, date and year
keeps none of them, an anniversary sent with a holiday keeps none, and its date and year);
a direct test of `_occasion_values` refusing three fields at once, the refusal's own code and
words the first's; an occasion of a plan shared to read is neither changed nor deleted (403
`read-only`, its words), and shared to change it is both), and `web/server/tests/test_gifts.py`
(one `xfail(strict=True)` test citing #724: deleting a plan shared to change is refused in
words saying it is its owner's to delete, never "shared with you to read"; it asserts only
"owner" in the words and "to read" not, since the right words aren't settled).

Counts (25): killed 25, standing 0, queued 0, bug 0, still left 0.

Note 3: `_occasion_values__mutmut_87` and `_88` (the refusal's own code and words) are killed by
the direct test only: through its callers the save reads only the Problem's `errors`, as
batches 43, 46 and 47 found: `remove:` them (raise with the errors alone), or keep them for the
Problem's shape.

Stand-ins: none. All 25 were tried locally first against a scratch copy, with the same result.

Proof: `donclaudio777/MoolaKata:47109249704` (success; branch pushed to dongryphon too, nothing
dispatched there): killed 25.

Doubts:
1. The #724 test pins no exact words (the issue says only that the refusal should say a shared
   plan is its owner's to delete); whoever fixes it may tighten it to the words chosen.
2. The occasion share test pins today's words for a read share's refusal, "This gift plan is
   shared with you to read.", which are right there. A reader making a new occasion is refused
   elsewhere (403 `share-read-only` at `giftPlanId`, "You can read this giftplan but not change
   it.": "giftplan" reads as a class name, not words); not in this batch, not pinned.
3. Holiday-kind fields sent with another kind (and the reverse) are taken and dropped rather
   than refused; pinned as the code's rule (whether the form ever sends them is not checked).

## Batch 49

Files: `web/server/tests/test_gift_plan_save.py` (one new test: an occasion taken away asks in
its exact words, by its name or "this occasion" for an anniversary with none, and by its gifts'
count, one ("1 gift is ... it becomes an idea") and two ("2 gifts are ... they become ideas");
only its own live gifts become ideas (a gift for another occasion, one for the birthday and a
deleted one for it keep theirs); each occasion is marked deleted by whoever took it away), and
`web/server/tests/test_gifts.py` (two new tests: a new gift is one Activity entry, kind
`gift.saved`, actor and owner whoever saved it, shown as "Jane saved a gift", and a receipt kept
in its first save is linked to the gift (kind, item, `linkedById` theirs) and read back with it;
a purchase linked when a gift is changed goes under Gifts and is one `gift.purchase-linked`
entry by whoever linked it, and a later change keeping that purchase is taken with read alone on
its account and records nothing more).

Counts (39): killed 37, standing 1, queued 1, bug 0, still left 0.

Standing:
- `moolakata.ui.gifts.x__occasion_delete__mutmut_8`: standing: filter: `Gift.deleted == false()`;
  the save's session is the caller's, whose GiftAccess leaves out a deleted gift (tried: a
  deleted gift for the occasion is neither counted in the question nor cleared under the change).

Queued:
- `moolakata.ui.gifts.x__gift_create__mutmut_25`: equivalent: `_set_people`'s user id is read
  only to mark a person left out as deleted, and a new gift has no people yet to leave out.

Note: `_gift_update__mutmut_2`, `_29` and `_53` were likely already killed by batches 46 and 47
(the people and link tests); the batch's new tests also kill `_2` (a change keeping a purchase on
an account shared to read).

Stand-ins: none. All 39 were tried locally first against a scratch copy, with the same result.

Proof: `donclaudio777/MoolaKata:47118585971` sat queued about 35 minutes and was cancelled at the
coordinator's word; proved instead on `EpiphanySoft/MoolaKata:47124678913` (success; branch also
pushed to dongryphon, nothing dispatched there): killed 37, survived 2 (the one standing and the
one queued).

Doubts:
1. `gift.saved` is recorded only when a gift is made, never when one is changed, and it is owned
   by whoever saved it even when the gift goes in another user's plan shared to change (whose
   owner then doesn't see it). Pinned only for a gift in the caller's own plan; whether a change
   should be an entry, and who owns one in a shared plan, isn't settled here.
2. The occasion question pins its words in full ("this occasion" for an unnamed anniversary,
   rather than "Anniversary" as the plan lists it): they are what a user confirms (S7.7.1).
3. The two gift tests take about 1.1 s each on this machine (a receipt upload; two users and a
   share), a little past the brief's second.
