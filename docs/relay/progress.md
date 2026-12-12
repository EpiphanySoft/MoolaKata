# Lane 31 progress (H1.29 #644, store, closing-run survivors)

## Batch 1

Files: none (every change in `_tax_book`, `_grants`, `_child`, `_admin`, `_access_member`, `_root_body`, `_person`, `_not_receiving` is a case-only change to SQL text, or to a table's name passed to a helper that builds SQL from it).

Counts (44): killed 0, standing 0, queued 44, bug 0, still left 0.

Queued (44):
- `x__tax_book__mutmut_4`: equivalent: SQL reads names in any case (`body = _root_body("taxbook")` names the same `TaxBookEffective` and `TaxBookShareEffective` views).
- `x__tax_book__mutmut_5`: equivalent: SQL reads names in any case (`body = _root_body("TAXBOOK")` names the same `TaxBookEffective` and `TaxBookShareEffective` views).
- `x__tax_book__mutmut_22`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('B.ID', 'f."userId"', '1', '1', '1', '1', '1')}\n"`).
- `x__tax_book__mutmut_24`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('b.id', 'f."userid"', '1', '1', '1', '1', '1')}\n"`).
- `x__tax_book__mutmut_25`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('b.id', 'F."USERID"', '1', '1', '1', '1', '1')}\n"`).
- `x__tax_book__mutmut_36`: equivalent: SQL reads its words and names in any case (`'JOIN "TAXBOOKFILEREFFECTIVE" AS F ON F."BOOKID" = B.ID AND NOT F."EFF`).
- `x__tax_book__mutmut_39`: equivalent: SQL reads its words and names in any case (`'AND F."ACCEPTEDAT" IS NOT NULL\n'`).
- `x__tax_book__mutmut_41`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = f."userid" and u.local\n'`).
- `x__tax_book__mutmut_42`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = F."USERID" AND U.LOCAL\n'`).
- `x__tax_book__mutmut_45`: equivalent: SQL reads its words and names in any case (`'WHERE NOT B."EFFECTIVEDELETED"'`).
- `x__grants__mutmut_12`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = S."USERID"\nWHERE NOT S."EFFEC`).
- `x__child__mutmut_16`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('c.id', 'p."userid"', *_INHERITED)}"`).
- `x__admin__mutmut_7`: equivalent: SQL reads its words and names in any case (`src, live = _src(table, "T")`).
- `x__admin__mutmut_23`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('T.ID', 'a."userId"', '1', '1', '1', '1', '0')}\nFROM`).
- `x__admin__mutmut_25`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t.id', 'a."userid"', '1', '1', '1', '1', '0')}\nFROM`).
- `x__access_member__mutmut_12`: equivalent: SQL reads its words and names in any case (`"AND G.ACTIVE\n"`).
- `x__access_member__mutmut_14`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = m."userid" and u.local\n'`).
- `x__access_member__mutmut_15`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = M."USERID" AND U.LOCAL\n'`).
- `x__access_member__mutmut_18`: equivalent: SQL reads its words and names in any case (`'WHERE NOT M."EFFECTIVEDELETED"'`).
- `x__root_body__mutmut_17`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('T.ID', 't."ownerId"', '1', '1', '1', '1', '1')}\n"`).
- `x__root_body__mutmut_20`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t.id', 'T."OWNERID"', '1', '1', '1', '1', '1')}\n"`).
- `x__root_body__mutmut_42`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('T.ID', 'g."userId"', *(f'g.{p}' for p in PERMISSIONS)`).
- `x__person__mutmut_3`: equivalent: SQL reads its words and names in any case (`'u."personid" = p.id\n'`).
- `x__person__mutmut_7`: equivalent: SQL reads its words and names in any case (`'  OR (U."USERID" = P."OWNERID" AND NOT EXISTS (\n'`).
- `x__person__mutmut_9`: equivalent: SQL reads its words and names in any case (`'    select 1 from "usereffective" as x where x."personid" = p.id\n'`).
- `x__person__mutmut_12`: equivalent: SQL reads its words and names in any case (`'    and not x."effectivedeleted" and x."linkid" is null))'`).
- `x__person__mutmut_13`: equivalent: SQL reads its words and names in any case (`'    AND NOT X."EFFECTIVEDELETED" AND X."LINKID" IS NULL))'`).
- `x__person__mutmut_33`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'U."USERID"', '1', '1', '1', '1', f'({own})')}`).
- `x__person__mutmut_42`: equivalent: SQL reads its words and names in any case (`'  or u."userid" in (select "userid" from "accessadmin"))\n'`).
- `x__person__mutmut_63`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('P.ID', 'u."userId"', '0', '0', '0', '0', '0')}\n"`).
- `x__person__mutmut_65`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'u."userid"', '0', '0', '0', '0', '0')}\n"`).
- `x__person__mutmut_73`: equivalent: SQL reads its words and names in any case (`'from "personeffective" as p\njoin "accessuser" as u on u.local\n'`).
- `x__person__mutmut_76`: equivalent: SQL reads its words and names in any case (`'where not p."effectivedeleted" and not p.private'`).
- `x__person__mutmut_77`: equivalent: SQL reads its words and names in any case (`'WHERE NOT P."EFFECTIVEDELETED" AND NOT P.PRIVATE'`).
- `x__person__mutmut_94`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('P.ID', 's."userId"', '0', '0', '0', '0', '0')}\n"`).
- `x__person__mutmut_109`: equivalent: SQL reads names in any case (`f'JOIN (\n{_grants("PERSON")}\n) AS s ON s."targetId" = p.id\n'` names the same `PersonShareEffective` view).
- `x__person__mutmut_132`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'A."USERID"', '0', '0', '0', '0', '0')}\n"`).
- `x__person__mutmut_142`: equivalent: SQL reads its words and names in any case (`'join "giftplanreceiverseffective" as r on r."personid" = p.id '`).
- `x__person__mutmut_143`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANRECEIVERSEFFECTIVE" AS R ON R."PERSONID" = P.ID '`).
- `x__person__mutmut_145`: equivalent: SQL reads its words and names in any case (`'and not r."effectivedeleted"\n'`).
- `x__person__mutmut_146`: equivalent: SQL reads its words and names in any case (`'AND NOT R."EFFECTIVEDELETED"\n'`).
- `x__person__mutmut_148`: equivalent: SQL reads its words and names in any case (`'join "giftplanaccess" as a on a."targetid" = r."planid"\n'`).
- `x__person__mutmut_149`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANACCESS" AS A ON A."TARGETID" = R."PLANID"\n'`).
- `x__not_receiving__mutmut_2`: equivalent: SQL reads its words and names in any case (`"not exists (\n"`).

