# Relay progress: settling mutation survivors, lane 21

Batches 1 to 14 of area ui (docs/relay/batch-N.txt; the area's batches are numbered across lanes 21 and 22): `moolakata/ui/activity.py`, `moolakata/ui/deps.py`, `moolakata/ui/portfolios.py`, `moolakata/ui/reimbursements.py`, `moolakata/ui/save.py`; whole functions of about 40 survivors, a function with more a batch of its own, 489 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale ui's `ui/dashboard.py` and `ui/conventions.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Merged MojoKata main (eaa698f9, with #802) first, per note 17: merge commit e9e84df6.

Files: `web/server/tests/test_activity_text.py` (new: `test_activity.py` is lane 14's, note 15). It renders plain `Activity` entries through `render` (no database, nothing stubbed).

Counts: killed 27, standing 0, queued 0, bug 0, still left 0 (27).

- killed: all 24 of `_fields` (fields said by their names or as recorded, in order, commas then "and"; none says "details") and all 3 of `_txns` (one transaction singular, none and more plural).

Proof: `EpiphanySoft/MoolaKata:47386939725`, success: killed 27.

Doubts: none.

## Batch 2

Files: `web/server/tests/test_activity_text.py` (added to batch 1's file). Plain `Activity` entries through `render`, no database, nothing stubbed. Batch 1's import tests already kill the `added_txns` changes on data.

Counts: killed 43, standing 0, queued 51, bug 0, still left 0 (94).

- killed: who made it (a user, else MoolaKata, or "The host" via the host: 15, 20-24); what is unknown reads "something" and "someone" (27, 29, 34, 35, 38, 40, 57, 58); a link exchange's count and its shares joined by "; ", none after an empty list (71, 73, 75, 76, 206, 212); `added_txns` (108-112, 114, 116, 117, 119, 120); a price source's name (121-123, 125, 127, 128); an unlock's fingerprint (130-132, 134, 136, 137); a kind without words reads "{actor}: {kind}" (226).
- x_render__mutmut_4: remove: `a.detail or "{}"`: `activity.detail` is NOT NULL and `activity.record` always writes JSON, so the `or` is never reached.
- x_render__mutmut_13, _31, _33: equivalent: placeholder "XXXX" for an empty actor/subject id or kind; `_names` has no key with an empty or "XXXX" part (note 13b).
- x_render__mutmut_48, _56: equivalent: placeholder "XXXX" for a missing granteeKind/granteeId (note 13b).
- x_render__mutmut_42, _44, _50, _52: equivalent: a missing granteeKind/granteeId looked up as None rather than "": `_names` holds neither, so "someone" either way.
- x_render__mutmut_78 to _86 (9): remove: `values["added"]` is read by no template (`account.imported` reads `added_txns`).
- x_render__mutmut_72, _74, _77 (count), _100, _102, _105 (count_txns), _113, _115, _118 (added_txns), _90, _92, _95 (allow), _124, _126, _129 (source), _133, _135, _138 (fingerprint), _142, _144, _147 (from), _151, _153, _156 (to), _160, _162, _165 (name), _178 (tool), _184, _186, _189 (why), _198 (files): remove: the `.get` default is never shown: every writer of a kind whose template reads that key records it (`link.pulled`/`link.served` count; `transaction.categorised` count, `rules.applied` only when it changed some; account imports and seeds `added`; `_given` an `Allow`, a required choice; prices, keys, host commands, connector, email, categories, tokens, MCP, copies and storage each write theirs), and for every other kind the value is computed and dropped.

Proof: `EpiphanySoft/MoolaKata:47392861224`, success: killed 43, survived 51 (the 51 queued).

Doubts:
1. A bug outside the batch's survivors: `email.opened` reads "Jane opened a written email to bob@x: something": its template's `{subject}` is the entry's item name (it has none), while the email's subject line is in `detail["subject"]`, never read. Test `test_an_opened_email_names_its_subject_line`, `xfail(strict=True, reason="mutation bug: ...")`, not counted in the batch. Yours to file.
2. Templates with no writer in `src/`: `key.made`, `category.moved`, `category.tax-tag`, `category.retention` (categories write only added, renamed, kind, deleted, merged). Dead text or missing records; for the area PR.
3. The `remove:` defaults are one owner choice for the whole `values` dict: drop the defaults (a missing key fails loudly) or build only the values a template reads.

## Batch 3

Proved on pguerrant/MoolaKata from this batch (note 21).

Files: `web/server/tests/test_activity_visible.py` (new: `test_activity.py` is lane 14's, note 15). Entries made with `activity.record` and read in an unscoped session, where `_visible` alone stands between a user and another's entries (the standing access-check kind, tested unscoped: so killed). Nothing stubbed.

Counts: killed 3, standing 0, queued 1, bug 0, still left 0 (4).

- killed: `_visible` 5, 6, 7 (each user is given exactly their own entries: two of Jane's, so one is never the only one she sees, and one of John's).
- x__filtered__mutmut_4: equivalent: the account filter's `subjectKind == "account"` restates the id: ids carry their table's prefix (schema.md), and every writer records an account's id with kind "account", so no entry of another kind has an account's id. Kept or removed is the owner's choice.

Proof: `pguerrant/MoolaKata:47408038920`, success: killed 3, survived 1 (the 1 queued).

Doubts: none.

Ruling (note 22, the coordinator's, after the batch): the account filter's `subjectKind == "account"` is a second guard, kept and tested directly. `x__filtered__mutmut_4` is killed by `test_the_account_filter_keeps_only_entries_about_an_account` (`test_activity_visible.py`: a hand-made entry of kind "portfolio" carrying the account's id is left out), and is added to `batch-4.names`, so batch 4's proof covers it. Batch 3 now counts killed 4, standing 0, queued 0, bug 0, still left 0 (4).

## Batch 4

Files: `web/server/tests/test_activity_names.py` (new: `test_activity.py` is lane 14's, note 15). `_names` called directly (note 2) on a page of hand-made entries, one about each kind it names, beside a record of each kind no entry is about and deleted ones; the records are real rows added in an unscoped session, nothing stubbed.

Counts: killed 51, standing 0, queued 3, bug 0, still left 0 (54).

- killed: each kind named as the Share dialog names it: a group, account, portfolio, projection, budget and person by name, a link as its server, its household, then "another server" (S11.8), gift plans by their own person (three people, two plans, so a wrong or missing join shows), giving plans and tax books by year (23, 24, 27-29, 32, 33, 36, 37, 57, 71, 73-76, 81, 82, 85, 88-100, 105, 106, 110, 111, 116, 117); a deleted person, gift plan, giving plan or tax book is not named, a deleted account is (3, 77, 80, 83, 86, 101, 104, 108); no record no entry is about is read (43, 47, 59, 63, 84, 107).
- x__names__mutmut_11, _12, _13: equivalent: unread text: the `unscoped=` reason (note 4).
- Batch 3's `x__filtered__mutmut_4` (ruling, note 22) is in this batch's names: killed in this proof.

Proof: `pguerrant/MoolaKata:47415695969`, success: killed 52 (51 and batch 3's ruling), survived 3 (the 3 queued).

Doubts:
1. 43, 47, 59, 63, 84 and 107 (dropping the "only the page's ids" filter) change no rendered text: an extra name is never looked up. They are killed only by the direct test stating `_names`' rule that it reads only what the page's entries are about (users and groups aside, read whole). If you rule that no rule, they are `equivalent:` instead.

## Batch 5

Files: `web/server/tests/test_deps_caller.py` (new: no test file of `ui/deps.py`'s own; note 15) and `web/server/tests/test_portfolios.py` (one test added). Real sessions made by signing in, the server's clock fixed where a span decides. Stubbed: one test (`test_a_session_ended_by_another_request_meanwhile_is_not_brought_back`) wraps `server.db.tx` so its first write first ends the session, standing in for another request's sign-out landing between this request's read and its write (note 6: a concurrent request, the one boundary it can't make for real). `caller_quiet`, `caller` and `recent_auth` are also called directly (note 2) with a request built around the real server.

Counts: killed 30, standing 0, queued 5, bug 0, still left 0 (35).

- killed: the sign-out clears the cookie (`set_cookie` 3, 5); a deleted user is disabled though still active (a second guard, hand-made row, note 22: `_resolve` 46); a request notes its session's use and keeps its token, no new cookie (78, 98; `caller` 2, 5); the live stream never notes it (`caller_quiet` 5); a change of privilege hands over a new token that works (88); a session ended by another request meanwhile is not brought back and fails nothing (97); an ended session is refused with "Your session ended. Sign in again." (104, 111-113); 600 requests a minute per session, each session counted alone, refused with "Too many requests. Try again in a moment." (126, 130, 131); an admin's route refuses anyone else with its code and words (`admin` 3, 4, 9-13); the password again once more than 10 minutes have passed, exactly 10 still recent, with its code and words (`recent_auth` 2, 6, 13-15); a portfolio holds only its own accounts (`member_ids` 5).
- x__resolve__mutmut_29: equivalent: `admin` for a session with no user is never read: `gone` refuses first and `rotate` needs not gone (and a user row is never removed).
- x__resolve__mutmut_58: mark: `>=` against `>` at exactly `TOUCH_SECONDS` (60 s), a tuning value no requirement names (note 14).
- x__resolve__mutmut_62: equivalent: unread text: the write's `unscoped=` reason (note 4); with None it reads the same, as it touches only `Session`, which has no access view.
- x__resolve__mutmut_132: equivalent: unread text: `request.state.user_id` is read only by the access log's line (note 4, log text).
- x_caller_quiet__mutmut_2: equivalent: `touch=None` is read only as a truth value, the same as False.

Proof: `pguerrant/MoolaKata:47422947941`, success: killed 30, survived 2 (62, `caller_quiet` 2), not run 3 (29, 58, 132), all five queued.

Doubts:
1. 132 is the access log's user id, data rather than wording; queued as log text (note 4). If an access line's user is a rule (S13.7.9 allows user ids in logs, doesn't require them), a caplog test kills it.
2. The race test (97) pins only "no server error, the ended session stays ended" (200 or 401): whether a request racing a sign-out should be answered as begun (today's 200) or refused is not stated anywhere; the owner may want 401.
3. The proof reports 29, 58 and 132 "not run" though their lines run in every signed-in request; they are queued either way.

Ruling (the coordinator's, after the batch): the access log's user id is S13.7.9's rule ("user ids, record ids, routes and outcomes" are what a log line holds), so `x__resolve__mutmut_132` is killed by `test_the_access_log_line_names_the_requests_user` (`test_deps_caller.py`: a signed-in request's access line reads `GET /ui/api/session 200 <its user's id>`; a scratch-copy trial showed it killed), and is added to `batch-6.names`, so batch 6's proof covers it. Batch 5 now counts killed 31, standing 0, queued 4, bug 0, still left 0 (35).

## Batch 6

Files: `web/server/tests/test_portfolios.py` (six tests added; the ruling's test for batch 5 is in `test_deps_caller.py`, its own commit). Real users, accounts, trades and portfolios made through the API; an avatar set on the user row by hand (no route sets one in a test); `value_of` called directly on a day (note 2) in the user's read session. Stubbed: none. Two pass-through wrappers: `valuation._tiers` is wrapped to count the price asks (it still answers), and `clock.now` moves a microsecond on at each reading during one save (note 24).

Counts: killed 38, standing 0, queued 0, bug 0, still left 0 (38).

- killed: *All my accounts*, the whole row (name, implicit, its reader's name and avatar, access, VT, its accounts, value, shared with 0, no notes, version 1: `shape` 14, 34-36, 39, 40, 45, 46); a portfolio names its owner and face to who reads it, and how many others hold it only to who may share it (owner 1, a reader 0: `shape` 53-57, 63, 84); an investing account counts its holdings at their prices, a checking account its cash (`value_of` 19, 23); the value on a day at that day's prices, the day's prices asked once for every investing account (`value_of` 6, 9, 20, 24); a name of exactly 80 kept, 81 refused, a benchmark not of the three refused, an account the maker can't see refused, each at its field with its code and words (`_check` 4, 5, 9, 17-19, 24, 32-34, 45, 54-56); an account taken out at the instant another is put in, by the saver (`_set_members` 21, 22, 24).
- For the owner (note 3, counted killed): `value_of`'s `day` is never passed (both callers, `shape`'s, value today), so `value_of` 6, 9, 20, 24 differ only through the direct test. remove: the `day` parameter, or keep it as `valuation.account_value`'s peers do.
- Batch 5's `x__resolve__mutmut_132` (ruling) is in this batch's names: killed in this proof.

Proof: `pguerrant/MoolaKata:47440131180`, success: killed 39 (38 and batch 5's ruling).

Doubts:
1. 6 and 9 (`price_ahead` asked for today, not the day) change no value, only how many times prices are asked (three asks for two accounts, not one); they are killed by counting `_tiers`' asks, the rule `price_ahead` states (a read over many accounts asks once per owner). If that is not a rule you want pinned, they are `equivalent:` (and `remove:` with the `day` parameter).
2. Outside the batch: a save's portfolio row gets its `updatedAt` from the store's flush stamp (`mapping._touch`, its own clock reading; `_portfolio_update`'s `p.updatedAt = clock.now()` is another), so under a moving clock the row and its accounts' rows carry different instants. Store-wide, not pinned here; for note 24's owner if it matters.

## Batch 7

Files: `web/server/tests/test_portfolios.py` (two tests added). Real users, an account and portfolios made and shared through the API; the activity entry read as its row in an unscoped session. Nothing stubbed.

Counts: killed 17, standing 0, queued 1, bug 0, still left 0 (18).

- killed: a portfolio is made with the benchmark and notes chosen (`_portfolio_create` 13, 14, 18, 19); its making is recorded as "portfolio.created" by its maker, about it, owned by its maker (who-columns, note 13a: 31-34, 38-44); a reader of a shared portfolio is refused a delete, and a change with a stale version, as a reader ("share-read-only", "You can read this portfolio but not change it."), not as a non-owner or as stale (`_portfolio_editable` 4, 8).
- x__portfolio_create__mutmut_24: equivalent: `_set_members`' `by` is read only when it takes an account out, and a new portfolio has no accounts to take out, so the saver passed on create is never read.

Proof: `pguerrant/MoolaKata:47447052807`, success: killed 17, survived 1 (the 1 queued).

Doubts:
1. `_portfolio_editable` at "write" is a second guard beside `_portfolio_update`'s own "write" check and `_portfolio_delete`'s "deletable" check; it differs only in which refusal a reader gets first (a reader's 403 before a stale version's answer or an owner-only words). Killed as that rule (note 22 style); if the refusal's order is no rule, 4 and 8 are `equivalent:`.

## Batch 8

Files: `web/server/tests/test_portfolios.py` (five tests added). Real users, accounts and portfolios made and shared through the API; activity entries and the deleted row read in an unscoped session. `_portfolio_update` is also called directly (note 2) in a reader's own session with a plain context of the session and the caller's id. Nothing stubbed; one test fixes the clock through `clock._fixed` (the mockup's fixed clock, S12.9).

Counts: killed 37, standing 0, queued 0, bug 1, still left 0 (38).

- killed: a change trims the name and keeps the notes as written, cleared too (`_portfolio_update` 57, 58); each change is recorded as "portfolio.updated" by its saver, about the portfolio, owned by its owner, naming the fields it changed in the form's order, "accounts" last (62, 90-92, 95-99, 103-106, 109-112); a writer who can't see every account changes the rest, the unchanged accounts not judged (30-32); the change's own write check refuses a reader, called directly (a second guard behind `_portfolio_editable`, note 22: 6, 10); an account taken out names its saver (84, by batch 6's test); a writer may not delete it ("owner-only", "Only the portfolio's owner can do this.": `_portfolio_delete` 5, 9); the owner's delete names who deleted it and is recorded as theirs, about it (12, 15-18, 22-24, 27, 28).
- x__portfolio_update__mutmut_89: bug: under a fixed clock (S12.9; also any two saves in the same microsecond), a save changing only a portfolio's accounts at the instant of its last save leaves its version as it was, so a copy read before it is not stale: `p.updatedAt = clock.now()` sets the same value, which the store's stamp (`mapping._touch`) counts as no change. With the change (`= None`) the version moves. Test `test_a_portfolios_version_moves_with_its_accounts_under_a_fixed_clock`, `xfail(strict=True)`; the change turns it XPASS, so the proof shows 89 killed.

Proof: `pguerrant/MoolaKata:47454259127`, success: killed 38 (37 and the bug's, by its strict xfail).

Doubts:
1. 57 and 58 pin that a change keeps the notes as written (spaces kept), as the making does; no requirement says whether notes are trimmed. If they should be, it's a choice for both create and update, and 58 then is the rule's own test to rewrite.
2. The bug (89) shows only under the fixed clock or two saves in one microsecond; a fix is the portfolio's version moved by hand (or a membership counter), not the stamp. If you rule a fixed clock outside what versions promise, 89 is `equivalent:` instead and the xfail test goes.

Filed (the coordinator's, after the batch): the bug (89) is MojoKata/MoolaKata#819, named in the xfail test's reason.

## Batch 9

First, its own commit (ac921604): batch 8's bug is #819, named in its xfail test's reason and noted under Batch 8.

Files: `web/server/tests/test_portfolios.py` (one test added) and `web/server/tests/test_reimbursements.py` (assertions added to `test_a_split_part_paid_back_and_the_rest_counted_again`). Real users, accounts, a portfolio, a split transaction and its pairing made through the API. Nothing stubbed.

Counts: killed 4, standing 0, queued 0, bug 0, still left 0 (4).

- killed: a portfolio's series, returns and holdings are of its own accounts alone, against the benchmark it was given, All my accounts' against "VT" (`_target` 6, 7, 17: `test_a_portfolios_figures_read_its_own_accounts_against_its_own_benchmark`); a pairing as saved names the part it pays back, beside its spending, deposit, amount and version (`_out` 3).

Proof: `pguerrant/MoolaKata:47461382026`, success: killed 4.

Doubts: none.

## Batch 10

Files: `web/server/tests/test_reimbursements.py` (seven tests added). Real users, accounts, transactions (a split one, a $0.00 one, a card payment matched as a transfer in), shares and pairings made through the API; the pairing and its activity entry read in an unscoped session. `_pair` is also called directly (note 2) twice: in a reader's own session, and in an unscoped session (each a second guard, note 22). Nothing stubbed.

Counts: killed 64, standing 0, queued 1, bug 0, still left 0 (65).

- killed: each refusal at its field with its code and words: spending not marked ("spendingId", "not-reimbursable"), a payback that is money out, $0.00 or a transfer in ("paybackId", "not-a-deposit"), an amount of 0.00 or -1.00 ("amount", "amount-invalid"), a part of no transaction ("splitId", "not-found"), a spending or deposit id of no transaction at all (404 "not-found") (8, 18, 19, 42, 61, 63, 67-69, 72-74, 96, 106, 107, 122, 124, 126, 128, 132-134, 137-139, 151, 152, 158, 159, 165-169); what spending awaits is its mark less its own live pairings, other spending's not counted, an unpaired one given back, each part of a split on its own, and a deposit's left is its amount less all its pairings, each bound met exactly (81-83, 85-88, 141, 142, 155); 1.00 paid from a deposit of 1.00 is kept (125, 153); a pairing names its maker (who-columns, note 13a: 176, 182) and is recorded as "reimbursement.paired" by its maker, about the spending's account, owned by that account's owner (John pairs Jane's spending: 186-189, 193-199); `_pair` asks to change each side's account itself, a reader refused "share-read-only" called directly (a second guard behind the save's create rule, note 22: 28, 32, 115, 119); an unpaired pairing counts for nothing where nothing scopes the read, called directly unscoped (the access view leaves deleted rows out of a scoped read: a second guard, note 22: 84).
- x__pair__mutmut_79: equivalent: the sum's start `reimbursements.ZERO` dropped starts it at int 0; `paid` is read only in `mark - paid`, a Decimal either way, so no comparison differs.

Proof: `pguerrant/MoolaKata:47468997659`, success: killed 64, survived 1 (the 1 queued).

Doubts:
1. 84 (the pairing's own `deleted == false()`) repeats the access view's filter, which leaves deleted rows out of every scoped read: the brief's "standing: filter" kind. I killed it as a second guard (note 22) with a direct call in an unscoped session; if the access view's filter is the rule you want counted, 84 is `standing: filter` instead and `test_a_pairing_unpaired_counts_for_nothing_read_unscoped` goes.
2. A split's parts came back in an order not the one sent (ids made in one millisecond): the new split test keys the parts by their mark rather than by position. No rule broken (the earlier tests read parts by position only where their marks differ the same way), but worth knowing for anyone reading `bill["splits"][0]`.

## Batch 11

Files: `web/server/tests/test_reimbursements.py` (two tests added, and the message pinned in `test_a_pairing_names_live_spending_its_own_part_and_a_live_deposit`). Real users, an account shared for writing or reading, transactions and a pairing made through the API; the pairing and the activity entries read in an unscoped session. Nothing stubbed. `ui/reimbursements.py` and `ui/save.py` are the same at 849031dd and MojoKata main (note 25): nothing stale.

Counts: killed 18, standing 0, queued 1, bug 0, still left 0 (19).

- killed: unpairing a pairing already gone is refused 404 "not-found", "No such pairing." (`_pair_editable` 10, 17-19); a reader of the spending's account may not unpair, refused "share-read-only", "You can read this account but not change it.", and the pairing stays (23, 27: through the API, not a second guard: nothing else refuses it); an unpairing names its saver (who-columns, note 13a: `_unpair` 10) and is recorded as one "reimbursement.unpaired" entry by its saver, about the spending's account, owned by that account's owner (John unpairs Jane's: 13-16, 20-26).
- xǁAskedǁ__init____mutmut_1: equivalent: unread text: the exception's own message (`str(Asked)`) is never read: every op and every verify runs inside `_Outcome.attempt`, which catches `Asked` and reads its `.message` attribute (note 4).

Proof: `pguerrant/MoolaKata:47472897620`, success: killed 18, survived 1 (the 1 queued).

Doubts: none.

## Batch 12

Files: `web/server/tests/test_save.py` (two tests added, and the words pinned in `test_ids_made_in_the_browser_are_checked`). The file's own two stand-in kinds (an organisation and a donation, as its other tests use) saved through the API; `_fields` also called directly (note 2) with the organisation kind. Nothing stubbed. `ui/save.py` is the same at 849031dd and MojoKata main (note 25): nothing stale.

Counts: killed 19, standing 0, queued 17, bug 0, still left 0 (36).

- killed: a browser-made id is refused at the id in its own words: "Not an id of Orgzn.", "This computer's clock is off by more than a day.", "This id is already taken." (`_new_id` 8, 23, 31-33, 41, 51-53); a field the request model refuses is refused at its path, a list's item at the item (`causes.1`), coded by the refusal's kind, in the model's own words (`_fields` 5, 35, 39, 42, 43, 45, 47, 48); each refusal is named by its record, called directly (`_fields` 36, 40).
- For the owner (note 3, counted killed): `_fields` 36 and 40 differ only through the direct test: `_Outcome.attempt` names every refusal `e.id or record_id`, the same record. remove: `record_id` from `_fields`' errors, or keep it as its docstring's rule.
- x__fields__mutmut_8, _10 (`loc`), _23, _25, _28, _29 (`type`), _44, _46, _49, _50 (`msg`): remove: the `.get` defaults are never reached: pydantic's every error carries `loc`, `type` and `msg` (its `ErrorDetails` keys; an error made without a `loc` still reads `()`), so `err["loc"]` and the like say the same.
- x__fields__mutmut_52, _53, _60, _61, _62, _63, _64: equivalent: unread text: the Problem's own code "invalid-request" and words "Some fields were not accepted." are never read: `_fields` runs only inside `_Outcome.attempt`, which, given errors, reads only those (note 4).

Proof: `EpiphanySoft/MoolaKata:47478515068`, success: killed 19, survived 17 (the 17 queued).

Doubts:
1. The field test pins the words as the request model gives them (read from the model itself, not pydantic's English typed out), so a pydantic update changing its wording changes no test. If the rule is fixed MoolaKata words per refusal kind, that is a change to `_fields`, not a test.

## Batch 13

Files: `web/server/tests/test_save.py` (three tests added; the refusals' words, ids and status pinned in `test_one_change_per_record_and_known_kinds_only` and `test_a_change_names_its_record_by_its_id_and_version`). The file's own stand-in kinds saved through the API, one of them on the TaxFigure table (its create makes a real TaxFigure row) to reach the admin-only rule as a signed-in non-admin and as the admin; `may_create` called directly (note 2) with the ReceiptLink table's rule, and `_apply` called directly in a user's own session with a plain caller. Nothing stubbed. `ui/save.py` is the same at 849031dd and MojoKata main (note 25): nothing stale.

Counts: killed 13, standing 0, queued 5, bug 0, still left 0 (18).

- killed: a second change to one record ("id", "id-repeated", "One change per record.") and a kind no dialog saves ("entity", "entity-unknown", "Not a kind of record a dialog saves.") are refused at their field, named by their record, 422 (`_Outcome.refuse` 4, 5, 8, 9, 11); a change sent without its version is refused 428 "version-required", "Send the record's version.", named by its record (`_apply` 46, 53-55); a record only admins make (a tax-table figure's correction, S16.11) is refused to anyone else, 403 "admins-only", "Only admins can do this.", and made by an admin (`_may` 104); a receipt link's kind of none of its tables is let by for the record's own checks, not failed (`_may` 21: the change's bare `next` raises StopIteration); an op's model refusals are named by its record, create and update, called directly (`_apply` 24, 92).
- For the owner (note 3, counted killed): `_apply` 24 and 92 differ only through the direct test: `_Outcome.attempt` names every refusal `e.id or record_id`, the same record. remove: `_fields`' `record_id` (as batch 12's `_fields` 36, 40), or keep it as `_fields`' docstring's rule.
- x__may__mutmut_32, _34, _37: remove: the `.get("prefix", "")` default is never reached: every table a creates rule asks about (each Via's foreign-key table, each ByKind's tables) declares a prefix; only the twelve pure relation tables have none, and no rule names one.
- x__may__mutmut_84, _90: equivalent: `access.need`'s `what` defaults to the entity's class name lowered, and every table a rule asks about has an entity named as the table (only relation tables' classes differ, singular), so `parent.name.lower()` and None (or no argument) word the refusal the same. remove: the argument, or keep it.

Proof: `EpiphanySoft/MoolaKata:47484043283`, success: killed 13, survived 2 (84, 90), not run 3 (32, 34, 37), all five queued.

Doubts:
1. The proof reports 32, 34 and 37 "not run" though line 249 runs in every create of a child record; they are queued either way (as batch 5's 29, 58, 132).
2. The admin-only test's stand-in on TaxFigure stands for the real kind (`ui/projections.py` registers one); its admin path makes a bare figure row (year 2026, value "1") only to show the admin passes the rule.

## Batch 14

Files: `web/server/tests/test_save.py` (two tests added, two extended, and one more stand-in name in the file's organisation kind: "Verify and ask" registers a check across records that asks). The file's own stand-in kinds saved through the API, the clock fixed through `clock._fixed` (S12.9) in the delete's test. Nothing stubbed. `ui/save.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale. Scratch-copy trials (note 1) of all 39 agreed with the proof (95, which the proof didn't run, survived the trial).

Counts: killed 24, standing 0, queued 15, bug 0, still left 0 (39).

- killed: a save of exactly 1000 ops is taken (refused only for its kinds), 1001 is not (`apply` 1); a kind no dialog saves and a second change to one record are refused at their field, coded, worded and named by their record (32, 34, 35, 40, 41, 44-46, 51, 52, 61-63: batch 13's `test_one_change_per_record_and_known_kinds_only`), and the ops after either are still checked, every refusal gathered (47, 64); a question a check across records asks is named by the record whose op asked for the check, not the op that went in last, and confirmed by that name (86); a delete answers its entity and id, no version or record, and what went: its id, the instant it went and the version it went at (194, 195, 209, 210, 212-214).
- For the owner (note 3, counted killed): 86 differs only through a stand-in kind's check that asks: no registered kind's check across records (loans, imports, items, settings, projections) calls `ctx.ask` or reads `ctx.record_id`. remove: the `ctx.record_id = record_id` line in the verify loop, or keep it as `Ctx.verify`'s docstring's rule ("named by the record that asked first").
- x_apply__mutmut_95: equivalent: the verify loop's `entity` ("" against "XXXX") is read only when its check answers a stale version (412), and no check across records (loans, imports, items, settings, projections) raises one.
- x_apply__mutmut_132, _141, _142, _143: equivalent: unread text: the 412's detail "Someone changed this since you loaded it.": the browser reads only the status (`draft.js` returns `{status: 'stale'}`, the form's bar has its own words) (note 4).
- x_apply__mutmut_154, _162, _163, _164: equivalent: unread text: the save-refused detail "Nothing was saved.": raised only with errors, and the browser shows each error's message; the outcome's `message` is read by nothing (note 4).
- x_apply__mutmut_167, _176, _177, _178: equivalent: unread text: the 409's detail "Saving this asks first.": the browser reads only `asks` (note 4).
- x_apply__mutmut_199, _200: equivalent: unread text: the `unscoped` reason "a record just deleted" (note 4).

Proof: `EpiphanySoft/MoolaKata:48239642073`, success: killed 24, survived 14, not run 1 (95), all 15 queued.

Doubts:
1. The three save-wide details (412, save-refused, confirm-needed: 12 changes) are on the wire, in each Problem's `detail` (S13.8.3), but S13.8.11 names only their codes and no screen shows them; queued as unread text like batch 12's "Some fields were not accepted.". If a Problem's detail is a rule wherever it is sent, one test pinning the three kills all 12.
2. The proof reports 95 "not run" though the verify loop runs in every save whose op asks for a check across records (the file's "Verify" tests); it is queued either way (as batches 5 and 13's).

Ruling (the coordinator's, after the batch): the save's three overall answers stay unread text, as batch 12 ruled; 95 queued stands; 86 is kept as `Ctx.verify`'s documented rule, counted killed (as `_fields`' `record_id`). Batch 14 stands at killed 24, standing 0, queued 15, bug 0, still left 0 (39).

## Batch 28

From the re-run of the stale modules on main 849031dd (`ui/conventions.py`), not the round's records. `ui/conventions.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale.

Files: `web/server/tests/test_conventions.py` (four tests added). `Quantity` and `IdOf` read through pydantic's `TypeAdapter`; `ExactRoute` given a router of its own, made in the test with four list routes, included in a bare FastAPI app and called through its test client; `plain` called directly (note 2). Nothing stubbed. Each runs `IdOf`, `ExactRoute.__init__` and `_paged` inside the test, so a change takes force there, though the app's own routes run them at import. Also, for note 36 (walk decisions reaching this lane's earlier tests, #840): `web/server/tests/test_deps_caller.py` and `web/server/tests/test_save.py` (below).

Counts: killed 33, standing 0, queued 7, bug 0, still left 0 (40).

- killed: a quantity keeps 18 places and refuses a 19th, at its words (`_quantity_in` 7, 9); a GET answering a list is paged, its page and the path's own parameters kept, a route added with no methods named counting as a GET, and a list answered to a POST is answered whole (`_paged` 12, 13, 15, 16; `ExactRoute.__init__` 1-4, 6, 9-17, 20); an id field's schema is a string, its pattern taking its table's ids and refusing another table's, a first digit past 7, a letter ids never spell, one short and one long, and it names the prefix in `x-prefix` and nothing else (`IdOf` 7-16, 18); words with no amount are written out as they are (`plain` 1).
- Killed (local), proof pending: memory (notes 23, 28): `ExactRoute.__init__` 1, 2, 3, 4, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17 (lines 156-157 run for every route of every app a test makes: `include_router` builds each route again with `ExactRoute`). Left out of the proof's names; a scratch-copy trial showed each killed. 20 (line 159, reached only by the new test) is in the proof.
- x__money_in__mutmut_1, _2, _3, x__quantity_in__mutmut_2: equivalent: unread text: the float refusal's words: no request brings a float (`ExactRequest` reads every number of a body as `Sent`, and no route outside `ExactRoute` takes `Money` or `Quantity`), so only server code that broke R1.9 would read them (note 4). The refusal itself is pinned already (`test_a_quantity_or_a_rate_is_never_taken_through_a_float`).
- x__paged__mutmut_7, _11: equivalent: the `paging` parameter's annotation, None or none at all, is never read: FastAPI takes the dependency from `Depends(Paging)`.
- x__paged__mutmut_14: equivalent: `Depends(None)` makes FastAPI take the dependency from the annotation, `Paging`, the same class.

Walk decisions reaching earlier tests (note 36, #840):
- Item 1 (batch 5): `test_a_session_ended_by_another_request_meanwhile_is_not_brought_back` now states the request is answered as begun (200, not "200 or 401"), the next refused (401). The code does so already: no xfail.
- Item 2 (batch 12): `test_a_field_not_accepted_is_refused_at_its_path_in_the_models_words` is restated as `test_a_field_not_accepted_is_refused_at_its_path_with_words` (field, code and record pinned, and words given, not the model's own), beside a new `test_a_field_not_accepted_is_refused_in_moolakatas_words_never_the_models`, `xfail(strict=True, reason="walk: ... (#840)")`. Batch 12's kills through the old words become:
  - x__fields__mutmut_42, _43, _45, _47, _48: remove: under #840 item 2 the model's own words (`err["msg"]`, its default "invalid") are never sent; the area PR's per-kind words take their place. (35, 36, 39, 40 stay killed by the restated test: words given, at the record.)

Proof: `EpiphanySoft/MoolaKata:48255809616`, success, on the 26 names left after the 14 memory-pending (scratch `lane-21-b28-proof.names`): killed 19, survived 7 (the 7 queued).

Doubts:
1. 42, 43, 45, 47 and 48 turn the new xfail test XPASS (their words, "None" or "invalid", are not the model's), so a proof would show them killed; they are `remove:` all the same, as the decision does away with the line.
2. The 14 memory-pending changes: the fresh re-run gave them "survived", so a job did run every test reaching them; if your per_job=1 proof is not needed for them, they can go in my next proof's names.

## Batch 29

From the re-run of the stale modules on main 849031dd (`ui/conventions.py`, `ui/dashboard.py`), not the round's records. Both are the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale.

Files: `web/server/tests/test_conventions.py` (six tests added; `test_an_idempotency_key_is_forgotten_after_a_day` keeps its key from instant 1000, not 0, as a monotonic clock's are) and `web/server/tests/test_dashboard.py` (one test added: no other open lane's file; lane 1's change to it is on main). Called directly (note 2): `Paging.query` (real users, unscoped), `everything`, `if_match` (a bare Starlette request), `check`, `stale`, `version_of` (real accounts, one deleted by hand, read in the owner's session) and `_upcoming` (hand-made transactions in an unscoped session, where only its own deleted filter keeps a deleted one out: a second guard, note 22). Nothing stubbed. A scratch-copy trial (notes 1, 30, 37) of all 37 agreed with the counts: 26 killed, 11 survived.

Counts: killed 26, standing 0, queued 11, bug 0, still left 0 (37).

- killed: a page of a SELECT holds its part of the rows and counts them all, none counting 0 (`Paging.query` 6); a whole list starts at its first row (`everything` 5); If-Match reads `"3"`, `W/"3"` and `3` as 3, and refuses `w/"3"` 400 (`if_match` 2, 4, 14, 15); a stale change is refused 412 "stale-version" with the record as it is and the record's own version, a create (0) matching only where there is no record, one made against a version where none is answered with version 0 (`check` 2, 4, 8, 10); `stale` answers with the version given, else its record's own, else none at all, under "current" (`stale` 7-12, 14, 16, 17); the version of records replaced together is the sum of theirs, deleted ones too, and of none 0 (`version_of` 8, 18); an idempotency key lasts a day from when it was kept, not from the clock's start (`Idempotency._prune` 2); Upcoming finds a series in the last 460 days, that day counted and the one before not (an older payment moves the usual amount), deleted transactions aside (`_upcoming` 21, 22, 26, 29).
- For the owner (note 3, counted killed): `if_match` 2, 4, 14 and 15 differ only for a weak tag (`W/"3"`): the server sends no ETag and the browser sends `"N"` (`api/client.js`), so only another client sends one. remove: the `W/` handling, or keep it as an entity tag's syntax. `check` 2 and 4 differ only for a missing record, which no caller passes (every `editable` and `wallets`' match refuse it first): kept as `check`'s docstring rule (as `_fields`' `record_id`, note 33). `check` 8, 10 and `stale` 7 differ only for a `current` with no version or another than the record's, which no caller gives.
- x_if_match__mutmut_5: remove: the first `.strip('"')` changes only a malformed tag (`"W/3"`); every well-formed one (`"3"`, `W/"3"`, `3`) reads the same without it.
- x_if_match__mutmut_11: equivalent: Starlette reads a header's name in any case (`IF-MATCH` is `if-match`).
- x_if_match__mutmut_13, _16: equivalent: placeholder "XX" added to `strip`'s characters: differs only for a tag edged with an X (note 13b).
- x_version_of__mutmut_4: equivalent: `coalesce`'s 0 against None: the `or 0` after it reads a NULL sum as 0 the same. remove: one of the two.
- x_version_of__mutmut_16, _17: equivalent: unread text: the `unscoped=` reason (note 4).
- x_stale__mutmut_25, _34, _35, _36: equivalent: unread text: the 412's detail "Someone changed this since you loaded it.": the browser reads only the status (batch 14's ruling on the same words in `apply`).

Proof: `EpiphanySoft/MoolaKata:48261566344`, success: killed 26, survived 11 (the 11 queued). No memory-pending changes.

Doubts:
1. S7.5.1 says a series is found in "the last 15 months"; the code (`_upcoming` here, and `ui/budgets.py`'s and `alerts.py`'s own reads) takes 460 days, about three days more than 15 calendar months (from Sep 20, 2026, 15 months back is Jun 20, 2025; 460 days is Jun 17). The test pins 460 days as the code's reading of the rule. If 15 calendar months is meant, it's a change to the three modules and the test's edge moves (xfail until then).
2. Also S7.5.1: a series needs three or more transactions, and a yearly one has at most two in 15 months (its third is about 730 days back), so no yearly series is ever found, though the requirement and `recurring.INTERVALS` name one. The requirement or the window is the owner's to change.

## Batch 30

From the re-run of the stale modules on main 849031dd (`ui/dashboard.py`, `_attention`), not the round's records. `ui/dashboard.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale.

Files: `web/server/tests/test_dashboard.py` (nine tests added, two of them bugs' `xfail(strict=True)`). Real users, accounts, transactions (categorised, a matched transfer, a split, a deposit, interest), a share to read, reported balances, gift plans and gifts, tax books and returns (a sale edited after its federal return was filed), all through the API; by hand in an unscoped session: an account closed, a statement import, a holding valued from an old statement (as the file's earlier test), a failing price source. `_attention` is called directly twice (note 2): in an unscoped session with hand-made deleted transactions, a deleted split and lots (its deleted filters are second guards behind the access view, note 22: hand-made rows), and in an admin's session with `dev` True and False. Nothing stubbed. A scratch-copy trial (notes 1, 30, 37) of all 64 agreed with the counts: 61 killed (16 by its bug's XPASS alone), 3 survived.

Counts: killed 60, standing 0, queued 3, bug 1, still left 0 (64).

- killed: To categorise counts each deposit or withdrawal with no category in an account the reader may change, not a matched transfer, not split, not holding an instrument, not deleted, a transaction whose parts were all deleted counted again, its words singular and plural, its link (11-15, 17, 23, 24, 29-31, 43-51); a lot without a basis counts only live ones in an account the reader may change (57, 58); each open checked account, read by name, needs its Reconcile tab once a reported balance disagrees, else once its next statement is overdue, a closed one needing nothing and not stopping those after it (84, 88, 112, 129-131); an occasion inside its reminder time needs a gift until something is bought, an idea not enough, one further off nothing yet (139, 142, 152-154, 157, 158); a return of a book the reader may change past its due date, named Federal or by its state, and a year's gains changed after filing, a book shared to read not stopping those after it (164, 175, 182, 194-198, 214-216); stale prices among what the reader holds, an admin led to the sources and anyone else to their accounts (246, 261-272); a dev server's own source (the stub) failing needs the admins, a server not in dev mode not running it (231).
- x__attention__mutmut_16: bug: To categorise counts only deposits and withdrawals, while the list its link opens (`/ui/transactions?category=none`, `categories.needs_category`, S7.3.1) holds interest and every other kind left without a category: interest of $1.25 with no category is listed but not counted. Test `test_to_categorise_counts_interest_left_without_a_category_as_its_list_does`, `xfail(strict=True)`; the change (the kind filter dropped) turns it XPASS.
- x__attention__mutmut_183, _184: remove: `f.place or "A"`'s "A" is never shown: a return not federal is refused at Save without its place ("place", "place-missing", `ui/taxes.py`), so `f.place` is always there (note 7).
- x__attention__mutmut_245: equivalent: `pricing.status`'s `dev` decides only which sources it counts and their last refresh; its `stale`, the one key `_attention` reads, is from the viewer's holdings alone.

Proof: `EpiphanySoft/MoolaKata:48268398227`, success: killed 61 (60 and the bug's, by its strict xfail), survived 3 (the 3 queued). The helper lost its connection while waiting and was read again with `--run` (note 19). No memory-pending changes.

Doubts:
1. A second bug, outside the batch's survivors (not counted): To categorise also leaves out a split transaction with a part without a category, which the list its link opens holds (S7.3.1). Test `test_to_categorise_counts_a_split_with_a_part_left_without_a_category`, `xfail(strict=True, reason="mutation bug: ...")`. Yours to file; it and batch 30's bug (16) are likely one fix: count `categories.needs_category()` over the writable accounts, whose docstring says the pill's list holds what it counts.

## Batch 31

From the re-run of the stale modules on main 849031dd (`ui/dashboard.py`: `_valuations`, `_sources`, `_giving`), not the round's records. `ui/dashboard.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale.

Files: `web/server/tests/test_dashboard.py` (eight tests added, one of them run in both row orders; and "(#852)" put in batch 30's two To categorise xfail reasons). Real users, accounts, a share to read, items and valuations, giving plans and donations (cash and a fund's) through the API; by hand in an unscoped session, as the file's earlier tests: statement holdings, statement imports, an account closed, a statement interval, Connections (one deleted, one keeping a deleted account of Jane's, one keeping John's own), a price source. `_valuations` called directly once (note 2), in Jane's read session, on two days. The Connection order is pinned under SQLite's `reverse_unordered_selects` off and on (note 16a). Nothing stubbed. A scratch-copy trial (notes 1, 30, 37) of all 35 agreed with the proof.

Counts: killed 25, standing 0, queued 10, bug 0, still left 0 (35).

- killed: each of the reader's own open accounts, by name, needs attention once for a holding still valued from a stale statement unless its next statement is overdue, and once for items valued over a year ago, "1 valuation" singular; one closed or another's shared to read needs nothing and doesn't stop those after it; one holding nothing needs nothing (`_valuations` 2, 5, 12, 15, 38, 70, 72); a statement value is judged stale on the day asked (22, direct); the reader's own Connections and another's keeping a live account of the reader's need attention once each, by label, a deleted one, one keeping only a deleted account or another's own account nothing (`_sources` 5, 6, 21, 25, 53); a price source failing for exactly the threshold needs nothing yet, a second more it does, once (78, 90); a dev server runs its own source (72, by batch 30's test); giving a dollar behind its pace is behind, exactly on it is not, the share of the target given rounded to a whole percent, a $1 target paced, a fund counted as the plan says, a percentage of the plan's typed income (`_giving` 25, 37, 54-56, 67, 72-74).
- For the owner (note 3, counted killed): `_valuations` 22 differs only for a `today` other than the clock's: its one caller, the dashboard, passes `figures.today()`, which is `clock.today()`, the day `valuation.prices` reads when given none. Kept as `_valuations`' rule (judged on the day given).
- x__sources__mutmut_12: equivalent: `as_server`'s `expire` None against False: both falsy, `if expire` reads them the same.
- x__sources__mutmut_15, _19: equivalent: `expire` True (given or by default) only expires the reader's read session's records after the Connections are read; nothing in it is changed, so each is read again as it was, and nothing after uses a record's state the expiry could lose.
- x__sources__mutmut_16, _17, _18: equivalent: unread text: the `as_server` reason (note 4).
- x__giving__mutmut_10, _11: equivalent: `plan_for` with no plan id answers only the reader's own plan (`held.mine`), so `givers(plan, c.id)` is `[c.id]` with or without the plan, and the plan's owner with or without `c.id`. remove: `who = [c.id]` says the same.
- x__giving__mutmut_18: equivalent: `sum`'s start `Decimal(0)` against `0`: each gift's amount is a Decimal, and with none, `given / goal` and `pace - given` are Decimals and the text the same.
- x__giving__mutmut_53: equivalent: `goal < 0` against `<= 0` differs only for a goal of 0, whose pace is 0, so `behind` is minus what was given, never above 0 (every gift's amount is above 0: typed amounts are refused otherwise, a charitable spending part counts its outflow), and the second test answers []. remove: the `goal <= 0` test restates `behind <= 0`, keeping only the division by 0 it guards for a negative gift no save makes.

Proof: `EpiphanySoft/MoolaKata:48276182382`, success: killed 25, survived 10 (the 10 queued). No memory-pending changes.

Doubts:
1. x__giving__mutmut_53 rests on given never being below 0. A donation recorded from a transaction takes its own amount (`ui/giving.py`, no `> 0` check then); if one could be linked to money coming in, `given` could go below 0 with a goal of 0, and the original's `goal <= 0` is then what keeps `given / goal` from dividing by 0. Queued `equivalent:` on the reading that no such link is made; if it can be, it's a direct test of the guard (kills 53).

## Batch 32

From the fresh re-run of `ui/conventions.py` on main 849031dd (the 7 survivors the 2-worker try added), not the round's records. `ui/conventions.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25): nothing stale.

Files: `web/server/tests/test_conventions.py` (three tests added, and a helper `_exact_app`). `ExactRoute` given a router of its own in the test, as batch 28's, with a route answering a model of a `Money` and a `Quantity` and one answering a `StreamingResponse` typed JSON, called through the test client; `ExactRequest` read directly with an empty body (note 2). Nothing stubbed. A scratch-copy trial (notes 1, 30, 37; the unchanged copy passed, a broken one failed) of all 7 agreed with the counts.

Counts: killed 4, standing 0, queued 3, bug 0, still left 0 (7).

- killed: an exact answer's Content-Length is that of the body as sent, its marks taken off (`get_route_handler` 33, 35); a streamed answer, typed JSON or not, is sent as it is (17); a request without a body has no JSON, None, not a parse error (`ExactRequest.json` 11).
- For the owner (note 3, counted killed): `ExactRequest.json` 11 differs only for an empty body, and FastAPI reads a body's JSON only when it has bytes (`fastapi/routing.py`: `if body_bytes:`), and no route calls `request.json()` itself. remove: the `if body else None`, or keep it as the class's rule. `get_route_handler` 17 differs only for a streamed answer typed JSON, which no route gives (receipts and linked files stream only sniffed image or PDF types, the live stream is `text/event-stream`, the link protocol's octet-stream): kept as `ExactRoute`'s rule that a streamed answer passes untouched.
- x__money_out__mutmut_4, x__quantity_out__mutmut_6: remove: `or "0"` is never reached: `money_str` and `quantity_str` answer None only for None, and pydantic writes a None in an optional `Money` or `Quantity` field as `null` without calling the serializer (tried: `{"a":null,"q":null}`); no code calls `_money_out` or `_quantity_out` directly. A None written as 0 would not be a rule to pin (R3.11).
- xǁExactRouteǁget_route_handler__mutmut_14: equivalent: Starlette reads a header's name in any case (`CONTENT-TYPE` is `content-type`), as batch 29's `if_match` 11.

Proof: `EpiphanySoft/MoolaKata:48283490293`, success: killed 4, not run 3 (the 3 queued). No memory-pending changes.

Doubts: none.
