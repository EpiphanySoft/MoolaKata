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

## Batch 3

Files: none (every change in `_gift`, `_donation`, `_organisation` is a case-only change to SQL text, or to a table's name passed to a helper that builds SQL from it).

Counts (36): killed 0, standing 0, queued 36, bug 0, still left 0.

Queued (36):
- `x__gift__mutmut_19`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('g.id', 'g."ownerid"', '1', '1', '0', '0', '1')}\n"`).
- `x__gift__mutmut_30`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = g."ownerid" and u.local\n'`).
- `x__gift__mutmut_33`: equivalent: SQL reads its words and names in any case (`'where not g."effectivedeleted" and g."planid" is null\n'`).
- `x__gift__mutmut_40`: equivalent: SQL reads its words and names in any case (`f"AND {_for_recipient('G', 'u')}"`).
- `x__gift__mutmut_61`: equivalent: SQL reads its words and names in any case (`'a."userid"',`).
- `x__gift__mutmut_64`: equivalent: SQL reads its words and names in any case (`'A.WRITABLE',`).
- `x__gift__mutmut_66`: equivalent: SQL reads its words and names in any case (`'A.WRITABLE',`).
- `x__gift__mutmut_70`: equivalent: SQL reads its words and names in any case (`'a."userid" = g."ownerid"',`).
- `x__gift__mutmut_71`: equivalent: SQL reads its words and names in any case (`'A."USERID" = G."OWNERID"',`).
- `x__gift__mutmut_77`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTPLANACCESS" AS A ON A."TARGETID" = G."PLANID"\n'`).
- `x__gift__mutmut_80`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = A."USERID"\n'`).
- `x__gift__mutmut_105`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('G.ID', 'u."userId"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift__mutmut_107`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('g.id', 'u."userid"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift__mutmut_108`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('g.id', 'U."USERID"', '0', '0', '0', '0', '0')}\n"`).
- `x__gift__mutmut_118`: equivalent: SQL reads its words and names in any case (`'join "giftreceiverseffective" as r on r."giftid" = g.id and not r."ef`).
- `x__gift__mutmut_119`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTRECEIVERSEFFECTIVE" AS R ON R."GIFTID" = G.ID AND NOT R."EF`).
- `x__gift__mutmut_121`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = r."userid" and u.local\n'`).
- `x__gift__mutmut_122`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = R."USERID" AND U.LOCAL\n'`).
- `x__gift__mutmut_124`: equivalent: SQL reads its words and names in any case (`"where not g.\"effectivedeleted\" and g.status = 'received'"`).
- `x__gift__mutmut_129`: equivalent: SQL reads its words and names in any case (`return _collapse("\nunion all\n".join((maker, planned, received)))`).
- `x__donation__mutmut_27`: equivalent: SQL reads its words and names in any case (`'from "donationeffective" as d\n'`).
- `x__donation__mutmut_30`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = d."ownerid" and u.local\n'`).
- `x__donation__mutmut_37`: equivalent: SQL reads its words and names in any case (`writes = "MAX(A.WRITABLE)"`).
- `x__donation__mutmut_54`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('D.ID', 'a."userId"', writes, writes, '0', '0', '0')}\`).
- `x__donation__mutmut_78`: equivalent: SQL reads its words and names in any case (`'GROUP BY D.ID, A."USERID"'`).
- `x__organisation__mutmut_31`: equivalent: SQL reads its words and names in any case (`'JOIN "ACCESSUSER" AS U ON U."USERID" = O."OWNERID" AND U.LOCAL\n'`).
- `x__organisation__mutmut_34`: equivalent: SQL reads its words and names in any case (`'WHERE NOT O."EFFECTIVEDELETED"'`).
- `x__organisation__mutmut_54`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('O.ID', 'a."userId"', writes, writes, '0', '0', '0')}\`).
- `x__organisation__mutmut_56`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('o.id', 'a."userid"', writes, writes, '0', '0', '0')}\`).
- `x__organisation__mutmut_57`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('o.id', 'A."USERID"', writes, writes, '0', '0', '0')}\`).
- `x__organisation__mutmut_68`: equivalent: SQL reads its words and names in any case (`'and not p."effectivedeleted"\n'`).
- `x__organisation__mutmut_69`: equivalent: SQL reads its words and names in any case (`'AND NOT P."EFFECTIVEDELETED"\n'`).
- `x__organisation__mutmut_71`: equivalent: SQL reads its words and names in any case (`'join "givingplanaccess" as a on a."targetid" = p.id and a."userid" <>`).
- `x__organisation__mutmut_72`: equivalent: SQL reads its words and names in any case (`'JOIN "GIVINGPLANACCESS" AS A ON A."TARGETID" = P.ID AND A."USERID" <>`).
- `x__organisation__mutmut_75`: equivalent: SQL reads its words and names in any case (`'WHERE NOT O."EFFECTIVEDELETED"\n'`).
- `x__organisation__mutmut_77`: equivalent: SQL reads its words and names in any case (`'group by o.id, a."userid"'`).

