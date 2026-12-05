# Relay progress: settling mutation survivors, lane 24

Batches 1 to 11 of area store (docs/relay/batch-N.txt; the area's batches are numbered across lanes 24 to 26): `moolakata/store/access_views.py`; whole functions of about 40 survivors, a function with more a batch of its own, 360 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_leaks.py` (seven tests, on the module's `household` world; no stubs).

Counts (38): killed 18 (6 proven, 12 killed (local), proof pending: memory), standing 0, queued 20, bug 0, still left 0.

Killed (18): `access_table` 20, 22, 23, 26, 32, 34 (the selectable's key, text keys and boolean
permissions read back as True/False); `has_view` 9, 10 (john's session reads only the account
share that reaches him), 14 (admin data: admins read it all, john none); `_cols` 12, 15, 16 (a
miscount refused); `_per_user` 9, 10 (a per-user row is (1,1,0,0,1); one declared configurable
gives `configurable`); `_access_user` 3, 5, 6 and `_access_member` 3 (the base views' column
names, by `PRAGMA table_info`: a raw read by name sees the alias's case).

Also queued beside a kill (notes 3), not counted again:
- `x_access_table__mutmut_20/22/23/26/32/34`: shape: no caller reads the selectable's key or column types: `access.perms`, `listing` and `holders_of` wrap each permission in `bool()`, `scoping._held` tests truthiness; the declared key and Boolean are what they could rely on instead.
- `x__cols__mutmut_12/15/16`: shape: every caller passes all seven values; `strict` refuses a miscount only a code change could make (a short view would also fail `schema_check`'s seven-columns check).
- `x__per_user__mutmut_9`: shape: no table is declared per-user and configurable (`Connection`, the one schema.md §7.1 names, is written by hand through `_per_user_body`), so `Seen.per_user(configurable=)` and `_per_user`'s `cfg` branch are never True; `_per_user` and `_per_user_body` repeat each other.

Queued (20):
- `x__root__mutmut_3`: remove: `_root_body`'s `share` is never read (a root's grants come from its `<Table>Share`, named from the table in `_grants`), so `_root`'s and `_tax_book`'s share arguments go nowhere.
- `x__grants__mutmut_11`: equivalent: SQL reads its words and names in any case (lowercased join and filter; no output name changes).
- `x__grants__mutmut_14`: equivalent: SQL reads its words in any case (`union all`).
- `x__grants__mutmut_16`: equivalent: SQL reads its words and names in any case.
- `x__grants__mutmut_17`: equivalent: SQL reads its words and names in any case (alias `M`, columns uppercased; no AS name changes).
- `x__child__mutmut_7`: equivalent: SQL reads names in any case (alias `C`).
- `x__child__mutmut_14`: equivalent: SQL reads names in any case (`C.ID`; its AS "targetId" stays).
- `x__child__mutmut_17`: equivalent: SQL reads names in any case (`P."USERID"`; its AS "userId" stays).
- `x__per_user__mutmut_7`: equivalent: SQL reads names in any case (alias `T`).
- `x__per_user__mutmut_28`: equivalent: SQL reads names in any case (`T.ID`; its AS stays).
- `x__admin__mutmut_26`: equivalent: SQL reads names in any case (`A."USERID"`; its AS stays).
- `x__access_user__mutmut_8`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_user__mutmut_9`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_member__mutmut_5`: equivalent: SQL reads its words and names in any case (the FROM).
- `x__access_member__mutmut_6`: equivalent: SQL reads its words and names in any case (the FROM, alias `M`).
- `x__access_member__mutmut_8`: equivalent: SQL reads its words and names in any case (the group join).
- `x__access_member__mutmut_9`: equivalent: SQL reads its words and names in any case (the group join).
- `x__access_member__mutmut_11`: equivalent: SQL reads its words in any case (`and g.active`).
- `x__access_member__mutmut_17`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_admin__mutmut_2`: equivalent: SQL reads its words and names in any case, and a bare column's view name is its source's (`userId` from AccessMember, checked with `PRAGMA table_info`), so even the view's column keeps its name.

The equivalents could take `# pragma: no mutate` as `_activity`'s case-only lines did; that's a mark, so queued.

Proof: `EpiphanySoft/MoolaKata:47451823501`: killed 6, not run 32. Its one mutate job (store.n-1, job 145471942648) stopped on memory ("12.0 GB past the 12 GB limit") at `has_view`'s first change, which every test reaches (every scoped query asks it); the six `access_table` changes before it show killed, everything after it not run. Per notes 23, not re-run.

Proof pending: memory (12, each killed in a scratch-copy trial of every batch change against the new tests, which also showed the 20 queued ones surviving):
`x_has_view__mutmut_9`, `x_has_view__mutmut_10`, `x_has_view__mutmut_14`, `x__cols__mutmut_12`, `x__cols__mutmut_15`, `x__cols__mutmut_16`, `x__per_user__mutmut_9`, `x__per_user__mutmut_10`, `x__access_user__mutmut_3`, `x__access_user__mutmut_5`, `x__access_user__mutmut_6`, `x__access_member__mutmut_3`. Only the three `has_view` ones reach every test; the other nine were left unrun by the stop and would prove in an ordinary run without them.

Doubts for the coordinator:
1. The base views' column-name test (`test_the_base_views_name_their_columns_as_every_rule_reads_them`) kills changes that only change case of an AS name. No reader in src reads those views raw by name (every view matches in any case); I counted them killed because the view's columns are its schema (as `schema_check` pins the `<Table>Access` views' seven), and a raw read by name would see the other case. If you'd rather they were `equivalent:`, drop that test and move the four.
2. `test_a_per_user_view_declared_configurable_gives_its_user_configurable` calls private `_per_user` directly (notes 2, 3) and runs its SELECT on the household's Tag table.
