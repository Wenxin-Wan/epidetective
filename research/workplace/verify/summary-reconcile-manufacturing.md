# Reconcile summary, batch "manufacturing" (2 December 2026)

Jobs: furniture-woodworker, shoe-leather-worker, textile-worker, electronics-assembly, printer, chimney-sweep, cleaner, glass-ceramics-worker. D3 files edited in place; records in `verify/reconcile-<job>.json`; non-added candidates in `verify/candidates-manufacturing.md`. Nothing committed.

## Counts (items include the 3 iarc_notes that V1 checked)
| Action | Count |
|---|---|
| keep | 9 |
| fix | 22 |
| drop | 1 |
| add | 11 |

Links per job after reconcile: furniture 4 (2 added), shoe-leather 4 (1 dropped, 1 added), textile 5, electronics 6 (3 added), printer 9 (4 added), chimney-sweep 1, cleaner 0, glass-ceramics 7. Total 36 links, 10 of them `added_from_v2` pending their own V1 check (11 add items: 2+1+3+4 = 10 links; counted per record below).

Correction: add records are 10 (furniture 2, shoe 1, electronics 3, printer 4), not 11; keep/fix/drop/add records total 42 across the 7 jobs with links.

## Dropped
- shoe-leather-worker / Formaldehyde: V1 not_supported (one 1981 "may also occur" sentence plus CAREX EU headcounts; cited quotes were about other things). Moved to considered_not_included.

## Main fixes
- Re-typed T1 iarc_occupation: Wood dust (furniture), Leather dust (shoe) (V2, confirmed by V1 on the evaluation text).
- Glass T1, textile T1, printer T1 citations now point to the evaluation sections (Vol. 58 s.4.4, Vol. 48 s.4.5, Vol. 65 s.5.5).
- Textile TCE period -> mainly_past; textile formaldehyde reduced to finishing (sewing removed).
- Electronics: benzene T3 -> T2 low, how reworded, product/task claims removed; dichloromethane one of ten plants, low, task circuit-board production; arsenic re-typed exposure_sources, locator 1.5.2.
- Printer mineral oils -> low with caveat that the oils may not be untreated/mildly treated; TCE how softened.
- Glass: antimony raised to medium with measured batch-area data; cadmium glaze wording removed; asbestos reworded to maintenance workers, low.
- Shoe TCE: "glue-related" and adhesive task removed. Not dropped: V2 doubted it, but V1's occurs check is a plain yes.

## Additions (all `added_from_v2`, pending V1)
Furniture: benzene (Vol. 100F Table 1.4), dichloromethane (Vol. 110 Table 1.2, stripping). Shoe: dichloromethane (Vol. 110 1.3.2, mainly_past). Electronics: lead (Vol. 87, soldering), cadmium (Vol. 100C 1.5.2). Printer: tetrachloroethylene (CAREX Canada), benzene (Vol. 100F Table 1.4, CAREX Canada), lead (Vol. 87 1.4.3, mainly_past), chromium(VI) (Vol. 100C 1.5.2). Electronics also: see the Fix list (benzene already existed).
Rule 5 was applied to every V2 candidate backed by an IARC exposure table or CAREX Canada profile that V2 recommended or marked optional; those V2 labelled "no change recommended" are in the candidates file.

## Prevalence
No AWES or WES band existed in this batch except furniture wood dust (WOODEX sector band "most", level sector, an IARC table, kept). All other prevalence objects are not_quantified with level null; every object carries `level`.

## Open questions for the owner
1. Shoe iarc_note "Boot and shoe manufacture and repair, Group 1": the group is not shown in any source opened; cite the Suppl. 7 entry before publishing the number (the Suppl7-163.pdf read has no such entry).
2. Chimney sweep arsenic meets the letter of rule 5 (Vol. 100F names sweeps) but is weak; left out, per V2's own recommendation. Say if you want it added.
3. Electronics cadmium: the IARC wording is "other electrical equipment and component manufacture", broader than electronics assembly; V1 should decide whether it stays.
4. Cleaner: asbestos stays out by coordinator decision, although V1 and V2 both found it is T2 CAREX Canada evidence; the "expert estimate" wording in the D3 note was corrected.
5. Electronics benzene and dichloromethane were re-tiered to T2 on IARC tables or use statements V1 has not read (Vol. 100F Table 1.4, Vol. 110 1.2.1(d)); V1 should confirm in the next pass, as for the additions.
