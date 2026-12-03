# D5 中国职业接触限值：摘要（agent D5b，2026-12-02）

## 先说结论：本次只完成了一小部分
GBZ 2.1—2019 的正文（表 1 化学物质、表 2 粉尘）在本会话可访问的主机上读不到：
国家卫健委页面（www.nhc.gov.cn 的 .shtml）返回 412 机器人验证，卫生健康标准网、中国疾控中心职业卫生所、各省卫健委及第三方镜像均被代理拒绝。
只有国家卫健委网站上的**修改单 PDF** 能下载并读全文。因此：

- `limits_cn.json` 共 82 行（68 个 "Occupational" 因子 + 14 个也在工作中出现的因子，如柴油机尾气、X/γ 射线、氡、砷、铅、汽油等）。
- 只有 **苯 1 行** 来自官方文本且 `verified: true`。
- 另有 **9 行有数值或标识**（氯乙烯、三氯乙烯、四氯乙烯、镉、氯甲醚、邻甲苯胺、1,2-二氯丙烷、矽尘、木粉尘），来自网络搜索摘要对第三方镜像的转述，全部 `verified: false`，不可直接发布。
- 其余行 `values` 为空，表示"未取得"，**不是"没有限值"**。
- 没有凭记忆补数值。甲醛（记忆中为 MAC 0.5 mg/m³、G1、敏）、石棉、柴油、电离辐射剂量限值等均未核实。

## 现行有效版本（2026 年 12 月）
| 文件 | 状态 | 依据 |
|---|---|---|
| GBZ 2.1—2019（国卫通〔2019〕10 号，2019-08-27 发布，2020-04-01 施行，代替 GBZ 2.1—2007） | 现行；正文表 1～3 的限值为强制性，其余为推荐性 | 搜索摘要及国卫通通告标题；未读正文 |
| 第 1 号修改单（国卫通〔2022〕14 号，官网页面 2022-11-28） | 现行；把苯改为 PC-TWA 3、PC-STEL 6 mg/m³，备注"皮，G1"（原为 6 / 10）；另增三甲基氯化锡生物限值 | 官方 PDF 已读：https://www.nhc.gov.cn/fzs/c100048/202211/477f7ef490d345008fddfb0db3638b2e/files/1733125130945_79360.pdf |
| 第 2 号修改单（国卫通〔2024〕9 号附件，2024-05-09 发布，2025-05-01 施行） | 现行；仅新增表 1 序号 359 乙草胺（PC-TWA 0.12 mg/m³） | 官方 PDF 已读：https://www.nhc.gov.cn/fzs/c100048/202407/aec21120b15e462180c1bdf51fc1cc3c/files/1743410695879_45986.pdf；公报：https://www.nhc.gov.cn/cms-search/downFiles/7be7a548fb524a808ea5600996043040.pdf |

本次搜索未发现 GBZ 2.1 的整体修订稿或 2025—2026 年新版。GBZ 2.1—2019 加两个修改单即为今日有效文本，使用时必须合并阅读。
苯的修改单实施日期各来源略有出入（通告落款 2022-11-08，官网发布 2022-11-28），未找到过渡期。

## 哪些因子有中国限值、哪些带 G1/G2A/G2B
- 已见标识（均未读原文，除苯）：苯 G1（已核实）；三氯乙烯 G1、敏；四氯乙烯 G2A；镉 G1；邻甲苯胺 G1；1,2-二氯丙烷 G1；二噁英类 G1（搜索摘要）；氯甲醚疑为 G1。
- 与 IARC 比较：上述几项与 IARC 现行分组一致（三氯乙烯 1，2014；四氯乙烯 2A，2014；镉 1；邻甲苯胺 1；1,2-二氯丙烷 1）。这是我对 IARC 分组的了解，浏览器内未逐条核对。无法据此判断 GBZ 标识是否滞后于新近评价。
- 2019 版标识沿用 IARC 分组，编制于 2019 年之前，因此可能落后于之后的评价（如 2020 年后的专著）。需在拿到原文后逐条与 explorer 的分组比对。
- 流程类/行业类因子（铝生产、焦炭生产、橡胶制造业、油漆工、夜班、消防员等）不是单一物质，一般无单一 PC-TWA；可对应其中的组分（如苯、苯并[a]芘、粉尘），需另行映射。
- 电离辐射：GB 18871—2002 在 2024 年的卫生标准中仍被引为规范性引用文件，未见替代版本；剂量限值（我所知为 5 年平均 20 mSv/年、单年不超过 50 mSv、晶状体 150 mSv/年）**未核实**，原因是全文主机不可达。GBZ 2.2—2007（物理因素）未查。

