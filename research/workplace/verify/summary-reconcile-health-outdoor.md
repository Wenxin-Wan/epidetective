# Reconcile summary, batch "health-outdoor" (2 December 2026)

Jobs: firefighter, night-shift-nurse, radiology-staff, oncology-pharmacy-staff, healthcare-bloodborne, farmer-pesticide, outdoor-worker, forestry-sawmill. D3 files edited in place; records in `verify/reconcile-<job>.json`; candidates in `verify/candidates-health-outdoor.md`. Nothing committed.

## Counts (records, including 2 iarc_notes entries)
| Action | Count |
|---|---|
| keep | 15 |
| fix | 21 |
| drop | 16 |
| add | 1 |
Total 53 records. Links per job after reconcile: firefighter 9, night-shift-nurse 5, radiology-staff 1, oncology-pharmacy-staff 1, healthcare-bloodborne 3, farmer-pesticide 11, outdoor-worker 1, forestry-sawmill 4 (1 added, pending V1). Total 35.

## Dropped (moved to `considered_not_included` with reason)
- oncology-pharmacy-staff: melphalan, chlorambucil, busulfan, etoposide, thiotepa, treosulfan (no measurement; one sentence kept in the cyclophosphamide notes).
- night-shift-nurse: X- and gamma-radiation. radiology-staff: radioiodines. firefighter: solar radiation.
- farmer-pesticide: benzene, arsenic. outdoor-worker: glyphosate (see open questions). 
- forestry-sawmill: mineral oils; also creosotes, arsenic and formaldehyde under rule 1 (V2 doubtful and V1 occurs=partly), which the coordinator's list did not name.

## Main fixes
- AWES-only bands to `not_quantified` (level null) and the unchecked Carey 2014 source removed: farmer solar (99%) and diesel (94%), outdoor-worker solar (agriculture 99%, construction 86%; now one object).
- forestry wood dust: prevalence list with a `setting` label per object (Sawmilling 76%, Forestry 33%, Forestry and logging EU-OSHA 52.7%, all level sector); felling and chainsaw task removed.
- Night-shift HBV, HCV, HIV: type to `exposure_sources`; IARC Vol. 100B Section 5 evaluation quotes added (read in the PDFs) for the infection-to-cancer clause. Bloodborne HCV: "no vaccine" clause removed.
- firefighter silica how reworded to IARC's text; asbestos gets the "tear down walls, ceilings" quote and WES Table 9 as second source; PFOA notes say to use the explorer group.
- farmer: alachlor period past_and_current; malathion how softened; diazinon unverified "EU withdrew in 2006" removed; glyphosate "can reach".
- Night shift work kept T2 `exposure_sources` for firefighter and night-shift-nurse (coordinator decision).

## Addition (pending V1)
forestry-sawmill, benzene from chain-saw exhaust (Neri 2016, PMID 27614911), T3 task_specific, confidence low. I read the PubMed abstract: 80 personal air samples for BTEX in forest operators; the abstract gives no benzene values (only "well below limits"), so the measurement is confirmed but its size is not.

## Open questions for the owner
1. outdoor-worker glyphosate was dropped on the coordinator's instruction, although V1 had occurs=yes and rule 1 alone would not drop it (V2 doubtful only). Confirm.
2. IARC groups for 2,4-D, parathion, tetrachlorvinphos (farmer iarc_notes) and gasoline engine exhaust (forestry iarc_notes) could not be confirmed from an opened source; `group` is null and the "Group 2B" wording is removed from the note text (decision 13). Restore 2B (believed correct) once V1 opens the Vol. 105, 112 and 113 summaries.
3. AWES paper (Carey 2014) still unchecked; if a session can reach oem.bmj.com or the Safe Work Australia 2016 report, the farmer and outdoor-worker sector figures could come back.
4. Atrazine and alachlor rest on the Vol. 140 Q&A only; T2 is nominal. Re-check when the monograph is published.
5. Optional: Vol. 124 health-care night-work sector figure (more than 30%, EuroFound) could replace `not_quantified` for night shift work in nurses; not added, since the reconciler did not open that table.
6. PFOA: the page must use the explorer group (Group 1, Vol. 135), not the 2B in Vol. 132 Table 1.1.
