# Relay progress: settling mutation survivors, lane 4

Areas auth, keys, gifts: 49 batches (docs/relay/batch-N.txt), whole functions of about 40 survivors, from the round's starting records (PR #704) at main 62ab54cb. One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_auth_edges.py` (a new section at its end: passwords, sessions and sign-up's own rules, called directly; a `frozen` clock fixture and `T0` of its own).

Counts (39): killed 31, standing 0, queued 1, bug 0, still left 7 (proof pending, below).

Killed by the proof (32 shown killed, 31 counted: `use_fast_hashing_for_tests__mutmut_9` is queued, not counted, and is in the pending job anyway): every survivor of `sessions.rotate`, `sessions.end_all`, `sessions.prune`, `signup.open_to`, `signup._waiting_for`, `signup.prune` (32 of 32).

Queued:

- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_9`: equivalent: drops `type=Type.ID`, argon2's `PasswordHasher` default type (argon2-cffi's signature: `type=Type.ID`); no output can differ.

Still left, proof pending (EpiphanySoft/MoolaKata:46821882482, auth.n-1; the job over passwords.py was still running at 2:06 AM):

- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_6`: expect killed (time_cost 3, not 1) by `test_tests_hash_at_argon2s_least_cost`.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_7`: expect killed (memory_cost 64 MiB, not 8 KiB), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_10`: expect killed (time_cost 2), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_11`: expect killed (memory_cost 9), same test.
- `moolakata.auth.passwords.x_use_fast_hashing_for_tests__mutmut_9`: expect survived (the queued equivalent above).
- `moolakata.auth.passwords.x_problem__mutmut_11`: expect killed (`or` to `and`) by `test_a_common_password_is_refused_in_any_case[SunfloweR]` ("sunflower" is on the list, "SunfloweR" and "SUNFLOWER" are not).
- `moolakata.auth.passwords.x_problem__mutmut_13`: expect killed (`lower` to `upper`), same test.

Proof: EpiphanySoft/MoolaKata:46821882482, still running when this was written: auth.n-3 (22 changes) and auth.n-2 (10) done, 32 killed, 0 survived; auth.n-1 (passwords.py, 7 changes) pending.

Doubts:

- The passwords.py job: the tests the pending changes rely on are fast (both well under 0.1 s each locally, no server fixture). The job is slow because of passwords.py's test map, not those tests: `hash_password` and `verify` are reached by nearly every test that signs in or builds the `server` fixture (its first admin's password), and `problem` by every password set, so mutmut's stats and clean run over passwords.py run most of the fast suite (roughly 8 minutes locally on every CPU, so likely an hour or more on a runner's 4 workers), and each `problem` change runs its whole map unless a catcher fails first. `use_fast_hashing_for_tests` is called at conftest's import; which tests the map gives it is unclear to me, and a mutant that swaps in the 64 MiB hasher (mutmut_7) slows every later hash in its session.
- The `_waiting_for` test calls the private function directly (an unscoped session, as the sign-up route runs: `unscoped="a sign-up asked"`), so its `SignupRequest.deleted == false()` survivors (mutmut_3, 6, 13) are killed, not "standing: filter": that route reads unscoped, so the filter is the only guard there.
- `mutate check` would not run in this worktree (no local run's `mutants/` tree; the `agents` submodule also had to be initialised), so the proof alone decided.

## Batch 2

Files: `web/server/tests/test_auth_edges.py` (one test after batch 1's `open_to` test, `test_a_sign_up_while_it_is_closed_is_refused_and_dev_mode_needs_no_mail`, calling `signup.must_be_open` directly; an import of `moolakata.errors.Problem`).

Counts (5): killed 5, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `signup.must_be_open` (mutmut_3: `dev` passed on, so dev mode opens sign-up without SMTP; mutmut_9, 16, 17, 18: the refusal's words, which the person sees, pinned with its status and code).

Proof: EpiphanySoft/MoolaKata:46838530200, success: killed 5, survived 0.

Doubts: none.

## Batch 3

Files: `web/server/tests/test_auth_edges.py` (after batch 2's sign-up tests: `_dev` (the server's services with a dev-mode config, so sign-up opens without SMTP and links are built on localhost), `_sign_up` (calls `signup.request` directly with a `passwords.Chosen` holding a plain hash), and two tests, `test_a_sign_up_refuses_each_field_at_its_own_with_the_words_shown` and `test_a_sign_up_mails_its_link_once_while_its_request_waits`; imports of `dataclasses` and `re`). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (43): killed 38, standing 0, queued 5, bug 0, still left 0.

Killed by the proof: `signup.request` mutmut_3 (dev mode's `svc.config.dev` passed on), 9 (a blank username refused, not read as "xxxx"), 22, 23, 29-33 (email-invalid's code and words), 45, 47, 51, 52, 57-62 (email-domain's field and words, two domains joined), 71-73, 77-83 (sex-invalid's field, code and words), 92, 93 (a second request for an address whose request waits sends nothing), 124 (the link built from the config, on localhost in dev mode), 133 (the household's name in the email), 153-158 (the email's subject and body).

Queued:

- `moolakata.auth.signup.x_request__mutmut_13`: equivalent: `email or "XXXX"`; a blank or None address becomes "xxxx", which `EMAIL` refuses with the same email-invalid as "" (and `SignupForm.email` is a required str, so None never comes; the `or ""` could be removed).
- `moolakata.auth.signup.x_request__mutmut_38`: equivalent: `rsplit("@")` without its limit; `EMAIL` (`^[^@\s]+@[^@\s]+\.[^@\s]+$`) lets one "@" only, so every split gives the same domain at [1].
- `moolakata.auth.signup.x_request__mutmut_39`: equivalent: `split` for `rsplit`, the same reason (one "@" only).
- `moolakata.auth.signup.x_request__mutmut_41`: equivalent: `rsplit("@", 2)`, the same reason (one "@" only).
- `moolakata.auth.signup.x_request__mutmut_152`: equivalent: drops `keep=timedelta(hours=CONFIRM_HOURS)`; the default `mail.LINK_LIFE` is a day, the same 24 hours, so the email's expiry is the same (the test asserts it, so a change to either constant is caught).

Proof: EpiphanySoft/MoolaKata:46841171588, success: killed 38, survived 5 (the five queued above).

Doubts:

- mutmut_152: equivalent only while `CONFIRM_HOURS` is 24 and `LINK_LIFE` a day; the owner may prefer to keep it unmarked as an equivalent (as queued) rather than mark it, since a change to either constant would make it matter.

## Batch 4

Files: `web/server/tests/test_auth_edges.py` (after batch 3's sign-up tests: `_link` (a real `new_token` on a request built with batch 1's `_request`) and six tests calling `signup._username_taken`, `signup.confirm`, `signup.waiting` and `signup._waiting_request` directly in unscoped sessions, as the confirm route (`unscoped="a sign-up confirmed"`) and the navigation's badge count (`unscoped="app: badges"`) read; imports of `json`, `new_token` and `Activity`). Nothing stubbed.

Counts (37): killed 36, standing 0, queued 1, bug 0, still left 0.

Killed by the proof: every survivor of `_username_taken` (13: the request itself doesn't hold its username; 14: a deleted request doesn't; 15: an unconfirmed one doesn't), `confirm` but mutmut_11 (6: a deleted request's link refused; 13, 19: a link lapsed at its very end refused; 21, 22, 27-31: link-not-valid's code and words; 47, 55-57: username-taken's words; 62: confirmed now; 63: no token hash kept; 66, 71, 75: the activity is for admins; 67, 72, 76, 77: its detail names who asked), `waiting` (3: in the order confirmed, made last-confirmed first so neither insertion nor id order matches; 7: not a deleted one, the badge count reading unscoped) and `_waiting_request` (7: an unknown id is a 404, not an AttributeError, and a deleted one is refused; 13, 14, 19-23: not-found's code and words).

Queued:

- `moolakata.auth.signup.x_confirm__mutmut_11`: equivalent: `token or "XXXX"`; no request's hash is the digest of "" or "XXXX" (hashes come from `new_token`, and a used link's is None), so a blank token finds nothing either way. `SignupConfirmation.token` is a required str, so the `or ""` could also be removed.

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.signup.x__username_taken__mutmut_13`: remove: `SignupRequest.id != req.id` restates the `status == "waiting"` filter for its one caller, `confirm`, which calls it only for a request still confirming; killed by a direct test of the docstring's rule ("another request").

Proof: EpiphanySoft/MoolaKata:46843980069, success: killed 36, survived 1 (the one queued above).

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed), all 36 killed there too; the scratch copy is deleted.

## Batch 5

