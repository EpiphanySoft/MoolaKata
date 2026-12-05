# Relay progress: settling mutation survivors, lane 15

Batches 19 to 36 of area core (docs/relay/batch-N.txt; the area's batches are numbered across lanes 14 to 17): `moolakata/jobs.py`, `moolakata/listener.py`, `moolakata/mail.py`, `moolakata/main.py`, `moolakata/mcp.py`, `moolakata/middleware.py`; whole functions of about 40 survivors, a function with more a batch of its own, 606 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale core's `contract.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 19

Files: `web/server/tests/test_jobs.py` (new: jobs' only tests were in `test_core.py`, which no lane adds to), `web/server/tests/test_listener.py`.

Counts (30): killed 26, standing 0, queued 4, bug 0, still left 0.

Killed by: `test_a_job_is_named_by_an_id_of_its_own_kind` (create_11); `test_a_started_job_runs_its_work_on_its_own_thread_and_ends_with_the_dict_it_returns` (start_9, 10, 11, 13, 35, 36, 41, 45, and daemon 51, 54, 55: S13.6, a job's thread never holds a stopping server); `test_a_job_ends_and_is_announced_when_it_is_done_or_has_failed_and_not_before` (update_10, 11); `test_a_finished_job_is_kept_until_a_day_after_it_ended` (_prune_2); `test_the_self_signed_pair_is_kept_in_a_directory_of_the_servers_own` (self_signed_18, 21, 92; sets umask 0o022 for its call); `test_a_new_self_signed_certificate_is_a_leaf_good_from_now_naming_addresses_as_addresses` (self_signed_51, 73, 79, 83, 84); `test_a_self_signed_certificate_30_days_from_its_end_is_signed_again` (_fits_22); `test_a_key_of_another_kind_in_the_pairs_place_is_made_anew` (_load_key_6: an Ed25519 key in the key's place is replaced by a new EC key, where the change kept it and the signing then raised).

Walk rule: `test_a_finished_job_is_gone_from_the_instant_its_day_is_up`, xfail(strict, "walk: an expiry counts from its instant on"): `_prune` keeps a job finished exactly a day ago (`finished < cutoff`); the walk's rule makes it gone from that instant. `xǁJobsǁ_prune__mutmut_4` (`<=`) makes it pass, so the strict xfail catches it: counted killed. The fix (`<=` in `_prune`) is the area PR's; the mark goes then.

Queued:
- `moolakata.jobs.xǁJobsǁstart__mutmut_50` — equivalent: unread text: the job thread's name (`mk-job-<kind>`); the log format (main.py) carries no thread name, nothing reads it.
- `moolakata.jobs.xǁJobsǁstart__mutmut_53` — equivalent: unread text: the same name left to threading's default.
- `moolakata.listener.x_self_signed__mutmut_75` — mark: the certificate's 5 minutes of back-dating (`not_valid_before(now - 5 min)`, here 6) is a clock-skew allowance no requirement names (notes, item 14); the test pins only that it is good from now.
- `moolakata.listener.x_renew__mutmut_5` — shape: `config.tls_cert and config.tls_key` vs `or` differs only with one of the two set, which config.py refuses at load (`[tls] needs both cert and key, or neither`); Config could hold the pair as one optional value (the same test is at `hypercorn_config`, line 173).

Proof: `EpiphanySoft/MoolaKata:47342543856`, killed 26, survived 4 (the four queued).

Doubts:
1. `_prune`'s day as an expiry: I read "kept a day" (schema.md §4.4) as an expiry under the walk's `<=` rule (notes, items 9 and 13d), not a time limit; if the coordinator reads it otherwise, the xfail test goes and `_prune_4` is queued instead.
2. self_signed_84 (BasicConstraints critical) is pinned as part of the certificate's whole shape, though RFC 5280 §4.2.1.9 lets an end-entity certificate mark it either way; if that is judged a choice rather than a rule, it moves to `equivalent:`.
3. The proof's stats part 4 failed on `test_doccheck.py::test_s17_1_s_layout_names_every_document_and_folder_tracked_in_docs` (`['relay/']`: the relay's own `docs/relay/` is tracked on the branch), so the job for jobs.py made its own stats and took about 70 minutes; the run still succeeded. Every lane's proof will hit this while `docs/relay/` is on its branch.

Ruling (coordinator's notes, item 18): `moolakata.listener.x_self_signed__mutmut_84` (BasicConstraints marked critical) is `equivalent:`: RFC 5280 §4.2.1.9 leaves the flag open for an end-entity certificate, so no test stricter than the real judge pins it. The certificate-shape test no longer asserts the flag (its `ca` and `path_length` stay). Counts (30): killed 25, standing 0, queued 5, bug 0, still left 0.
- `moolakata.listener.x_self_signed__mutmut_84` — equivalent: BasicConstraints' critical flag, which RFC 5280 §4.2.1.9 leaves open for a leaf; TLS clients accept either.

## Batch 20

Files: `web/server/tests/test_listener.py`, `web/server/tests/test_mail.py`.

Counts (23): killed 14, standing 0, queued 9, bug 0, still left 0.

Killed by: `test_the_listener_lets_requests_finish_for_5_seconds_and_takes_headers_up_to_16_kb` (hypercorn_config_3, 6, 7: S13.6's 5 seconds, S13.7.6's 16 KB); `test_hypercorns_own_errors_go_to_the_servers_log` (hypercorn_config_9: with no error log Hypercorn drops its errors); `test_a_response_names_no_server_software` (hypercorn_config_14, read through Hypercorn's own `response_headers`); `test_each_server_is_given_its_app_its_own_config_and_its_stop`, with and without the host app (run_1, 35, 36, 37, 46, 52; Hypercorn's `serve` stood in, as test_config.py's run tests do); `test_smtp_is_as_settings_email_has_it_with_its_from_address_as_given` (smtp_settings_18, 43); `test_the_vetted_socket_waits_20_seconds` (_vetted_3: S13.5, SMTP waits 20 seconds). Each was tried first against a scratch copy of the module (notes, item 1): exactly these 14 failed, the 9 below passed.

Queued:
- `moolakata.listener.x_hypercorn_config__mutmut_5` — mark: `keep_alive_max_requests` 1,000,000 (here 1,000,001) is a tuning value no requirement names (notes, item 14); `test_a_connection_is_not_closed_after_a_thousand_requests` pins the rule (`>= 1_000_000`).
- `moolakata.listener.x_hypercorn_config__mutmut_8` — equivalent: `accesslog = ""` and `None` are the same to Hypercorn (`_create_logger` makes a logger only for a truthy target): no access log either way.
- `moolakata.listener.x_hypercorn_config__mutmut_10` — equivalent: unread text: Hypercorn's errors logged through the root logger in place of `hypercorn.error` differ only in the logger's name on the line (main.py's format); no level is set on either.
- `moolakata.listener.x_hypercorn_config__mutmut_11` — equivalent: unread text: the error logger's name (`XXhypercorn.errorXX`), the tool's placeholder (notes, item 13b).
- `moolakata.listener.x_hypercorn_config__mutmut_12` — equivalent: unread text: the error logger's name upper-cased.
- `moolakata.listener.x_hypercorn_config__mutmut_13` — equivalent: `include_server_header = None` is read by Hypercorn as false (`if self.include_server_header:`), so no server header either way (notes, item 18).
- `moolakata.listener.x_hypercorn_config__mutmut_18` — shape: `tls_cert and tls_key` vs `or`, as batch 19's `renew_5`: they differ only with one of the pair set, which config.py refuses at load.
- `moolakata.listener.x_run__mutmut_13` — mark: the one-second window in which a repeated signal is the same request (here `>=`) is a launcher allowance no requirement names (S13.6 says only that a second signal stops at once); the existing tests pin within and past it.
- `moolakata.listener.x_run__mutmut_14` — mark: the same window made 2 seconds.

Proof: `EpiphanySoft/MoolaKata:47364483349`, killed 14, survived 9 (the nine queued).

Doubts:
1. `test_a_response_names_no_server_software` (hypercorn_config_14): no requirement names the missing `server` header; I read the code's deliberate `False` (and host.py's same line) as the rule that a response doesn't tell callers what serves it. If that is judged a choice rather than a rule, the test goes and `_14` is queued `mark:`.
2. `test_hypercorns_own_errors_go_to_the_servers_log` (hypercorn_config_9) states that Hypercorn's errors are logged, never dropped; the log line's text and logger name stay unpinned (10, 11, 12 queued as unread text).
3. test_config.py's `test_the_first_signal_ends_the_streams_and_a_repeat_within_a_second_is_the_same` raises its signal only when its stand-in is handed `"app"`, so under `run_35` (app None) it waits forever rather than failing (a timeout in a mutation run, not a kill). My new test signals from the listener's serve whatever app it gets; the old test is test_config.py's (not this lane's file) and left as it is.
4. The proof's mail job made its own stats again (the `docs/relay/` doccheck failure, notes item 17; #802 was still open at this batch's start) and took about 65 minutes.

## Batch 21

Merged current MojoKata main (eaa698f9, #802 merged) first, as notes item 17 says; `mail.py` is unchanged by it.

Files: `web/server/tests/test_mail.py`.

Counts (40): killed 23, standing 0, queued 17, bug 0, still left 0.

Killed by: `test_each_security_connects_by_its_own_client_naming_the_host_and_waiting_20_seconds` (deliver_15, 16, 17, 19, 21, 25, 32; 34 and 37 also by batch 20's `test_the_vetted_socket_waits_20_seconds`: TLS through SMTP_SSL, STARTTLS and none through SMTP, each naming the host and waiting 20 seconds, S13.5, S16.2); `test_tls_and_starttls_verify_the_servers_certificate_and_its_name` (deliver_14, 22, 26, 45: with no context smtplib makes an unverified one); `test_a_username_with_no_password_saved_signs_in_with_an_empty_one` (deliver_51); `test_written_emails_are_listed_newest_first_at_their_utc_time_with_headers_decoded` (written_5, 7, 11, 18, 20); `test_an_unreadable_file_is_passed_over_and_the_emails_after_it_still_listed` (written_29); `test_a_written_email_with_no_recipient_or_subject_lists_them_blank` (written_44, 50); `test_an_opened_email_reads_as_its_recipient_subject_and_text` (read_written_15). SMTP's two clients are stood in (an outside boundary, as the file's other deliver tests do); the mail folder's files are written as the server writes them (`bytes(EmailMessage)`). Each was tried first against a scratch copy of the module (notes, item 1): exactly these 23 failed, the 17 below passed.

Queued:
- `moolakata.mail.x_deliver__mutmut_7` — equivalent: the guard's port reaches only its resolver, and the system's (`getaddrinfo`) answers the same addresses for any port, so the address connected to is the same (notes, item 18); Guard.check's port could go (`remove:`) or a resolver stand-in that reads it would be stricter than the real one.
- `moolakata.mail.x_deliver__mutmut_53` — equivalent: `del msg["from"]`: EmailMessage deletes a header by name whatever its case.
- `moolakata.mail.x_deliver__mutmut_54` — equivalent: `del msg["FROM"]`, the same.
- `moolakata.mail.x_deliver__mutmut_57` — equivalent: the From header goes out as `from:`; header field names are case-insensitive (RFC 5322 §1.2.2), so every SMTP server and mail client reads it the same (notes, item 18).
- `moolakata.mail.x_deliver__mutmut_58` — equivalent: the same as `FROM:`.
- `moolakata.mail.x_written__mutmut_14` — equivalent: `_class=None` gives the default policy's own message factory, EmailMessage; the argument restates it and could go (`remove:`).
- `moolakata.mail.x_written__mutmut_17` — equivalent: `_class` left out, the same.
- `moolakata.mail.x_written__mutmut_42` — equivalent: `msg["to"]`: EmailMessage reads a header by name whatever its case.
- `moolakata.mail.x_written__mutmut_43` — equivalent: `msg["TO"]`, the same.
- `moolakata.mail.x_written__mutmut_48` — equivalent: `msg["subject"]`, the same.
- `moolakata.mail.x_written__mutmut_49` — equivalent: `msg["SUBJECT"]`, the same.
- `moolakata.mail.x_read_written__mutmut_7` — equivalent: `_class=None`, as written_14.
- `moolakata.mail.x_read_written__mutmut_10` — equivalent: `_class` left out, as written_17.
- `moolakata.mail.x_read_written__mutmut_13` — equivalent: `msg['to']`, a header read by name whatever its case.
- `moolakata.mail.x_read_written__mutmut_14` — equivalent: `msg['TO']`, the same.
- `moolakata.mail.x_read_written__mutmut_16` — equivalent: `msg['subject']`, the same.
- `moolakata.mail.x_read_written__mutmut_17` — equivalent: `msg['SUBJECT']`, the same.

Proof: `EpiphanySoft/MoolaKata:47388859219`, killed 23, survived 17 (the seventeen queued). Its stats no longer failed on the doccheck layout test: about 50 minutes.

Doubts:
1. `test_tls_and_starttls_verify_the_servers_certificate_and_its_name` (deliver_14, 22, 26, 45): S16.2 says sign-in goes "only over an encrypted connection" and S13.5 that TLS names the host, but no requirement says in words that SMTP's certificate is verified. I read it as the rule (an unverified TLS hands the password to whoever answers; `_vetted`'s docstring says "verifies the host"). If S16.2 should say it, that is a requirements line, not a test change.
2. `test_a_username_with_no_password_saved_signs_in_with_an_empty_one` (deliver_51): Save allows a username with no password over STARTTLS or TLS, and the code sends an empty password; I pinned that rather than queue `shape:`. If a username without a password should be refused at Save, the test goes and `_51` is queued `shape:`.
3. `test_a_written_email_with_no_recipient_or_subject_lists_them_blank` (written_44, 50): the server always writes To and Subject, so only a file put in the folder by hand lacks them (as `notes.eml` in the existing test); killed per notes item 3, and could also be `shape:` if the list should skip such files.

## Batch 22

Files: `web/server/tests/test_mail.py`.

Counts (33): killed 14, standing 0, queued 19, bug 0, still left 0.

Killed by: `test_an_email_is_from_the_households_moolakata_dated_now_in_utc_with_an_id_of_its_own` (send_2, 10, 11, 33, 34, 38, 39, 40, 43, 44: a written email's From is `MoolaKata (<household>) <moolakata@localhost>`, read from the file as written since a parsed address drops the comment; Date is the instant it was made with a UTC offset; Message-ID is each email's own on `moolakata.local`, never the host's name `make_msgid` would put there); `test_a_subject_is_one_line_with_each_control_character_read_as_a_space` (send_30: NUL, bell, DEL and ESC, which `str.split` leaves alone, become spaces); `test_written_emails_are_removed_from_the_instant_their_links_expire_and_counted` (expire_written_23, 28: S16.2, from its instant on, notes items 9 and 13d; two removed count 2); `test_a_queued_email_starts_the_mail_task_once_its_transaction_has_committed` (send_86: S16.2, sent at once once committed, not at the next five-minute run). The written-email tests use the file's `stored` settings and `config` (no server); the queue test the `server` world, with `notify` recorded in place of the task runner. Each was tried first against a scratch copy of the module (notes, item 1): exactly these 14 failed, the 19 below passed.

Queued:
- `moolakata.mail.x_expire_written__mutmut_13` — equivalent: `_class=None` gives the default policy's own message factory, EmailMessage (as batch 21's written_14); the argument could go (`remove:`).
- `moolakata.mail.x_expire_written__mutmut_16` — equivalent: `_class` left out, the same.
- `moolakata.mail.x_expire_written__mutmut_17` — equivalent: parsed under compat32 in place of the default policy, the one header read (`X-MoolaKata-Expires`, an ISO instant the server writes, never folded or encoded) reads as the same text.
- `moolakata.mail.xǁMailerǁ__init____mutmut_4` — equivalent: the stand-in `notify`'s return is never read (and runtime.py replaces it at start).
- `moolakata.mail.xǁMailerǁsend__mutmut_12` — equivalent: `msg["from"]`: a header's name is the same in any case (RFC 5322 §1.2.2), and EmailMessage reads it so (as batch 21's deliver_57).
- `moolakata.mail.xǁMailerǁsend__mutmut_13` — equivalent: `msg["FROM"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_16` — equivalent: `msg["to"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_17` — equivalent: `msg["TO"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_20` — equivalent: `msg["subject"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_21` — equivalent: `msg["SUBJECT"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_31` — equivalent: `[\x00-\x1F\x7F]` is the same character class as `[\x00-\x1f\x7f]`.
- `moolakata.mail.xǁMailerǁsend__mutmut_35` — equivalent: `msg["date"]`, a header name in any case.
- `moolakata.mail.xǁMailerǁsend__mutmut_36` — equivalent: `msg["DATE"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_41` — equivalent: `msg["message-id"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_42` — equivalent: `msg["MESSAGE-ID"]`, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_45` — equivalent: the Message-ID's domain as `MOOLAKATA.LOCAL`: a domain name is the same in any case (RFC 1035 §2.3.3; notes, item 18).
- `moolakata.mail.xǁMailerǁsend__mutmut_79` — equivalent: `once=None` keeps the commit listener after it fires, but every session `Db.tx` opens commits once and is then closed (save.py's `point.commit()` is a savepoint, which fires no `after_commit`), so it never fires again; and a second start of the mail task finds nothing more to send.
- `moolakata.mail.xǁMailerǁsend__mutmut_83` — equivalent: `once` left out, the same.
- `moolakata.mail.xǁMailerǁsend__mutmut_87` — equivalent: `once=False`, the same.

Proof: `EpiphanySoft/MoolaKata:47400210958`, killed 14, survived 18, not run 1 (`Mailer.__init___4`, queued: the run gave it no test, its line being reached only as a constructor default); the 19 not killed are the nineteen queued.

Doubts:
1. send_2, 10, 11 (the From line `send` writes): with SMTP set up `deliver` replaces From with the sender, so it is only ever seen in a written email's file, which Settings › Email lists and opens without it (who for, subject, when; Open shows To, Subject and text). I pinned it as part of the file being a whole email (RFC 5322 §3.6 requires From), read from the file's text. If a written file's From is judged unread text, the three move to `equivalent:` ("unread text").
2. send_44 (`XXmoolakata.localXX`): killed by pinning the Message-ID's domain, which the code states (and `ui/settings.py`'s test email shares); the rule I meant is that it never names the server's host (send_43). If only that rule stands, 44 is `equivalent:` (any fixed domain of its own does).
3. send_79, 83, 87 (`once`): I queued them rather than kill them with a session committed twice, a shape no caller makes; a direct test could pin "one start per queued email" if that is judged a rule.

## Batch 23

Files: `web/server/tests/test_mail.py`.

Counts (21): killed 18, standing 0, queued 3, bug 0, still left 0.

Killed by: `test_a_written_email_is_the_servers_alone_in_a_folder_made_where_configured` (_file_2, 4, 5, 7, 8, 29, 32: a configured mail folder whose parent doesn't exist yet is made with it, mode 0700, each email 0600, under umask 022; 2, 5 and 8 also by batch 22's written-email tests, whose `config` data directory isn't made yet); `test_with_the_clock_fixed_emails_are_named_by_it_in_the_order_written` (_file_16: S12.9, a fixed clock's emails named by its instant and a count in the order written); `test_emails_two_servers_write_in_one_instant_are_both_kept` (_file_17: with the clock running, two processes' emails in one microsecond, each with its own count, are two files; `clock.now` held at one instant without freezing it, and `mail._counter` set fresh for each as a new process has it); `test_in_dev_mode_a_written_email_also_prints_its_links` (_write_5, 6, 7, 8: S17.7, "their links printed": the log line ends with each https link, not an http one); `test_the_queue_lists_what_waits_oldest_first_until_the_instant_its_link_expires` (waiting_8, 14, 18: S16.2, oldest first with rows written out of order, an email expiring this instant and a refused one not listed, notes items 9 and 16a, each with its queuedAt); `test_a_waiting_email_with_no_message_kept_reads_as_an_empty_one` (waiting_32: notes item 22, a hand-made unrefused row with no message reads as an empty one; only refused rows lose it, and those the filter leaves out); `test_queued_emails_are_removed_from_the_instant_their_links_expire_and_counted` (expire_10: S16.2, from the instant on, the refused one as old with them, counted). Queue rows are made through the `server` world's database as `send` leaves them (`_queue`). Each was tried first against a scratch copy of the module (notes, item 1): exactly these 18 failed, the 3 below passed.

Queued:
- `moolakata.mail.xǁMailerǁwaiting__mutmut_26` — equivalent: `_class=None` gives the default policy's own message factory, EmailMessage (as batch 21's written_14); the argument could go (`remove:`).
- `moolakata.mail.xǁMailerǁwaiting__mutmut_29` — equivalent: `_class` left out, the same.
- `moolakata.mail.xǁMailerǁexpire__mutmut_4` — equivalent: `unscoped=None` leaves the session with no scope, and scoping reads only selects (`do_orm_execute` returns at once for a bulk DELETE, and no flush runs), so the same rows go; the reason itself is unread text (notes, item 4).

Proof: `EpiphanySoft/MoolaKata:47413533849`, killed 18, survived 3 (the three queued), about 33 minutes.

Doubts:
1. `test_a_written_email_is_the_servers_alone_in_a_folder_made_where_configured` (_file_4, 7, 29, 32): no requirement names the mail folder's modes; S14.2 sets 0600 in a 0700 directory for receipts and links, and the mail folder holds working links in the clear (S15.1.7), so I read the code's 0700/0600 as that rule. If it should be written into S14.2 or S16.2, that is a requirements line, not a test change.
2. `test_emails_two_servers_write_in_one_instant_are_both_kept` (_file_17): it holds `clock.now` at one instant without freezing it and sets `mail._counter` fresh per write, standing in for two processes. One server process writes the folder today, so the clash needs two processes (or a restart) in one microsecond; if the random suffix isn't judged a rule, the test goes and _17 is queued `equivalent:` (a count tells one process's emails apart as well).
3. expire_4: scoping lets a bulk DELETE through a session that names no scope at all (`_scope` in scoping.py reads only selects). Not this batch's to change; it may be worth an issue that an unscoped write isn't refused as an unscoped read is.

## Batch 24

Files: `web/server/tests/test_mail.py`.

Counts (36): killed 24, standing 0, queued 12, bug 0, still left 0.

Killed by: `test_an_earlier_outbox_email_moves_in_whole_queued_when_written_until_its_link_expires` (adopt_outbox_24, 62, 63, 64, 70, 77: S16.2, recipient and subject read as words with an RFC 2047 subject decoded, which compat32 leaves encoded; the whole message; queued at its file's time; expiring at the `X-MoolaKata-Expires` it carries, a week, not the default day; no refusal and no error); `test_an_earlier_outbox_refused_email_moves_in_set_aside_without_its_message` (adopt_outbox_15, 16, 31, 33, 34, 68, 42, 50, 74, 43, 51, 76: S16.2, a `.refused` file keeps only recipient, subject and an error, set aside at its file's time, waits no more, counted set aside, its file gone); `test_an_earlier_outbox_moves_every_email_past_what_isnt_one_or_cant_be_read` (adopt_outbox_17, 30: a non-email and an unreadable `.eml` listed ahead of an email, each passed over where it lies); `test_an_earlier_outbox_email_with_no_recipient_or_subject_moves_in_with_them_blank` (adopt_outbox_61, 67); `test_the_mail_task_counts_what_it_sent_and_sets_aside_a_refused_one_with_why` (send_waiting_23, 41: three queued, the middle one's recipient refused; two sent and counted 2, the refused one's message dropped, set aside at the fixed now, its error `describe(refusal)`; `deliver`, the SMTP boundary, stood in). Queue rows are made through the `server` world's database (`_queue`), outbox files as `bytes(EmailMessage)` with their mtime set. Each was tried first against a scratch copy of the module (notes, item 1): exactly these 24 failed, the 12 below passed.

Queued:
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_8` — equivalent: unread text: `unscoped=None` leaves the session with no scope, and nothing checks the writes of a session that names neither a user nor a reason (#813), so the same rows are added (as batch 23's expire_4); once #813 is fixed, the outbox tests kill it.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_20` — equivalent: `_class=None` gives the default policy's own message factory, EmailMessage (as batch 21's written_14); the argument could go (`remove:`).
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_23` — equivalent: `_class` left out, the same.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_59` — equivalent: `msg["to"]`: EmailMessage reads a header by name whatever its case.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_60` — equivalent: `msg["TO"]`, the same.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_65` — equivalent: `msg["subject"]`, the same.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_66` — equivalent: `msg["SUBJECT"]`, the same.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_78` — equivalent: unread text: the words of an adopted refused email's kept error; nothing reads a queued email's `error` (Settings › Email shows only how many are set aside and the mail task's last error); the test pins that one is kept.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_79` — equivalent: unread text, the same words lower-cased.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_80` — equivalent: unread text, the same words upper-cased.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_82` — remove: `missing_ok=True` differs only when an adopted file vanishes between its read and its removal, which only a second process adopting the same outbox makes (and that one would queue it twice); the one server's mail task runs serially, so the case is never reached.
- `moolakata.mail.xǁMailerǁadopt_outbox__mutmut_83` — remove: `missing_ok=False`, the same.

Proof: `EpiphanySoft/MoolaKata:47420456957`, killed 24, survived 12 (the twelve queued), about 22 minutes.

Doubts:
1. adopt_outbox_78, 79, 80 queued as unread text while send_waiting_23 is killed: S16.2 says a refused email keeps "the error", so I pinned that one is kept (adopt) and that the mail task's is the refusal as `describe` words it, not `"None"`; the adopted one's literal words are pinned nowhere. Note that the two differ: an adopted refused email says "the SMTP server refused the recipient", a refusal now "… refused the recipient's address". If the kept error is judged read (a later screen), 78-80 can be killed by pinning the words, or the two made one.
2. adopt_outbox_61, 67 (an outbox email with no To or Subject moves in blank): an earlier release always wrote both, so only a file put there by hand lacks them; killed per notes item 3, as batch 21's written_44, 50; it could be `shape:` instead.
3. send_waiting_41 (`sent = 1`): nothing in `src/` reads `send_waiting`'s count (runtime's mail task drops it; only the log line says it); pinned as the function's stated result, as batch 22 did expire_written's count. If that is judged not a rule, it moves to `remove:` (the return) with the log text as unread text.
4. adopt_outbox_82, 83 (`missing_ok`): queued `remove:` rather than killed with a stand-in second process deleting the file mid-adoption; notes item 22 is about a guard repeating another check, which this isn't. If the owner reads it as a kept guard, a test can wrap the real `db.tx` so the file goes before the unlink.

Ruling (coordinator): `missing_ok` (adopt_outbox_82, 83) is a guard against the file going before it is removed, kept and killed directly: `test_an_earlier_outbox_email_whose_file_goes_before_its_removal_still_moves_in` wraps the server's real `db.tx` so the adopted file goes once the adoption has committed; the email is still queued and the emptied folder goes. Tried against a scratch copy (notes, item 1): both changes fail it. Both names are added to `batch-25.names`, so batch 25's proof covers them. send_waiting_41 (the send count) stays pinned. Counts (36): killed 26, standing 0, queued 10, bug 0, still left 0.

## Batch 25

Files: `web/server/tests/test_main_logging.py` (new: no test file of this lane's covered `main.py`'s log; named per notes item 15). Also proves batch 24's ruling (adopt_outbox_82, 83, added to `batch-25.names`).

Counts (22): killed 17, standing 0, queued 5, bug 0, still left 0.

Killed by: `test_the_log_takes_sign_ins_and_up_each_line_with_its_time_level_and_logger` (setup_logging_2, 5, 23: S13.7.9, sign-ins and admin actions are logged at info, which a root left at WARNING drops; 9: no debug lines without `-v`; 3, 6, 10, 11: S13.7.8, each line is its time, level, logger and message, which 11's upper-cased fields lose altogether); `test_with_v_the_log_also_takes_debug_lines` (8); `test_the_http_libraries_and_the_access_log_write_only_warnings_even_with_v` (12 to 19: S13.7.9, no secrets or tokens in the log, `-v` included: httpx logs each outbound URL, where a price source's `apiKey` rides; httpcore's debug traces carry response headers; hpack's each decoded request header, a session cookie among them; the access log each request's path; 18, 19 per notes item 22, a second guard behind the listener's `accesslog = None`). The log is set up through `main.parser()` and `setup_logging` with the test run's own handlers set aside (basicConfig acts only on a root with none) and a stderr of the test's own, then put back. Each was tried first against a scratch copy of the module (notes, item 1): exactly these 17 failed, the 5 below passed.

Queued:
- `moolakata.main.x_setup_logging__mutmut_1` — remove: `verbose`'s default; the one caller (`main`) always passes `-v`'s value, so the default is never read.
- `moolakata.main.x_setup_logging__mutmut_4` — equivalent: `stream=None` gives basicConfig a StreamHandler whose own default is `sys.stderr`, read at the same moment; the argument could go (`remove:`).
- `moolakata.main.x_setup_logging__mutmut_7` — equivalent: `stream` left out, the same.
- `moolakata.main.x_setup_logging__mutmut_20` — mark: quieting alembic is a noise choice no requirement names (notes, item 14): its info lines name migration steps, no secret or record.
- `moolakata.main.x_setup_logging__mutmut_21` — mark: the same, `ALEMBIC`.

Proof: `EpiphanySoft/MoolaKata:47425186261`, killed 19 (the 17 above and batch 24's adopt_outbox_82, 83), survived 4 (4, 7, 20, 21, queued), timeout 1 (setup_logging_1, queued `remove:`; no test calls `setup_logging` without an argument, so the timeout is some test made slow by debug logging, not a rule pinned), about 25 minutes.

Doubts:
1. setup_logging_3, 6, 10 (the line's layout): pinned as S13.7.8's admin reading the log (each line's time, level and logger). If the layout is judged log text, 3, 6 and 10 move to `equivalent:` ("log text"); 11 stays killed, since it loses every line.
2. setup_logging_14, 15 (httpcore): I read S13.7.9's list of what a log line holds (ids, routes, outcomes) as keeping out the response headers httpcore's debug traces carry; no secret of ours is shown riding in them. If that is judged a noise choice, they move to `mark:` with alembic.
3. setup_logging_1 showed timeout in the proof: counted queued, not killed, as no test states its rule.

## Batch 26

Files: `web/server/tests/test_main_dev.py` (new: no test file of this lane's covered `main.py`'s dev mode; `test_config.py`, where the older dev tests are, isn't this lane's; named per notes item 15).

Counts (37): killed 36, standing 0, queued 1, bug 0, still left 0.

Killed by: `test_a_dev_server_keeps_everything_it_writes_under_its_folder_and_listens_where_told` (dev_config_17, 18, 19, 21, 24, 25, 29, 30, 45, 46, 48, 49, 52 to 55: S17.7, data, backups and mail in the dev folder, emails in its `mail/`; S13.3, the host commands' socket there too, never `/run/moolakata`; the whole `Config` with a listen address other than the default every-interface one, stubs on, and a second call's stubs off); `test_with_no_folder_given_a_dev_server_and_its_peer_each_use_their_own_in_web` (4 to 11, 33 to 38: S17.7 and web/dev.md, `web/.dev` by default and `web/.dev-peer` for the peer, each named `dev` / `dev-peer`, the name Settings and a backup's manifest show); `test_dev_mode_refuses_root_the_image_and_an_installed_servers_data_saying_which` (refuse_dev_4, 11, 19: each refusal's words exactly, which follow "refusing to start: " on the terminal; the older tests in test_config.py match them as a search, so the XX-wrapped words passed); `test_only_a_dev_server_asked_to_plants_the_seed_users` (serve_1, 5, 7: S17.7, `moolakata serve` starts unseeded, `dev` seeded only with `--seed`; `runtime.start`, the running server, stood in for, notes item 6). Each was tried first against a scratch copy of the module (notes, item 1): exactly these 36 failed, the 1 below passed.

Queued:
- `moolakata.main.x_dev_config__mutmut_1` — remove: `listen`'s default; the one caller (`cmd_dev`) always passes `--listen`'s value, whose own default (127.0.0.1) is the rule, so the function's is never read (as batch 25's setup_logging_1).

Proof: `EpiphanySoft/MoolaKata:47430037794`, killed 36, survived 1 (dev_config_1, queued), about 38 minutes.

Doubts:
1. dev_config_19, 30, 52 to 55 (`run/sock`): S13.3 says only that dev mode's socket is under `web/.dev/`; the `run/sock` names are pinned as the function's stated layout (the keys and db commands find it through the same config). If only "under the dev folder" is judged the rule, 52 to 55 move to `equivalent:` and 19, 30 stay killed.
2. dev_config_17, 45, 46 (`backups/`): web/dev.md says the dev folder keeps the backups, not under what name; pinned likewise. Same alternative as 1 for 45, 46.

## Batch 27

Files: `web/server/tests/test_main_dev.py` (batch 26's file for `main.py`'s dev mode).

Counts (22): killed 22, standing 0, queued 0, bug 0, still left 0.

Killed by: `test_a_dev_server_starts_on_its_port_and_its_peer_on_the_next_unless_told_another` (cmd_dev_1 to 6: S17.7 and web/dev.md, 37373, the peer's 37374, `--port` over either); `test_a_dev_server_is_started_with_everything_its_command_line_says` (8 to 20 but 14's port also: every option reaches the started server's whole `Config`: stubs, peer, `--data`, a non-default `--listen`, two `--hostname`s; 29, `serve(None)`); `test_with_no_options_a_dev_server_keeps_its_data_in_web_and_starts_with_the_defaults` (21: plain `dev` keeps its data in `web/.dev`; `Path(None)` raises); `test_a_frozen_dev_server_has_a_fixed_clock_repeatable_ids_and_no_file_sandbox` (27: S12.9's generated mockup shows no Landlock wherever it's built: `parsing.PINNED is False`, which None would leave to the host's kernel; also the fixed clock and repeatable ids). `runtime.start` stood in for, as batch 26's `started` fixture (notes, item 6); the clock and ids state put back by monkeypatch. Each was tried first against a scratch copy of the module (notes, item 1): all 22 failed.

Proof: `EpiphanySoft/MoolaKata:47436565609`, killed 22, about 32 minutes.

Doubts: none.

## Batch 28

Files: `web/server/tests/test_main_health.py` (new: `main.py`'s health check; its older tests are in `test_welcome.py`, not this lane's; named per notes item 15).

Counts (21): killed 17, standing 0, queued 4, bug 0, still left 0.

Killed by: `test_in_tls_mode_the_check_asks_over_https_taking_the_servers_self_signed_certificate` (cmd_health_4, 6, 9, 10: S13.3, S13.6, a `tls` server is asked over https; 15, 18, 20: it takes the server's own self-signed certificate, which `verify=None` (httpcore's default context), `True` or the default refuse; 35: it prints the answer); `test_in_proxy_mode_the_check_asks_over_http_and_prints_a_locked_servers_answer` (35: a locked server's `locked` printed, exit 0); `test_with_nothing_answering_the_check_fails_saying_why_on_stderr` (22 to 25: why, on stderr, with nothing on stdout; in both modes); `test_something_else_answering_fails_the_check_naming_its_status_on_stderr` (30 to 33: `unhealthy: /healthz answered 502` on stderr; 34: exit 1, the image health check's one failing code, 2 being reserved). The tests run a real listener on a free loopback port (stdlib `ThreadingHTTPServer`, wrapped in TLS with `listener.self_signed`'s certificate for tls) and real httpx, so the certificate check is httpx's own (notes, item 18); nothing answering is a socket bound but not listening. Each was tried first against a scratch copy of the module (notes, item 1): exactly these 17 failed, the 4 below passed.

Queued:
- `moolakata.main.x_cmd_health__mutmut_7` — equivalent: `HTTPS://`: httpx reads a URL's scheme in any case (`httpx.URL('HTTPS://…')` is `https://…`; RFC 3986 §3.1), the real judge (notes, item 18).
- `moolakata.main.x_cmd_health__mutmut_16` — mark: the request's timeout (4 s), a value chosen in code (notes, item 14); `None` waits until the image's HEALTHCHECK `--timeout=5s` stops it, which counts the same failure.
- `moolakata.main.x_cmd_health__mutmut_19` — mark: the timeout left to httpx's default (5 s), the same.
- `moolakata.main.x_cmd_health__mutmut_21` — mark: a timeout of 5 s, the same.

Proof: `EpiphanySoft/MoolaKata:47441917977`, killed 17, survived 4 (the four queued), about 30 minutes.

Doubts:
1. cmd_health_22 to 25, 30 to 33 (stderr and its words): pinned as what a person running `moolakata health`, or reading Docker's health log, sees on failure, the same as the refusal words in batch 26. If the check's output is judged unread text (smoke.sh throws it away), 22, 24, 30, 32 move to `equivalent:` ("unread text"); 23, 25, 31, 33 (stdout for stderr) would follow them.
2. cmd_health_16, 19, 21: the 4 s is just under the Dockerfile's `--timeout=5s`, so the check says why before Docker stops it; no requirement names either value. If the gap is judged a rule, a test can pin that the timeout is below the Dockerfile's.

Ruling (coordinator, after batch 28): the health check's timeout staying below the Dockerfile's `HEALTHCHECK --timeout` is a rule, so the check says why it failed before Docker stops it; the 4 s itself stays a tuning value. Pinned by `test_the_check_gives_up_before_the_images_health_check_stops_it` (in `test_main_health.py`): it reads `--timeout` from `web/install/Dockerfile` and checks every part of the request's effective timeout (httpx's default where none is given) is positive and under it. Tried on a scratch copy (notes, item 1): it fails on cmd_health_16 (`None`), 19 (httpx's default, 5 s) and 21 (5 s), and passes on the code as it is, so all three move from queued `mark:` to killed. They are added to `batch-29.names`, so batch 29's proof covers them. The failure message's words on stderr stay pinned as they are (doubt 1 settled).

Counts after the ruling (21): killed 20, standing 0, queued 1 (cmd_health_7, `equivalent:`), bug 0, still left 0.

## Batch 29

Files: `web/server/tests/test_main_commands.py` (new: the `moolakata` command line, `main.parser()`; named per notes item 15, no file of this lane's fitting). Three tests: each command (`serve`, `dev`, `health`, `openapi`) runs its own function; `moolakata --help` names the program and lists each command and option with what it says; `moolakata dev --help` names what each option takes (its metavar) and says what it does. Help text is compared whitespace-normalized (however argparse wraps it) and with `NO_COLOR` set, as `test_keys_help_says_what_each_command_and_switch_does` (merged in #790) does for `keys`. Some changes are also caught by this lane's earlier tests in `test_main_dev.py` and `test_main_logging.py` (`--stubs`/`--peer` switches, `--port`'s int, `--listen`'s 127.0.0.1 default, `--hostname` repeatable, `-v`).

Counts (88): killed 88, standing 0, queued 0, bug 0, still left 0. Every change was tried first on a scratch copy of the module (notes, item 1) against `test_main_commands.py`, `test_main_dev.py` and `test_main_logging.py`: all 88 failed them, the unchanged copy passed.

Proof: `EpiphanySoft/MoolaKata:47447135685`, killed 91 of 91: batch 29's 88 and batch 28's `cmd_health_16`, `_19`, `_21` (the ruling above, added to `batch-29.names`), about 34 minutes.

Doubts:
1. `parser_2` and `_4` (`prog=None` or left out): every real start is the `moolakata` console script (pyproject's `[project.scripts]`, the image's `CMD`), whose name argparse takes when `prog` is None, so they differ only when started otherwise (`python -m moolakata.main`, which the module's `__main__` block allows, or under pytest). I counted them killed, the program calling itself `moolakata` however started being the rule; if that's judged stricter than the real judge (notes, item 18), they move to `equivalent:`.
2. The help strings and metavars (most of the 88) are pinned as what the host's operator reads, following lane 8's `keys` help test, merged in #790. If help text is ruled unread, the two help tests go and those become `equivalent:` ("unread text").

## Batch 30

Files: `web/server/tests/test_mcp.py`, `web/server/tests/test_main_commands.py`, and in `web/server/src/moolakata/mcp.py` a `# pragma: no mutate start`/`end` around `tool` with its reason above (the import-time kind; checked with mutmut 3.8's own `PragmaVisitor`: it covers lines 60 to 67, `tool` whole).

Counts (40): killed 25, standing 15, queued 0, bug 0, still left 0.

Killed by: `test_moolakata_with_no_command_runs_the_server` (main_7, 10: `serve` is the default its help names; `runtime.start` stood in for, notes item 6); `test_with_v_the_commands_log_takes_debug_lines` (main_3: S13.7.9, `-v` reaches the log of the command it starts); `test_a_refused_server_says_it_refuses_to_start_and_a_refused_command_that_it_refused` (main_18, 19: no command, `serve` and `dev` print "refusing to start: …", `keys fingerprint` "refused: …", each exit 78, nothing started); `test_an_account_outside_a_chosen_items_token_is_refused_saying_so` (_account_ok_8, 15, 16, 17: S10.9.5, the tool's error text for another account's holdings or transactions); `test_an_item_outside_a_chosen_items_token_is_not_found_as_the_screens_answer_one` (_account_ok_6, 7, 12, 13, 14 and _portfolio_ok_6, 7, 12, 13, 14: a direct test, notes items 2 and 3, that the refusal is 404 `not-found`, as the screens answer an account or portfolio the user doesn't read, which the test reads from the real routes); `test_a_chosen_items_tokens_positions_are_its_accounts_open_and_closed_rows` (_accounts_of_3, 5, 8, 9, 10, 11: a position's row has no `id`, only `accountId`, so without the fallback a chosen-items token's positions, open and closed, came out empty). Each change was tried first on a scratch copy of the module (notes, item 1) against the two touched files: all 40 failed, the unchanged copy passed.

Standing (import-time: `tool` runs only as the module is imported, building `TOOLS`; its result is pinned by `test_the_tools_are_s10_9_5s_with_their_arguments_and_the_whole_households_marked`: the twelve tools of S10.9.5 in order, each under its own name, the six whole-household ones marked and only they, two tools whole as `Tool`s and as `tools/list` answers them; it fails on every one of the 15 in a scratch copy, where the change is in force at import):
- `moolakata.mcp.x_tool__mutmut_1`, `_2`, `_3`, `_4`, `_5`, `_6`, `_7`, `_8`, `_10`, `_11`, `_12`, `_13`, `_14`, `_15`, `_16` — standing: import-time, marked.

Proof: `EpiphanySoft/MoolaKata:47453207865`, killed 25 of 25 (the 25 above; the 15 standing left out of the names, since the mark means mutmut no longer makes them), about 58 minutes.

Doubts:
1. _account_ok and _portfolio_ok's status and code (the ten in the direct test): `_call` answers a tool's Problem with its detail alone, so no MCP caller sees the 404 or `not-found` (notes item 3). Killed as the rule that the item isn't found to the token, as on the screens; also `remove:` if judged otherwise: the status and code could be any, or the refusal a plain message.
2. The proof ran on a names file of the 25 killed (`lanes/l15-b30-proof.names`) rather than `batch-30.names`, the 15 `tool` changes no longer being generated.

## Batch 31

Files: `web/server/tests/test_mcp.py`.

Counts (27): killed 21, standing 0, queued 6, bug 0, still left 0.

Killed by: `test_without_a_bearer_token_a_call_is_refused_saying_what_is_needed` (_who_11: S10.9.1, S10.9.6, a live token under another scheme of the same length, `Digest <secret>`, is refused; 31, 39, 40: the 401's code `token-refused`; 32, 41 to 43: its words, which say where a token comes from; 47: the challenge exactly `Bearer realm="MoolaKata MCP"`, RFC 6750's scheme, which the older test matched as a search); `test_calls_are_limited_to_60_a_minute_per_token`, extended (52, 55, 56: the 429's code and words, "Too many calls. Try again in a moment."); `test_every_answer_is_a_json_rpc_2_0_response_with_its_requests_id` (_result_1 to 5: S10.9.6, the whole response to a ping, with a number id and a string one); `test_a_tokens_caller_is_never_an_admin_even_on_an_admins_token` (_who_64, 68: S10.9.3, a direct test of `_who` (notes items 2, 3) with the first admin's token: the caller is the admin's user, no session, `admin` False and a bool); `test_a_date_not_of_its_form_is_refused_where_a_tool_reads_it`, extended (_date_3, 9: the refusal is 422, as every refused value is). Each change was tried first on a scratch copy of the module (notes, item 1) against `test_mcp.py`: exactly these 21 failed, the 6 below passed, the unchanged copy passed.

Queued:
- `moolakata.mcp.x__who__mutmut_7` — equivalent: `"AUTHORIZATION"`: Starlette's request headers are looked up in any case (RFC 9110 §5.1, field names are case-insensitive), the real judge (notes, item 18).
- `moolakata.mcp.x__who__mutmut_8` — equivalent: a missing header read as `"XXXX"` in place of `""`: neither starts `bearer `, so both give no token (notes, item 13b).
- `moolakata.mcp.x__who__mutmut_17` — equivalent: no bearer token read as `"XXXX"` in place of `""`: `tokens.find` refuses both (no `mkt_` prefix) without reading anything (notes, item 13b).
- `moolakata.mcp.x__who__mutmut_23` — equivalent: `tokens.find` called with `""` too: it refuses it by its prefix check before reading anything, so the `if raw` gives the same None (see doubt 2).
- `moolakata.mcp.x__who__mutmut_45` — equivalent: `"www-authenticate"`: Starlette writes every response header name in lower case, so the bytes on the wire are the same (checked: `JSONResponse(headers=…).raw_headers`).
- `moolakata.mcp.x__who__mutmut_46` — equivalent: `"WWW-AUTHENTICATE"`, the same.

Proof: `EpiphanySoft/MoolaKata:47461380935`, killed 21, survived 6 (the six queued), about 31 minutes.

Doubts:
1. _who_64, 68 (the caller's `admin`): no tool of S10.9.5 reads `caller.admin` today, so neither change differs through `/mcp`; killed by the direct test as S10.9.3's rule (a token never reaches Settings), the caller being an admin's. 64 (`None`) is killed by `admin is False`: `Caller.admin` is a bool, and a None would reach `categories`' `merge=c.admin and not fixed` as null. If a token caller's `admin` being falsy is judged enough, 64 moves to `equivalent:`.
2. _who_23: queued `equivalent:` rather than `remove:`, since notes item 22 keeps a second guard; but this one can't be tested directly without standing in for `tokens.find` (notes item 6), whose own prefix check makes it unreachable. If it's judged a guard restating another, it is `remove:` (or kept per item 22, untestable).
3. _date_3, 9: `_date`'s refusal is reached by no call (its tool's schema, `_invalid`, refuses a malformed date first, and `_call` reads only a Problem's words), so per notes item 3 also `remove:` if judged otherwise: the `try` could go, or its status be any.

## Batch 32

Files: `web/server/tests/test_mcp.py`.

Counts (37): killed 37, standing 0, queued 0, bug 0, still left 0.

Killed by: `test_the_tools_are_s10_9_5s_with_their_arguments_and_the_whole_households_marked` (batch 30's, written after the round's records: its whole `tools/list` entries for two tools catch all 16 of `_tools_list`, 5 to 31); `test_a_call_without_arguments_takes_none` (_call_6, 8: MCP's `arguments` may be left out); `test_a_call_missing_several_arguments_is_told_each_it_needs` (25: "needs_two needs a, b."; no tool of S10.9.5 needs two, so the test adds one to `TOOLS` with `monkeypatch.setitem`, see doubt 2); `test_a_chosen_items_token_reads_only_its_items`, extended (34, 35: the whole-household refusal's words exactly, which it matched only on "chosen"); `test_each_call_is_recorded_in_activity_as_the_users_own_through_mcp` (48: the feed's entry is the token's user's, actorId and name, its text; 50, 56, 60, 61: its `via` `mcp`, which the feed sends; 49, 55: the row's `ownerId`, read from the database, see doubt 1); `test_a_tools_answer_is_its_result_as_exact_json_text_and_not_an_error` (74 to 82: the result's keys, its one text content of type `text`, the text exact JSON, S13.8.2, a balance `0.00`). Each change was tried first on a scratch copy of the module (notes, item 1) against `test_mcp.py`: all 37 failed, the unchanged copy passed.

Bug found beside the batch (not a survivor, not counted): `test_a_tools_structured_content_is_the_same_exact_json_as_its_text`, `xfail(strict=True, reason="mutation bug: structuredContent carries a Decimal as its internal mark, not a number")`. `/mcp` answers a `tools/call` with a plain `JSONResponse(_result(id_, out))`, so the `structuredContent` sends each Decimal as exactjson's internal marked string (`"\u0000<token>#0.00"` for an account's balance) where S13.8.2.3 says MCP's JSON goes through the exact encoder (a number literal `0.00`). The text content is right (`exactjson.dumps`). For the coordinator to file.

Proof: `EpiphanySoft/MoolaKata:47466063912`, killed 37 of 37, about 23 minutes.

Doubts:
1. _call_49, 55 (`owner=None` or left out): the entry stays visible to the user through `actorId` (Activity's view reads actor or owner), so only the row read tells them apart. Killed as the who-column rule (notes, item 13a: an entry is its token's user's own, S10.8 "those they made or own"); if `ownerId` is judged not a who-column here, both move to `equivalent:`.
2. _call_25 (the ", " joining missing arguments): reached only by a tool needing two arguments, which S10.9.5 has none of; killed by the direct test with an added tool (notes, items 2, 3), and also `shape:` if judged otherwise (today at most one is missing).
3. _call_50, 56, 60, 61 (`via`): pinned through the feed, which sends `via`; the Activity screen shows it only for an entry without a person (`host`), so if `via` on a person's entry is judged unread, they move to `equivalent:`.

Filed (coordinator): the structuredContent bug is MojoKata/MoolaKata#823, now named in its xfail reason.

## Batch 33

Files: `web/server/tests/test_mcp.py`, `web/server/tests/test_middleware.py`.

Counts (38): killed 27, standing 0, queued 11, bug 0, still left 0.

Killed by: `test_params_name_or_arguments_of_the_wrong_type_are_invalid_params`, extended with its words (_params_wrong_2, 3, 15, 16: S10.9.6, the -32602's message, "params is an object." or "arguments is an object."); `test_an_argument_exactly_at_its_bound_is_taken` (_invalid_19, 22, 25: `limit` 1 and 500, a 200-character `payee`); `test_a_call_from_the_servers_own_origin_is_answered_and_from_another_refused` (_origin_ok_10, 12: S10.9.6, only another site's Origin is refused; the server's own is answered, the same host under http refused); `test_tls_mode_believes_no_forwarded_header_even_from_a_listed_proxy` (ClientAddress.__call___1, 2: S13.3); `test_a_websockets_client_is_the_forwarded_one_as_a_requests_is` (8, 9; see doubt 2); `test_the_first_forwarded_proto_and_host_are_taken_and_none_leaves_the_requests_own` (45, 47, 49, 53, 62, 63, 77, 78); `test_a_hop_or_peer_that_isnt_an_address_is_never_a_trusted_proxy` (_is_trusted_3: S13.3, the right-most hop not a trusted proxy is the client, "unknown" included); `test_a_refusal_before_the_app_carries_its_bodys_length` (_send_problem_20, 22: header names read in any case, RFC 9110 §5.1); `test_a_requests_confirmations_are_the_codes_its_header_lists` (Confirmations.__call___22, 25, 29: S2.8.2, a direct test of the middleware; see doubt 3). Each change was tried first on a scratch copy of the module (notes, item 1) against the touched file: exactly these 27 failed, the 11 below passed, the unchanged copy passed.

Queued:
- `moolakata.mcp.x__origin_ok__mutmut_4` — equivalent: `"ORIGIN"`: Starlette's request headers are looked up in any case (RFC 9110 §5.1), as batch 31's `_who_7`.
- `moolakata.mcp.x__origin_ok__mutmut_13` — equivalent: `"HOST"`, the same.
- `moolakata.mcp.x__origin_ok__mutmut_9` — equivalent: no Host read as None: differs only for a request without a Host header carrying the Origin `scheme://None`; every browser sends Host, and lower-cases an origin's host, so no web page (what S10.9.6 guards against) can send it; any other client can pass the check by sending a matching Host (see doubt 1).
- `moolakata.mcp.x__origin_ok__mutmut_11` — equivalent: `get('host', )`, the same as 9.
- `moolakata.mcp.x__origin_ok__mutmut_14` — equivalent: no Host read as `"XXXX"`: only for data equal to the placeholder (notes, item 13b), or the Origin `scheme://` with no Host, which no browser sends.
- `moolakata.middleware.x__send_problem__mutmut_21` — equivalent: `b"CONTENT-LENGTH"`: h11 frames by the name read in any case and writes it as given; every HTTP reader reads field names in any case (RFC 9110 §5.1), and HTTP/2's h2 lower-cases it (notes, item 18).
- `moolakata.middleware.xǁClientAddressǁ__call____mutmut_25` — equivalent: `"LATIN-1"`: Python's codec lookup ignores case, the same codec.
- `moolakata.middleware.xǁClientAddressǁ__call____mutmut_96` — equivalent: `"LATIN-1"`, the same.
- `moolakata.middleware.xǁConfirmationsǁ__call____mutmut_28` — equivalent: `"LATIN-1"`, the same.
- `moolakata.middleware.xǁClientAddressǁ__call____mutmut_52` — equivalent: no X-Forwarded-Proto read as `"XXXX"` in place of `""`: neither is http or https, so the scheme is left alone either way.
- `moolakata.middleware.xǁClientAddressǁ__call____mutmut_60` — equivalent: unread value: the forwarded client's port, 0 or 1; nothing reads a client's port (no `client.port` or `client[1]` in `src/`).

Proof: `EpiphanySoft/MoolaKata:47469557914`, killed 27, survived 10, not run 1 (`Confirmations.__call___28`, queued `equivalent:` above, so nothing is left to prove: every API test reaches `Confirmations`, see notes item 28), about 70 minutes.

Doubts:
1. _origin_ok_9, 11 (and 14): queued `equivalent:` rather than killed with a direct test sending Origin `http://None` and no Host, which reads like naming data after the change (notes, item 13b). If a no-Host request is judged a case to pin ("a request naming no host matches no origin"), a direct test of `_origin_ok` kills 9 and 11.
2. ClientAddress 8, 9 (`"websocket"`): the app has no websocket route, so a websocket from a proxy is refused either way; killed by the direct test as S13.3's rule for every connection, and also `remove:` if judged otherwise (the type check could be `http` alone). Likewise 62, 63 (`"http"` taken from X-Forwarded-Proto): in proxy mode the listener is plain, so the scope's scheme is already `http` and taking `http` changes nothing reached; killed by the direct test (a scope whose scheme is `https`, as the existing forwarded-host test uses), also `remove:` if judged otherwise.
3. Confirmations_22 (`b"XXXX"` for a missing header): killed by asserting the whole confirmed set of a request without the header (empty), not by naming data `XXXX`; through the API it differs only for a check whose code is `XXXX` (notes, item 13b), so it moves to `equivalent:` if the set itself is judged unread.

## Batch 34

Files: `web/server/tests/test_middleware.py`.

Counts (22): killed 13, standing 0, queued 9, bug 0, still left 0.

Killed by: `test_changes_need_the_apps_own_origin`, extended with its words (OriginCheck.__call___48, 55, 56, 57: S13.7.4, the 403's detail "This request did not come from MoolaKata's own page."); `test_a_change_whose_scope_names_no_scheme_is_checked_against_http` (OriginCheck 40, 41: a direct test, notes items 2, 3, an ASGI scope without `scheme` is http, the ASGI spec's default: `http://` origin answered, `https://` refused); `test_a_response_started_without_headers_still_carries_the_security_headers` (SecurityHeaders.__call___20, 22: S13.7.7, a response start with no `headers` key, which ASGI allows, gets the CSP and the common headers; names compared in any case); `test_a_websocket_from_outside_the_ranges_never_reaches_the_app` (AddressRanges.__call___7, 8: S16.14, a direct test with a websocket scope); `test_a_statement_sent_by_the_connector_is_held_to_the_imports_size_and_others_to_uploads` (BodyLimit.limit_for_14, 15: S13.7.6, S16.8, with the import and upload limits different); `test_an_upload_without_a_session_cookie_is_no_ones_whatever_the_lookup_says` (BodyLimit._caller_10: S13.7.6, a second guard kept and tested directly, notes item 22, with an injected `session_user` that answers any token: no cookie is 401 `not-signed-in`, the lookup never asked). Each change was tried first on a scratch copy of the module (notes, items 1, 30) against `test_middleware.py`: exactly these 13 failed, the 9 below passed, the unchanged copy passed and a deliberately broken one failed.

Queued:
- `moolakata.middleware.xǁSecurityHeadersǁ__call____mutmut_32` — equivalent: `b"CONTENT-SECURITY-POLICY"`: written as given by h11 and lower-cased by h2, read in any case by every HTTP reader (RFC 9110 §5.1), as batch 33's `_send_problem_21` (notes, item 18); nothing in the app reads it after.
- `moolakata.middleware.xǁAddressRangesǁ__call____mutmut_1` — shape: `or` for `and` differs only for an HTTP or websocket scope with no client address (ASGI allows None, e.g. a Unix socket), where the code passes it to the app and the change fails on `scope["client"][0]`. The app is served only on TCP (`listener.hypercorn_config` binds `config.bind`; the host commands' Unix-socket app, `host.create_host_app`, has no AddressRanges), so nothing makes that shape (see doubt 1).
- `moolakata.middleware.xǁOriginCheckǁ__call____mutmut_18` — equivalent: `"LATIN-1"`: Python's codec lookup ignores case, as batch 33's.
- `moolakata.middleware.xǁOriginCheckǁ__call____mutmut_27` — equivalent: no Host read as None: differs only for a request without a Host header and the Origin `scheme://` or `scheme://None`, which no browser sends (it always sends Host); as batch 33's `_origin_ok_9`.
- `moolakata.middleware.xǁOriginCheckǁ__call____mutmut_29` — equivalent: `get(b"host", )`, the same as 27.
- `moolakata.middleware.xǁOriginCheckǁ__call____mutmut_32` — equivalent: no Host read as `"XXXX"`: only for data equal to the placeholder (notes, item 13b), or the Origin `scheme://` with no Host, as 27; batch 33's `_origin_ok_14`.
- `moolakata.middleware.xǁBodyLimitǁ_token__mutmut_4` — equivalent: no cookie loaded as `None`: `SimpleCookie.load(None)` raises AttributeError, which the `except` turns into no session, the same None that `""` gives.
- `moolakata.middleware.xǁBodyLimitǁ_token__mutmut_6` — equivalent: `get(b"cookie", )`, the same as 4.
- `moolakata.middleware.xǁBodyLimitǁ_token__mutmut_9` — equivalent: no cookie loaded as `"XXXX"`: a bare name is no cookie (`SimpleCookie().load("XXXX")` holds nothing), and the session cookie is `mk_session` (notes, item 13b).

Proof: `EpiphanySoft/MoolaKata:47476524711`, killed 13 of 13 (the 13 above; see doubt 4), about 32 minutes.

Doubts:
1. AddressRanges_1: queued `shape:` rather than `bug:`. A connection with no client address passes the range check (fails open), where `test_an_address_that_isnt_one_is_outside_every_range` refuses a client named by no address. If a no-address connection is judged a case to answer, it is a bug: an xfail test that it reaches only what is open to any address.
2. SecurityHeaders_20, 22 and OriginCheck_40, 41: hypercorn always sends a response's `headers` through and sets a scope's `scheme`, so these differ only for ASGI shapes the server never makes; killed by direct tests of the ASGI spec's defaults (notes, item 3), and also `shape:` if judged otherwise (the default could go).
3. AddressRanges_7, 8 (`"websocket"`): the app has no websocket route, so a websocket is refused either way through the app; killed by the direct test as S16.14's rule for every connection, and also `remove:` if judged otherwise, as batch 33's ClientAddress 8, 9.
4. The proof ran on the 13 killed only (`lanes/l15-b34-proof.names`): the 9 queued survive on functions every API test (SecurityHeaders) or every change (OriginCheck) reaches, so proving them would run the whole test map and risk the memory stop (notes, item 28); the round's records already show them surviving.

Ruling (coordinator): `moolakata.middleware.xǁAddressRangesǁ__call____mutmut_1` is a bug, filed as MojoKata/MoolaKata#831: the range check must fail closed, so a connection with no client address is refused as one from outside the ranges. Stated by `test_a_connection_with_no_client_address_is_outside_every_range`, `xfail(strict=True, reason="#831: …")` (no-address `/ui/api/x` is 404 `not-found`, `/healthz` still answers). On a scratch copy the change doesn't let the test through: it raises on `scope["client"][0]` (None) rather than refusing, so the strict xfail still xfails and `_1` stays surviving. Its name is added to `batch-35.names`, where it is expected to survive. Counts (22): killed 13, standing 0, queued 8, bug 1, still left 0.
- `moolakata.middleware.xǁAddressRangesǁ__call____mutmut_1` — bug: a connection with no client address passes the range check (fails open); `test_a_connection_with_no_client_address_is_outside_every_range` (#831).

## Batch 35

Files: `web/server/tests/test_middleware.py`.

Counts (38): killed 33, standing 0, queued 5, bug 0, still left 0.

Killed by: `test_a_body_exactly_at_its_limit_is_taken_declared_or_counted` (64, 184: S13.7.6, a body as large as its limit is taken, declared or chunked; one byte past is 413); `test_a_body_past_64_kb_to_the_api_needs_a_session_and_one_of_64_kb_doesnt` (89, 92: S13.7.6's "any body past 64 KB", and a length that isn't a number, has its session checked: 401 without one; 64 KB exactly reaches the app); `test_an_upload_holds_its_declared_length_at_once_unless_it_is_counted_as_it_arrives` (122, 125, 126, 129, 131: S13.7.6, the connector's, a link key's and a chunked upload hold 0 before their bytes arrive, a user's and an address's their declared length; each holds what it carried once read); `test_uploads_exactly_at_a_ceiling_are_taken_and_one_byte_past_refused` (136, 145, 200, 201: a user's 100 MB and everyone's 256 MB, here 1000 and 1500, reached exactly, declared or counted, are taken; one byte past is 429 or 503); `test_an_upload_past_its_users_share_as_it_arrives_is_told_to_wait` (223, 224, 229, 231 to 236, 238: the 429 raised while counting, its code, words and `retry-after: 10`, header names compared in any case); `test_an_upload_within_its_declared_length_is_never_refused_for_what_arrives_after_it` (186: another user's upload grows past everyone's ceiling while this one reads no more than it declared; it is still taken); `test_two_uploads_of_one_user_at_once_each_let_go_only_what_it_held` (190, 192, 193, 242, 244, 245, 251, 255: one user's two uploads, the second run whole inside the first's app, real requests through the same `BodyLimit`: when the inner one ends it takes the user's entry with it, and the outer one's reading and ending must work without it; an outer declared byte stays held after the inner ends; nothing is left once both end); `test_a_body_longer_than_its_declared_length_holds_what_it_carried` (198; see doubt 1). Each change was tried first on a scratch copy of the module (notes, items 1, 30) against `test_middleware.py`: exactly these 33 failed, the 5 below passed, the unchanged copy passed and a deliberately broken one failed. The "another upload arriving" in the 186 test is a direct `mw.in_flight` write inside the app, as the existing tests set `in_flight` (see doubt 2).

Queued:
- `moolakata.middleware.xǁBodyLimitǁ__call____mutmut_20` — equivalent: `"LATIN-1"`: Python's codec lookup ignores case, as batch 33's.
- `moolakata.middleware.xǁBodyLimitǁ__call____mutmut_30` — equivalent: no Content-Type read as `"XXXX"` in place of `""`: neither starts `application/octet-stream` or `multipart/`, so `limit_for` gives the same (notes, item 13b).
- `moolakata.middleware.xǁBodyLimitǁ__call____mutmut_77` — equivalent: no Transfer-Encoding read as `"XXXX"`: neither holds `chunked` (notes, item 13b).
- `moolakata.middleware.xǁBodyLimitǁ__call____mutmut_173` — equivalent: `started = None` for `False`: it is read only as `not started`, the same for both.
- `moolakata.middleware.xǁBodyLimitǁ__call____mutmut_237` — equivalent: `b"RETRY-AFTER"`: written as given by h11 and lower-cased by h2, read in any case by every HTTP reader (RFC 9110 §5.1), as batch 33's `_send_problem_21` (notes, item 18).

Proof: `EpiphanySoft/MoolaKata:47480191213`, killed 33 of 33, about 39 minutes, on the 33 killed only (`lanes/l15-b35-proof.names`; see doubt 3).

Doubts:
1. BodyLimit_198 (`seen + declared`): it differs only for a body carrying more than its Content-Length, which h11 and h2 refuse before the app sees it; killed by the direct test as the rule that an upload holds what it carried (notes, item 3), and also `shape:` if judged otherwise.
2. The 186 test stands in for another user's upload arriving by writing `mw.in_flight["user:u2"]` from inside the app (the existing tests set `in_flight` before a call). A real concurrent request reaching that point needs a second request suspended mid-body, more machinery than the rule warrants; if that write is judged stubbing the module's internals (notes, item 6), 186 needs a two-request test like the 190 one.
3. Batch 34's `AddressRanges.__call___1` was added to `batch-35.names` as asked but left out of the proof: its xfail doesn't pass under the change (it raises on `None[0]`), so it survives and would run every API test's map, the memory stop of notes item 28; the round's records already show it surviving. The five queued are left out for the same reason (BodyLimit is on every request).

## Batch 36

Files: `web/server/tests/test_middleware.py`. `middleware.py` is the same on MojoKata main (45edfe7c) as at 849031dd (notes, item 25).

Counts (31): killed 21, standing 0, queued 10, bug 0, still left 0.

Killed by: `test_a_signed_in_requests_log_line_names_its_user` (AccessLog 30, 31, 40, 41, 42: S13.7.9, a request's line is its route, outcome and user id; the first admin's `GET /ui/api/session` through the real app names the admin's id, where each change writes `-` or `None`); `test_a_session_cookie_is_http_only_secure_strict_and_kept_to_ui_for_its_lifetime` (SessionCookie 29: S13.7.1, the cookie's attributes read as a browser reads them, names and SameSite's value in any case, RFC 6265 §5.2, so `XXHttpOnly` is no HttpOnly; 41, 45: the response's own headers kept beside it); `test_signing_out_clears_the_session_cookie_where_it_was_set` (33, 35: the clearing cookie is `mk_session` at `/ui`, matched exactly, empty with Max-Age 0); `test_a_websocket_to_a_locked_server_never_reaches_the_app` (Locked 8, 9: S13.6, a direct test with a websocket scope, locked and starting refused, open reached; see doubt 3); `test_a_records_location_is_its_lists_path_and_id_with_or_without_a_trailing_slash` (location_of 11; see doubt 2); `test_an_answer_naming_no_record_by_its_id_gets_its_lists_location` (location_of 15: an id that is a number or `true` is no record's, where the change raised on joining it; see doubt 2); `test_a_201_started_without_headers_or_ended_without_a_body_part_still_names_its_location` (Created 35, 89, 91: a start with no `headers`; 56, 59: a last body part with no `body`, the ASGI spec's defaults, the body sent exactly); `test_a_201_keeps_its_own_headers_beside_the_location_it_is_given` (92, 93). The SessionCookie, Locked and Created tests run the middleware alone with a small ASGI app, as the file's other direct tests do. Each change was tried first on a scratch copy of the module (notes, items 1, 30) against `test_middleware.py`: exactly these 21 failed, the 10 below passed, the unchanged copy passed and a deliberately broken one failed.

Queued:
- `moolakata.middleware.xǁAccessLogǁ__call____mutmut_13` — equivalent: unread text: the status written for a request the app sent no answer for (it raised; `errors.on_error` answers the 500 outside the log), `None` in place of `0` (notes, item 4; see doubt 1).
- `moolakata.middleware.xǁAccessLogǁ__call____mutmut_14` — equivalent: unread text: the same written as `1`.
- `moolakata.middleware.xǁAccessLogǁ__call____mutmut_32` — equivalent: unread text: the blank written for a request with no signed-in user, `None` in place of `-`.
- `moolakata.middleware.xǁAccessLogǁ__call____mutmut_34` — equivalent: unread text: the same, the default left out.
- `moolakata.middleware.xǁSessionCookieǁ__call____mutmut_34` — equivalent: the clearing cookie's attributes lower-cased: attribute names and SameSite's value are read in any case (RFC 6265 §5.2; RFC 6265bis), and the name `mk_session` and path `/ui` are unchanged (notes, item 18).
- `moolakata.middleware.xǁSessionCookieǁ__call____mutmut_48` — equivalent: `b"SET-COOKIE"`: written as given by h11 and lower-cased by h2, read in any case by every HTTP reader (RFC 9110 §5.1), as batch 33's `_send_problem_21` (notes, item 18).
- `moolakata.middleware.x_location_of__mutmut_3` — equivalent: `json.loads(b"")` raises ValueError, which the `except` turns into the same None; the `if body` restates it.
- `moolakata.middleware.x_location_of__mutmut_8` — equivalent: `made = ""` in place of None: both fail `isinstance(made, str) and made`, so the list is named either way.
- `moolakata.middleware.x_location_of__mutmut_13` — equivalent: `rstrip("XX/XX")` also strips a trailing `X`, and no path the API answers a 201 on ends in one: ids are a prefix, `_` and lower-case base32 (`ids.ALPHABET`), route words are lower case, and no OpenAPI path ends in `X` or `/` (checked).
- `moolakata.middleware.x__reads__mutmut_34` — equivalent: the readers aren't kept, so they are worked out again from the app's OpenAPI document (cached by FastAPI) on each 201: the same list, the same answer; only the work is repeated.

Proof: `EpiphanySoft/MoolaKata:47484175265`, killed 21 of 21, about 50 minutes, on the 21 killed only (`lanes/l15-b36-proof.names`): the 10 queued survive on functions every request reaches (AccessLog, SessionCookie) or every 201 (location_of, `_reads`), so proving them would run the whole test map and risk the memory stop (notes, item 28); the round's records already show them surviving.

Doubts:
1. AccessLog 13, 14: a request whose route raises is logged with status `0`, while the client gets the 500 that `errors.on_error` (in Starlette's ServerErrorMiddleware, outside every middleware here) sends. I queued the placeholder's wording as unread text; if the access line should carry the status the client got (S13.7.9's "outcomes"), that is a bug for the owner: the line would say 500, and a test of a raising route would pin it.
2. location_of 11 (trailing slash) and 15 (an id not text): FastAPI routes have no trailing slash (a POST to one is redirected, never a 201) and every id is text, so neither differs through a real 201; killed by direct tests of `location_of`'s rule (notes, items 2, 3), and also `shape:` if judged otherwise (the `rstrip` and the `isinstance` could go).
3. Locked 8, 9 (`"websocket"`): the app has no websocket route, so a websocket is refused either way through the app; killed by the direct test as S13.6's rule for every connection, and also `remove:` if judged otherwise, as batch 33's ClientAddress 8, 9 and batch 34's AddressRanges 7, 8.
4. AccessLog 32, 34 (`-` for no user) are queued as unread text, though batch 25 pinned the log line's layout (its doubt 1); if the access line's blank is judged part of that layout, a test of an anonymous request's line kills both.

Lane totals (batches 19 to 36, 606 survivors): killed 480, standing 15, queued 110, bug 1, still left 0. Proof pending (memory): none.