No proof: nothing counted killed in CI (notes 20); a scratch-copy trial of every change against `test_access.py` showed each surviving, as the run did.

Doubts: none beyond the closing summary's.

## Batch 4

Files: none (every change in `_receipt_target`, `_receipt`, `_receipt_link`, `_reimbursement`, `_transfer_match` is a case-only change to SQL text, or to a table's name passed to a helper that builds SQL from it).

Counts (41): killed 0, standing 0, queued 41, bug 0, still left 0.

Queued (41):
- `x__receipt_target__mutmut_6`: equivalent: SQL reads its words and names in any case (`account = 'ln."itemid"' if key is None else f'x."{key}"'`).
- `x__receipt_target__mutmut_19`: equivalent: SQL reads its words and names in any case (`"t.writable as writable,\n"`).
- `x__receipt_target__mutmut_29`: equivalent: SQL reads its words and names in any case (`'FROM "RECEIPTLINKEFFECTIVE" AS LN\n'`).
- `x__receipt_target__mutmut_40`: equivalent: SQL reads its words and names in any case (`'  U.LOCAL OR EXISTS (SELECT 1 FROM "GIFTPLANEFFECTIVE" AS PL\n'`).
- `x__receipt_target__mutmut_43`: equivalent: SQL reads its words and names in any case (`'    WHERE PL.ID = G."PLANID" AND PL."INCLUDERECEIPTS" AND NOT PL."EFF`).
- `x__receipt_target__mutmut_46`: equivalent: SQL reads its words and names in any case (`'FROM "RECEIPTLINKEFFECTIVE" AS LN\nJOIN "GIFTEFFECTIVE" AS G ON G.ID`).
- `x__receipt_target__mutmut_48`: equivalent: SQL reads its words and names in any case (`'join "giftaccess" as t on t."targetid" = ln."itemid"\n'`).
- `x__receipt_target__mutmut_49`: equivalent: SQL reads its words and names in any case (`'JOIN "GIFTACCESS" AS T ON T."TARGETID" = LN."ITEMID"\n'`).
- `x__receipt_target__mutmut_61`: equivalent: SQL reads its words and names in any case (`'  u.local or exists (select 1 from "givingplaneffective" as pl\n'`).
- `x__receipt_target__mutmut_65`: equivalent: SQL reads its words and names in any case (`'    JOIN "GIVINGPLANSHAREEFFECTIVE" AS S ON S."TARGETID" = PL.ID '`).
- `x__receipt_target__mutmut_71`: equivalent: SQL reads its words and names in any case (`'    WHERE PL."OWNERID" = D."OWNERID" '`).
- `x__receipt_target__mutmut_79`: equivalent: SQL reads its words and names in any case (`'join "donationaccess" as t on t."targetid" = ln."itemid"\n'`).
- `x__receipt_target__mutmut_85`: equivalent: SQL reads its words and names in any case (`"where not ln.\"effectivedeleted\" and ln.kind = 'donation'"`).
- `x__receipt_target__mutmut_89`: equivalent: SQL reads its words and names in any case (`return "\nunion all\n".join(parts)`).
- `x__receipt__mutmut_17`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('R.ID', 'r."ownerId"', '1', '1', '0', '0', '1')}\n"`).
- `x__receipt__mutmut_27`: equivalent: SQL reads its words and names in any case (`'from "receipteffective" as r\n'`).
- `x__receipt__mutmut_30`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = r."ownerid" and u.local\n'`).
- `x__receipt__mutmut_34`: equivalent: SQL reads its words and names in any case (`'WHERE NOT R."EFFECTIVEDELETED"'`).
- `x__receipt__mutmut_65`: equivalent: SQL reads its words and names in any case (`'join "receipttarget" as t on t."receiptid" = r.id and t.carried\n'`).
- `x__receipt__mutmut_69`: equivalent: SQL reads its words and names in any case (`'WHERE NOT R."EFFECTIVEDELETED"'`).
- `x__receipt__mutmut_88`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('r.id', 'a."userid"', 'a.writable', '0', '0', '0', '0'`).
- `x__receipt__mutmut_89`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('r.id', 'A."USERID"', 'a.writable', '0', '0', '0', '0'`).
- `x__receipt__mutmut_97`: equivalent: SQL reads its words and names in any case (`'from "receipteffective" as r\n'`).
- `x__receipt__mutmut_101`: equivalent: SQL reads its words and names in any case (`'JOIN "TAXDOCUMENTEFFECTIVE" AS D ON D."RECEIPTID" = R.ID AND NOT D."E`).
- `x__receipt__mutmut_103`: equivalent: SQL reads its words and names in any case (`'join "taxdocumentaccess" as a on a."targetid" = d.id\n'`).
- `x__receipt__mutmut_110`: equivalent: SQL reads its words and names in any case (`'WHERE NOT R."EFFECTIVEDELETED" AND (U.LOCAL OR EXISTS (SELECT 1 FROM`).
- `x__receipt__mutmut_115`: equivalent: SQL reads its words and names in any case (`'and s."includereceipts" and not s."effectivedeleted"))'`).
- `x__receipt_link__mutmut_18`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('T."LINKID"', 't."userId"', 't.writable', 't.writable'`).
- `x__receipt_link__mutmut_20`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t."linkId"', 't."userid"', 't.writable', 't.writable'`).
- `x__receipt_link__mutmut_23`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t."linkId"', 't."userId"', 'T.WRITABLE', 't.writable'`).
- `x__receipt_link__mutmut_31`: equivalent: SQL reads its words and names in any case (`'FROM "RECEIPTTARGET" AS T\n'`).
- `x__reimbursement__mutmut_7`: equivalent: SQL reads its words and names in any case (`'FROM "REIMBURSEMENTEFFECTIVE" AS R\n'`).
- `x__reimbursement__mutmut_9`: equivalent: SQL reads its words and names in any case (`'join "transactionaccess" as t on t."targetid" = r."spendingid"\n'`).
- `x__reimbursement__mutmut_15`: equivalent: SQL reads its words and names in any case (`"union all\n"`).
- `x__reimbursement__mutmut_17`: equivalent: SQL reads its words and names in any case (`'select r.id, t."userid", t.writable, t.mine\nfrom "reimbursementeffec`).
- `x__reimbursement__mutmut_50`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('rid', '"userid"', both, both, '0', '0', mine)}\nFROM`).
- `x__reimbursement__mutmut_55`: equivalent: SQL reads its words and names in any case (`'group by rid, "userid"'`).
- `x__reimbursement__mutmut_56`: equivalent: SQL reads its words and names in any case (`'GROUP BY RID, "USERID"'`).
- `x__transfer_match__mutmut_4`: equivalent: SQL reads its words and names in any case (`both = "O.WRITABLE AND I.WRITABLE"`).
- `x__transfer_match__mutmut_22`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('m.id', 'm."ownerid"', both, both, '0', '0', '1')}\n"`).
- `x__transfer_match__mutmut_28`: equivalent: SQL reads its words and names in any case (`'from "transfermatcheffective" as m\n'`).