Files: `web/server/tests/test_auth_edges.py` (after batch 4's tests: `_deciding` (the first admin, by `accounts.by_login`) and three tests calling `signup.approve` and `signup.reject` directly with batch 3's `_dev` services and batch 1's `_request`: `test_an_approved_request_becomes_a_user_who_is_told_where_to_sign_in`, `test_a_username_taken_since_the_request_is_refused_with_the_words_shown`, `test_a_rejected_request_tells_the_admins_and_the_person_in_the_households_name`; an import of `Person`). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (39): killed 39, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `approve` (12, 20, 21: username-taken's words, at no field, 409; 67, 74: the password set now; 82, 86: the user's person added by the approving admin; 107-111, 115-118, 121-123: the activity's actor, subject, owner and admins' flag; 124, 126, 131, 132, 143: the email's subject and its link to sign-in, built from the config, localhost in dev mode) and of `reject` (12-14, 18, 19, 22-24: the activity's actor, admins' flag and detail; 25: the household's name in the email; 43-48: its subject and body).

Proof: EpiphanySoft/MoolaKata:46847014470, success: killed 39, survived 0.

Doubts:

- mutmut_82/86 pin the person a request's approval makes as added by the approving admin (`Person.ownerId` = `by.id`), as `users.invite` does too; schema.md §7's `mine` ("one added and not yet joined") reads the owner as the person's creator. If a user's own person should have no owner, that is the owner's call and the test changes with it.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed), all 39 killed there too; the scratch copy is deleted.

## Batch 6

Files: `web/server/tests/test_twostep.py` (a new section at its end, "the parts' own rules, called directly": six tests of `code_at`, `matching_step`, `new_seed`, `uri`, `qr_image` and `_normal`, and two through the profile routes, `test_recovery_codes_show_four_groups_of_four_and_keep_hashes_of_their_letters` and `test_a_seed_being_set_up_is_kept_as_set_by_its_user`; imports of `base64`, `re`, `urllib.parse` and `tokens.digest`). One stub: `test_a_new_seed_is_160_random_bits_in_32_base32_letters` replaces `secrets.token_bytes` (the randomness boundary) with bytes whose seed ends in "X", after checking an unstubbed seed's length.

Counts (34): killed 25, standing 0, queued 9, bug 0, still left 0.

Killed by the proof: `_normal` mutmut_2, 3 (the kept hash is of the code's lower-case letters with nothing between); `code_at` 5, 7 (a seed without its "=" padding decodes); `matching_step` 13 (a code two steps ahead refused); `new_seed` 4, 5 (20 bytes, 32 letters), 6 (a seed ending in "X" kept whole); `uri` 1, 7-12 (the link's label and every query key); `qr_image` 3, 8, 4 (dark modules, a white background), 5, 15 (4 pixels a module), 16 (a quiet zone of 4), 10, 12 (medium correction: version 7 for the 107-character link, where low fits version 6); `_new_codes` 25 (four groups of four, no trailing dash); `begin` 22 (the pending seed set by its user).

Queued:

- `moolakata.auth.twostep.x_code_at__mutmut_21`: equivalent: `struct.pack(">q")` for `">Q"`; a step is never negative (seconds since 1970 over 30) nor past 2**63, so signed and unsigned pack the same bytes.
- `moolakata.auth.twostep.x_code_at__mutmut_34`: equivalent: `struct.unpack(">i")` for `">I"`; the `& 0x7FFFFFFF` after it keeps the same low 31 bits of a negative int as of the unsigned one.
- `moolakata.auth.twostep.x_new_seed__mutmut_1`: equivalent: `rstrip(None)`; 20 bytes are exactly 32 base32 letters, so there is no padding or whitespace to strip (the `.rstrip("=")` could be removed).
- `moolakata.auth.twostep.x_new_seed__mutmut_2`: equivalent: `lstrip("=")`, the same reason.
- `moolakata.auth.twostep.x_qr_image__mutmut_2`: equivalent: `border=None`; segno's default border for a QR code is 4.
- `moolakata.auth.twostep.x_qr_image__mutmut_6`: equivalent: `border` left out, the same default.
- `moolakata.auth.twostep.x_qr_image__mutmut_7`: equivalent: `dark` left out; segno's default dark is "#000".
- `moolakata.auth.twostep.x_qr_image__mutmut_14`: equivalent: `error="M"`; segno reads the level in any case.
- `moolakata.auth.twostep.x_qr_image__mutmut_19`: equivalent: `light="#FFF"`; segno writes the colour in lower case, the same SVG.

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.twostep.x_code_at__mutmut_5`, `_7`: shape: `code_at` only ever gets seeds from `new_seed`, 32 letters, which need no padding; killed by a direct test of the rule (a seed without its padding, as setup links carry one, decodes); the padding could go if seeds made elsewhere are never read.

Proof: EpiphanySoft/MoolaKata:46850236158, success: killed 25, survived 9 (the nine queued above). One job over all 34 changes, about 50 minutes.

Doubts:

- `_normal` mutmut_2 and 3 are equivalent through the callers alone (codes are hashed and looked up through the same `_normal`); they are killed by asserting the kept form, the hash of the lower-case letters, which matters to codes already stored when the rule changes.
- `qr_image`'s medium correction is pinned through the symbol's size (version 7 for a 107-character link, 212 pixels); a longer issuer or account would change the version, so the test builds its own link and asserts its length.
- The qr_image equivalents restate segno's defaults (`border=4`, `dark="#000"`); the owner may prefer them kept as written (the docstring's "dark on white") rather than removed.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 25 killed, the 9 queued survived, as the proof showed; the scratch copy is deleted.

## Batch 7

Files: `web/server/tests/test_twostep.py` (after batch 6's tests: `_entry` (the one activity entry of a kind, as actor, subject kind, subject id, owner, admins' flag) and four tests through the profile and sign-in routes: `test_a_wrong_code_while_turning_it_on_is_refused_at_the_code_with_the_words_shown`, `test_turning_it_on_keeps_the_seed_as_set_by_its_user_and_tells_the_admins_and_the_user`, `test_the_code_that_turned_it_on_is_not_taken_again_to_sign_in`, `test_new_recovery_codes_are_logged_about_their_user_as_their_own_doing`; an import of `Activity`). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (36): killed 36, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `confirm` (37, 38, 44-48: code-wrong's code and words, at the code; 55: the seed set by its user; 78: the step that turned it on is spent, so its code can't sign in in the same step; 86-90, 94-97, 100-102: the activity's actor, subject, owner and admins' flag; 107, 115-117: the email's words) and of `new_recovery_codes` (23-26, 30-36: the activity's kind, actor, subject and owner).

Proof: EpiphanySoft/MoolaKata:46860995686, success: killed 36, survived 0. One job over all 36 changes, about an hour.

Doubts:

- The recovery-codes test pins the entry's actor, subject and owner only, not its admins' flag (left False by the code): no requirement says whether admins see new recovery codes, and no survivor asked.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed), all 36 killed there too; the scratch copy is deleted.

## Batch 8

Files: `web/server/tests/test_twostep.py` (after batch 7's tests: three tests through the profile and users routes, `test_turning_it_off_while_it_is_off_is_refused_with_the_words_shown`, `test_turning_it_off_keeps_nothing_of_it_and_tells_the_admins_and_the_user`, `test_an_admins_reset_is_logged_as_the_admins_doing_and_tells_the_user_how_to_turn_it_on`; imports of `User` and `store.repos.secrets`). Nothing stubbed: the real mailer writes to the test server's mail folder. One record planted: a pending seed put with `secret_repo.put` beside the confirmed one before turning off (see the remove: line below).

Counts (37): killed 37, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `turn_off` (4, 12-14: two-step-off's words, at no field, 409; 17: no step kept; 30-32, 37-39: no pending seed kept; 61, 64, 65: the kind `user.two-step-off` when the user turns it off; 48-52, 56-59, 66-68: the activity's actor (the user, or the admin for a reset), subject, owner and admins' flag; 86-92: the email's words for each) and of `_tell` (6: sent to the user's address; 19-21: "If you didn't do this, tell an admin.").

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.twostep.x_turn_off__mutmut_30`, `_31`, `_32`, `_37`, `_38`, `_39`: remove: `secret_repo.remove(..., PENDING_SEED)` in `turn_off` never finds a row through the routes: `begin` refuses while two-step is on and `confirm` removes the pending seed as it turns it on, so none waits when `turn_off` runs; killed by a direct test of the rule (turning it off leaves no seed of either kind) with a pending seed planted.
- `moolakata.auth.twostep.x_turn_off__mutmut_17`: remove: `user.totpLastStep = None` changes no output: the step is read only while two-step is on, and `confirm` sets it before it is on again; killed by asserting the record keeps no step of the old seed.

Proof: EpiphanySoft/MoolaKata:46873563853, success: killed 37, survived 0. One job over all 37 changes, about 50 minutes.

Doubts:

- The self-turn-off entry is pinned with the admins' flag True, as the code has it (S10.1's activity list names two-step turned on or off); no requirement says otherwise.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed), all 37 killed there too; the scratch copy is deleted.

