# V1 re-check of added links, batch 1

Jobs: painter, furniture-woodworker, shoe-leather-worker, electronics-assembly, printer.
All cited sources opened (IARC PDFs, Europe PMC full text, CAREX Canada pages). Files: `v1add-<job>.json`.

## Verdicts (13 entries: 12 links plus 1 IARC-note check)
- supported: 9 (furniture Benzene, furniture Dichloromethane, shoe Dichloromethane, electronics Lead, electronics Benzene, electronics Dichloromethane, printer Tetrachloroethylene, Benzene, Lead)
- partly_supported: 4 (painter Coal-tar pitch; electronics Cadmium; printer Chromium(VI); IARC note on boot and shoe)
- not_supported / source_unreachable: 0

## Recommended changes
- Drop: electronics-assembly Cadmium (sector list for "electrical equipment and component manufacture", Canada, no link to electronics assembly); printer Chromium(VI) (industry list from CAREX Canada, no task or level). Both were weak when added.
- Period: painter Coal-tar pitch `mainly_past` -> `past_and_current` (Vol. 98 is present tense); furniture Benzene `past_and_current` -> `mainly_past` (data 1960-2003); electronics Lead `past_and_current` -> `mainly_past` (soldering data pre-1994).
- Locators: electronics Dichloromethane "1.2.1(d)" -> 1.2.2(d); electronics Lead "1.4.3(e)" -> 1.4.3 soldering table/text; painter Coal-tar pitch: add the Vol. 98 paint-constituent table and pipeline coal-tar enamel sentence (the quoted sentence is about PAHs, not pitch).
- Caveats to add: IARC Vol. 100F says the Chinese benzene data (Table 1.4) are short samples, many from poisoning follow-ups, "cannot be considered as representative" (furniture, electronics, printer Benzene). CAREX "11,000 exposed" for PERC is all Canadian workers, not printers. Electronics Dichloromethane: sampling years "2021-22" not confirmable; the 10-plant survey is borderline T2 (a measurement study, T3 by the rule); the use statement itself is T2.
- Printer Chromium(VI) and electronics Cadmium wording "IARC lists" should read "CAREX Canada, cited in IARC" if kept.

## IARC group of "Boot and shoe manufacture and repair"
NOT confirmable as a group of the occupation. The live IARC list of classifications data (webapi.iarc.who.int/loc/loc.app.js, the data behind monographs.iarc.who.int/list-of-classifications) has the entry "Boot and shoe manufacture and repair (see Leather dust, Benzene)", Vol. 25 / Sup 7, 1987, with no group field. It points to Leather dust (Group 1, Vol. 100C) and Benzene (Group 1). Vol. 100C Leather dust Section 2 quotes the Vol. 25 conclusion and says the industry was re-reviewed in Suppl. 7. The Suppl. 7 PDF available (Suppl7-163.pdf) has no boot and shoe entry. Recommendation: publish "listed under Leather dust and Benzene, both Group 1", not "Group 1" for the occupation. Same pattern for "Furniture and cabinet making (see Wood dust)" in the live list, though the Suppl. 7 PDF heading reads "(Group 1)".

## Unreachable
Nothing blocking. Europe PMC REST full text was used for PMC papers; the IARC download URLs return a redirect page that must be followed to the S3 file.