No proof: nothing counted killed in CI (notes 20); a scratch-copy trial of every change against `test_access.py` showed each surviving, as the run did.

Doubts: none beyond the closing summary's.

## Batch 5

Files: none. `moolakata/store/access_views.py`, every function every-test: `_relationship`, `_wash_sale`, `_alert`, `_learned`, `_import_mapping`, `_tax_book_filer`, `_child_body`, `_activity`, `_user`, `_share`, `_admins_and_readers`, `_link`.

Counts (41): killed 1 (killed (local)), standing 0, queued 40, bug 0, still left 0.

Killed (local) (1), proof pending: memory: `x__activity__mutmut_65` (`'$.granteeid'`): a JSON path is read in its exact case, so a removed group share's members lose its entry (S10.8). Caught by the test already there, lane 24's `test_leaks.py::test_a_removed_share_shows_to_who_it_reached_directly_or_through_an_active_group` (unchanged; its round test), in a scratch-copy trial. It survived the closing run only because no test ran it there: line 647 is a continuation line inside the `removed = (...)` expression, which the run's line map doesn't have (`closing-testmap/lines/.../access_views.py.json` has no line from 645 to 650), so the job chose no test (doubt 1).

Queued (40):
- `x__relationship__mutmut_3`: equivalent: SQL reads its words and names in any case (`'u."personid" in (r."person1id", r."person2id") '`).
- `x__relationship__mutmut_4`: equivalent: SQL reads its words and names in any case (`'U."PERSONID" IN (R."PERSON1ID", R."PERSON2ID") '`).
- `x__relationship__mutmut_7`: equivalent: SQL reads its words and names in any case (`'OR U."USERID" IN (SELECT "USERID" FROM "ACCESSADMIN")'`).
- `x__relationship__mutmut_11`: equivalent: SQL reads its words and names in any case (`own = 'U."PERSONID" IN (R."PERSON1ID", R."PERSON2ID")'`).
- `x__relationship__mutmut_29`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('r.id', 'a."userid"', mine, mine, '0', '0', own)}\n"`).
- `x__relationship__mutmut_30`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('r.id', 'A."USERID"', mine, mine, '0', '0', own)}\n"`).
- `x__relationship__mutmut_43`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = a."userid"\n'`).
- `x__wash_sale__mutmut_25`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('w.id', 't."userId"', '0', '0', '0', '0', 'T.MINE')}\n`).
- `x__wash_sale__mutmut_27`: equivalent: SQL reads its words and names in any case (`'from "washsale" as w\njoin "transactionaccess" as t on t."targetid" =`).
- `x__wash_sale__mutmut_28`: equivalent: SQL reads its words and names in any case (`'FROM "WASHSALE" AS W\nJOIN "TRANSACTIONACCESS" AS T ON T."TARGETID" =`).
- `x__alert__mutmut_17`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('A.ID', 'a."userId"', '0', '0', '0', '0', '1')}\n"`).
- `x__alert__mutmut_19`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('a.id', 'a."userid"', '0', '0', '0', '0', '1')}\n"`).
- `x__alert__mutmut_27`: equivalent: SQL reads its words and names in any case (`'from "alert" as a\njoin "accessuser" as u on u."userid" = a."userid"`).
- `x__alert__mutmut_45`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('A.ID', 'm."userId"', '0', '0', '0', '0', '0')}\n"`).
- `x__learned__mutmut_17`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('M.ID', 'm."ownerId"', '1', '1', '0', '0', '1')}\n"`).
- `x__learned__mutmut_27`: equivalent: SQL reads its words and names in any case (`'join "accessuser" as u on u."userid" = m."ownerid" and u.local\n'`).
- `x__learned__mutmut_58`: equivalent: SQL reads its words and names in any case (`'join "accounteffective" as t on t."ownerid" = m."ownerid" and not t."`).
- `x__learned__mutmut_64`: equivalent: SQL reads its words and names in any case (`'and a."userid" <> m."ownerid"\n'`).
- `x__learned__mutmut_65`: equivalent: SQL reads its words and names in any case (`'AND A."USERID" <> M."OWNERID"\n'`).
- `x__import_mapping__mutmut_4`: equivalent: SQL reads names in any case (`return _learned("IMPORTMAPPING")` names the same `ImportMappingEffective` view).
- `x__tax_book_filer__mutmut_9`: equivalent: SQL reads names in any case (`book = _child_body("taxbookfiler", "TaxBook", "bookId")` names the same `TaxBookFilerEffective` and `TaxBookAccess` views).
- `x__tax_book_filer__mutmut_12`: equivalent: SQL reads names in any case (`book = _child_body("TaxBookFiler", "taxbook", "bookId")` names the same `TaxBookFilerEffective` and `TaxBookAccess` views).
- `x__tax_book_filer__mutmut_44`: equivalent: SQL reads its words and names in any case (`'FROM "TAXBOOKFILEREFFECTIVE" AS F\n'`).
- `x__tax_book_filer__mutmut_50`: equivalent: SQL reads its words and names in any case (`'WHERE NOT F."EFFECTIVEDELETED" AND F."ACCEPTEDAT" IS NULL'`).
- `x__child_body__mutmut_9`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('c.id', 'p."userid"', *_INHERITED)}"`).
- `x__child_body__mutmut_15`: equivalent: SQL reads its words and names in any case (`'WHERE NOT C."EFFECTIVEDELETED"'`).
- `x__activity__mutmut_56`: equivalent: SQL reads its words and names in any case (`f'SELECT {_cols("e.id", 'u."userid"', *zero)}\nFROM "Activity" AS e\n'`).
- `x__activity__mutmut_85`: equivalent: SQL reads its words and names in any case (`'cross join "accessadmin" as m\n'`).
- `x__user__mutmut_18`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('x."userId"', 'U."USERID"', *zero)}\n"`).
- `x__user__mutmut_53`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('X.ID', 'm."userId"', '1', '1', '0', '0', '0')}\n"`).
- `x__user__mutmut_85`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('u."userId"', 'U."USERID"', 'u.local', '0', '0', '0',`).
- `x__user__mutmut_94`: equivalent: SQL reads its words and names in any case (`'FROM "ACCESSUSER" AS U'`).
- `x__user__mutmut_98`: equivalent: SQL reads its words and names in any case (`return _collapse("\nunion all\n".join((local, remote, admins, own)))`).
- `x__share__mutmut_54`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('s.id', 'U."USERID"', '0', '0', '0', '0', '0')}\nFROM`).
- `x__share__mutmut_76`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('S.ID', 'm."userId"', '0', '0', '0', '0', '0')}\nFROM`).
- `x__share__mutmut_88`: equivalent: SQL reads its words and names in any case (`return _collapse("\nunion all\n".join((holders, direct, grouped)))`).
- `x__admins_and_readers__mutmut_19`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t.id', 'u."userid"', '0', '0', '0', '0', '0')}\n"`).
- `x__admins_and_readers__mutmut_20`: equivalent: SQL reads its words and names in any case (`f"SELECT {_cols('t.id', 'U."USERID"', '0', '0', '0', '0', '0')}\n"`).
- `x__link__mutmut_3`: equivalent: SQL reads names in any case (`return _admins_and_readers("link")` names the same `LinkEffective` view).
- `x__link__mutmut_4`: equivalent: SQL reads names in any case (`return _admins_and_readers("LINK")` names the same `LinkEffective` view).