## 来源与再利用
- 官方来源：国家卫健委网站的修改单 PDF 为官方副本。强制性国家职业卫生标准按 GB 5.1 公开免费阅读，但本次未找到再利用许可的明文；展示数值并链接原文似无问题，整页转载标准文本之前需请示。
- 第三方镜像（codeofchina、chemicalwatch、reach24h 等）为商业或转载站，不得作为引用依据或转载；本次只用其搜索摘要提示值，且已标 `verified: false`。
- 需要所有者批准的网络放行：wsbz.nhc.gov.cn、niohp.chinacdc.cn、nirp.chinacdc.cn、wjw.sz.gov.cn、www.chinacdc.cn，或允许用户直接提供标准 PDF。有了正文后，可在约半小时内补全本文件。

## Update of 2026-12-03: the 2019 text was read

The base text of GBZ 2.1-2019 could not be reached in the first round. It was read on 2026-12-03 in two copies:

- A copy supplied by the site owner: PDF of 53 pages made with Word 2010 on 29 Aug 2019,
  SHA-256 `349a44ea961780ba9b52dec9356e54a31722cc46e17f001482464d62cfd02047`.
- The copy on the China CDC site,
  <https://www.chinacdc.cn/jkyj/hjwsyzdkz/bzxg/202109/W020220826468162167916.pdf>: PDF of 53 pages made with
  Word 2010 on 6 Sep 2019, SHA-256 `1fda5167317a55be7db01f98645bb50ae9c514127fcc3d95dbf90010264a0d02`.
  Every row links to this copy.

Neither file is in the repository.

How the rows were read. Each of the 37 rows with values was read once from the text layer and once,
independently, from the rendered page (by a second reader who did not see the first reading). The two readings
agreed on every value. `scripts/workplace/cn_limits.py <text dump>` repeats the check by script (row number,
CAS number and values together on the page) and passes on both copies.

The two copies differ on pages 7 to 37 in 22 places. All but one are names and layout (for example
"N,N-二甲基甲酰胺" for "二甲基甲酰胺"). The one that matters: Table 2, no. 34, asbestos fibres. The earlier
file prints "0.8 f/m3", the later one "0.8 f/mL". The later one is used (0.8 f/mL = 0.8 fibres per cm3;
the 2007 edition also had f/ml).

What the pages show.

- 37 agents have values (36 from the 2019 text, benzene from Amendment 1).
- 39 agents are marked verified with no values, which the pages show as "No specific limit": 23 are jobs,
  industries or processes, and 16 are substances for which Tables 1 and 2 have no row of their own (searched
  by CAS number and by the Chinese and English names). The note of each row says which.
- 6 radiation agents stay unverified ("Not checked yet"): their limits are in GB 18871-2002, which was not read.

Rows that stand for more than the agent's name says, or less:

- Strong inorganic acid mists: the row is for sulfuric acid and sulfur trioxide.
- Cobalt metal with tungsten carbide: the general row for cobalt and its compounds.
- alpha-Chlorinated toluenes and benzoyl chloride: only benzyl chloride has a row (MAC 5 mg/m3).
- Polychlorinated biphenyls: the row is for chlorodiphenyl with 54% chlorine.
- Trivalent antimony: the row is for antimony and all its compounds.
- Bitumens (both agents): the row is for petroleum asphalt fume, measured as benzene-soluble matter.
- Wood dust: the row is for hardwood dust, as total dust.
- Automotive gasoline: no value shown. Row no. 236 (solvent gasolines, 300 mg/m3) is for solvent grades.

Table 3 (biological limits) was not used.