No proof: nothing counted killed in CI (notes 20); a scratch-copy trial of every change against `test_access.py` showed each surviving, as the run did.

Doubts: none beyond the closing summary's.

## Batch 2

Files: none (every change in `_gift_plan` is a case-only change to SQL text, or to a table's name passed to a helper that builds SQL from it).

Counts (27): killed 0, standing 0, queued 27, bug 0, still left 0.

Queued (27):
- `x__gift_plan__mutmut_14`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('P.ID', 'u."userId"', *giver)}\n"`).
- `x__gift_plan__mutmut_16`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'u."userid"', *giver)}\n"`).
- `x__gift_plan__mutmut_17`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'U."USERID"', *giver)}\n"`).
- `x__gift_plan__mutmut_19`: equivalent: SQL reads its words and names in any case (`'from "giftplaneffective" as p\n'`).
- `x__gift_plan__mutmut_22`: equivalent: SQL reads its words and names in any case (`'join "giftplangiverseffective" as g on g."planid" = p.id and not g."e`).
- `x__gift_plan__mutmut_23`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANGIVERSEFFECTIVE" AS G ON G."PLANID" = P.ID AND NOT G."E`).
- `x__gift_plan__mutmut_25`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = g."userid" and u.local\n'`).
- `x__gift_plan__mutmut_32`: equivalent: SQL reads its words and names in any case (`f'WHERE NOT p."effectiveDeleted" AND {_not_receiving("P.ID", "u")}'`).
- `x__gift_plan__mutmut_34`: equivalent: SQL reads its words and names in any case (`f'WHERE NOT p."effectiveDeleted" AND {_not_receiving("p.id", "U")}'`).
- `x__gift_plan__mutmut_42`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('P.ID', 'u."userId"', *giver)}\n"`).
- `x__gift_plan__mutmut_47`: equivalent: SQL reads its words and names in any case (`'from "giftplaneffective" as p\n'`).
- `x__gift_plan__mutmut_48`: equivalent: SQL reads its words and names in any case (`'FROM "GIFTPLANEFFECTIVE" AS P\n'`).
- `x__gift_plan__mutmut_50`: equivalent: SQL reads its words and names in any case (`'join "giftplangroupseffective" as g on g."planid" = p.id and not g."e`).
- `x__gift_plan__mutmut_51`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANGROUPSEFFECTIVE" AS G ON G."PLANID" = P.ID AND NOT G."E`).
- `x__gift_plan__mutmut_53`: equivalent: SQL reads its words and names in any case (`'join "accessmember" as m on m."groupid" = g."groupid"\n'`).
- `x__gift_plan__mutmut_54`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSMEMBER" AS M ON M."GROUPID" = G."GROUPID"\n'`).
- `x__gift_plan__mutmut_56`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = m."userid"\n'`).
- `x__gift_plan__mutmut_57`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = M."USERID"\n'`).
- `x__gift_plan__mutmut_63`: equivalent: SQL reads its words and names in any case (`f'WHERE NOT p."effectiveDeleted" AND {_not_receiving("P.ID", "u")}'`).
- `x__gift_plan__mutmut_82`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('P.ID', 'u."userId"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift_plan__mutmut_84`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'u."userid"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift_plan__mutmut_85`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('p.id', 'U."USERID"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift_plan__mutmut_92`: equivalent: SQL reads its words and names in any case (`'from "giftplaneffective" as p\n'`).
- `x__gift_plan__mutmut_95`: equivalent: SQL reads its words and names in any case (`'join "giftplanreaderseffective" as r on r."planid" = p.id and not r."`).
- `x__gift_plan__mutmut_96`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANREADERSEFFECTIVE" AS R ON R."PLANID" = P.ID AND NOT R."`).
- `x__gift_plan__mutmut_105`: equivalent: SQL reads its words and names in any case (`f'WHERE NOT p."effectiveDeleted" AND {_not_receiving("P.ID", "u")}'`).
- `x__gift_plan__mutmut_107`: equivalent: SQL reads its words and names in any case (`f'WHERE NOT p."effectiveDeleted" AND {_not_receiving("p.id", "U")}'`).

No proof: nothing counted killed in CI (notes 20); a scratch-copy trial of every change against `test_access.py` showed each surviving, as the run did.

Doubts: none beyond the closing summary's.
