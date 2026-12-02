# Panel round 3: workers and families (built pages)

Method note: the phone screenshots were too small to read at full size, so I judged layout from the thumbnails and read the wording from the generated HTML (`work/hairdresser.html`, `work/welder.html`, `work/patients.html`, `zh/work/furniture-woodworker.html`, `zh/work/electronics-assembly.html`, `zh/work/patients.html`, `index.html`, `zh/index.html`). I did not check the UK content or the Spanish hub in this pass.

## 1. Who I am

Maria (hairdresser, Madrid, reads on her phone, English second language, wants a baby). Dave (welder-mechanic, Ohio, distrusts "everything causes cancer" sites). Tomasz (agency worker, UK, does many short jobs). 李师傅 (45, spray painter and sander, Guangdong furniture factory, reads WeChat, poor eyesight). 小芳 (24, electronics line, searches for her uncle). Anne (66, France, widow of a shipyard electrician). Robert (61, Pennsylvania, bladder cancer, closed rubber and dye plant).

## 2. Pages I checked

- Hub EN and ZH (`index.html`, `zh/index.html`)
- Hairdresser EN (`work/hairdresser.html`)
- Welder and flame-cutter EN (`work/welder.html`)
- Furniture ZH (`zh/work/furniture-woodworker.html`)
- Electronics ZH (`zh/work/electronics-assembly.html`)
- Patients checklist EN and ZH (`work/patients.html`, `zh/work/patients.html`)

## 3. What works

- The hub finds jobs quickly. Four doors sit at the top, and a search box with chips such as "hairdresser", "welding", "night shift" is near it.
- Each job page leads with "What protects you" and the employer's duty, then the agents. Dave and 李师傅 both said they would read the protection box first.
- Colloquial search terms exist in the search index (天那水, 洗板水, 稀释剂, 喷漆工, 打磨 are in `assets/workplace/search-zh.json`). Chinese job pages use plain phrases such as "这份工作" and "工序".
- The patient checklist is non-diagnostic and says it does not ask which cancer you have. The printed list is general per job, with no score. Anne's "no ranking, no score" concern is met.
- The patient page gives real deadline language for France (CPAM, two-year clock from the certificate) and says deadlines "may be short". Anne and Robert can act on this.
- "Suspected" is shown as a visible label next to "Established" and is not hidden.

## 4. What fails

**Blocker**
- The job summary counts read as "nothing found". The hairdresser page says "0 documented agents", and the Chinese electronics and furniture pages show "0 项 IARC 直接评价的工作". To Maria, Dave and 小芳 these read as "safe". Change to "No agents documented here. This is not the same as none."

**Should fix**
- Maria's question (hair dye and pregnancy) is answered only inside the "IARC evaluated this work itself" block, as "Group 3, not classifiable". Pregnancy and birth effects do not appear on the hairdresser, welder or patients pages (zero matches). Say near the top: "This page does not cover pregnancy or birth defects. IARC did not assess them. Ask your midwife or occupational doctor."
- The hairdresser card puts "Probable cause Group 2A" next to "Suspected link Bladder cancer". Maria will read "probable cause" as the strongest message. Use plain labels: "IARC: probably causes cancer (Group 2A)" and "Some evidence: bladder cancer".
- Chinese workers' pages use 用人单位 (17 times on the furniture page, 13 on electronics) and the patients page uses 雇主 (13) and 用人单位 (41). 李师傅 asked for 厂里/老板 in plain text. Switch the body text.
- The patients page uses 农民工 four times. 李师傅 asked for it to be removed from page text.
- The checklist privacy line says the list "stays on this device" and that ticking "保留" keeps it on the device. Anne asked for "Nothing is stored" next to the print button. The round-1 decision says "Nothing is saved". Pick one truthful version, and say it next to print. The same applies to 小芳's "print for the team leader" use.
- English hub: the fourth door reads "I, or someone close to me, has cancer". Anne asked for "someone who has died". The Chinese door appears to include 已故者; check that the English door matches.
- Welder page: "In one NIOSH-listed field test, fume fell from 2-60 to 3-13 mg/m3" gives a range with no meaning for the reader. Dave will ask what 2-60 refers to. Say "from about 2 to 60 down to about 3 to 13 mg/m3 (sampling, one field test)" or remove it.
- Welder page: the "Suspected link" label has no short definition beside it on the card. The definition appears only once on the page. Put "some evidence, not enough to be sure; not safe" next to the first suspected label.
- Furniture ZH uses 怎样防护 and 全部措施（按层级） before the hazard box, which is good. But 消除或替代 and 工程控制 are jargon for 李师傅. Add plain brackets.

**Nice to have**
- Tomasz (agency) is not covered by any visible sentence in what I read. Check the UK content.
- Spanish: the hub links to `es/index.html`. Maria will land on a hub with no job pages in Spanish. Say so on the link.

## 5. Wording changes

- "0 documented agents" → "No agents documented here. This is not the same as none."
- "Probable cause Group 2A" → "IARC: probably causes cancer (Group 2A)"
- "Suspected link" → "Some evidence, not enough to be sure. Not the same as safe."
- "Personal use of hair colourants ... not classifiable" → "IARC found no clear evidence for personal hair dye. That does not prove it safe."
- 用人单位 → 厂里 / 老板 (body text); keep 用人单位 only in the legal box
- 农民工 → 打工的人 or 你 (page text)
- 疑似关联 → 有迹象，还没查清楚（不等于安全）
- 没有记录不等于安全 → 没有记录，不等于没有危险
- "Nothing is stored" → "Nothing is sent to us. If you tick Keep, the list is saved only in this browser."

## 6. Would I use it / share it / cite it?

- **Maria:** Use the hub and hairdresser page. Not yet for pregnancy. I would cite the hazard box to my clinic only after the pregnancy line is added.
- **Dave:** Yes for the welder page. I would share it with the safety officer if the fume range is clear and the source is named.
- **Tomasz:** Use the protections section. Not yet, pending UK content.
- **李师傅 and 小芳:** Share it in a WeChat group after the 用人单位 and 农民工 fixes, and if the page opens fast on a phone. I would not share a page that says "0 项".
- **Anne and Robert:** Anne would use the French deadline section and the checklist. Robert would read the US section only after adding a "closed employer" route. I would cite the page for its method and dates.
