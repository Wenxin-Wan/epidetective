# D2 job profiles: summary

Made 2 December 2026 by research agent D2. File: `jobs.json` (50 profiles; schema D2 plus extra fields `agency_temp_relevant`, `sector_exposure`, structured `notes`).

## How the list was built
- Start list of 49 candidates, revised: coal miner, cleaner, beautician/nail technician and glass/ceramics worker added (China coal, women's jobs, IARC art-glass evaluation); underground miner narrowed to metal and other non-coal mines; panel additions (machinist/grinder/maintenance, furniture sprayer and sander, shoe and bag gluing, electronics, textile) folded into existing profiles or kept as their own.
- ESCO: preferred labels, URIs, alternative labels and ISCO groups read from the ESCO API (verified). English synonyms combine my own with ESCO alternative labels (managerial or odd labels filtered out).
- ISCO-08 four-digit codes follow the ESCO hierarchy; titles of a few groups not returned by ESCO were entered from memory.
- SOC 2018: every code and title was checked against the O*NET-SOC 2019 taxonomy structure page (www.onetcenter.org, SOC 2018 codes); `verified: true`. Three codes from the first draft were wrong or retired and were corrected (51-2028 to 51-2022, 47-5042 to 47-5049, 29-1228 to 29-1229 and 29-1249). The check confirms the code and title exist, not that a job is classified there; chimney sweep (37-2019) is the least certain mapping.
- Chinese classification (2022 edition): the full catalogue text could not be read at an official source. chinajob.mohrss.gov.cn has only ten 职业画像 pages with codes. Codes read there (`verified: true`): 美发师 4-10-03-02, 中式烹调师 4-03-02-01, 缝纫工 6-05-01-03. Their pages date from April and June 2022, before the new edition was published, so each carries an `edition_note`. Three more codes remain `verified: false` (焊工 6-18-02-04, 涂装工 6-18-03-03, 美容师 4-10-03-01; from secondary sources). The other 44 profiles have a Chinese title and `code: null`. This is the main gap. Probing the site's undocumented data interface was blocked, so I did not pursue it.
- IARC: `iarc_occupation.agent` and group were checked against `data/workplace/explorer_agents.json` (all matched). Where the explorer entry is an agent and not the job itself, `kind` says `agent_proxy`.
- `sector_exposure` copies the WES (EU) and AWES (Australia) sector shares of 10% or more from `exposure-atlas/data/sectors.json`. They are sector-level, not job-level.
- `notes.main_tasks` has 3 to 6 tasks in en and zh per job; `notes.likely_agents_preliminary` is for D3 and comes from background knowledge, not source-checked. `selection_reasons` such as `recognition_list` are likewise my expectation, to be confirmed by D6.
- Chinese synonyms include colloquial terms (油漆工, 喷漆工, 打磨工, 电焊工, 焊工, 焊锡, 打石头, 风钻工, 喷砂工, 配料工, 夜班). Solvent product words (天那水, 香蕉水, 洗板水, 白电油) are in `notes.product_terms_zh` and flagged as products, not jobs. 农民工 is not used anywhere.

## Final list (reasons per job)
1. **Painter and decorator** (油漆工、涂装工) [`painter`]; ISCO 7131, 7132; IARC: Painter (occupational) (1); reasons: eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, recognition_list.
2. **Roofer** (屋面工、防水工) [`roofer`]; ISCO 7121; IARC: Bitumens (oxidized, roofing) (2A); reasons: eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed.
3. **Asbestos removal, demolition and insulation worker** (石棉拆除、拆房、保温绝热工) [`asbestos-demolition`]; ISCO 7133, 7124, 7119, 9313; reasons: eu_us_cn_relevance, legacy_exposure, many_exposed, recognition_list, agency_or_subcontract.
4. **Stonemason and stone or engineered-stone cutter** (石材加工工、石匠) [`stone-worker`]; ISCO 7113, 8112, 8114; reasons: china_reality, eu_us_cn_relevance, legacy_exposure, many_exposed, recognition_list.
5. **Construction labourer** (建筑普工、小工) [`construction-labourer`]; ISCO 9313, 7119, 7111; reasons: eu_us_cn_relevance, many_exposed, agency_or_subcontract.
6. **Electrician** (电工) [`electrician`]; ISCO 7411, 7412; reasons: eu_us_cn_relevance, legacy_exposure, many_exposed.
7. **Plumber and pipefitter** (管工、水暖工) [`plumber-pipefitter`]; ISCO 7126, 7212; reasons: eu_us_cn_relevance, legacy_exposure, many_exposed.
8. **Carpenter and joiner** (木工、细木工) [`carpenter-joiner`]; ISCO 7115; IARC: Carpentry and joinery (2B); reasons: eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list.
9. **Road paver and asphalt worker** (沥青铺路工、道路施工工) [`road-paver`]; ISCO 8342, 9312, 8114; IARC: Bitumens (hard, mastic asphalt work) (2B); reasons: eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed.
10. **Welder and flame-cutter** (焊工、电焊工) [`welder`]; ISCO 7212; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
11. **Foundry worker** (铸造工) [`foundry-worker`]; ISCO 7211, 8121; IARC: Iron and steel founding (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list.
12. **Machinist, grinder and metal-maintenance worker** (机加工、磨工、设备维修工) [`machinist`]; ISCO 7223, 7222, 7233; reasons: eu_us_cn_relevance, legacy_exposure, many_exposed, recognition_list.
13. **Aluminium smelter worker** (电解铝工) [`aluminium-smelter`]; ISCO 8121, 3135; IARC: Aluminium production (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, recognition_list.
14. **Coke-oven and steel-plant worker** (焦化工、炼铁炼钢工) [`coke-steel-worker`]; ISCO 8131, 3135, 8121; IARC: Coke production (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, recognition_list.
15. **Electroplater and metal finisher** (电镀工、表面处理工) [`electroplater`]; ISCO 8122; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
16. **Battery maker and battery or e-waste recycler** (电池制造、废旧电池和电子垃圾回收工) [`battery-worker`]; ISCO 8212, 9612, 9611; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list, agency_or_subcontract.
17. **Shipyard worker** (造船厂工人) [`shipyard-worker`]; ISCO 7214, 7212, 7132; reasons: china_reality, eu_us_cn_relevance, legacy_exposure, many_exposed, recognition_list, agency_or_subcontract.
18. **Chemical plant operator** (化工操作工) [`chemical-plant-operator`]; ISCO 3133, 8131; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
19. **Rubber and tyre worker** (橡胶、轮胎工人) [`rubber-worker`]; ISCO 8141, 7231; IARC: Rubber manufacturing industry (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, recognition_list.
20. **Plastics and composites worker** (塑料、复合材料工) [`plastics-composites-worker`]; ISCO 8142, 8143; reasons: china_reality, eu_us_cn_relevance, many_exposed.
21. **Dye, pigment and paint maker** (染料、颜料、涂料工) [`dye-pigment-worker`]; ISCO 8154, 8131, 8155; IARC: Auramine production (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure.
22. **Laboratory technician** (实验室技术员、化验员) [`lab-technician`]; ISCO 3111, 3141, 2113; reasons: eu_us_cn_relevance, many_exposed, women_job.
23. **Underground metal and non-coal miner** (井下矿工(金属矿等)) [`underground-miner`]; ISCO 8111, 7542; IARC: Haematite mining (underground) (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list.
24. **Coal miner** (煤矿工人) [`coal-miner`]; ISCO 8111, 8112; reasons: china_reality, eu_us_cn_relevance, legacy_exposure, many_exposed, recognition_list.
25. **Quarry and surface-mine worker** (采石场、露天矿工人) [`quarry-worker`]; ISCO 8111, 8112; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
26. **Oil refinery worker** (炼油厂工人) [`oil-refinery-worker`]; ISCO 3134, 8131; IARC: Petroleum refining (occupational) (2A); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list.
27. **Petrol station attendant and fuel tanker driver** (加油站员工、油罐车司机) [`fuel-handler`]; ISCO 5245, 8332; reasons: china_reality, eu_us_cn_relevance, many_exposed.
28. **Nuclear and radiation worker** (核与辐射工作人员) [`radiation-worker`]; ISCO 3131, 3111, 7543; reasons: eu_us_cn_relevance, many_exposed, recognition_list.
29. **Truck and bus driver** (货车、客车司机) [`driver`]; ISCO 8331, 8332, 8322; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
30. **Car mechanic and vehicle repair worker** (汽车维修工) [`car-mechanic`]; ISCO 7231, 7132; reasons: china_reality, eu_us_cn_relevance, legacy_exposure, many_exposed.
31. **Hairdresser or barber** (理发师、美发师) [`hairdresser`]; ISCO 5141; IARC: Hairdresser or barber (occupational) (2A); reasons: eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list, women_job.
32. **Beautician and nail technician** (美容师、美甲师) [`beautician`]; ISCO 5142; reasons: eu_us_cn_relevance, many_exposed, women_job.
33. **Dry cleaner and laundry worker** (干洗、洗衣工) [`dry-cleaner`]; ISCO 8157, 9121; IARC: Dry cleaning (2B); reasons: eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, women_job.
34. **Cook and chef** (厨师、炒菜师傅) [`cook-chef`]; ISCO 5120, 3434; reasons: china_reality, eu_us_cn_relevance, many_exposed, women_job.
35. **Firefighter** (消防员) [`firefighter`]; ISCO 5411; IARC: Firefighter (occupational) (1); reasons: eu_us_cn_relevance, iarc_occupation, recognition_list.
36. **Nurse and other night-shift worker** (护士、夜班工作者) [`night-shift-nurse`]; ISCO 2221, 3221, 5321; IARC: Night shift work (2A); reasons: eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list, women_job.
37. **Radiographer and radiology staff** (放射科技师、介入放射人员) [`radiology-staff`]; ISCO 2269, 3211, 2212; reasons: eu_us_cn_relevance, many_exposed, recognition_list, women_job.
38. **Oncology nurse and pharmacy staff handling cancer drugs** (肿瘤科护士、药房配药人员) [`oncology-pharmacy-staff`]; ISCO 2221, 2262, 3213; reasons: eu_us_cn_relevance, many_exposed, recognition_list, women_job.
39. **Health-care worker exposed to blood (hepatitis B and C)** (接触血液的医务人员) [`healthcare-bloodborne`]; ISCO 2212, 2221, 5329, 3251, 3212; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list, women_job.
40. **Farmer and pesticide applicator** (农民、农药喷洒工) [`farmer-pesticide`]; ISCO 6130, 6111, 6112, 7544; IARC: Non-arsenical insecticides (application) (2A); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, many_exposed, recognition_list.
41. **Outdoor worker (sun exposure)** (户外作业者(日晒)) [`outdoor-worker`]; ISCO 6113, 9214, 9611, 4412, 5419; reasons: eu_us_cn_relevance, many_exposed, recognition_list.
42. **Forestry and sawmill worker** (林业、锯木厂工人) [`forestry-sawmill`]; ISCO 6210, 9215, 8172; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list.
43. **Furniture maker, wood-machinist, furniture sprayer and sander** (家具厂工人(木工、喷漆、打磨)) [`furniture-woodworker`]; ISCO 7522, 7523, 7132, 8172; IARC: Wood dust (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, recognition_list.
44. **Shoe, bag and leather worker** (制鞋、箱包、皮革工人) [`shoe-leather-worker`]; ISCO 7536, 7535, 8155, 8156; IARC: Leather dust (1); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed, recognition_list, women_job.
45. **Textile and garment worker** (纺织、服装工人) [`textile-worker`]; ISCO 8153, 8151, 8152, 8154; IARC: Textile manufacturing industry (2B); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, many_exposed, women_job, agency_or_subcontract.
46. **Electronics assembly and semiconductor worker** (电子厂装配、半导体工人) [`electronics-assembly`]; ISCO 8212, 7421, 8219; reasons: china_reality, eu_us_cn_relevance, many_exposed, recognition_list, women_job, agency_or_subcontract.
47. **Printer and print-shop worker** (印刷工) [`printer`]; ISCO 7322, 7321, 7323; IARC: Printing processes (2B); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, recognition_list.
48. **Chimney sweep** (烟囱清扫工) [`chimney-sweep`]; ISCO 7133; IARC: Soot (chimney sweeps) (1); reasons: eu_us_cn_relevance, iarc_occupation, legacy_exposure, recognition_list.
49. **Cleaner and janitor** (保洁员、清洁工) [`cleaner`]; ISCO 9111, 9112, 9122; reasons: eu_us_cn_relevance, many_exposed, women_job, agency_or_subcontract.
50. **Glass and ceramics worker** (玻璃、陶瓷工人) [`glass-ceramics-worker`]; ISCO 7315, 8181, 7314; IARC: Art glass / glass containers / pressed ware manufacture (2A); reasons: china_reality, eu_us_cn_relevance, iarc_occupation, legacy_exposure, many_exposed.

## Merged or dropped
- Machinist, grinder and metal-maintenance worker: one profile (metalworking fluids); metal worker not split.
- Furniture maker and woodworker: one profile with sprayer and sander; carpenter/joiner kept separate as the construction trade.
- Night-shift nurse and other night workers: one profile anchored on nurses; night work is cross-cutting (drivers, textile, electronics also list it).
- Health-care worker exposed to blood: one profile that covers surgeons, phlebotomists, dental staff.
- Outdoor worker (sun) is a cross-cutting profile with example occupations, not one ISCO group.
- Not made separate: abrasive blasting / sandblasting (in electroplater, shipyard, stone), tunnel and shotcrete work (in underground miner), flight crew (cosmic radiation, night work; add in v2 if wanted), tanning-salon staff, hospital sterilisation staff (ethylene oxide), tobacco and betel workers, fishers, dental technicians, denim sandblasters.
- Nothing from the start list was dropped.

## Gaps and cautions
- Chinese classification codes: 3 verified, 3 unverified, 44 missing (see above). A reachable official copy of the 2022 大典 text (PDF) would close this.
- SOC codes are verified as existing codes; the job-to-code mapping is my judgment.
- Recognition-list membership and IARC agent lists are provisional until D3 and D6.
- Cleaner, beautician and electronics profiles have weak or no direct IARC occupation link; the notes say so. They are in for numbers exposed, women's work and agency work.
- `agency_temp_relevant` is true for 11 jobs (construction labour, asbestos/demolition, painter, welder, shipyard, battery recycling, furniture, shoe, textile, electronics, cleaner). Warehouse is not a profile.
- Some claims in notes about China (benzene in shoe and electronics workshops, Osaka 1,2-DCP precedent, Danish recognition of breast cancer after night work) are from memory and must get sources in D3 and D6.