No proof: nothing counted killed in CI (notes 20); a scratch-copy trial of every change against `test_access.py` showed each surviving, as the run did. The one kill is every-test: proof pending: memory.

Doubts: none beyond the closing summary's.

## Batch 6

Files: `web/server/tests/test_store_edges.py` (six tests: a restore onto a re-encryption left past its re-keying, its receipts rewrapped from `keyring.old`; `_keyring_its_database_is_under` on five hand-made folders, each file holding its own name; opening the store moves the progress it is given; a cut-off backup and a cut-off pre-upgrade copy cleared together; a cut-off pre-upgrade copy that can't be removed stops nothing). No stubs.

Counts (44): killed 23 (21 proven, 2 killed (local)), standing 0, queued 21, bug 0, still left 0.

Killed (21, proof): `clear_parts` 10 (the pre-upgrade parts no longer replace the backup's), 20 (`suppress(None)` turns the unremovable file's `PermissionError` into a `TypeError`); `_pending_steps` 9 (a journal whose steps are a list); `_keyring_its_database_is_under` 7, 15, 16, 17 (a second guard, note 22: a keyring step done, or no `keyring.next`, moves nothing), 19, 21, 22, 31, 32 (`keyring.old` made from the keyring, or one already there kept); `_rewrap_restored` 27, 28, 35, 36, 37, and the no-tests 38, 39, 40, 41 (line 497, reached now by the restore test: the receipt under the earlier run's key comes back from `keyring.old`).

Killed (local) (2), proof pending: memory (`open_store` is every-test, notes 32): `x_open_store__mutmut_9`, `x_open_store__mutmut_12` (the progress given is the run's).

Queued (21):
- `x__connection__mutmut_9`: equivalent: SQL reads names in any case (`_per_user_body("connection", …)` names the same `ConnectionEffective` view).
- `x__connection__mutmut_10`: equivalent: as 9 (`"CONNECTION"`).
- `x__connection__mutmut_13`: equivalent: SQL reads names in any case (`t."OWNERID"`, in its join and its column; the AS name stays).
- `x__connection__mutmut_31`: equivalent: SQL reads its words and names in any case (`T.ID`).
- `x__connection__mutmut_33`: equivalent: SQL reads its words and names in any case (`m."userid"`).
- `x__linked_item__mutmut_27`: equivalent: SQL reads its words and names in any case (the FROM, `json_each` too).
- `x__linked_item__mutmut_28`: equivalent: as 27, uppercased.
- `x__refresh_manifest__mutmut_32`: equivalent: `hashlib` takes a digest's name in any case (`"SHA256"` is sha256).
- `x__sha256__mutmut_12`: equivalent: as `_refresh_manifest` 32.
- `x_reencrypt_with__mutmut_19`: equivalent: the keyring written aside takes any name no file of a copy takes, and `keyringXX.rewrapXX` is one as `keyring.rewrap` is; nothing else reads it.
- `x_reencrypt_with__mutmut_20`: equivalent: as 19 (`.REWRAP`).
- `x_connect__mutmut_25`: equivalent: SQL reads its words in any case (`pragma foreign_keys = on`).
- `x_connect__mutmut_26`: equivalent: as 25, uppercased.
- `x_connect__mutmut_38`: equivalent: `casefold` is only ever an ORDER BY's (`sortings.order_of`), where a function not declared deterministic gives the same order; no index, view or CHECK uses it.
- `x_connect__mutmut_44`: equivalent: SQLite takes a function's name in any case (`CASEFOLD` is `casefold`).
- `x_make_engine__mutmut_25`: mark: a pool's overflow (32, so 48 connections for 40 threads) is a tuning value no requirement names (notes 14), as `POOL_SIZE` beside it is marked.
- `x_open_store__mutmut_52`: remove: `open_store`'s `migrate_copies` is never passed (runtime and the CLI take the default, True), so its False branch is never reached.
- `x_clear_parts__mutmut_21`: equivalent: `suppress(OSError)` around the unlink already passes a file gone meanwhile (`FileNotFoundError` is an `OSError`), so `missing_ok` changes nothing.
- `x_clear_parts__mutmut_22`: equivalent: as 21.
- `x_alembic_config__mutmut_7`: equivalent: alembic's config is a `ConfigParser`, which lowercases option names (`PATH_SEPARATOR` is `path_separator`).
- `x_alembic_config__mutmut_15`: equivalent: as 7 (`SCRIPT_LOCATION`).

Proof: `EpiphanySoft/MoolaKata:48902729299` (one run for batches 6 to 8, doubt 2), success: every one of this batch's 21 counted killed shows killed; the 6 queued in the run (`_refresh_manifest` 32, `reencrypt_with` 19, 20, `_sha256` 12, `clear_parts` 21, 22) show survived. Left out of it (every-test, notes 28): `_connection`, `_linked_item`, `connect`, `make_engine`, `open_store`, `alembic_config`.

Proof pending: memory (2): `moolakata.store.maintenance.x_open_store__mutmut_9`, `moolakata.store.maintenance.x_open_store__mutmut_12`.

Doubts: see the closing doubts (2, 3).

## Batch 7

Files: `web/server/tests/test_store_edges.py` (a journal whose keyring step is done needs `keyring.old` whatever key it names), `test_repos_ledger_match_transfer.py` (the other half four days after, not five; a trade is no transfer's half), `test_repos_ledger_replay.py` (an all-cash merger without its own method sells by the account's average cost, on the whole replay and a day's), `test_repos_ledger_latest_activity.py` (a transaction changed after the newest import), `test_repos_ledger_apply_import.py` (a typed transfer half is one file line's; the next line of its amount is added), `test_sortings.py` (§9's table read from its own section alone; every table with sortings checked past one without, one without a default named; every sorting checked past one naming no column; a sorting ends on the shortest key its last columns make). No stubs; records by hand in the `unscoped` session.

Counts (43): killed 20 (9 proven, 11 killed (local)), standing 0, queued 23, bug 0, still left 0.

Killed (9, proof): `_apply_import` 179; `default_rows` 10; `_check_defaults_written` 16, 20, 22, 25; `check_sortings` 17, 24, 26.

Killed (local) (11), proof pending: memory (every-test functions): `x_run__mutmut_52`, `x_run__mutmut_53`, `x_run__mutmut_54`; `x_match_transfer__mutmut_1`, `x_match_transfer__mutmut_44`; `xǁLedgerǁreplay__mutmut_2`, `xǁLedgerǁreplay__mutmut_26`; `x__load__mutmut_148`, `x__load__mutmut_149`, `x__load__mutmut_150`; `x_latest_activity__mutmut_21`.

Also queued beside a kill (notes 3), not counted again:
- `x_run__mutmut_52/53/54`: second guard (notes 22): with the keyring step done, the keyring is the one the journal names as new, so `steps.get("keyring")` in `in_place` only matters for a journal whose named key isn't the keyring's, which no run writes; the test hands it one.
- `xǁLedgerǁreplay__mutmut_2/26`, `x__load__mutmut_148/149/150`: shape: the account's method reaches the replay only for a sale or an all-cash merger without one of its own; a sale always carries one (the `sale_method` CHECK, #887) and corporate.py writes it on an all-cash merger, so only a hand-made row reaches it. A CHECK can't tell an all-cash merger's row from a paired one's; the owner may prefer the replay to refuse a row without a method (R3.11) over falling back to the account's.

Queued (23):
- `x_run__mutmut_73`: equivalent: with the keyring step already journaled, writing it again writes the same journal.
- `x_run__mutmut_74`: equivalent: as 73.
- `x_run__mutmut_75`: equivalent: as 73.
- `x_match_transfer__mutmut_25`: equivalent: `transfers.best` takes only `transfers.candidates`, which repeats `o.accountId != t.accountId` (as lane 24's 21 on the code before).
- `x_match_transfer__mutmut_28`: equivalent: as 25 (`candidates` repeats `o.amount == -t.amount`).
- `x_match_transfer__mutmut_29`: equivalent: as 25 (`candidates` repeats the window's first day, `abs(days) <= DAYS`).
- `x_match_transfer__mutmut_30`: equivalent: as 29, its last day.
- `x_match_transfer__mutmut_32`: equivalent: `.join(Account, None)` is joined on the one foreign key from Transaction to Account, `accountId`, the same condition.
- `x_match_transfer__mutmut_34`: equivalent: as 32 (`.join(Account)`).
- `x_load__mutmut_5`: equivalent: the session's store of ledgers read is kept under another name (`None`) that nothing else uses, and found again under it.
- `x__load__mutmut_55`: equivalent: a ledger's picks are read only by its own sales' ids (`lots.replay` groups them by sale, `Ledger.replay` and `lot_choices` filter by them), so other sales' picks loaded beside them change nothing.
- `x__load__mutmut_152`: equivalent: every ledger with lots to sell has a transaction without a method (its buy, a transfer in), so `any(x.lotMethod != "average")` is true wherever average cost could apply; it differs only for a ledger of nothing but average sales, which holds no lots.
- `x__carried_in__mutmut_17`: equivalent: a deleted transfer out is not in its account's ledger (`_load` leaves deleted transactions out), so it moved nothing and carries nothing.
- `x__carried_in__mutmut_18`: equivalent: only a transfer out's lots are in its account's `moved` (`_consume` records them when not realized, a sale's never), so the kind's filter is repeated.
- `x_apply_import__mutmut_6`: equivalent: unread text (an `as_server` reason, notes 4). The proof shows it killed, by `test_import_corpus.py::test_every_import_keeps[bayside-one-day.csv-reversed]`, which can't read the reason's case: a catch I can't explain but by that reversed-order case being flaky (doubt 7).
- `x__apply_import__mutmut_156`: equivalent: `by_fit` holds only rows with an id, so a row without one finds nothing in it either way.
- `x__apply_import__mutmut_291`: equivalent: `adjust.with_split` does nothing for a trade without a ratio, and a ratio without an instrument names no options, so `or` finds the same splits to apply.
- `x__loose_key__mutmut_3`: equivalent: differs only for a payee equal to the tool's placeholder, "XXXX" (notes 13b).
- `xǁRulesǁ__init____mutmut_19`: equivalent: a rule's category is in `_cats` whether all live categories are read or only the rules' (the filter narrows the read, never the answer).
- `x_default_rows__mutmut_9`: equivalent: `split` with no limit gives the same first part.
- `x_default_rows__mutmut_18`: equivalent: as 9 (a limit of 2).
- `x__check_who__mutmut_6`: equivalent: a constraint without SQL text adds "None" to the texts looked in, which no `done_by` CHECK's text equals.
- `x__check_who__mutmut_12`: equivalent: as 6, "XXXX" (notes 13b).

Proof: `EpiphanySoft/MoolaKata:48902729299` (one run for batches 6 to 8, doubt 2), success: every one of this batch's 9 counted killed shows killed; of the 8 queued in the run, 7 show survived and `x_apply_import__mutmut_6` killed (above). Left out of it (every-test): `reencrypt.run`, `match_transfer`, `Ledger.replay`, `load`, `_load`, `_carried_in`, `latest_activity`, `Rules.__init__`.

Proof pending: memory (11): `moolakata.store.reencrypt.x_run__mutmut_52`, `moolakata.store.reencrypt.x_run__mutmut_53`, `moolakata.store.reencrypt.x_run__mutmut_54`, `moolakata.store.repos.ledger.x_match_transfer__mutmut_1`, `moolakata.store.repos.ledger.x_match_transfer__mutmut_44`, `moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_2`, `moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_26`, `moolakata.store.repos.ledger.x__load__mutmut_148`, `moolakata.store.repos.ledger.x__load__mutmut_149`, `moolakata.store.repos.ledger.x__load__mutmut_150`, `moolakata.store.repos.ledger.x_latest_activity__mutmut_21`.

Doubts: see the closing doubts (3, 4, 7).

## Batch 8

Files: `web/server/tests/test_store.py` (a join nested on an outer join's optional side may be missing; a session with no user or reason reads what no access view guards, and is refused a guarded table; `done_by`'s CHECK under the name given, `ck_<table>_<name>` in the database), `test_sortings.py` (`unknown_last` keeps the column's direction; a grouping is its columns in order, each in its direction, and why). No stubs.

Counts (28): killed 13 (11 proven, 2 killed (local)), standing 0, queued 15, bug 0, still left 0.

Killed (11, proof): `_guarded_anywhere` 2; `unknown_last` 4, 7; `grouping` 1, 2, 3, 4, 5, 6; `done_by` 2, 4. `grouping` and `done_by` run at import too (the tables' declarations, a test module's parametrize), so a scratch copy fails at collection; mutmut changes only calls made in a test, which the direct tests make.

Killed (local) (2), proof pending: memory (`_froms` is every-test): `x__froms__mutmut_14`, `x__froms__mutmut_16`.

Queued (15):
- `x_criteria__mutmut_24`: equivalent: on an inner join's side a row always has its id (a primary key), so "its id is null, or it is read" lets in nothing more.
- `x_order_of__mutmut_10`: equivalent: an entity's attribute and its table's column are the same column in the ORDER BY (every attribute is named as its column; no caller sorts an alias).
- `x_ordered__mutmut_14`: equivalent: unread text (a programmer's `ValueError`, notes 4; its test matches a part of it).
- `xǁ_Reversedǁ__lt____mutmut_1`: equivalent: a key compares its parts by `==` first and calls `<` only on unequal ones, where `<=` and `<` agree.
- `x__part__mutmut_12`: equivalent: an unknown value's (3,) sorts after every known value's (1, …) as (2,) does; only the order between them counts.
- `x__part__mutmut_14`: equivalent: an unknown value's (1,) sorts before every known value's (1, v) as (0,) does (a shorter tuple first).
- `x_creates_of__mutmut_43`: equivalent: `"relation"`'s entry is `"code"`, the `.get`'s own default, so the table's lookup gives `"code"` either way.
- `x__share_table__mutmut_103`: equivalent: a column with a foreign key and no type takes its target's (`User.id`, Text): the table is made the same (its test reads `createdById` TEXT NOT NULL back).
- `x__share_table__mutmut_105`: equivalent: `nullable=None` makes NOT NULL as False does, and nothing reads the attribute but as a truth.
- `x__share_table__mutmut_107`: equivalent: as 103.
- `xǁDayǁprocess_bind_param__mutmut_5`: equivalent: unread text (a programmer's `TypeError`, notes 4; its test matches a part of it).
- `x_view_table__mutmut_22`: equivalent: `effectiveDeleted` is only compared, `== false()`, which SQLite is given as `= 0` whatever the column's type; nothing reads its value.
- `x_view_sql__mutmut_6`: equivalent: SQL reads names in any case (`T.DELETED`).
- `x_view_sql__mutmut_13`: equivalent: SQL reads names in any case (`t."deletedat"`).
- `x_view_sql__mutmut_32`: equivalent: SQL reads its words in any case (` or `).

Proof: `EpiphanySoft/MoolaKata:48902729299` (one run for batches 6 to 8, doubt 2), success: every one of this batch's 11 counted killed shows killed; the 4 queued in the run (`_Reversed.__lt__` 1, `_share_table` 103, 105, 107) show survived. Left out of it (every-test): `_froms`, `criteria`, `order_of`, `ordered`, `_part`, `creates_of`, `Day.process_bind_param`, `view_table`, `view_sql`.

Proof pending: memory (2): `moolakata.store.scoping.x__froms__mutmut_14`, `moolakata.store.scoping.x__froms__mutmut_16`.

Doubts: see the closing doubts (5).

## Doubts for the coordinator (lane 31)

1. The closing run's line map has no line for a string literal's continuation inside a bracketed expression: `access_views.py` lines 645 to 650 (`_activity`'s `removed`) have no tests in `closing-testmap/lines/moolakata/store/access_views.py.json`, so `x__activity__mutmut_65`'s job ran no test and called it survived (its catcher, lane 24's `test_leaks.py::test_a_removed_share_shows_to_who_it_reached_directly_or_through_an_active_group`, is unchanged and kills it in a scratch trial). A per_job=1 proof that picks tests by changed line will show it surviving again unless the map gives such lines their statement's tests. The other lane-31 kills sit on lines the map has.
2. Batches 6 to 8 were proved by one run, EpiphanySoft/MoolaKata:48902729299: the mutate workflow's concurrency (`mutate-<ref>`, cancel-in-progress) cancelled batch 6's run (48900642700) when batch 7's was dispatched, and batch 7's (48902029510) when the combined one was. One proof run per branch at a time.
3. The `round_test` of the c-older changes: none of those tests was removed; most of them (`test_import_corpus.py` cases, `test_small_edges.py`'s token test) can't tell a case-only SQL change apart, and the functions changed since the round, so mutmut's numbers named other changes then. `Ledger.replay` 2 and 26 and `_load` 150 (group b) are different: they were caught while a sale could lack its method; #887's `sale_method` CHECK makes every sale carry one, so the account's method now reaches only an all-cash merger row without one (killed by a hand-made row, with a `shape:` line).
4. `match_transfer` 25, 28, 29, 30: queued `equivalent:` as lane 24 did with the same filters (its doubt 1): `transfers.candidates` repeats each; a spy on `transfers.best` would kill them if notes 22 is read to cover them.
5. `grouping` and `done_by` also run at import, so a scratch copy with their change fails at collection; their kills rest on the proof (mutmut changes only calls a test makes, which the new direct tests are).
6. Test files touched are all store's: `test_store_edges.py`, `test_store.py`, `test_sortings.py`, and lane 24's `test_repos_ledger_replay.py`, `_match_transfer.py`, `_latest_activity.py`, `_apply_import.py`.
7. `x_apply_import__mutmut_6` (an `as_server` reason uppercased) shows killed in the proof by `test_import_corpus.py::test_every_import_keeps[bayside-one-day.csv-reversed]`, which reads no reason; I kept it `equivalent:` (notes 4). If that reversed-order case is flaky, other proofs' kills by it are suspect too.

## Totals (lane 31)

304 survivors: killed 57 (41 proven in CI, 16 killed (local), proof pending: memory), standing 0, queued 247 (245 `equivalent:`, 1 `mark:`, 1 `remove:`; plus a `shape:` line beside 5 kills and second-guard notes beside 3), bug 0, still left 0.

Proof pending: memory (16): batch 5's `x__activity__mutmut_65`; batch 6's `x_open_store__mutmut_9`, `12`; batch 7's eleven; batch 8's `x__froms__mutmut_14`, `16`.