## Batch 9

Files: `web/server/tests/test_twostep.py` (after batch 8's tests: `test_a_new_sign_in_takes_the_place_of_its_users_waiting_one_and_no_other` and `test_a_sign_in_token_found_at_its_end_is_dropped` (calling `start_sign_in` and `pending_user` directly in unscoped sessions, as the sign-in routes run), `test_a_sign_in_waiting_for_its_code_ends_at_its_very_end_with_the_words_shown` (through the routes), `test_a_good_code_says_which_kind_it_was` (calling `check_code` directly); imports of `Problem` and `OneTimeToken`) and `web/server/tests/test_users.py` (`test_one_of_two_admins_may_be_switched_off_and_the_last_is_refused_with_the_words_shown` after `test_the_last_admin_stays`, through the save route; at its end a section "who is an admin, and a live invitation, called directly": `test_admins_are_the_live_active_local_members_of_the_admins_group` (unscoped, as the sign-up confirmation reads the admins to tell), a `frozen` clock fixture, and `test_an_invitation_is_live_for_its_own_user_until_its_very_end`). Nothing stubbed. Records planted: a reset token beside the two-step ones; a group membership, a removed admin membership, an inactive, a deleted and a linked admin (a Link as test_copies.py makes one, the user with a remoteId and no password, as `ck_User_remote` needs); invitation and reset tokens.

Counts (39): killed 35, standing 1, queued 3, bug 0, still left 0.

Killed by the proof: every survivor of `start_sign_in` (2-5, 7-10: the user's waiting two-step token goes, another user's and the user's reset link stay), `pending_user` but mutmut_8 (15: refused at its very end; 22, 29-31: two-step-expired's words; 18: the token found at its end is dropped), `check_code` (25, 26, 33, 34: "code" for the app's code, "recovery-code" for a recovery code), `_last_admin_guard` (7: one of two admins may be switched off; 8, 16, 17: the refusal at `active`; 10, 20-22: its words), `admin_ids` (10-14: not a member of another group, a removed membership, an inactive, deleted or linked user) and `invited` (5: not another user's invitation; 6: not a link of another kind; 7, 14: not one at its very end).

Standing:

- `moolakata.auth.users.x_group_ids__mutmut_8`: standing: filter: `Group.deleted == false()`; every caller (`user_row`, `_admin_change`, `_user_current`, `set_user_groups`) runs in the admin's scoped session, whose Group view hides deleted groups (`_group` in access_views.py, joined tables scoped too).

Queued:

- `moolakata.auth.twostep.x_pending_user__mutmut_8`: equivalent: `token or "XXXX"`; no token's hash is the digest of "" or "XXXX" (hashes come from `new_token`), so a blank token finds nothing either way. `TwoStepCode.token` is a required str, so the `or ""` could also be removed.
- `moolakata.auth.users.x_group_ids__mutmut_10`: equivalent: `.join(Group, None)`; SQLAlchemy infers the same `ON "Group".id = "UserGroups"."groupId"` from the one foreign key (compiled and compared).
- `moolakata.auth.users.x_group_ids__mutmut_12`: equivalent: `.join(Group)`, the same inferred condition.

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.twostep.x_pending_user__mutmut_18`: remove: the `s.delete(row)` of a token found expired never lands through the route: the refusal raised after it rolls the unit of work back (`db.tx`), and runtime.py's hourly prune removes expired tokens; killed by a direct test catching the refusal inside the unit of work.
- `moolakata.auth.twostep.x_check_code__mutmut_33`, `_34`: shape: the sign-in route reads only `how == "code"`, so any other text acts as "recovery-code"; killed by a direct test of the docstring's two values. A two-valued result (an enum) would make the text impossible to get wrong.

Proof: EpiphanySoft/MoolaKata:46885089797, success: killed 35, survived 4 (the standing one and the three queued above). Two jobs, about 50 and 55 minutes.

Doubts:

- `admin_ids` doesn't require the Admins group be active, as `is_admin` and the AccessAdmin view do (`g.active`); the built-in group can't be switched off (`group-built-in`), so it can't differ today. Not pinned, no survivor asked.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 35 killed, the 4 above survived, as the proof showed; the scratch copy is deleted.

## Batch 10

Files: `web/server/tests/test_users.py` (a new section at its end, "the first admin and the fields' own refusals, called directly": `test_the_first_admin_is_made_once_an_admin_and_logged_as_their_own_doing` and `test_the_first_admins_refusals_come_at_once_each_at_its_field_with_the_words_shown` (calling `make_first_admin` in an unscoped write on the `store` fixture, which has no users yet, as the welcome's route runs), `test_the_once_published_password_is_refused_only_at_the_welcome`, `test_a_name_is_one_line_of_at_most_80_characters_refused_at_its_field`, `test_a_username_a_user_holds_is_taken_at_its_field_with_the_words_shown`; imports of `passwords`, `FieldError`, `Problem` and `ONE_LINE`). Nothing stubbed. Main merged first (note 8: 11048930).

Counts (38): killed 0, standing 0, queued 3, bug 0, still left 35 (all proof pending, below).

Still left, proof pending (EpiphanySoft/MoolaKata:46897651580, auth.n-2, still running at 10:30 AM after about 2 hours). Every one was killed by the new tests on a scratch copy of the module (note 1; the unchanged copy passed), so each is expected killed:

- `moolakata.auth.users.x_make_first_admin__mutmut_11`, `_26`, `_30`, `_36`, `_44`, `_48`, `_69`, `_86`, `_123`, `_129`, `_131`, `_134`: the two first-admin tests (admin-exists' words; a blank name refused, not read as "XXXX"; 81 characters refused; name-invalid at `displayName` with its words, and the problem's detail the first refusal's; the password changed now; the activity's subject, owner and admins' flag).
- `moolakata.auth.users.x__setup_problems__mutmut_6`, `_12`, `_16`, `_18`, `_23`: the refusals test (sex-invalid at `sex` with "Female or male."; the password's refusal at `password`).
- `moolakata.auth.users.x_new_password__mutmut_1`: the once-published password test (`setup` is False unless the welcome says so).
- `moolakata.auth.users.x__email_problems__mutmut_20`: the refusals test ("Enter an email address.").
- `moolakata.auth.users.x__username_problems__mutmut_8`, `_9`, `_15`, `_16`, `_17`, `_18`, `_19`: the username test (username-taken's code and words).
- `moolakata.auth.users.x__name_problems__mutmut_9`, `_13`, `_19`, `_20`, `_21`, `_24`, `_25`, `_29`, `_30`: the name test (80 characters kept; name-invalid's code and words for too long and for a control character).

Queued:

- `moolakata.auth.users.x_new_password__mutmut_2`: equivalent: `db.read(unscoped=None)`; its one read, `settings.get`, marks its own statement unscoped, so a session with no scope reads the same (the session's own reason could be removed).
- `moolakata.auth.users.x_new_password__mutmut_3`: equivalent: unread text (the `unscoped=` reason).
- `moolakata.auth.users.x_new_password__mutmut_4`: equivalent: unread text, the same.

Batch 1, re-proved (in the same run, its job auth.n-1, success): `passwords.x_use_fast_hashing_for_tests__mutmut_6`, `_7`, `_10`, `_11` and `passwords.x_problem__mutmut_11`, `_13` killed; `_9` survived (queued in batch 1 as an equivalent). Batch 1's 7 still-left lines are settled: 6 killed, `_9` the queued equivalent; its counts are the coordinator's to restate (its entry lists `_9` both as queued and among the 7).

Proof: EpiphanySoft/MoolaKata:46897651580, not finished: auth.n-1 (7 changes) success, 6 killed, 1 survived (above); auth.n-2 (batch 10's 38 changes) still running at 10:30 AM, left for the next batch's dispatch to cancel, as the coordinator asked.

Doubts:

- `new_password` mutmut_1 is killed by pinning that the once-published password ("moolakata-setup") is a password like any other outside the welcome (S13.7.3's rule alone). S10.1.2 says no password is published; whether a user should be refused it everywhere is the owner's call, and the test changes with it.
- auth.n-2's slowness is users.py's test map: `_name_problems`, `_email_problems` and `make_first_admin` are reached by nearly every test that builds the `server` fixture or makes a user, so text changes no catcher fails first run much of the suite.

## Batch 11

Files: `web/server/tests/test_users.py` (a new section at its end, "a mailed link's token, called directly": `_plant` (a link's token kept as its hash, as batch 9's invitation test plants one) and two tests in unscoped sessions, as the routes run (`OneTimeToken` is server-seen, schema.md §7, so no access view filters it): `test_a_new_link_ends_its_users_earlier_one_of_its_purpose_and_no_other` (calling `_issue`, with batch 9's `frozen` clock) and `test_a_link_is_good_for_its_own_purpose_until_its_very_end_refused_with_the_words_shown` (calling `_take` and `peek_invitation`, parametrized)). Nothing stubbed.

Counts (17): killed 0, standing 0, queued 2, bug 0, still left 15 (all proof pending, below).

Still left, proof pending (EpiphanySoft/MoolaKata:46926822506, its one job auth.n-1, started 10:58 AM, still running past 75 minutes at 12:14 PM). Every one was killed by the new tests on a scratch copy of the module (note 1; the unchanged copy passed, the two queued below survived there), so each is expected killed: every survivor of `_issue` (2, 3, 4, 7: a new link ends its user's earlier one of its purpose, not another user's nor the user's link of another purpose), `_take` but mutmut_8 (13: refused at its very end) and `peek_invitation` but mutmut_8 (9: a live link of another purpose refused; 15: refused at its very end; 17, 18, 22-27: link-not-valid's status, code and words).

Queued:

- `moolakata.auth.users.x__take__mutmut_8`: equivalent: `token or "XXXX"`; no token's hash is the digest of "" or "XXXX" (hashes come from `new_token`), so a blank token finds nothing either way. `Token.token` (ui/session.py) is a required str, so the `or ""` could also be removed.
- `moolakata.auth.users.x_peek_invitation__mutmut_8`: equivalent: `token or "XXXX"`, the same reason.

Batch 10, proved: its 35 pending changes (`batch-10.names` without `new_password` mutmut_2, _3, _4) ride in the same run and job (52 changes in all), so they are still proof pending; batch 10's run 46897651580 ended cancelled (auth.n-2 never finished).

Proof: EpiphanySoft/MoolaKata:46926822506, not finished: one job, auth.n-1 (52 changes: batch 11's 17 and batch 10's 35), in progress past 75 minutes at 12:14 PM; left running for the coordinator (the helper, waiting on it, is stopped: `prove.py ... --run 46926822506` reads it when it ends). The names file is `/tmp/claude-1000/-home-dev-kata-MoolaKata/0b56cdc9-27c1-47be-b3ed-eb9c4ac1977f/scratchpad/lane4-batch-11-proof.names`.

Doubts:

- The helper's first wait gave up ("the run didn't appear" after 5 minutes: the dispatch queued behind other lanes' runs); the run it had started was found by `gh run list` and waited on with `--run`. Nothing was dispatched twice.
- auth.n-1 is slow for the reason batch 10 gave: users.py's test map (most tests make users), so each change runs much of the suite unless a catcher fails first. All 52 go into one job, so nothing is read until it ends.
- `_issue`'s rule (one live link per user and purpose) has no requirement id of its own beyond S10.1.3's invitations; the test cites S10.1.3.

## Batch 12

Files: `web/server/tests/test_users.py` (`dev_services`, moved here from test_auth_edges.py's `_dev` beside `set_public_url`, and a new section at its end, "an invitation, called directly": `test_an_invitation_makes_a_user_the_admin_added_and_mails_a_link_for_seven_days` (calling `invite` with dev-mode services, no public URL, the household named, batch 9's `frozen` clock), `test_an_invitations_refusals_come_at_once_each_at_its_field_with_the_words_shown` (calling `invite`), `test_an_invitation_resent_to_a_user_who_has_joined_is_refused_with_the_words_shown` (calling `resend_invitation`); an import of `dataclasses`) and `web/server/tests/test_auth_edges.py` (its `_dev` removed, `dev_services` imported from test_users.py in its place; the `dataclasses` import dropped). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (39): killed 38, standing 0, queued 1, bug 0, still left 0.

Killed by the proof: every survivor of `invite` (4: a blank username refused, not read as "xxxx"; 21, 22, 28-32: sex-invalid's code and words; 42, 43, 50-54: group-unknown's code and words; 75, 79: the user's person added by the inviting admin; 105-109, 113-116, 119-121: the activity's actor, subject, owner and admins' flag), `_send_invitation` but mutmut_49 (19: the link built from the config, on localhost in dev mode; 28: the household's name in the email; 50, 51: its body; 47: its link good for 7 days, the email's `X-MoolaKata-Expires`) and `resend_invitation` (2, 3, 9, 10: already-joined's code and words).

Queued:

- `moolakata.auth.users.x__send_invitation__mutmut_49`: remove: `u.email or "XXXX"`; every user reaching it has an address (`invite` and the admin's correction refuse a blank, R3.11; the resend route answers 404 for a linked user, who may have none), so the `or ""` never applies.

Proof: MojoKata/MoolaKata:46939038180, success: killed 38, survived 1 (the one queued above). About 74 minutes (12:21 to 1:35 PM).

Doubts:

- `dev_services` moved so test_users.py and test_auth_edges.py share it (test_auth_edges.py already imports from test_users.py); both files run whole and pass.
- mutmut_75/79 pin the invited user's person as added by the inviting admin (`Person.ownerId` = `by.id`), as batch 5 pinned for an approved request; the same doubt as there about schema.md §7's `mine`.
- The refusals test also pins username-invalid's words (no survivor asked) to state the whole list in order.
- The helper again didn't see its own dispatch (`gh run list --branch` stayed empty for 15 minutes though the run was listed without the filter); it was stopped and the run waited on with `--run`. Nothing was dispatched twice.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 38 killed, mutmut_49 survived, as the proof showed; the scratch copy is deleted.

## Batch 13

Files: `web/server/tests/devmode.py` (new: a shared test helper module holding `dev_services`, moved from test_users.py, where batch 12 put it), `web/server/tests/test_users.py` (`dev_services` and the `dataclasses` import removed, `dev_services` imported from devmode.py; a new section at its end, "joining, and a reset, called directly": `_invited` (a user made by `make_user`, their password taken away, as an invited user who hasn't joined), `test_a_resent_invitation_is_the_admins_doing_about_the_user_theirs_and_the_admins` (calling `resend_invitation`), `test_joining_keeps_the_password_chosen_now_ends_the_link_and_is_the_users_own_doing` and `test_joining_with_a_password_the_rule_refuses_is_refused_at_its_field` (calling `accept_invitation`, the password chosen through `new_password`), `test_a_link_of_a_user_removed_or_switched_off_opens_nothing` (calling `accept_invitation` and `reset_password`, parametrized), `test_a_reset_link_is_mailed_only_to_an_active_user_who_has_joined` (calling `request_reset` with dev-mode services and no public URL); all in unscoped sessions, as the routes run, tokens planted with batch 11's `_plant`, batch 9's `frozen` clock) and `web/server/tests/test_auth_edges.py` (`dev_services` imported from devmode.py in place of test_users.py). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (34): killed 34, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `_resent` (3-7, 11-14, 17-19: the resend's activity is the admin's doing, about the user, theirs and the admins'), `accept_invitation` (16: a removed user's link refused; 31, 34, 35: a refused password at `password`; 38: the password changed now; 41-45, 49-52, 55-57: the joining's activity is the user's own doing, about them, theirs and the admins'), `request_reset` (6: none mailed to a user who hasn't joined; 7: none to one switched off; 27: the link built from the config, on localhost in dev mode; 40: mailed to the user's address) and `reset_password` (16: a removed user's link refused).

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.users.x_accept_invitation__mutmut_16`, `x_reset_password__mutmut_16`: shape: `user is None or user.deleted`: a token's user is always there (`OneTimeToken.userId` is a foreign key and users are never removed from the table), and the only users marked deleted are a linked server's (links/manage.py, S10.3.3), who are never mailed a link (`invite` makes local users; the resend route answers 404 for a linked one); so only `not user.active` can refuse today. Killed by a direct test planting a local user marked deleted.

Batches 10 and 11, proved: the coordinator read EpiphanySoft/MoolaKata:46926822506: their 50 pending changes all killed, and `_take_8`/`peek_invitation_8` survived (already queued). Batch 10's 35 and batch 11's 15 still-left lines are settled as killed; their counts are the coordinator's to restate.

Proof: MojoKata/MoolaKata:46955876457, success: killed 34 (its one mutate job, auth.n-1, about 52 minutes: 2:08 to 3:00 PM; the run 1:46 to 3:00 PM).

Doubts:

- test_auth_edges.py still imports `kinds`, `mails` and `set_public_url` from test_users.py, as it did at main 62ab54cb before the relay; the same rule would move them to a shared helper module too (a mail one beside devmode.py). Left as they were, since only `dev_services` was asked; a few lines to move if wanted.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 34 killed there, each by the test meant for it (checked by its failing test's name); the scratch copy is deleted.

## Batch 14

Files: `web/server/tests/told.py` (new: a shared test helper module holding `mails`, `last_link` and `kinds`, moved from test_users.py), `web/server/tests/devmode.py` (`set_public_url`, moved from test_users.py, beside `dev_services`), `web/server/tests/test_users.py` (those four removed and imported from told.py and devmode.py, its `email` import dropped; a new section at its end, "a password changed, called directly": `test_a_password_change_is_refused_at_the_current_password_unless_it_was_found_right_and_is` and `test_a_changed_password_is_the_users_own_doing_and_mailed_with_the_tokens_it_stopped` (parametrized over 0, 1 and 2 access tokens), calling `change_password` in a session scoped to the user, as the profile route runs, with batch 9's `frozen` clock and tokens made by `tokens.make`), and the other files that imported from test_users.py, now importing from told.py and devmode.py: `test_auth_edges.py`, `test_mail.py`, `test_twostep.py`, `test_tokens.py` (its `PW` now its own constant, make_user's password, as test_mail.py has it). No test file imports test_users.py any more. Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (36): killed 36, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `change_password` (2: a current password found right with no new one chosen is refused, not an AttributeError; 8, 17-19: password-wrong's words at `currentPassword`; 36, 37: the kind `user.password-changed`) and of `_set_password` (2: changed now; 14-18, 22-28: the activity's actor, subject, owner and admins' flag; 33: mailed to the user's address; 39, 40: its subject; 45-61: its body whole, for no token, one and two: "and its access token revoked", "and its 2 access tokens revoked", nothing for none).

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.users.x_change_password__mutmut_2`: shape: `new is None` in the guard: the profile route passes `new` None only when `checked` is None, so `checked is None` alone refuses it today; killed by a direct test of the case (found right, nothing chosen). `new` could be made required, or the route's two values one.

Proof: MojoKata/MoolaKata:46970969924, success: killed 36, survived 0. Its one mutate job, auth.n-1, about 53 minutes (3:38 to 4:31 PM); the run 3:08 to 4:31 PM.

Doubts:

- The helper move went past the three names asked (`kinds`, `mails`, `set_public_url` for test_auth_edges.py): test_mail.py, test_twostep.py and test_tokens.py imported the same helpers (and `last_link`, `PW`) from test_users.py, so they moved with them. Other test files still import from other test files (test_accounts.py, test_options.py and more, outside this lane's areas); left as they are.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 36 killed there; the scratch copy is deleted.

## Batch 15

Files: `web/server/tests/test_users.py` (a new section at its end, "an email change, called directly": `test_an_email_change_mails_the_new_address_a_link_to_confirm_it_for_a_day`, calling `request_email_change` with dev-mode services and no public URL in a session scoped to the user, as the profile route runs, with batch 9's `frozen` clock). Nothing stubbed: the real mailer writes to the test server's mail folder.

Counts (9): killed 8, standing 0, queued 1, bug 0, still left 0.

Killed by the proof: every survivor of `request_email_change` but mutmut_46 (26: the link built from the config, on localhost in dev mode; 33, 34: its path `/ui/confirm-email`; 47-49: the email's subject; 50, 51: its body's last line, "your old address stays in use.").

Queued:

- `moolakata.auth.users.x_request_email_change__mutmut_46`: equivalent: drops `keep=timedelta(hours=EMAIL_CHANGE_HOURS)`; the default `mail.LINK_LIFE` is a day, the same 24 hours, so the email's expiry is the same (the test asserts it, so a change to either constant is caught). As batch 3's `signup.request` mutmut_152.

Proof: MojoKata/MoolaKata:46986716553, success: killed 8, survived 1 (the one queued above). Its one mutate job, auth.n-1, about 63 minutes (5:23 to 6:27 PM); the run 4:36 to 6:27 PM, its first 47 minutes queued for runners.

Doubts:

- mutmut_46: the same doubt as batch 3's mutmut_152: equivalent only while `EMAIL_CHANGE_HOURS` is 24 and `LINK_LIFE` a day.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 8 killed by the new test alone, mutmut_46 survived; the scratch copy is deleted.
- The helper's background task was reported finished several times while it still ran (its log held only the run's id); a second helper started on `--run` was stopped by its PID, and the first was waited on to its real end. Nothing was dispatched twice.

## Batch 16

Files: `web/server/tests/test_users.py` (at the end of its section "an email change, called directly": `_email_link` (an email-change link made by `_issue`, as `request_email_change` makes one) and three tests in unscoped sessions, as the route runs, with batch 9's `frozen` clock: `test_a_confirmed_email_change_takes_effect_tells_the_old_address_and_is_the_users_own_doing` (the address set, the notice to the old address with its subject and every word, the activity row's every field and its detail), `test_an_email_change_confirming_the_address_held_tells_no_one` (S10.1.9: the old address is told once a change took effect; nothing changed, nothing mailed) and `test_an_email_change_link_of_a_user_removed_or_switched_off_changes_nothing` (a removed user still marked active, and one switched off: refused with the words shown, address kept, nothing mailed or logged)). Nothing stubbed: `server.services`' mailer writes to the test server's mail folder.

Counts (33): killed 33, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `confirm_email_change` (16: a removed user still active refused; 39, 46-49, 54: the notice goes to the old address, only when it changed; 60-65: its subject and body; 68-90: the activity row's kind, actor, subject, owner, admins' flag and detail).

Proof: MojoKata/MoolaKata:47004341725, success: killed 33, survived 0. Its one mutate job, auth.n-1, about 52 minutes (7:02 to 7:54 PM); the run 6:34 to 7:54 PM.

Doubts:

- The same-address case (a link to the address the user holds) is reachable: `_email_problems` lets a user ask for their own address, so the link is mailed and, when opened, logs `user.email-changed` though nothing changed. The test pins only that nothing is mailed; whether such a request should be refused at Profile, or not logged, is the owner's call.
- `svc: Services | None = None`: the one caller (the confirm route) always passes services, so the `svc is not None` half of the guard is reached only one way; the default could be removed (not a survivor here: mutmut_48 was killed by the notice test).
- A user with no address (`old` None) isn't reached through S10.1.1 (every user has an email), so no test states it.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 33 killed by the new tests alone; the scratch copy is deleted.

## Batch 17

Files: `web/server/tests/test_users.py` (a new section at its end, "switching a user off and on, called directly": `test_switching_a_user_off_ends_their_sessions_alone_and_is_the_admins_doing_about_them` (two sessions of the user and one of another made with `sessions.create`: the user's ended and their hashes returned, the other's kept, `active` off, the activity row's every field, nothing mailed) and `test_switching_a_user_on_ends_nothing_mails_them_and_is_the_admins_doing_about_them` (returns `[]`, `active` on and the reactivation request cleared, the activity row's every field, the email's address, subject and every word)), in unscoped sessions as the route runs. Nothing stubbed: `server.services`' mailer writes to the test server's mail folder.

Counts (30): killed 30, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `set_active` (1: nothing ended returns `[]`; 9, 11: the user's own sessions end and are returned; 16-32: the `user.deactivated` row's kind, actor, subject, owner and admins' flag; 38-54: the `user.reactivated` row's; 70: the email's "You can sign in as before.").

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.users.x_set_active__mutmut_1`: shape: the one caller (the user save route) reads the result only for its truth (`if ended:`), so `None` and `[]` act alike there; killed by a direct test of the docstring's rule (returns the ended ones: none when switched on). A result typed and read as the list it is, or a bool, would make the two impossible to confuse.

Proof: MojoKata/MoolaKata:47016112839, success: killed 30, survived 0. Its one mutate job, auth.n-1, about 48 minutes (8:34 to 9:22 PM); the run 7:59 to 9:22 PM, about 30 minutes of it in the plan job.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 30 killed by the two new tests alone; the scratch copy is deleted.
- `test_auth_edges.py::test_reactivation_tells_the_user_by_email` covers reactivation through the route with a partial body check; the new test pins the whole email, so the older one's checks overlap (left as is).

## Batch 18

Files: `web/server/tests/test_users.py` (a new section at its end, "a reactivation asked, a rename and an admin's edit, called directly": `_switched_off` (a user made by `make_user`, switched off, their password taken away when not joined) and four tests in unscoped sessions, as the routes run: `test_a_reactivation_is_asked_once_a_week_and_is_the_users_own_doing` (calling `ask_reactivation` with batch 9's `frozen` clock: never asked, asked a week less a second ago, asked a week ago to the second; the request's time and the activity row's every field), `test_a_reactivation_asked_without_the_password_found_right_is_refused_and_kept_nowhere` (parametrized: an unknown login, a hash the password has changed from since, a user who hasn't joined with none found right), `test_a_rename_to_someone_here_is_refused_with_their_name_unless_birth_years_tell_them_apart` (calling `rename`; people made by `people.make`, the user born through `make_user(born=)`) and `test_an_admins_edit_returns_and_logs_the_fields_it_changed_as_the_admins_doing` (calling `update_user` on batch 13's `_invited` user with `server.services`: the name and address corrected, then the same again)). Nothing stubbed.

Counts (38): killed 0, standing 0, queued 1, bug 0, still left 37 (all proof pending, below).

Still left, proof pending (MojoKata/MoolaKata:47027901687, its one mutate job auth.n-1 (38 changes), started 10:17 PM, still running at 11:10 PM). Every one was killed by the new tests on a scratch copy of the module (note 1; the unchanged copy passed, mutmut_22 survived there), each by the test meant for it, so each is expected killed: every survivor of `ask_reactivation` (6: a hash the password changed from since refused; 7: a user who hasn't joined, none found right, refused; 15: asked a week ago to the second may ask again; 21-25, 29-32, 35-37: the activity row's actor, subject, owner and admins' flag), `rename` (9: a namesake told apart by a different birth year isn't a clash; 18: person-exists' words, "Max Ray is already here.", at `displayName`, 409) and `update_user` but mutmut_22 (13-16: "displayName" among the fields returned and logged; 59-64, 68-72, 75-79: the `user.updated` row's actor, subject, owner, admins' flag and detail).

Queued:

- `moolakata.auth.users.x_update_user__mutmut_22`: remove: `user.email or "XXXX"`; every user reaching it has an address (the save route answers 404 for a linked user, `_user` in ui/users.py, and local users are made with one, refused blank, R3.11), so the `or ""` never applies. As batch 12's `_send_invitation` mutmut_49.

Proof: MojoKata/MoolaKata:47027901687, not finished: the run started 9:28 PM, its plan job 10:15 PM (about 47 minutes queued for runners), its one mutate job, auth.n-1 (38 changes), 10:17 PM, still in progress at 11:10 PM; left running, not cancelled (the helper waiting on it is stopped: `prove.py MojoKata/MoolaKata h1-29-lane-4 docs/relay/batch-18.names --run 47027901687` reads it when it ends). Also pushed to EpiphanySoft/MoolaKata h1-29-lane-4.

Doubts:

- `ask_reactivation` mutmut_7 (`user is None and checked is None or ...`) is killed two ways: an unknown login with a hash raises AttributeError, and a user who hasn't joined (no hash, none found right) is let through and recorded. The second is the rule; both cases are in the parametrized test.
- The once-a-week test plants `reactivationAskedAt` and keeps the clock fixed rather than moving it, so the three cases run in one test; the request's time is asserted unchanged (a week less a second) or set now (never asked, a week to the second).
- The rename test calls `rename` directly; `test_sign_in_edges.py` already covers the refusal's code through both routes, so this adds only the words and the birth-year rule.
- This session's background-task notices came at once with no output (the commands still running), so waits were done in the foreground in spans under three minutes, on the helper's PID; no process-list loop.

## Batch 19

Files: `web/server/tests/test_users.py` (a new section at its end, "a group made, called directly": `_activity_ids` and `_new_activity` (the activity rows written since, every field) and four tests in unscoped sessions, as the group save route runs: `test_a_new_group_takes_its_trimmed_name_its_members_once_and_is_logged_once_as_the_admins` (calling `create_group` with no id: its `Group` prefix, the name trimmed, a member named twice held once, the one activity row's every field, no `group.members` row), `test_a_group_named_blank_is_refused_at_its_name_and_made_nowhere` (`""`: refused at `name`, nothing logged), `test_a_group_name_another_group_holds_in_any_case_is_refused_at_its_name_saying_so` (the refusal's status, code, words and field) and `test_a_deleted_groups_name_is_free_for_a_new_group`). Nothing stubbed.

Counts (33): killed 31, standing 0, queued 2, bug 0, still left 0.

Killed by the proof: every survivor of `create_group` but mutmut_29 and 32 (3: a blank name refused, not read as some name; 23-26: an id made with the `Group` prefix; 37, 38: the members not logged a second time; 41-45, 49-59: the `group.created` row's kind, actor, subject, admins' flag and member count) and of `_group_name_taken` (6: a deleted group's name is free; 16-28: the refusal's field and words).

Also queued, not counted (killed above, by note 3):

- `moolakata.auth.users.x_create_group__mutmut_23` to 26: remove: `group_id or ids.new_id("Group")`; the one caller (the group save route, `_group_create` in ui/users.py) always passes the draft's record id, so the default id is made only by a direct call; killed by a direct test of the id's kind (schema.md §2).
- `moolakata.auth.users.x__group_name_taken__mutmut_6`: remove: `Group.deleted == false()`; no group is ever deleted (the save's delete is refused, "A group stays; make it inactive.", `_group_delete` in ui/users.py), so the filter is reached only by a direct test marking one deleted; killed by that test of the soft-delete rule (schema.md §4.1).

Queued:

- `moolakata.auth.users.x_create_group__mutmut_29`: equivalent: `set_members(s, None, ...)`; `by` is read only to mark removed members deleted, and a group just made has none to remove.
- `moolakata.auth.users.x_create_group__mutmut_32`: equivalent: `record=None` in place of `record=False`; `set_members` reads it only for its truth, and both are false.

Proof: MojoKata/MoolaKata:47043835224, success: killed 31, survived 2 (the two queued above). Its one mutate job, auth.n-1 (33 changes), about 53 minutes (11:56 PM to 12:49 AM); the run 11:36 PM to 12:49 AM, its first 19 minutes queued for runners. First started as EpiphanySoft/MoolaKata:47041363473 (11:16 PM), queued behind the rest round there; cancelled at the coordinator's word (11:36 PM, before any mutate job ran) and the branch pushed to MojoKata/MoolaKata h1-29-lane-4 to prove there. Also pushed to EpiphanySoft/MoolaKata h1-29-lane-4.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 31 killed by the new tests alone, mutmut_29 and 32 survived; the scratch copy is deleted.
- The blank-name test pins `""`: the route's `GroupRecord.name` is a plain `str`, so `""` reaches `create_group` (a name of spaces is already pinned through the route by `test_a_groups_name_is_checked_at_its_field_and_its_own_in_another_case_is_free`).
- Case-blind group names are pinned as the code has them (and as `test_groups` already pins through the route); S10.1.8 doesn't say it in words.

## Batch 18 follow-up

The coordinator read batch 18's proof (MojoKata/MoolaKata:47027901687) once it ended: killed 37, survived 1 (`moolakata.auth.users.x_update_user__mutmut_22`, the one queued). Its 37 still left, proof pending, are killed: batch 18's counts are killed 37, standing 0, queued 1, bug 0, still left 0.

## Batch 20

Files: `web/server/tests/test_users.py` (a new section at its end, "a group edited, called directly": `test_a_group_edit_logs_the_fields_it_changed_once_as_the_admins_doing`, parametrized over a rename alone, switching off alone, both (a name with spaces about it, trimmed), the same name with spaces and the flag it has, and nothing given; calling `update_group` in unscoped sessions, as the group save route runs, on a group made by `create_group`: the name and flag after, and the new activity rows by batch 19's `_new_activity`, every field: one `group.updated` row naming the fields changed in order, none when nothing changed). Nothing stubbed.

Counts (22): killed 22, standing 0, queued 0, bug 0, still left 0.

Killed by the proof: every survivor of `update_group` (20-22: "name" among the fields logged; 27-29: "active"; 44, 45: the kind `group.updated`; 32: the admin as actor; 33, 40, 46, 47: about a group; 34, 41: about this group; 35, 42, 48: for the admins; 36, 43, 49, 50: the detail `{"fields": [...]}`).

Proof: MojoKata/MoolaKata:47053433340, success: killed 22, survived 0. Its one mutate job, auth.n-1 (22 changes), about 51 minutes (1:14 to 2:05 AM); the run 12:52 to 2:06 AM, about 22 minutes of it in the plan jobs. Also pushed to EpiphanySoft/MoolaKata h1-29-lane-4.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 22 killed by the new test alone; the scratch copy is deleted.
- `member_ids` isn't in this batch (`set_members` logs members itself); the test passes None so only the name and flag are edited.


## Batch 21

Files: `web/server/tests/test_users.py` (a new section at its end, "a group's members set, called directly": `_group`, `_set_members` (through `update_group`, which records by default, as the group save route runs it) and `_members`, and six tests in unscoped sessions: `test_a_groups_members_changed_are_logged_once_as_the_admins_doing_counting_each_way` (parametrized: two added, one removed, two added and one removed, the same members in another order; the members after, each removed membership marked deleted by the admin, and the one `group.members` row's every field, none when nothing changed), `test_a_group_member_is_a_live_local_user_or_refused_at_its_field` (parametrized: a removed user, a linked server's user, an unknown id: the refusal's status, code and field error, members and log unchanged), `test_the_admins_group_keeps_an_active_admin_refused_with_the_words_shown` (the last admin removed alone, or swapped for a user switched off: 409, code, words and field), `test_the_last_admin_may_be_swapped_for_an_active_user_at_once`, `test_the_only_admin_may_leave_another_group` and `test_a_users_groups_set_from_their_side_keep_each_groups_other_members` (calling `set_user_groups`)). Nothing stubbed.

Counts (40): killed 0, standing 0, queued 2, bug 0, still left 38 (all proof pending, below).

Still left, proof pending (MojoKata/MoolaKata:47064583444, its one mutate job auth.n-1 (40 changes), started 2:30 AM, still running at 3:50 AM). Every one was killed by the new tests on a scratch copy of the module (note 1; the unchanged copy passed), so each is expected killed: every survivor of `set_members` but mutmut_80 and 82 (1: the members' change logged by default; 10, 11: a removed or linked user refused; 43: the last-admin check only for the Admins group; 50: an active user added in the same change keeps an admin; 54-56, 62-69: the refusal's field, code and words; 79: a removed membership the admin's doing; 83, 84: logged only when something changed, either way; 87-91, 95-107: the `group.members` row's kind, actor, subject, admins' flag and detail) and `set_user_groups` mutmut_33 (each group's other members kept).

Queued:

- `moolakata.auth.users.x_set_members__mutmut_80`: equivalent: `mark_deleted(by.id, None)`; `mark_deleted` takes `at or _now()`, the same `clock.now()` `users.now()` reads, so the time is the same.
- `moolakata.auth.users.x_set_members__mutmut_82`: equivalent: `mark_deleted(by.id, )`; as mutmut_80, the default time is the same clock's now. Both would also fall to a `remove:` of the `now()` argument, the owner's call.

Proof: MojoKata/MoolaKata:47064583444, not finished: the run started 2:13 AM, its plan job done and its one mutate job, auth.n-1 (40 changes), started 2:30 AM, still in progress at 3:50 AM; left running, not cancelled, at the coordinator's word (the helper waiting on it is stopped: `prove.py MojoKata/MoolaKata h1-29-lane-4 docs/relay/batch-21.names --run 47064583444` reads it when it ends). Also pushed to EpiphanySoft/MoolaKata h1-29-lane-4.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 38 killed by the new tests alone, mutmut_80 and 82 survived; the scratch copy is deleted.
- The linked user is made as `test_admins_are_the_live_active_local_members_of_the_admins_group` makes one (a `Link` row and the user's `linkId`), repeated inline rather than shared.

## Lane 4's batches

At the coordinator's word (Dec 3, 3:36 AM), this lane does batches 21 to 25 only; batches 26 to 30 moved to lane 11 (branch `h1-29-lane-11`).

## Batch 22

Files: `web/server/tests/test_auth_edges.py` (a new section at its end, "Profile as its user reads it (S12.2.16), whom they are married to (S10.10.4)": `test_a_profile_shows_its_users_own_email_change_while_its_link_is_live` (parametrized: the user's own live link, one at its very end, another user's, and a reset link issued before or after it; links made with the file's `_token`, batch 1's `frozen` clock), `test_a_profile_shows_its_users_zone_birth_year_and_when_two_step_went_on` (a zone other than the host's, `twoStepAt` set after sign-in), `test_a_profile_names_its_partner_and_its_spouse_only_when_a_user_confirmed` (parametrized: John married and confirmed, John married by an admin's record that neither confirmed, Max a household person, nobody; through the save and confirm routes) and `test_a_partner_their_user_cant_read_is_not_named` (calling `profile._partner` in an unscoped session, a private person an admin added married to the user, then made public); an import of `timezones`) and `web/server/tests/test_projections.py` (`test_a_shared_projection_shows_on_a_dashboard_when_its_receiver_asks`: owner-sees-it's field and words pinned, and the hidden row marked deleted by its receiver; imports of `select` and `ShownProjection`). Nothing stubbed.

Counts (36): killed 35, standing 0, queued 1, bug 0, still left 0.

Killed by the proof: every survivor of `profile` (6: another user's email change isn't shown; 7: a reset link beside it doesn't hide it; 8, 14: not one at its very end; 82: the user's own zone; 50: the person's birth year; 88: two-step's date; 57, 58, 99, 103, 104: the spouse and partner named), `_partner` but mutmut_10 (1, 3, 8, 9, 12: the partner found; 15, 18, 20, 21: not one the user can't read, one they can named; 27: the birth year), `_spouse` (1, 3, 16, 21) and `_show` (21, 23, 27-29, 32-34: owner-sees-it's field and words; 51: a hidden row marked deleted by its receiver).

Queued:

- `moolakata.ui.profile.x__partner__mutmut_10`: equivalent: `if (other) or True`; with no spouse, `s.get(Person, None)` loads nothing and returns None (SQLAlchemy warns of a null identity), so `p` is None either way. The `if other else None` only spares that warning.

Proof: EpiphanySoft/MoolaKata:47081618072, success: killed 35, survived 1 (the one queued above). Its one mutate job, auth.n-1 (36 changes), about 36 minutes (4:23 to 5:00 AM); the run 4:00 to 5:00 AM.

Doubts:

- `_partner` mutmut_15 (`p.deleted and not readable`): `not people.readable(...)` restates the scoped session `profile` always runs in (the profile route's and the save's), whose Person view already keeps an unreadable person from `s.get`; killed, as the brief's access-check rule says, by a direct test in an unscoped session.
- `profile` mutmut_7 (the purpose filter dropped) shows only when a link of another purpose comes first: no other purpose carries an address, so the reset link's empty `data` is what `.first()` would read. The test issues the reset link both before and after the email change, so either row order catches it.
- The two-step test sets `twoStepAt` straight in the database after sign-in (no seed): the profile reads only that date, and the full turn-on is covered by test_twostep.py.
- The unconfirmed marriage is one an admin recorded between two users (S10.10.4: neither spouse's side confirmed; a spouse who records it confirms their own side).
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 35 killed, mutmut_10 survived; the scratch copy is deleted.

## Batch 23

Files: `web/server/tests/test_auth_edges.py` (a new section at its end, "Profile's own fields saved, called directly (S12.2.16)": `_profile_change` (calls `profile.change` in an unscoped session as the user's own save does, the body their current profile with the values given in it, and returns the activity rows it wrote, every field) and `_profile`, and four tests: `test_a_profile_change_is_logged_once_as_the_users_own_naming_the_fields_sent` (parametrized: every field at once, sex alone, the birth day alone, nothing sent; the one `profile.updated` row's every field, none when nothing was sent, and the profile after: each field sent kept, the rest as they were), `test_a_profile_takes_each_value_on_its_bounds` (a name of 80 characters, an avatar of exactly `AVATAR_MAX`, 1 January and 31 December, the years 1900 and 2100, each alert-email and the btc choice), `test_a_profile_refuses_a_value_past_its_bounds_at_its_field_with_the_words_shown` (a name with a tab, day 32, the years 1899 and 2101, no budget to follow: the `FieldError` whole) and `test_a_budget_followed_is_logged_as_the_users_doing_about_that_budget` (a budget made through the route, then followed: the one `budget.activated` row's every field)). Nothing stubbed; the body is a plain namespace in place of the route's `UserRecord`.

Counts (93): killed 89, standing 0, queued 4, bug 0, still left 0.

Killed by the proof: every survivor of `change` but the four queued (26: a name of 80 taken; 44, 45, 52, 53: a name off one line refused, its code and words; 61-64, 85-87, 113-115, 206-208, 235-238, 263-266: each field's name in the log; 73: an avatar of its full size taken; 116, 120-122: the birthday saved only when one of its parts is sent, the day alone included; 148-155: every day of the year, none past the 31st; 173-176, 178-190: years 1900 to 2100, the refusal's field, code and words; 214-217, 244, 245: each choice offered taken; 272-285: no budget refused at its field with its words; 296-309, 298, 299, 304, 305: the `budget.activated` row; 313-330: the `profile.updated` row).

Queued:

- `moolakata.ui.profile.x_change__mutmut_23`: remove: `(body.displayName or "")`; `UserRecord.displayName` is a required `str`, so the save never lets None through (note 7: not pinned; `.strip()` and the blank check do the work).
- `moolakata.ui.profile.x_change__mutmut_105`: equivalent: `people.change(None, me, {"sex": ...})`; `people.change` reads its session only when the values hold a name, which sex never is. A `remove:` of the argument would be the owner's call.
- `moolakata.ui.profile.x_change__mutmut_191`: equivalent: `people.change(None, me, {birthday})`; as mutmut_105, no name among the values.
- `moolakata.ui.profile.x_change__mutmut_310`: equivalent: `u.updatedAt = None`; the line is there to make the user's row written so its version moves with the person's fields, and setting None writes it too: the save's `_touch` (store/mapping.py) stamps `updatedAt` with now and moves the version either way. It could differ only under a stopped clock at the instant of the user's last save, which no real save meets.

Proof: EpiphanySoft/MoolaKata:47093432818, success: killed 89, survived 4 (the four queued above). Its one mutate job, auth.n-1 (93 changes), about 20 minutes (5:37 to 5:57 AM); the run 5:11 to 5:57 AM.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 89 killed by the new tests alone, the four queued survived; the scratch copy is deleted.
- `test_profile_refuses_each_field_at_its_own` (through the route) already had some refusals; the new ones are called directly, covering only the bounds and words it lacked.
- The birth-day-alone case first gives the person a birthday of 11 April, so sending the day alone (12) is what the save's `sent` would hold for a change of day.

## Batch 21 follow-up

The coordinator read batch 21's proof (MojoKata/MoolaKata:47064583444) once it ended: killed 38, survived 2 (`moolakata.auth.users.x_set_members__mutmut_80` and `_82`, the two queued). Its 38 still left, proof pending, are killed: batch 21's counts are killed 38, standing 0, queued 2, bug 0, still left 0.

## Batch 24

Files: `web/server/tests/test_bitcoin_dates.py` (where Profile's time zone from a date is tested: the zone-invalid words added to `test_since_when_is_refused_blank_or_in_the_future`; time-zone-kept's field, code and words, for a change and a delete, in `test_a_time_zone_from_a_date_is_replaced_never_changed_and_its_users_alone`; and three tests at its end: `test_since_when_takes_each_date_on_its_bounds` (1 January 1900, and Tokyo's Mar 2, whose 00:00 is the file's fixed now exactly), `test_a_blank_time_zone_is_refused_at_its_field_never_read_as_auto` (the bug below, xfail strict) and `test_a_time_zone_entry_is_editable_only_live_and_by_its_own_user` (calling `profile._zone_editable` in an unscoped session: an entry a correction replaced, another user's, an unknown id: the 404's status, code and words; the live own entry returned)) and `web/server/tests/test_auth_edges.py` (`test_password_asks_count_against_the_address_they_come_from_with_the_words_shown`, after the stubbed throttle test: the server's real `password_asks` window filled for 127.0.0.1, the test client's address, then one ask refused 429 with rate-limited's words and a Retry-After within the window, the refused ask not counted). Nothing stubbed.

Counts (25): killed 18, standing 0, queued 0, bug 2, still left 5 (all proof pending, below).

Killed by the proof: every survivor of `_zone_create` but mutmut_9 and 10 (19, 28-30: zone-invalid's words; 45: 1 January 1900 taken; 63: a date whose start is this very moment taken), `_zone_editable` (6: a replaced entry or another user's not editable; 11, 12, 17-21: the 404's code and words) and `_zone_kept` (2, 8-10: its words).

Bug:

- `moolakata.ui.profile.x__zone_create__mutmut_9`: bug: a blank time zone (`timeZone: ""`) is read as Auto (`body.timeZone or "auto"`), not refused (R3.11: a blank is never taken as the default; the browser sends `auto` for Auto). Test: `test_a_blank_time_zone_is_refused_at_its_field_never_read_as_auto` (test_bitcoin_dates.py), xfail strict: a blank refused at `timeZone` as zone-invalid, "Choose a time zone from the list.".
- `moolakata.ui.profile.x__zone_create__mutmut_10`: bug: the same (`"AUTO"` in place of `"auto"`), the same test.

Still left, proof pending (MojoKata/MoolaKata:47102363956, its job auth.n-2 (5 changes), started 7:01 AM, still running at 7:49 AM). Every one was killed by the new test on a scratch copy of the module (note 1; the unchanged copy passed), so each is expected killed by `test_password_asks_count_against_the_address_they_come_from_with_the_words_shown`: `moolakata.ui.session.x__counted__mutmut_1` (the address counted, not "-" for every caller), `x__throttle__mutmut_2` (the ask counted against the caller's address, not None), `x__throttle__mutmut_6`, `_9`, `_10` (rate-limited's words: "Too many attempts. Try again in a moment.").

Proof: MojoKata/MoolaKata:47102363956, not finished: auth.n-1 (profile.py, 20 changes) success, 20 killed (read from its `mutation-auth.n-1` artifact while the run went on: mutmut_9 and 10 among them, failed by the bug's xfail test passing strictly); auth.n-2 (session.py, 5 changes) still in progress at 7:49 AM; left running, not cancelled, at the coordinator's word (the helper waiting on it is stopped: `prove.py MojoKata/MoolaKata h1-29-lane-4 docs/relay/batch-24.names --run 47102363956` reads it when it ends). The run queued from 6:06 to 7:07 AM before its first job. Also pushed to EpiphanySoft/MoolaKata h1-29-lane-4.

Doubts:

- mutmut_9 and 10 show killed in the proof, but only because the bug's strict xfail test passes on them (a blank refused as zone-invalid); counted as bug, not killed. If the owner instead wants a blank refused with a code of its own (say `zone-required`), the test's code and words change, and these two would then survive until the fix. If the owner rules the blank a shape the browser never sends, it is a `shape:` (refuse it at the model) rather than a default to keep.
- `_zone_editable` mutmut_6 restates a scoped session's view only for another user's entry; for the user's own replaced entry it is the only guard (the view is per user, not per live row, as far as I read `Seen.per_user`), so a route test would also catch it; the direct unscoped test covers both.
- The throttle test fills the server's real window directly (`password_asks.hit("127.0.0.1")`, as many as its limit) instead of making 30 asks through the route, to stay fast; it relies on the test client calling from conftest's `LOOPBACK`.
- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): all 25 failed the new tests; the scratch copy is deleted.

## Batch 25

Files: `web/server/tests/test_users.py` (`test_failed_sign_ins_are_logged_for_admins_about_the_user_named_and_lock_by_settings_figures`, after the wrong-password lockout test: Settings' lockout at 3 failures for 60 minutes, then wrong passwords for john, a login naming nobody and john again through the sign-in route; the three new activity rows' every field by batch 19's `_new_activity` (two `signin.failed`, the last `signin.locked`; about the user and owned by them for john, neither for nobody; for the admins, no actor), then the right password refused 429 with a Retry-After within the hour), `web/server/tests/test_tokens.py` (two tests at its end: `test_a_chosen_item_its_user_can_no_longer_see_is_listed_unnamed` (a chosen token's two accounts, one removed through the save: listed by kind and id, the removed one named "—") and `test_a_token_is_expired_from_its_expirys_instant_on` (two tokens expiring at a fixed now and a second after, listed with the clock fixed there by `clock.fix`: expired at its instant, not before; note 9)) and `web/server/tests/test_bitcoin_dates.py` (batch 24's blank-time-zone bug test cites its issue: the xfail reason ends "(See GH #752)"). Nothing stubbed.

Counts (21): killed 20, standing 0, queued 1, bug 0, still left 0.

Killed by the proof: every survivor of `count_failure` (25: the lock lasts Settings' minutes, not the default 15; 28, 35, 45-48: about a user, kind "user", only when the login named one; 29, 36, 49: that user's id; 30, 37, 51: owned by them; 31, 38, 53: for the admins) and `_out` but mutmut_23 (13, 15, 20: an item the user can't see named "—"; 42: expired from its instant on).

Queued:

- `moolakata.ui.tokens.x__out__mutmut_23`: remove: `t.items or "[]"`; `AccessToken.items` is NOT NULL with a server default of `'[]'`, and `tokens.make` alone writes it, as `json.dumps` of a list, so it is never blank. The same `or "[]"` is in the token kind's `current` (ui/tokens.py) and `tokens.py`'s chosen-items reader.

Proof: EpiphanySoft/MoolaKata:47124662789, success: killed 20, survived 1 (the one queued). Its jobs: auth.n-1 (session.py, 16 changes), about 52 minutes (8:41 to 9:33 AM); auth.n-2 (tokens.py, 5 changes), about 10 minutes (8:43 to 8:53 AM); the run 8:15 to 9:33 AM, about 25 minutes of it in the plan jobs. The proof was first started on donclaudio777/MoolaKata:47120839140 (7:55 AM), queued there behind other lanes, and cancelled at the coordinator's word (8:16 AM; it ended cancelled before any mutate job ran). Also pushed to donclaudio777/MoolaKata h1-29-lane-4.

Doubts:

- Every change was tried first against a scratch copy of the module (note 1; the unchanged copy passed): 20 killed by the new tests alone, mutmut_23 survived; the scratch copy is deleted.
- The lockout test's second failure names nobody, so the same three sign-ins pin both the user's and no user's row; the lockout's row comes from a login naming john, so `signin.locked` is pinned about a user only.
- The expiry test sets `expiresAt` straight in the database and fixes the clock at a whole second (`clock.fix`, released in a `finally`), as `test_a_token_dies_when_revoked_expired_or_its_user_is_inactive` sets an expiry in the past.
- The "—" for an item the user can no longer see is pinned as the code has it; S10.9.1 says only that chosen items are ones the user can see, not how one they lost is shown.
