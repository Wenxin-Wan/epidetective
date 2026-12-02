# V1 source check: batch health-outdoor (2 December 2026)

Verifier: V1-health-outdoor (independent of the D3 author). Files: `v1-<job>.json` for firefighter, night-shift-nurse, radiology-staff, oncology-pharmacy-staff, healthcare-bloodborne, farmer-pesticide, outdoor-worker, forestry-sawmill. Sources were downloaded and read as full text (IARC PDFs, EU-OSHA WES, NIOSH list, Europe PMC abstracts, NIOSH web page). D3 files were not edited.

## Verdict counts (50 links; 2 iarc_notes entries checked separately)
| Job | supported | partly | not_supported | unreachable |
|---|---|---|---|---|
| firefighter | 8 | 2 | 0 | 0 |
| night-shift-nurse | 5 | 1 | 0 | 0 |
| radiology-staff | 1 | 1 | 0 | 0 |
| oncology-pharmacy-staff | 1 | 6 | 0 | 0 |
| healthcare-bloodborne | 3 | 0 | 0 | 0 |
| farmer-pesticide | 8 | 2 | 0 | 3 |
| outdoor-worker | 1 | 1 | 0 | 0 |
| forestry-sawmill | 3 | 4 | 0 | 0 |
| Total | 30 | 17 | 0 | 3 |
iarc_notes: forestry gasoline exhaust supported (group not shown in the file read); farmer 2,4-D/parathion/tetrachlorvinphos partly (groups not confirmed from an opened source).

## Recommend dropping
- oncology-pharmacy-staff: melphalan, chlorambucil, busulfan, etoposide, thiotepa, treosulfan. Vol. 124 full text only says Italian nurses in a DNA-damage study "worked with" the seven drugs. No measurement of these six exists in any source read, so T3 is not met (treosulfan is also not on the NIOSH 2024 list). Keep one sentence in the cyclophosphamide notes if wanted.
- night-shift-nurse: X- and gamma-radiation (co-exposure remark and a self-report in Vol. 124; T2 not met; task mismatched).
- radiology-staff: radioiodine (only external dose-rate phantom study; how and task not supported). Alternative: reword as external dose from patients, caveated.
- firefighter: solar radiation (one generic phrase; not tied to wildland work).
- farmer-pesticide: benzene (WES circumstances are "not specific to any job", farm source inferred, AWES figure unverified); arsenic (use documented, not worker exposure).
- forestry-sawmill: mineral oils (type of oil unknown, 3% of exposed workers in forestry circumstance).

## Change rather than drop
- farmer alachlor: period "current" should be past_and_current (IARC Q&A: use "declined sharply" since the 1990s). Atrazine and alachlor rest on the Vol. 140 Q&A only (monograph unpublished); T2 is nominal, keep medium and recheck later.
- firefighter silica: how mentions "soil and ash while digging firebreaks"; not in IARC. Reword.
- forestry wood dust: remove or justify the "felling and chainsaw work" task (IARC: chainsaw lumberjacks not counted as exposed in a US survey).
- forestry formaldehyde: panel-board factories are a different job from sawmill/forestry; creosote how unsupported by the summary section read; arsenic CCA linked to forestry only by inference (suggest low).
- outdoor-worker solar: the two AWES sector figures (agriculture, construction) are not figures for outdoor workers; glyphosate how adds "roads and parks" not in IARC.
- night-shift-nurse/healthcare-bloodborne: add IARC Vol. 100B as the source for the infection-to-cancer clause; HCV "no vaccine" has no cited source.
- Inconsistency: farmer iarc_notes uses "Vol. 113, 2015" and "(2018)" for the same volume.
- PFOA (firefighter): Vol. 132 Table 1.1 says 2B; explorer holds Group 1 (Vol. 135); use the explorer group.

## Unreachable
- AWES paper (Carey 2014, doi 10.1136/oemed-2013-101651): doi.org and oem.bmj.com are blocked in this session; Europe PMC has only the abstract. Affects farmer solar (99%), diesel (94%), benzene (82%) and the outdoor-worker solar figures (99%, 86%). The numbers match `exposure-atlas/data/sectors.json` (same citation), so they are consistent with the repo but not verified against the paper. Retry from a session that can reach oem.bmj.com, or the Safe Work Australia 2016 report.
- Chinese rice-sprayer paper (doi 10.1016/j.etap.2026.105026): abstract read via Europe PMC only (supports dermal route).

## Checks that passed
Vol. 132 quotes (benzene, almost all fires, asbestos 15 of 46, diesel, PFAS/AFFF, quartz, shift work), WES figures (51% butadiene, Table 34, Table 5, 52.7/23.4/3.5%), WOODEX Table 1.2 (sawmilling 76%, forestry 33%), Vol. 124 Dutch nurse figures (27%, 26%, 2%), Vol. 53 Group 2A, HBV/HCV/HIV sources, Vol. 112/113/117 occupational exposure sentences. Chinese `how` matched English in every link.
