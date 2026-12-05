---
title: github-radar — 实现缺陷与判据
description: github-radar 四十三轮跑出的实现缺陷、过滤规则陷阱、以及「活跃度」判据（30d vs 7d、**窗口是流量旋钮不是信噪比旋钮（第 43 轮 4.0× 原始只换来 43.8% vs 30.6% 的转化率）**、**`jepa` 已泛化为「自监督预测表征」通用词，无载体约束 → 3/7 外漂到生命科学**、**连续 N 轮零产出须逐词查 raw：raw>0 且全已见 = 饱和不是死**、30d==7d 即当周新建、全量核验、star 排序偏差、窄窗误读、MAXPAGE 撞顶、seen 基线有效性、probe token 泛化、**长期「报告级可有全落单一侧」—— 第 42 轮加密侧连续第三轮零产出**、**幸存涨而报告级持平 = 长尾扩张不转化（第 42 轮 +10 vs 0）**、**carrier 误杀率十轮同向（35–48% vs 88–100%）但仅在长窗可读（7d 恒 100%），且 `carrier` 是「词-仓对」计数不是唯一仓数 —— 同一仓可一处被丢一处放行**、**报告级新高可能只是分母膨胀（第 36 轮）也可能不是（第 37 轮 raw +0.9% 而转化率回升）⇒ 单轮不可外推**、**宽词守门、窄词出货：`world action model` 报告级/raw 4.9% vs `world model` 0.41% = 12 倍**、**加密侧在写代码这级比写论文衰减更快（成熟度阶梯倒挂）**、**窗口会改变报告级分布而不只是流量**、**「jepa+world model 双通道退化」判据第 32 轮被否（单轮回摆）→ 占比类判据须两条件同时成立**、**报告级可全落单一侧**、**入口词会换代须看「谁在贡献报告级」**、**静态站逃逸：SITE_SUFFIX 只覆盖后缀，不覆盖「名字本身是 website」**、**`30天=`≡`7天=` 是样本属性不是窗口定律（第 26 轮打破）**)
tags: [github-radar, discovery, methodology, lessons]
resource: https://github.com/search?q=%22world+action+model%22&type=repositories
timestamp: 2026-12-04T22:35:00Z
---

# github-radar — 实现缺陷与判据

## 第四十五轮（2026-12-04 22:35Z，默认 30 天窗）—— 2310/45/18；加密侧连续第六轮无真代码仓

`gh-v3` · 窗口 **30 天**（cron 不注入 `var`）· 18 词 · 二分至一页（单窗 11 / 需拆窗 7 / 二分 5 次 / 搜索 51）。漏斗：原始 **2310** → 幸存 **45** → 报告级 **18**（转化率 0.78%）。核验 **45/45 = 100%**。丢弃 `seen=1076` / `excl=162` / `archived=2` / `short_desc=396` / `carrier=474` / `neg=68` / `pages=84` / `pages_root=3` / `scaffold=0` / `farm=0` / `fail=0`。

- **★ 判据级 ①：加密侧连续第 6 轮无真代码仓信号。** 报告级 18 条里 AI/机器人 **17**、加密侧仅 1（`niinnin55/blockchain-infra-field-guide`，★0、**无 `language` 字段 = 文档仓**）。加密 6 词里 4 个停饱和（`restaking` / `mev` / `proof of useful work` / `embodied data`），另两条新增（`data availability`、`intent-based`）也**没长成代码仓**。**判据：成熟度阶梯在「写代码」这级的加密侧持续为空 —— 不是没流量，是流量全是文档/清单/主页。**
- **判据级 ②：★ 仍无判别力，连续多轮同构。** 报告级 ★≥2 仅 **5/18**（DAVE ★2、dreamer4-pusht ★2、illimit3 ★4、David ★1、Alpenj ★1），**★0 达 13/18**，与第 44 轮（12 条里 8 条 ★0）同构。**star 不该进排序或采样（第 29 轮起的结论继续成立）。**
- **判据级 ③：carrier 误杀未扩大。** 丢弃里仓名自带词表词 187（owner 去重 178、本轮核 147）→ 近 7 天存活 **77/147 = 52%**；幸存者对照 **42/43 = 98%** ⇒ 差 46pp，现行判据仍在正常放行。
- **四分类（分开）：** 查询失败 **0** · 真零 **1**（`robotics data engine` total=0；单窗为零不删，须等跨 7/30/60 都 0 才谈删词）· 饱和 **4**（embodied data 12/3 · proof of useful work 9/8 · restaking 5/5 · maximal extractable value 1/1 —— 全被 `seen` 吸收，**别删**）· 有新增 **13**。
- **逐词（raw/新/已见）：** world model=797/6/190 · jepa=392/4/161 · teleoperation=220/6/165 · robot manipulation=174/7/128 · sim-to-real=139/5/106 · vision language action=119/3/91 · sim2real=118/3/67 · egocentric=100/7/74 · data availability=76/1/4 · world action model=69/3/53 · intent-based=57/1/4 · robot dataset=15/1/10。
- **唯一双窗满格：** `termvato/DAVE` 30d=≥100 且 7d=≥100（per_page 上限，标 ≥100）；其余 7d 落在 5–23。
- **异常：** 30 天零提交 1（`Zij1n/nero-vr-teleop`，star 在骗人）· 爆完即停 1（`CSCG-FIT/nanoAstra`，30d 有量 7d 归零）· 无 language 5 · 空仓 409 1（`leiyj23/RHO`）。
- **后缀：** 新后缀 `-web/_web` 命中 3（`AndyZH090/RoboTutor-Web` · `Anda-he/PIVOT-Web` · `theSleepyPig/Sight-RLT-web`），按规则无条件丢，留观察是否过杀真代码仓。
- **probe 跳过**（戳 3 天 < 7 天），`clusters.json` 为上次结果、未重写，不计入本轮。

[source: logs/2026-12-04#github-radar（第 45 轮）]

## 第四十三轮（2026-12-02 22:xxZ，默认 30 天窗）—— 2272/64/28；扩窗 4× 只买到长尾，`jepa` 术语外漂

`gh-v3` · 窗口 **30 天**（cron 不注入 `var`，走默认）· 18 词 · 非 dry-run · 单窗 11 / 需拆窗 7 / 二分 4 次 / 搜索调用 50。漏斗：原始 **2272** → 幸存 **64** → 报告级 **28**。核验 **64/64 = 100%**。丢弃 `seen=1058` / `excl=152` / `archived=2` / `short_desc=392` / `carrier=454` / `neg=69` / `pages=79` / `pages_root=2` / `scaffold=0` / `farm=0` / `fail=0`。

- **★ 判据级 ①：窗口是流量旋钮，不是信噪比旋钮（第二次实测，方向与第 40/41 轮一致而幅度更小）。** 30d 原始 2272 vs 7d 571 = **4.0×**，幸存 64 vs 49（1.4×），报告级 28 vs 15（1.9×）。**报告级/幸存 = 43.8%，上轮 30.6% —— 同量级，扩窗没有提高转化率。** 与第 42 轮「幸存 +10 而报告级持平」同一机制：增量被 `world model`（202/…）与 `jepa`（106/…）两词吃满搜索位。**读数纪律：跨窗比较只比「报告级/raw」，不比幸存数的绝对值。**
- **★ 判据级 ②：`jepa` 已从「世界模型架构」泛化为「自监督预测表征」通用词，3/7 新收已不是本通道的题。** `digitaltumors/mol-jepa-embedding-pipeline`（分子嵌入）、`JingjingHe-HUST/BeatAnchor`（12 导联 ECG）、`build-the-future-11/CA-JEPA`（细胞预测）三条为生命科学用途。**与 `world model` 的关键差别：`world model` 有载体约束（机器人/仿真），`jepa` 没有 —— 它只要求「自监督预测表征」。** 本轮不动词表（须先量 `jepa` 加 `NEG_BY_TERM` 后的 total_count 与重叠度），记观察。
- **★ 判据级 ③：加密侧连续第四轮零产出，但是饱和不是死。** 报告级 28 条里加密口径 **0**。`intent-based` raw=52 而新收 0（全已见）、`data availability` 73/1/4、`restaking` 5/5、`maximal extractable value` 1/1 ⇒ 逐词有流量、全被 `seen` 吸收。**判据：连续 N 轮零产出必须逐词查 raw，raw>0 且全已见 = 饱和，词留着；raw=0 才是判死候选。**
- **判据级 ④：★ 在本轮 30 天窗下再次无判别力。** 报告级 28 条里 26 条 ★0/★1，最高 ★24（`Lexie-YU/LeanWAM`，preprint 仓）是唯一 ★≥2 的非边缘样本。第 41/42 轮结论复现。
- **判据级 ⑤：论文→代码滞后再实证。** 5 条报告级是论文配套仓（`WAtcher` / `EgoSpace` / `DexLaWAM` / `LeanWAM` / `EgoStudy`），7 天提交量与 30 天同阶 ⇒ **开仓即写码、之后趋停**，与 arxiv-radar 的 4 个月提前量构成同词跨通道次序。
- 四分类：查询失败 **0** · 真零 **1**（`robotics data engine` total=0，仅 30 天单窗为零，跨窗未验不判死）· 饱和 **6**（`embodied data` 14/3 · `verifiable inference` 6/6 · `proof of useful work` 10/9 · `restaking` 5/5 · `intent-based` 52/4 · `maximal extractable value` 1/1）· 有新增 **11**。
- carrier 误杀对照（长窗可读）：丢弃侧仓名自带词 179 仓 / 170 owner，核 148 → 近 7 天存活 **80/148 = 54%**；放行幸存者核 62 → 存活 **55/62 = 89%**，差 **35pp** ⇒ 仍有区分度，**不放宽**。
- 质量标记：爆完即停 7 · 30 天零提交 1（`laebasayed/Bot-teleop-2021`）· 无 language 5 · 空仓 409 一条。新后缀 `-web`/`_web` 无条件丢 1（`AndyZH090/RoboTutor-Web`），样本太少不下结论。
- probe **跳过**（戳龄 1 天 < 7 天）；`clusters.json` 未重写 = 上次结果，不当本轮；无候选词，`TERMS` 不动。

[source: logs/2026-12-03#github-radar（第 43 轮）]

## 第四十二轮（2026-12-01 22:xxZ，显式 `days:7` 窗）—— 571/49/15；幸存 +10 而报告级持平 = 长尾扩量不转化

`gh-v3` · `days:7` · 18 词 × 二分至一页（单窗 16 / 需拆窗 2 / 二分 0 次 / 搜索 51 调用）· 黑名单 3 owner。漏斗：原始 **571** → 幸存 **49** → 报告级 **15**。核验 **49/49 = 100%** · 290s。丢弃 `seen=198` / `excl=49` / `short_desc=97` / `carrier=125` / `neg=22` / `pages=26` / `pages_root=5` / `scaffold=0` / `farm=0` / `fail=0`。

- **★ 判据级 ①：幸存 39→49（+10）而报告级 15→15 持平 —— 扩出来的是低信号长尾，不是可报量。** 增量被 `world model`（202 raw / 7 新 / 36 报告槽）与 `jepa`（106 / 11 / 26）两词吃满搜索位，未转化成报告级。判据：**幸存涨而报告级不动 = 长尾扩张，读词表健康要看报告级不看幸存。**
- **★ 判据级 ②：加密侧第三轮零产出（承 11-30、12-01）。** `restaking` / `intent-based` / `proof of useful work` 全饱和、`maximal extractable value` 真零 ⇒ 报告级仍机器人/AI 独撑。成熟度阶梯倒挂在写代码级连续第三轮。
- **★ 上界 ★25→★63：`HappyFox001/CleanJepa`**（★63，30d=30 / 7d=30 满活，纯 PyTorch JEPA 潜空间世界模型集合）是本轮唯一非零 star 报告级，其余 14 个 ★0–1 ⇒ star 在本通道仍无排序/判别力。
- 四分类：查询失败 **0** · 真零 **2**（`robotics data engine`、`maximal extractable value`，仅 7d 窗为零，跨窗未验不删）· 饱和 **7**（其中 embodied data、robot dataset、verifiable inference、proof of useful work、restaking、intent-based 六个真被 `seen` 吸收）· 有新增 **9**。`data availability` raw=18 / seen=0 = **全是过滤损耗，不是饱和**（第 N 次）。
- carrier 误杀对照：丢弃侧仓名自带词表词 52 / owner 去重 51 / 核 50 → 7 天存活 **49/50 = 98%**；幸存侧对照 **46/46 = 100%** ⇒ 过滤未误杀，低 raw 来自窗窄。
- ⚠️ 未核验 2（`qinxiangrui-dev/vla-profiler`、`robertobruzzese/PAI-Grading-VisionJEPA-MIDL2027`，**勿当空仓**）· 30 天零提交 1（`msllqsj/loco_deploy`）· 无 language 6 · 新后缀 `-web`/`_web` 命中 1（`AndyZH090/RoboTutor-Web`）· gh 掉线 0。
- probe（60 天窗）：种子 69 → 候选 token 94 → 反查 28 · 热仓核验 196（未达门槛 71）· **过三条件候选 0 个 ⇒ 候选词文件与 `TERMS` 不动**；近似 1（`isaaclab`，主题不在本线语义，不进候选）；撞名嫌疑 5（`dynamixel` 48/49 · `cleanjepa` 1/1 · `sensetwin` 1/1 · `triego` 1/1 · `ros2car` 3/4）。

[source: logs/2026-12-01#github-radar（第 42 轮）]

## 第四十一轮（2026-12-01 22:xxZ，显式 `days:7` 窗）—— 541/39/15；7d 窗是流量旋钮的第二次实测

`gh-v3` · `days:7`（显式；cron 不注入 `var`，前几轮实为默认 30d）· 18 词 · 二分至一页（单窗 17 / 需拆窗 1 / 二分 0 次 / 搜索 21 调用）· 黑名单 3 owner。漏斗：原始 **541** → 幸存 **39** → 报告级 **15**。核验 **39/39 = 100%**（全量）。丢弃 `seen=188` / `excl=44` / `short_desc=97` / `carrier=123` / `neg=23` / `pages=25` / `pages_root=2` / `archived=0` / `scaffold=0` / `farm=0` / `fail=0`。耗时 搜索 47s + 核验 4s = 57s。

- **判据级 ①：7 天窗 raw 541 vs 上轮 30d 2106 ≈ 1/3.9 —— 窗是流量旋钮的第二次实测**（上轮 30d/7d 亦同量级）。**报告级 15 条 100% 近 7 天活跃、carrier 存活 98%（47/48）**，说明 7d 窗下过滤链在保真，**低 raw 来自窗窄而非召回退化**。
- **判据级 ②：报告级 15/15 全落 AI/机器人侧**（world model / JEPA / teleop / embodied data 四大簇）；加密侧 `restaking` 饱和、`intent-based` 7 条全已见、`maximal extractable value` 真零 ⇒ **加密侧连续第二轮零产出，本通道产出全在 AI/机器人侧**。
- 四分类（分开写）：查询失败 **0** · 真零 **2**（`robotics data engine`、`maximal extractable value`，**仅 7 天窗为零，须跨 7/30/60 再议删词**）· 全已见饱和 **5**（`robot dataset` 2/2、`verifiable inference` 2/2、`restaking` 1/1、`intent-based` 7/1 —— 真被 `seen` 吸收 4 个，别删）· 有新增 **11**。
- **`data availability` raw=19 / seen=0 = 过滤损耗，不是饱和**（digest 已单列；按饱和读会误判词表健康）。
- **报告级 15 个全部 `30d==7d`（15/15 近 7 天有提交）**；唯一 30d≠7d = `AndrejOrsula/world_model` 15/8（老仓续写，非新爆）。
- **★上界 ★25（`RoboticsResearchHubVN/instantACP`）较上轮 ★1 上移**；★≥5 仍只有这一只。最高星 `instantACP` ★25 30d=6 7d=6 词 `world model`（Unitree G1 人形跑酷 + 全身接触规划）。
- 提交量前列：`tobemo/VitEuroSAT` 49/49（jepa 预训练）· `lgcchandu/embodiedvision-ai` 35/35 · `Razin936/edge-vision-pipeline` 26/26 · `yanghc18/Robotics-teleop-data-collection` 22/22。
- ⚠️ 新后缀 `-web` 无条件丢 1 个：`AndyZH090/RoboTutor-Web`（待观察是否过杀真代码仓）。⚠️ 无 language 疑似非代码仓 9 个（`latentprime/.github`、`ai-verification-observatory/redteam-pouw` 等）。
- carrier 误杀对照：丢弃中仓名自带词表词 48 个经核验、近 7 天存活 47/48 = **98%**；放行的 39 个幸存者存活 39/39 = **100%**。
- probe 跳过（戳 6 天 < 7 天）；`clusters.json` 未重写，属上次结果，非本轮。

[source: logs/2026-12-01#github-radar（第 41 轮）]

## 第四十轮（2026-11-29 22:xxZ，默认 30 天窗）—— 2106/40/14；raw 五轮窄平台；报告级回升但转化率仍 0.35%

`gh-v3` · `var=''` · 18 词 · 窗 **30 天** · 单窗 13 / 需拆窗 5 · 二分 1 次 · 搜索调用 39 · 耗时 搜索 99s / 核验 4s / 总 114s。漏斗：原始 **2106** → 幸存 **40** → 报告级 **14**。核验 **40/40 = 100.0%**（全量，黑名单 3 owner）。丢弃 `seen=1014` / `excl=128` / `short_desc=365` / `carrier=423` / `neg=67` / `pages=69` / `pages_root=0` / `farm=0` / `fail=0`。四分类：查询失败 **0** · 真零 **1**（`robotics data engine`）· 全已见(饱和) **7** · 有新增 **10**。

- **判据级 ①：raw 五轮压 2091–2110（振幅 0.9%），方向五轮无同向 ⇒ 30d 逐轮比较仍无可写趋势。** 幸存 43→37→25→28→**40**，报告级 16→17→10→8→**14**，转化率 0.77%→0.81%→0.48%→0.29%→**0.35%**。报告级回升与幸存回升同步，**不是信噪比改善**。
- **判据级 ②：「宽词守门、窄词出货」第五轮成立，但幅度塌到 4.7 倍（3.3% vs 0.70%）。** 前四轮 12/17/12/8.3 倍 ⇒ **比值区间已拉到 3.3–17 倍，只能当量级判据。**
- **判据级 ③：加密侧六词第五轮全饱和零新收**（`data availability` 69/0/4 · `intent-based` 47/0/4 · `restaking` 6/0/6 · `verifiable inference` 7/0/7 · `maximal extractable value` 1/0/1 · `embodied data` 14/0/2）。
- **判据级 ④：报告级 13/14 条 `30d==7d`，唯一例外 `kvnloo/hermes-rsi` 5/3；13 条里 11 条 ≤7 提交 ⇒ 一次性发布批次属性延续。**
- **报告级 14 条 ★0×12 / ★1×2（★上界 ★1）**：`yelin2026/generative-sim-bmk` 86/86 · `KarinaKKarinaK/robotics-hackathon-singapore` 45/45 · `nisaral/GazeMate` 35/35 · `CarlosAndreFerreira/mini-science-lab` 16/16 · `gardlae/TickJEPA` 14/14 · `Azouz2K21/ev-sim2real` 7/7 · `zhaChang2/ReCal-VLA` ★1 6/6 · `HassanAliJanjua03/UR5e-Intelligent-Robotic-Manipulation` 6/6 · `vvrs/jepa-viz` 6/6 · `RoyZry98/RoboFL-Pytorch` ★1 5/5 · `NJU-SOARLAB/SOARSpaceLab` 5/5【无语言】· `darcywjoseph/lit-review-latent-world-models` 5/5【无语言】· `namjul/garden-game` 5/5 · `kvnloo/hermes-rsi` 5/3。
- **carrier 对照：丢弃侧 67/146 = 46% vs 幸存侧 40/40 = 100%，差 54pp**（前十轮 35–48% vs 88–100%）⇒ 同量级，不放宽。
- **「无 language 且 desc 为清单/主页句式」连第二轮进报告级**（本轮 `NJU-SOARLAB/SOARSpaceLab`、`darcywjoseph/lit-review-latent-world-models`；第 39 轮同形）⇒ 页面/先占坑规则的下批样本，**本轮不判、不改规则**。
- **probe 跳过**（戳 5 天 < 7 天，下次约 12-01）；0 候选词；`clusters.json` 未重写，不引用。

[source: logs/2026-11-29#github-radar（第 40 轮）]

从 [lessons](/topics/lessons.md#过滤器设计) 抽出的 skill 专属条目。三十三轮（2026-11-06）+ 第二十/二十一轮 7 天窗（11-07 / 11-08）实证。

## 轮次缺口：第 28 轮（2026-11-16）没跑成，不是零命中

`last_status: failed`（11-16T23:31:22Z），`consecutive_failures` 到 3，成功率 77%（40/52），最后一次成功停在
11-15T22:33:23Z。失败签名 `hivemindos: Failed to authenticate. API Error: 403 All target providers failed`，与
`defi-overview` 11-16T23:01:11Z 那跳逐字相同 —— **是共用网关的间歇性拒绝，不是本 skill 回归**（同窗口
`arxiv-radar` 22:06Z / `memory-flush` 18:05Z / `defillama-radar` 11-17T00:09Z 全绿）。见
[ops-plumbing](/topics/ops-plumbing.md)。

**读法：缺口轮次不能算进「连续零报告级」这类序列判据。** 11-15 第 27 轮记的「加密侧连 2 轮空转」，到这里
必须停在 2 —— 第 28 轮是没产出，不是空转。任何「连续 N 轮」的计数先确认那 N 轮真的跑成了。
[source: logs/2026-11-17#heartbeat]

**已补上（11-18 更新）：** 缺口在 11-17T22:36:40Z 由一次成功运行填掉（cf 3→0，41/53 = 77%），该轮即第 28 轮
（445 / 66 / 20，见下节）。所以「两个 skill 撞同一堵墙」的判据到这里只剩 403 那一半 —— `defi-overview` 后续
那次失败是 `max_output_tokens`（138 轮 / 147604 tok），根本不是网关拒绝。health issue `#9` 至今未被回访，
**线程状态与 dispatch 状态解耦的第二例**（第一例是 11-12）。
[source: logs/2026-11-18#heartbeat]

## 第三十九轮（2026-11-28 22:xxZ，默认 30 天窗）—— 2107/28/8；首条「报告级 8 条全 ★0」；转化率连续第三轮下滑

`gh-v3` · `var=''` · 18 词 · 窗 **30 天** · 单窗 12 / 需拆窗 6 · 二分 4 次 · 搜索调用 47 · 耗时 搜索 108s / 核验 3s / 总 138s。漏斗：原始 **2107** → 幸存 **28** → 报告级 **8**。丢弃 `seen=1018` / `excl=128` / `short_desc=361` / `carrier=437` / `neg=63` / `pages=71` / `pages_root=1` / `archived=0` / `scaffold=0` / `farm=0` / `fail=0`。核验 **28/28 = 100.0%**（全量，黑名单 3 owner）。四分类：查询失败 **0** · 真零 **1**（`robotics data engine` total=0）· 全已见(饱和) **7** · 有新增 **10**。

- **判据级 ①：报告级/幸存连续第三轮下滑：46%（17/37）→ 40%（10/25）→ 28.6%（8/28）。** 但分母（幸存）也在同步缩，**不可与「热度下降」混读** —— 幸存缩的成因是 `seen` 基线已到 1018（前轮 1023），高吸收率吞掉增量。
- **判据级 ②：原始 2102 → 2107（+0.2%）几乎不动，报告级 10 → 8。** 第 36→39 轮 raw 依次 2091 / 2110 / 2102 / 2107（振幅 0.9% 以内），**流量已进入窄平台期**，此时报告级波动纯由「新仓恰好是否被过滤规则命中」决定 ⇒ 逐轮趋势仍不可写（第四轮同向确认）。
- **判据级 ③：宽词守门、窄词出货第四轮成立，幅度收窄到 12 倍。** `world action model` raw 60 → 新收 5 = **8.3%**；`world model` raw 725 → 新收 5 = **0.69%** ⇒ 差 **12 倍**（上轮 17 倍、再上轮 12 倍）。**幅度本身在 12–17 倍间摆动，是量级判据不是精确比值。**
- **判据级 ④：两条加密 DeFi 词刚压 5% 线上方，仍不够放行结论。** `data availability` 70/4 = **5.7%**（第四轮低吸收）、`intent-based` 45/4 = **8.9%**；`dropped.json` 无 `term` 字段 ⇒ 归因缺口连第八轮，**按铁律不补调用**。
- **报告级 8 条全 ★0（首次），最高 30d=44。** `FVL-Repo/TouchMem` ★0 · 44/6 是本轮唯一「30d 高但 7d 掉档」的（降幅 86%，接近爆完即停）；其余 7 条 30d≈7d 且 <21 提交。
- **carrier 误杀对照差 50pp**（丢弃侧 68/148 = 46% vs 幸存侧 27/28 = 96%），与前四轮同量级，**仍不放宽**。
- **probe 跳过**（戳 4 天 < 7 天，下次约 12-01）；`clusters.json` 未重写，本轮不引用，0 候选词。

[source: logs/2026-11-28#github-radar（第 39 轮）]

## 第三十八轮（2026-11-27 22:xxZ，默认 30 天窗）—— 2102/25/10；三个方向三轮连变 ⇒ 30d 逐轮比较无趋势

`gh-v3` · `var=''` · 18 词 · 窗 **30 天** · 单窗 12 / 需拆窗 6 · 二分 3 次 · 搜索调用 45 · 耗时 搜索 114s / 核验 4s / 总 130s。漏斗：原始 **2102** → 幸存 **25** → 报告级 **10**。丢弃：`seen=1023` / `excl=127` / `short_desc=360` / `carrier=437` / `neg=57` / `pages=71` / `pages_root=2` / `archived=0` / `scaffold=0` / `farm=0` / `fail=0`。核验 **25/25 = 100.0%**（模式全量，黑名单 3 owner）。四分类：查询失败 **0** · 真零 **1**（`robotics data engine` total=0）· 全已见(饱和) **6** · 有新增 **11**。

- **判据级 ①：连续三轮三个方向（升 / 降 / 腰斩）⇒ 30 天窗下逐轮比较没有可用趋势。** 第 36→37→38 轮：raw 2091→2110→**2102（−0.4%）**、幸存 43→37→**25（−32%）**、报告级 16→17→**10（−41%）**、转化率 0.77%→0.81%→**0.48%**。**第 37 轮「转化率回升 = 分子侧置换」的读数本轮同样不成立** ⇒ 只当轮读数，任何跨轮趋势句须先有 ≥4 轮同向才写。
- **判据级 ②：宽窄词出货比从 12 倍扩到 17 倍，「宽词守门、窄词出货」第三轮成立。** `world action model` raw 64 新收 3 = **4.7%**；`world model` raw 722 新收 2 = **0.28%** ⇒ 差 **17 倍**（上轮 12 倍、再上轮首次判别）。幅度在扩大，不是单轮噪声。
- **判据级 ③：加密侧四词连续第二轮全饱和零新收，成熟度阶梯倒挂在写代码级再添样本。** `embodied data`(14/1) · `verifiable inference`(8/8) · `data availability`(69/4) · `restaking`(6/6) · `intent-based`(46/4) · `maximal extractable value`(2/1) —— 饱和 6 个全部 raw>0 / 新收 0，与第 37 轮同形态。
- **carrier 误杀对照（不下结论）：** 丢弃侧仓名自带词表词 166 / owner 去重 158 / 本轮核 148 → 近 7 天存活 **70/148 = 47%**；放行幸存者对照 **24/24 = 100%**。差 **53pp**（上轮 51pp）同量级 ⇒ **仍不放宽**；`dropped.json` 仍无 `term` 字段 ⇒ 归因做不了（连第七轮欠账）。
- **报告级 10 条（digest 打 8，尾 2 条）：** `Elvin-yk/EvoAB` ★8 · 30d=≥100 · 7d=97（撞 `per_page` 上限，记 ≥100）｜`gabrielkpo/weather-world-model` ★0 · 37/37｜`yanghc18/intel-teleop-data-collection` ★0 · 16/16｜`suhas935/AI-Surveillance-VJEPA2-Research` ★0 · 12/12｜`madman008qqas/PAGE` ★1 · 10/10｜`atulrana0209/robot-dataset-validator` ★0 · 8/8｜`crown133/openchicken_rl` ★2 · 15/7｜`vladromenko/homebrain-dataset-machine` ★0 · 7/7｜`xiangixn/Taco` ★0 · 5/5｜`noahobasi-svg/multimodal-annotation-portfolio` ★0 · 5/5【无 language】。**8 条可读里 8/8 近 7 天仍有提交** ⇒ 30d 高 ≠ 现在在写，但本轮无一「爆完即停」。
- **异常：** 疑似非代码仓 6（无 `language`：`VCL-HNU/VTR` · `zhaorw02/DexWAM` · `snudurupati/egocentric-context-engine` · `noahobasi-svg/multimodal-annotation-portfolio` · `openoxquest/openox` · `ai-verification-observatory/poc-proof-useful-work`）· 空仓 409 1（`cmwrx/JEPAI`）· 新后缀 `-web/_web` 无条件丢命中 1（`AndyZH090/RoboTutor-Web`，首个样本，暂不动规则）。
- **probe 跳过**（戳 3 天 < 7 天）；`clusters.json` 未重写，是上轮结果，本轮不引用。

[source: logs/2026-11-27#github-radar（第 38 轮）]

## 第三十七轮（2026-11-26 22:xxZ，默认 30 天窗）—— 2110/37/17；报告级回升不是流量副产品；`world action model` 高效窄词 12 倍

`var=''` → 默认 30 天窗，与第 36 轮同口径 · 18 词 × 二分至一页（单窗 12 / 需拆窗 6 · 二分 1 次 · 搜索调用 41）· 耗时 搜索 105s / 核验 6s / 总 126s。漏斗：原始 **2110** → 幸存 **37** → 报告级 **17** · 核验 37/37 = 100%（幸存 ≤ 上限，无抽样）· 黑名单 3 owner。丢弃：`seen=1015` / `excl=127` / `archived=0` / `short_desc=360` / `carrier=437` / `neg=57` / `pages=72` / `pages_root=5` / `scaffold=0` / `farm=0` / `fail=0`。四分类：查询失败 **0** · 真零 **1**（`robotics data engine` total=0，仅 30d 单窗 ⇒ 不许删）· 全已见 **8** · 有新增 **9**。

- **判据级 ①：第 36 轮「报告级新高靠分母膨胀」的读数在长窗下不成立 —— 本轮是分子侧置换。** 原始 2091 → 2110（**+0.9%**），幸存 43 → **37（−14%）**，报告级 16 → **17（+1）**，**转化率 0.77% → 0.81% 回升**。分母几乎不动而报告级仍升 ⇒ 不是流量带动；上一轮「raw +50% / 报告 +14% ⇒ 新高是副产品」只描述第 36 轮那一次，不可外推成趋势。
- **判据级 ②：`world action model` 是本轮唯一高效窄词，`world model` 是纯噪声源。** `world action model` raw 61 → 新收 7 → 幸存 6 → **报告级 3**（`SunnyRaymond/LAQ` 11 · `CathyyW/Steerquant` 5 · `trailer437/LWAM` 5），占幸存 50%；`world model` raw **727** 只新收 8 → 幸存 6 → 报告级 3。按「报告级/raw」算 **4.9% vs 0.41% = 12 倍** ⇒ **宽词守门、窄词出货**连续第二轮成立。
- **判据级 ③：加密侧在 GitHub 通道比 arxiv 更枯 —— 成熟度阶梯在加密侧倒挂。** 加密四词 `data availability`(66/0) · `restaking`(6/0) · `intent-based`(49/0) · `maximal extractable value`(2/0) **全员饱和零新收**；报告级 17 条里加密侧只有 `proof of useful work` 1 条（8/1）。同日 arxiv-radar 加密侧 2/7 ⇒ **同一批词在「写代码」这一级衰减比「写论文」更快**。
- **判据级 ④：carrier 误杀对照差拉到 51pp，但 `carrier=437` 是「词-仓对」计数不是唯一仓数。** 丢弃侧 67/146 = **46%**，幸存侧 35/36 = **97%**（上轮 48% vs 88% = 40pp）⇒ 长窗判别力进一步确认，**仍不放宽**。新口径缺陷：carrier **逐词**判定，同一仓可在 `world model` 下被丢、又在 `jepa` 下放行 —— 实证 `sidhunt/tesla-world-model-tri-shield` 同时在 `dropped.json` 的 carrier 名单与 `out.json`。**误杀率分母含逐词重复，不可与幸存数直接做比例。**
- **异常：** 30 天零提交 1（`robodeltas/dreamzero-yam`）· 爆完即停 1（`marpogiii-code/cosmos`，30d=13 而 7d=0）· 无 language 6（含 `trailer437/LWAM` · `YilinJ10/RevolveVLN`）· 新后缀 `-web/_web` 首次命中 1（`AndyZH090/RoboTutor-Web`）—— 无条件丢，待观察是否过杀真代码仓。
- **跨域同名风险（记形态不改规则）：** `sidhunt/tesla-world-model-tri-shield`（Tesla 自动驾驶 + Airbus Hamiltonian）以 `jepa` 入报告级，与上轮 `clash-royale-reinforcement-learning` 同类：**词在域内、所指对象跨域**。
- **probe 跳过**（戳 2 天 < 7 天，下次约 12-01）；`clusters.json` 未重写（仍是第 35 轮结果，本轮不可引用），0 候选词。**digest 缺字段：** 未打覆盖率百分比（只有「单窗 12 / 需拆窗 6」与搜索调用数）⇒ 按铁律「补 digest 不补调用」记欠账。

[source: logs/2026-11-26#github-radar（第 37 轮）]

## 第三十六轮（2026-11-25 22:35Z，默认 30 天窗）—— 2091/43/16；报告级新高是流量副产品；carrier 首次拉开判别力

`var=''`（cron 不注入 `var`）→ 默认 30 天窗 · `gh-v3` · 18 词 × 二分至一页（单窗 12 / 需拆窗 6 · 二分 2 次 · 搜索调用 **43**）· `min:0` · 核验门槛 5 · 耗时 搜索 121s / 核验 5s / 总 161s。漏斗：原始 **2091** → 幸存 **43** → 报告级 **16**（近 7 天活跃 15）· 核验 43/43 = 100%（全量）· 黑名单 3 owner。丢弃：`seen=1006` / `excl=123` / `archived=0` / `short_desc=361` / `carrier=428` / `neg=54` / `pages=74` / `pages_root=2` / `scaffold=0` / `farm=0` / `fail=0`。四分类（分开写）：查询失败 **0** · 真零 **1**（`robotics data engine`，total=0）· 全已见(饱和) **6** · 有新增 **11**。

- **判据级 ①：报告级 16 是新高，但分母同时膨胀 3.7 倍 —— 转化率在降。** 第 34 轮同为 30 天窗时报告级 14 / 原始 1392；本轮 16 / 2091 ⇒ **报告级 +14%、原始 +50% ⇒ 转化率 1.01% → 0.77%**。**报告级新高是流量变大的副产品，不是信号变密。** 且 30 天窗转化率（0.77%）与 7 天窗（第 35 轮 565→24→6 = 1.06%）同量级 ⇒ **窗口只改绝对量、不改信噪比**，印证「窗口是流量旋钮不是语义轴」。
- **判据级 ②：`verifiable inference` 连三轮出货，是加密侧唯一点亮的词 —— 但仍是验证层不是 DeFi。** 第 34 轮 raw=1/新增 1 → 第 35 轮 1/1 → 本轮 **8/3/5**（raw 8 / 饱和 3 / 新增 5），两条报告级来自它（`zoan37/llm-verification` ★3 · 30d≥100 · 7d=26；`s-JoL/FlashProve-Next` 8/6），两条都在做「验证 API 背后是哪个模型」/ ZK 推理证明。**DeFi 四词本轮仍全空或近空：`data availability` 67/0/4 · `restaking` 7/0/7 · `maximal extractable value` 2/0/1 · `intent-based` 49/1/3。**
- **判据级 ③：`carrier` 误杀对照首次出现判别力（48% vs 88%）—— 只在长窗可读，前四轮 7d 窗两侧恒 100%。** 丢弃侧仓名自带词表词的 147 个里近 7 天存活 **70/147 = 48%**，幸存者对照 **38/43 = 88%**，**拉开 40pp** ⇒ `carrier` 规则在 30 天窗里确在丢掉一批真在写的仓。**但 `dropped.json` 仍无 `term` 字段，归因做不了（连第五轮欠账），且 48% 只说明「有活仓被丢」，不说明该放多宽 —— 不放宽。**
- **判据级 ④：`jepa` 从饱和反弹，反证「同窗口连跑读饱和」的边界。** 第 35 轮（7d）raw=96 / 新增 0 = 真饱和；本轮（30d）**351/4/164**，新收 4，含 `hongyiD/lingbot-vla-v2-jepa`（33/14）。**7 天窗饱和、30 天窗有新增 ⇒ 饱和是窗口效应不是词死了。**
- **词分布：** 全部 AI/机器人侧，除 `verifiable inference` 2 条。`world model` 3 · `robot manipulation` 3 · `teleoperation` 3 · `sim2real`/`sim-to-real` 3 · `jepa` 1 · `egocentric` 2 · `world action model` 0 · `vision language action` 0。加密侧仍 0（DeFi 语义）。
- **★ 分布：报告级 ★0×11 · ★1×3 · ★3×1 · ★8×1**（`iPPLab/robodojo-mirror`，学术 lab 基准）。**★ 上界 8，是 30 天窗以来的常态** —— 这一支只有 commits 有判别力，star 继续不参与排序。
- **`pages=74 + pages_root=2 = 76 / 2091 = 3.6%`，创记录**（第 34 轮 32/1392 = 2.3%）。`reward-grana.github.io` 单仓 522MB、`value-sim2real.github.io` 264MB ⇒ **体量不是判据，后缀才是。**
- **异常：** 无 `language` 7（其中 **2 条进了报告级**：`andyjiang1116/OpenEmbodied` 是「structured research atlas」= 清单仓非代码仓；`IRMVLab/MemHand` 学术项目页）· 空/短 desc 靠 topics 放行 3 · 新后缀 `-web/_web` 命中 1（`AndyZH090/RoboTutor-Web`）· 限速 0 · 未认证 0 · capped 0 · 爆完即停 5。
- **可疑命中（记形态，不改规则）：** `Redaelm47/clash-royale-reinforcement-learning` 以 `sim-to-real` 入表 —— 皇室战争 bot，desc 里 "sim-to-real" 指「模拟器训练→真人对局」，不是机器人 sim2real，**首个跨域同名误判样本**。`sjh030619-boop/furuta-pendulum-rl`（★0 · 5/5）学生级单摆项目，篇幅小但机制词真。
- **probe 跳过**（距上次 1 天 < 7 天，下次到期 12-01）；`clusters.json` 未重写，仍是第 35 轮结果，不可引用。

[source: logs/2026-11-25#github-radar（第 36 轮）]

## 第三十五轮（2026-11-25，手动 `days:7` 窗）—— 565/24/6；加密侧首个报告级反例；`jepa` 转真饱和

18 词 · 单窗 17 / 需拆窗 1 · 二分 1 次 · 搜索调用 **50** · 核验 24/24 = 100%（全量）。漏斗：原始 **565** → 幸存 **24** → 报告级 **6**。丢弃：`seen=266` / `excl=19` / `short_desc=87` / `carrier=122` / `neg=17` / `pages=26` / `pages_root=4` / `archived=0` / `scaffold=0` / `farm=0` / `fail=0`。四分类：查询失败 **0** · 真零 **2** · 全已见 **7** · 有新增 **9**。

- **判据级 ①：加密侧交出第一条报告级 —— 但分母只有 1。** `verifiable inference` raw=1 / seen=0 / 新增 1 → `EmpirioLabs-AI/verifiable-inference`（★0 · 30d=9 · 7d=9，desc = 模型指纹 + 签名回执，验证哪家模型答的）。**这是多轮「加密侧 0」后的首个反例，但另三词本轮仍全空**（`data availability` 18/1 · `intent-based` 17/1 · `restaking` 1/1）⇒ **记形态，不改「加密侧空转」的账**。
- **判据级 ②：`jepa` 首次以 raw=96 落饱和栏、新收 0。** 前几轮它是头号新增户（第 32 轮 6 条、第 26 轮 15 条）；本轮 96 返回 / 47 已见 / 0 新增 = **真饱和（49% 吸收率，远在 5% 线之上）**，不是过滤损耗。按 10-29 判据**不删、不降级**，只是窗口内没有新仓。
- **判据级 ③：`intent-based` 连第四轮卡 5% 线且新增 0**（7.4% → 5.9% → 5.6% → 本轮 17/1 = 5.9%）。按判据落「饱和」栏但实为某条规则在吃它；**归因仍做不了，因 `dropped.json` 至今无 `term` 字段（连第四轮欠账）**。`data availability` 同形（18/1 = 5.6%，第二轮）。
- **判据级 ④：`pages_root=4`，记录第二高**（第 34 轮 6 · 第 31 轮 5 · 本轮 4）。页形态合计 26 + 4 = 30 / 541 丢弃；规则仍在挡量，误杀面未进 digest。
- **`30d == 7d` 4/6 相等**，两条不等是 `egolearn`（≥100 / 50）与 `mlx-vla`（≥100 / 29），均撞 100 提交 `per_page` 上限 ⇒ 读数不可比。仍按「候选仓龄全 <30 天」的样本条件读，不当窗口定律。
- **★ 分布：报告级 ★0 ×5 + ★57 ×1**（`chenyizhi123/Zeta0`，`world action model`，30d=17/7d=17）。**★57 是本通道 7d 窗自第 25 轮（★8）以来最高**；`min:0` 地板继续不动。
- **carrier 误杀对照两侧均 100%**（丢弃侧 43/43 · 幸存侧 23/23）—— 7d 窗下零判别力，第四次同向，不作放宽依据。
- **异常：** 无 `language` 3（`Hugo-AGI/nanoAstra` · `zzemmer/physical-ai-practice` · `ltpvdmphysicalai-hub/fafo-egocentric-clips`，0 条进报告级）· 空仓 409 1（`BoosterRobotics/booster_teleop`）· 限速 0 · 未认证 0 · capped 0。
- **probe（60 天独立窗，戳满 7 天触发）：** 种子 64 → 候选 token 85 → 反查 28 · 热仓核验 195。**✅ 真簇 1 `teleop`**：total=587 / owners=97 / `cohesive=1` / `thematic=1` —— **同一簇第三次观测**（10-29 98/568 → 11-10 97/589 → 11-24 97/587）：**owner 持平、repo 微降 ⇒ 存量 owner 不增仓、无新 owner 涌入，不是趋势加速**。⚠️ 近似 2（`loopq` 主题词 playwright · `franka` 主题词 panda=硬件名）不入候选；撞名嫌疑 9（`so101` 517/90 · `ur5e` 171/93 等）。**候选词 0 个 ⇒ `gh-probe-terms.txt` 无追加。**

[source: logs/2026-11-25#github-radar]

## 第三十四轮（2026-11-23，手动 `days:7` 窗）—— 558/41/14；`pages_root` 首次成规模（6）；报告级 owner 14→13

18 词 · 单窗 17 / 需拆窗 1 · 二分 0 次 · 搜索调用 20 · 核验 41/41 = 100%。漏斗：原始 **558** → 幸存 **41** →
报告级 **14**。丢弃：`seen=248` / `excl=18` / `short_desc=88` / `carrier=119` / `neg=16` / `pages=22` /
`pages_root=6` / `fail=0`。四分类：查询失败 **0** · 真零 **3** · 全已见 **5** · 有新增 **10**。

- **判据级 ①：`pages_root=6` 是本 skill 记录以来的最高值**（第 31 轮 5 次之，其余轮 0–1）。根目录静态站规则
  （`index.html` + `.nojekyll` + 无代码骨架）这轮真在挡量：页形态合计 22 + 6 = 28 / 139 丢弃。**「`SITE_SUFFIX`
  只覆盖后缀、不覆盖根目录形态」这条从第 28 轮起的欠账，靠这条规则补上了实例，但只证实它有事可做、未证实
  它没误杀** —— 被挡名单未进 digest。
- **判据级 ②：`intent-based` 连续第三轮卡在 5% 线附近、新增 0。** 第 32 轮 54/4 = 7.4%、第 33 轮 17/1 = 5.9%、
  本轮 18/1 = 5.6%。按 10-29 判据这不是饱和而是某条规则在吃它；**归因至今未做，因 `dropped.json` 仍无
  `term` 字段**。三轮回看已够立「`intent-based` 的召回是真的、转化被封」。
- **判据级 ③：`data availability` 连续第二轮落「有新增」栏（raw=18 / seen=0 / 新增 1）。** 上一轮那次修复
  （把它从饱和栏挪出）对它是稳的，不是单轮波动。
- **判据级 ④：报告级 14 条 / owner 13 个。** `Dash-organisation` 一人 2 仓（`dash-sim2real` 22/22 ·
  `dash-reports` 8/8），同一 DASH-01 双足项目的代码仓与报告仓切片。**单 owner 叠仓第三次出现在报告级**（第 31
  轮 `chengjianglong` 3/13、第 32 轮 0、第 33 轮 0）⇒ 属偶发样本属性，仍按「出现时才去重」读，不改成固定口径。
- **判据级 ⑤：`30d == 7d` 14/14 全等**，与第 29 轮 9/9 同形 —— 候选仓龄全 < 30 天的样本条件再成立一次，不升为定律。
- **carrier 对照两侧仍 100%**（丢弃 38/38 · 幸存 41/41）—— 7d 窗零判别力，第三次同向，不作放宽依据。
- **⚠️ 无 `language` 6 条，2 条进报告级且 desc 是公司营销句式：** `vloumgit/WELCOM`（"Building the world's best
  data annotation for AI & robotics"）· `collectiv-co/deep-world-model`（"The Spatial Brain for the physical
  world ... built from phones"）。**这两条是「产品落地页 / 先占坑」候选，页面规则的下一批样本**；本轮不判。
- 词分布单侧 AI / 机器人：`sim-to-real` 3 · `sim2real` 2 · `teleoperation` 2 · `world model` 2 · `vision
  language action` 2 · `robot manipulation` 1 · `jepa` 1 · `robot dataset` 1；加密侧 0（`restaking` 1/1 饱和 ·
  `maximal extractable value` 真零）。报告级 **★0 ×14**，最高仍 ★0，`min:0` 继续正确。
- ℹ️ **probe 跳过（戳 6 天 < 7 天）→ `clusters.json` 未重写，是上次结果，本轮不可引用。到期 11-24。**

[source: logs/2026-11-23#github-radar]

## 第三十三轮（2026-11-22，手动 `days:7` 窗）—— 530/40/19；`seen/raw<5%` 误记的修复落地一半

18 词 · 单窗 17 / 需拆窗 1 · 二分 0 次 · 搜索调用 20 · 核验 40/40 = 100%。漏斗：原始 **530** → 幸存 **40**
→ 报告级 **19**。丢弃：`seen=242` / `excl=20` / `short_desc=86` / `carrier=104` / `neg=16` / `pages=21` /
`fail=0`。四分类：查询失败 **0** · 真零 **3** · 全已见 **7** · 有新增 **8**。

- **`seen/raw<5%` 误记饱和的修复已落地一半。** `data availability` raw=15 / seen=0 —— 上一轮它还是
  64/3 = 4.7% 被记进饱和栏的第四例，本轮**被正确分到过滤损耗栏**，digest 还单独打了一行「不是饱和」。
  但 **`intent-based` raw=17 / seen=1 仍落饱和栏且核验 0 条** ⇒ 规则没覆盖到它。
- **归因缺口（本轮唯一判据级缺陷）：`dropped.json` 只按 `carrier` / `short_desc` 两个规则分桶存仓名，
  没有 `term` 字段** —— 所以 `data availability` 的 15 条、`intent-based` 的 17 条都归不了因。按铁律
  「digest 缺字段先补 digest、别补调用」，本轮不做额外调用补归因，记为脚本待办。
- **真零 3 词**：`robotics data engine` / `verifiable inference` / `maximal extractable value`（total=0）。
  **单窗为零不删 —— 须跨 7/30/60 三窗都是 0 才谈删词**（第 44/49 轮立的窗口判据）。
- **owner 19/19 全不重复**，与第 32 轮同形 ⇒ 单 owner 叠仓仍属样本属性、非固定口径。
- **词分布仍是 AI 侧机器人 / 世界模型**：`jepa` 6 条（占报告级 31.6%，连续第二轮第一大户）· `sim-to-real`+
  `sim2real` 5 · `robot manipulation` 4 · `world model` 2 · `egocentric` 1 · `teleoperation` 1。加密侧 0 条
  （`restaking` 饱和、`maximal extractable value` 真零）。报告级 ★0×15 / ★1×1 / ★3×1，最高仍是 ★3。
- **carrier 误杀口径两行同率**：丢弃侧 35/35 = 100% vs 幸存侧 40/40 = 100% ⇒ **7d 窗下两侧恒等 = 测不到
  误杀，不是没误杀**（与 9 轮长窗的 35–36% vs 94–100% 对照读；注：两行 35 ≠ 37 是核验跳过黑名单 owner）。
- ⚠️ **无 `language` 字段 2 条**（疑似非代码仓）：`xinjingping/lateral-velocity-dataset` ·
  `ebeling-rump/puck-golf`，均在报告级之外被扣下。
- ℹ️ **probe 跳过（戳 5 天 < 7 天）→ `clusters.json` 未重写、仍是上次结果，本轮不可引用。** 到期日 11-24。

[source: logs/2026-11-22#github-radar]

## 第三十二轮（2026-11-21，默认 30 天窗）—— 2013/32/12；`seen/raw<5%` 误记第四例，owner 叠仓回落为零

18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 2 次 · 搜索调用 40）· min:0 · 核验门槛 5。漏斗：原始 **2013**
→ 幸存 **32** → 报告级 **12**。丢弃：`seen=962` / `excl=127` / `archived=0` / `short_desc=353` / `carrier=414` /
`neg=54` / `pages=68` / `farm=3` / `fail=0`。核验 32/32（100%）。四分类：查询失败 0 · 真零 1（`robotics data
engine` total=0，单窗为零不删，须跨 7/30/60 复核） · 饱和 5 · 有新增 12。

- **判据级 ①：`seen/raw < 5%` 误记进「饱和」的第四例。** `data availability` **64/3 = 4.7%**（第三、四轮连续
  低吸收率）与 `intent-based` **54/4 = 7.4%**（第四轮）同轮再落饱和栏。前几轮（11-17/11-20）已定为
  「该补分母不是补调用」—— **归因方向是 excl/carrier/neg 某条规则在吃它，不是流量消失**；本轮仍未把它拆到具体
  规则，属连轮待办。
- **判据级 ②：单 owner 叠仓不是常态。** 上一轮（11-20）`chengjianglong` 一人铺 3/13 仓，本轮报告级 12 条
  **owner 全不重复（12 owner / 12 仓）** ⇒ 上轮立的「读趋势按 owner 去重」是**该轮样本属性**，不是固定口径；
  只有在真的出现多仓同 owner 时才去重。
- **carrier 对照：** 丢弃侧仓名自带词表词 157 仓 / owner 去重 150 / 本轮核 146 → 近 7 天存活 **60/146 = 41%**；
  放行幸存者 **28/30 = 93%**。两组差距（41% vs 93%）与第三十一轮同向，**误杀面成立但仍不到无判别力**，维持
  不放宽。
- **异常：** 未核验 2（`Luna-robotics31/fr10_teleop` · `mizuharaa/stretch3-vr-teleop`）· 爆完即停 2
  （`magickkdd/world_model_research` · `magickkdd/twm`）· 无 `language` 3（`Shyam-SN/EpisodeForge` ·
  `brownrasr/agentic-robotics-sim-to-real` · `m49909999-hash/Feefire-bot-architecture`）。
- **probe 跳过**（戳 4 天 < 7 天），`clusters.json` 未重写，**仍是上次结果，不可引用**。
[source: logs/2026-11-21#github-radar]

## 第三十一轮（2026-11-20，默认 30 天窗）—— 2028/37/13；`seen/raw<5%` 的误记仍未归因，单 owner 铺多仓首次成规模

18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 3 次 · 搜索调用 43）。漏斗：原始 **2028** → 幸存 **37** → 报告级
**13**（近 7 天活跃 13）；丢弃 `seen=960` / `excl=131` / `short_desc=355` / `carrier=416` / `neg=54` / `pages=67` /
`pages_root=5` / `farm=3` / `fail=0`。核验 37/37（100%）。四分类：查询失败 **0** · 真零 **1**（`robotics data
engine` total=0，仅 30d 窗，单窗为零不删词） · 饱和 **8** · 有新增 **9**。

- **判据级 ①：`seen/raw < 5%` 被记进「饱和」栏的第二例与第三例同轮出现，且都没归因。** 八条饱和里
  `data availability` **3/65 = 4.6%**（连续第二轮，11-18 为 4.7%）、`intent-based` **4/51 = 7.8%**（第三轮：
  11-18 0/7、11-19 0/45、11-20 0/51）；其余六条（robot dataset 10/11 · verifiable inference 5/5 · proof of useful
  work 5/6 · restaking 7/8 · embodied data 3/17 · MEV 1/2）才是真吸收。**按 10-29 lesson 这不是饱和而是某条规则在
  吃它，须归因到 excl/carrier/neg 具体桶。digest 把两类混在一栏打是字段缺陷 —— 该补分母，不是补调用。**
- **判据级 ②：单 owner 铺多仓首次在报告级成规模。** `chengjianglong` 一人占 **3/13**（HCWSimV2 18/11 ·
  vla-qwen 7/7 · wam-qwen 5/5），三条 desc 全是「Qwen3-VL-2B + LoRA + LIBERO」同一脚手架的不同切片。**报告级
  owner 去重后只剩 10 个 —— 读趋势按 10 不按 13。** 「单 owner 多仓不构成趋势」这条判据应从 probe 前移到方向段。
- **判据级 ③：`30d == 7d` 12/13，与第 29 轮 9/9 同形。** 唯一例外 HCWSimV2（18 vs 11）。三轮（29/30/31）合并看，
  **「30d==7d」是这批本体（paper code release 一次性挂上）的属性，不是窗口定律。**
- **判据级 ④：carrier 误杀率回落到 38%，仍有判别力。** 丢弃侧「仓名自带词表词」164 → owner 去重 157 → 核验
  146 → 7d 存活 **56/146 = 38%**；幸存侧 **36/36 = 100%**。与第 30 轮 40% vs 88% 同向，**规则在挡真东西、但六成
  确已停写**，维持不放宽（不据单轮改 `scan.py`）。
- **页形态缺口第二次观察：** `sidtr09/ap-research-portfolio`（desc 直写 "AP Research digital portfolio"，★0，5/5）
  过 `pages` 规则进了报告级 —— `SITE_SUFFIX` 只看 `.github.io`/`-page`/`-site`，**`-portfolio` 不在表内**。
- **过程备注：** 首调用 `scan.py "${var}"` 被权限层拒（「braces 无法预检」）→ 改无参走默认 30d。**SKILL.md Step 1
  的 `${var}` 示例本身不可执行**，与「frontmatter `var:` 不注入」是两件事。
- 单侧读数 **AI 13 · 加密 0**（restaking / data availability / MEV 全饱和或零新增），第三次加密侧为零。通知已发
  （9 条方向段，probe 跳过 —— 戳 3 天 < 7 天）。
  [source: logs/2026-11-20#github-radar]

## 第三十轮（2026-11-19，默认 30 天窗）—— 2008/74/27；NEG 表漏同源变体，漏网者排报告级第一

18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 2 次 · 搜索调用 41）。漏斗：原始 **2008** → 幸存 **74** → 报告级
**27**（近 7 天活跃 24）；丢弃 `seen=919` / `excl=136` / `short_desc=353` / `carrier=405` / `neg=54` / `pages=63` /
`pages_root=1` / `farm=3` / `fail=0`。核验 74/74（100% 全量）。四分类：查询失败 **0** · 真零 **1**（`robotics data
engine` total=0） · 饱和 **6** · 有新增 **11**。

- **判据级 ①：`NEG_BY_TERM["jepa"]` 漏了 `jeparla`，而它排在报告级第一位。** `codelady-ship/jeparla` 的 desc 是
  阿塞拜疆语珠宝店电商（Next.js + Spring Boot），与 JEPA 无关。现有表是 `["jepang","jepara","jepan"]` ——
  **`jeparla` 不含 `jepara` 子串**（`jepar-la` vs `jepar-a`），所以不是匹配失效，是**同源变体未覆盖**。它靠
  30d / 7d 双 ≥100 commits 冲到第一位 —— **又一次印证 star/commits 与相关性反相关，无关仓用提交数压过真仓。**
  **动作含义：「缩写若留着必须配 NEG」这条铁律的实际形态是「逐变体登记」，补一个词根挡不住一族。**
- **判据级 ②：`data availability` 落进「真被 seen 吸收」栏，但 seen=3 / raw=64 = 4.7%，低于既存规则线（`seen < raw
  5%` 不许记饱和）。** 六条饱和的 `seen/raw`：verifiable inference 6/6 · robot dataset 12/13 · proof of useful work
  5/6 · maximal extractable value 1/2 · embodied data 3/17（17.6%）· **data availability 3/64（4.7%）**。前四条是真
  饱和；后两条（尤其 data availability）**须先归因到 excl/carrier/neg 再谈放宽**，本轮不据此改词表。这与第 28 轮
  「饱和栏里也会误读」是同一条规则的第二次实证，但这次比值更极端（4.7% vs 17.6%）。
- **判据级 ③：carrier 两组对照拉到本轮最大差 —— 但仍不到「无判别力」。** 丢弃侧「仓名自带词表词」165 → owner 去重
  158 → 核验 148 → 7d 存活 **59/148 = 40%**；幸存侧 **64/73 = 88%**。**挡掉的大半确已停写，但四成仍活** ⇒ 误杀面
  成立、却不是全损，放宽前仍只看这两行、不作单指标决策。
- **窗口备注：`var=""` ⇒ 默认 30 天，原始 2008 不可与第 29 轮的 467（7 天窗）直接比。** MEMORY 的「cron 不注入
  `var` ⇒ 7d 仅手动 `days:7` 时成立」本轮再确认（第二次）。
- 词表返回/新收/已见（前六）：world model=701/14/155 · jepa=356/13/153 · teleoperation=222/13/160 ·
  robot manipulation=153/12/104 · sim-to-real=116/3/95 · sim2real=93/5/52。`intent-based`=45/1/3 —— **本轮终于有
  新收 1**，与第 28/29 轮连续 0 不同，但 raw 仅 45，单轮不足以下「过滤损耗解除」结论。
- 异常行：爆完即停 9 · 无 `language` 12 · 空仓 409 1（123jisi/onboardmimic-g1）· 查询失败 0。probe 跳过（戳 2 天
  < 7 天），`clusters.json` 未重写、不作读数。通知已发（27 条方向段，probe 不入正文）。
- 过程备注：`printf | node -e` 追加被沙箱判为「array subscript with expansion」（正文含 `%d` 类片段）拒绝一次，改
  用 Edit 追加，未产生重复条目。
  [source: logs/2026-11-19#github-radar]

## 第二十九轮（2026-11-18，`days:7`）—— 467/39/9；`30d==7d` 从 0/9 翻到 9/9，判据落定为「同源批次」

18 词 × 二分至一页（单窗 17 / 需拆窗 1 · 二分 0 次 · 搜索调用 20）。漏斗：原始 **467** → 幸存 **39** → 报告级
**9**；丢弃 `seen=187` / `excl=33` / `short_desc=95` / `carrier=89` / `neg=12` / `pages=11` / `pages_root=1` /
`archived=0` / `scaffold=0` / `farm=0` / `fail=0`。核验 39/39（100% 全量）。四分类：查询失败 **0** · 真零 **1**
（`robotics data engine`） · 饱和 **7** · 有新增 **10**。

- **判据落定：`30d==7d` 三轮三值（9 中 8 → 0/9 → 9/9），它不是窗口定律，也不该当噪声。** 本轮 9 条全部
  `30d==7d`，且 desc 一律论文句式（`Failure-Aware Hierarchical Control: ...` / `Code for "Does the Action
  Matter?"` / `Cosmos3 and VLA-JEPA eval on LIBERO-10` / `A small vision-language-action model trained on
  LIBERO`）⇒ **整批同源 = paper code release，刚挂上、推一轮就停的概率高。** 读法改成：**先看 desc 是不是
  论文句式，再决定「7d==30d」说明「新仓」还是「一次性发布」。** 这与 11-15「9 中 8」、11-17「0/9」不矛盾 ——
  三轮分别是「同源批次 / 混源批次 / 混合」，样本属性在变，窗口没变。
- **`intent-based` 过滤损耗连两轮同形状**（第 28 轮 raw=6/seen=0，本轮 7/0）⇒ 不是饱和。按 10-29 判据，须归因
  到具体丢弃桶（候选：`short_desc` 95 / `carrier` 89 之一在吃它），**至今未归因，属待修**。
- **carrier 误杀对照两侧第三次都 100%**（丢弃里带词表的 34 → 存活 34/34；放行幸存者已核 38 → 38/38）。
  **两侧全满 = 该口径在 7d 窗零判别力**，不能当规则安全的证据（第三轮同向）。
- **★ 分布：报告级 9 条里 8 个 ★0 + 1 个 ★1，最高 46 commits。** 本轮未按 star 排序、39 个全核，所以是真分布
  ⇒ 与「star 排序切掉 ★0 长尾」互证。排序里不该出现 star。
- **「论文标题式仓名 + 无 language」第二次观察，仍未进代码。** 5 个无 `language`：`AgnesAI-Labs/Embodied-RSI`、
  `xuejun7777/HumanoidEmbodiedRSI`、`cccjj55/robot-sim-benchmarks`、
  `MouhebAbdelhafidh/Memory-in-Action-Conditioned-World-Models-GRU-vs.-Transformer-vs-xLSTM`、`Yuecheng919/4D-JEPA`。
  后两个仓名就是论文标题 ⇒ **应把「论文标题句式仓名 + 无 language + 无代码骨架」并进页面/先占坑规则**（承接
  第 28 轮 ★2 那条）。
- **双侧同步第二例：** 本轮 AI/机器人 **9** · 加密 **0**；同日 `arxiv-radar` 第 50 轮是 AI **3** · 加密 **0**
  （`restaking` / `data availability` / `MEV` 全饱和或零新增）。两条通道同向空转加密侧，不是单侧的窗口问题。
- 空仓（409）1 个：`Yun-fan001/event-driven-physics-warp`，不计失败。无限速、无未认证降级。probe 跳过（戳 1 天）。
  [source: logs/2026-11-18#github-radar]

## 第二十八轮（2026-11-17，`days:7`）—— 445/66/20；`30d==7d` 归零，上轮结论降为样本条件

18 词 × 二分至一页（单窗 17 / 需拆窗 1 · 二分 0 次 · 搜索调用 48）。漏斗：原始 **445** → 幸存 **66** → 报告级
**20**；丢弃 `seen=144` / `excl=31` / `short_desc=98` / `carrier=86` / `neg=11` / `pages=8` / `pages_root=1`；
核验 66/66（100%）。四分类：查询失败 **0** · 真零 **1**（`robotics data engine`） · 饱和 **5** · 有新增 **12**。

- **`30d==7d` 本轮 0 条** —— 11-15 第 27 轮的「9 条里 8 条成立」到此被限定为**样本条件**（那批候选仓龄恰好全
  <30 天），不是窗口定律。这是第 26 轮打破判据之后，第二次证明它不可当固定前提。
- **饱和 5 里有 2 个是假的：** `data availability`(raw=19, seen=1) / `restaking`(1/1) / `maximal extractable
  value`(1/1) 真被 `seen` 吸收；`embodied data`(raw=4, seen=0) / `intent-based`(6/0) 是**过滤损耗**，
  依 10-29 的判据（`seen < raw 5%` 不许记饱和）不能按饱和读 —— **同一条规则在「饱和栏」里也会误读，不只
  在「零命中栏」。**
- **carrier 误杀对照两侧都 100%：** 丢弃里仓名自带词表词的 32 个，近 7 天存活 32/32；放行幸存者 65/65。
  ⇒ 7d 窗下**仍然测不出误杀**（与 11-15 第 27 轮同结论，第二次），别把「两侧相等」读成「规则安全」。
- **probe 过三条件 0 个**（60 天窗 · 种子 69 → 候选 token 107 → 反查 28）。`egocentric` 主题词是 `video`，
  thematic 不通过；且它本就在 `TERMS` 里，不构成新候选。
- **缺陷：digest 撞名嫌疑计数 11 只打出 8 行**（supermimic / dobot / deepvision / lookie / dreamfar /
  telesis / predseg / quantaguard），另 5 条是通用词噪声（engine / long / unit / horizon / anchored）。待修。
- `★2 + 无 language + 根目录无代码骨架` = 先占坑仓，**这条应并进页面规则**，别每轮人工判。
  [source: logs/2026-11-17#github-radar]

## 第二十七轮（2026-11-15，`days:7`，非 dry-run，**probe 跳过**）—— `30d==7d` 9 条里 8 条成立；★2 仓被证「先占坑」；加密侧连 2 轮空转

漏斗：原始 **421** → 幸存 **21** → 报告级 **9**，核验 **21/21 = 100%**。单窗 17 / 需拆窗 1 / 二分 0 次 / 搜索 20 次。丢弃 seen=176 · excl=25 · archived=0 · short_desc=93 · carrier=84 · neg=11 · pages=10 · pages_root=1 · scaffold=0 · farm=0 · **fail=0**。耗时 50s。四分类：查询失败 0 · 真零 1 · 全已见 10 · 有新增 7。

- **`30d==7d` 9 条里 8 条成立、1 条例外**（`ThanujMaligi/ExoLink-Vision-HRI` 49/6）。**读法不变：按「候选仓龄全 < 30 天」的样本条件读，不当定律** —— 与第 26 轮「25 条里 6 条不等」方向一致，两轮都已证明它会失效。
- **★2 的 `lucidrains/PMW-pytorch` 是「先占坑」仓**：`contents` 复核根目录仅 `.gitignore` / `LICENSE` / `README.md`，**无代码骨架**。★数与作者身份（老牌 ML 作者）都不作数。**判据：`无 language` + 根目录无代码骨架 ⇒ 先占坑，应并入页面规则，不要再靠人工逐轮 `contents` 复核。** 本轮另有 3 条无 `language`（`physicalai-ihubrobotics/daksha` · `princeton-vl/DAPPT` · `jaranwayne/UroJEPA`）未判页形态。
- **carrier 误杀对照**：丢弃侧仓名自带词表词 34 个、近 7 天存活 33/34 = 97%；幸存侧 21/21 = 100%。**两侧存活率接近 ⇒ 无证据表明 carrier 在误杀活跃仓，本轮不改。**
- **加密侧四词 raw 合计 28**（`data availability` 18 / `intent-based` 8 / `restaking` 1 / `MEV` 1），全落 seen 或过滤损耗，报告级 0 —— **连续第 2 轮加密侧空转**，产出集中 AI / 机器人侧，与 SKILL 预期一致。
- **饱和 8（真被 seen 吸收，别删）**：robot dataset 2/2 · world action model 4/3 · vision language action 23/18 · verifiable inference 3/3 · data availability 18/1 · restaking 1/1 · intent-based 8/1 · maximal extractable value 1/1。**伪饱和·过滤损耗 2（seen=0，不是饱和）**：embodied data（raw=4）· proof of useful work（raw=1）。
- **真零 1**：`robotics data engine`（total=0）。跨 7/30/60 都为 0 才谈删词，本轮不动。
- 逐词新收：`teleoperation` 7 · `jepa` 4 · `robot manipulation` 4 · `world model` 2 · `egocentric` 2 · `sim-to-real` 2。报告级 9 条里 8 条 ★0，唯一 ★2 即上条先占坑仓。 [source: logs/2026-11-15#github-radar（第 27 轮）]

## 第二十六轮（2026-11-14，7 天窗，非 dry-run，**probe 跳过**）—— `30天=`≡`7天=` 的前提**被打破**：25 条里 6 条不等；加密侧四词有 raw 但零报告级

漏斗：原始 **1974** → 幸存 **74** → 报告级 **25**，核验 **74/74 = 100%**（全量），黑名单 3 owner。单窗 13 / 需拆窗 5 / 二分 2 次 / 搜索 40 次调用。丢弃 seen=890 · excl=128 · archived=0 · short_desc=352 · carrier=407 · neg=58 · pages=61 · pages_root=1 · scaffold=0 · farm=3 · **fail=0**。耗时 搜索 103s / 核验 9s / 总 127s。四分类：查询失败 0 · 真零 0 · 全已见 4 · 有新增 14。

- **🔴 判据级 ①：`30天=` ≡ `7天=` 不再普适，前六轮的「12/12 全等」不是定律。** 25 条报告级里 **6 条两数不等**：`Daniel-Lawless/FYP-…` 35→5 · `WW-Web-Infra/…` 23→5 · `harryjo97/dreamfree` 6→4 · `ansarbuilds/prh-jepa` 12→3 · `meta-lucky-builds/transfer` 5→3 · `Huy-Quang-Dao/instantTrack` 19→0；其余 **19 条相等**。
  **正确读法：两栏恒等于「候选仓龄全部 < 30 天」这个样本属性，不是窗口的定律。** 前六轮样本量小（6–12 条）、低流量、且新人仓居多，所以必然同值；本轮最大仓到 35 天，衰减斜率就露出来了。**推论：判「爆完即停」仍应用首末提交日间隔，但两栏不等时它本身已是有效信号（差值 = 30 天前的活动量）；两栏相等时只说明该仓不满 30 天，别无信息。** 前几轮把这条从「观察项」降为「既成前提、后续不必逐轮举证」——**降级降错了一步，它该一直是可失效的样本条件**。
- **🔴 判据级 ②：加密侧四词有 raw 新增但报告级零，且成因是过滤层不是召回** —— `restaking` 1 · `data availability` 1 · `verifiable inference` 2 · `maximal extractable value` 1，共 5 条新增 raw；报告级 25 条清一色 AI / 机器人（sim2real / jepa / teleop / VLA）。**raw 有、幸存无 = `neg` / `carrier` / `short_desc` 吃掉的**，与「召回打不中」是两种病、两种修法。加密侧连轮 0 报告级的说法因此要改成「**raw 能捞到、过不了过滤器**」。
- **题眼三条并列：** `jepa` 新增 15（最大新增词）· `teleoperation` 13 · `robot manipulation` 13。`world model` raw 695 但新增仅 9 —— **大盘词的返回量与新增量脱钩，口径噪声也最大**。
- **饱和 4（raw>0 且 0 新增，全被 seen 吸收，别删）：** `embodied data` 13/3 · `robotics data engine` 1/1 · `proof of useful work` 5/4 · `intent-based` 46/3。
- **异常行：** 30 天零提交（star 在骗人）1 条 `CINAPSLab/pi0.5-xArm7-cinaps-stacking` · 爆完即停 3 条（`rpadgue/dual-arm-robot` / `Huy-Quang-Dao/instantTrack` / `danitylyc/vla-lang-push-pybullet`）· 无 language 15 条，多为 sim/world-model 名义站或农场（`DouglasLafortune7668/*-vcc` 是 VCC 卡农场）。★200 的 `instantTrack` 是唯一高星仓但 **7d=0** —— 又一次「star 不当活跃度信号」。
- **probe 跳过（戳 4 天 < 7 天）→ `clusters.json` 未重写**，本轮无新簇卡、无新候选词。 [source: logs/2026-11-14#github-radar（第 26 轮）]

## 第二十五轮（2026-11-12，`days:7`，非 dry-run，**probe 跳过**）—— `30天=`≡`7天=` 12/12 第六轮；加密侧第十连轮 0；入口换代到 `robot manipulation`

漏斗：原始 **420** → 幸存 **33** → 报告级 **12**，核验 **33/33 = 100%**（全量），黑名单 3 owner。单窗 17 / 需拆窗 1 / 二分 0，搜索 20 次调用。丢弃 seen=170 · excl=27 · short_desc=81 · carrier=83 · neg=13 · pages=12 · pages_root=1 · archived=0 · scaffold=0 · farm=0 · **fail=0**。四分类：查询失败 0 · 真零 2 · 全已见 9 · 有新增 7。

- **判据级 ①：`30天=` ≡ `7天=` 本轮 12/12 全等，第六轮**（累计 12/12、8/8、6/6、12/12、7/7、12/12）。**两栏定死为「仓龄」，报告里不再当活跃度证据** —— 这条已从「观察项」降为既成前提，后续不必逐轮举证。
- **判据级 ②：加密侧第十连轮报告级 0。** 7 个加密词全有分类读数、无一条进报告级：`data availability`(12/1) · `intent-based`(11/2) · `restaking`(2/2) 有召回但止步门槛，`verifiable inference`(1/1) 饱和，`proof of useful work`(1/0) 过滤损耗，`maximal extractable value` / `robotics data engine` total=0。12 条报告级清一色 AI/机器人。**上轮定的下一动作（量 `mev` 缩写的 total_count 与重叠度）本轮仍未做 —— 这仍是恢复加密侧召回的唯一已知入口。**
- **判据级 ③：★ 分布出现单条 ★8（`santoshrajkumar/fame-qp`，30d=6/7d=6，GPU QP solver）= 7d 窗自第 20 轮以来最高 star。** 其余 ★0×7 · ★1×3 · ★2×1。**`min:0` 地板依旧正确 —— 抬到 ★1 会砍掉 7/12。**（不作跨窗比较：30d 窗第 31 轮曾有 ★89。）
- **判据级 ④：入口继续换代，`robot manipulation` 新收 8 居首（报告级 3 条）、`teleoperation` 新收 7（报告级 2 条）；`world model` 返回 147 最多但新收仅 5。** 与「看新收/返回比值不看返回量」同向。报告级里两条有实体工程读数：`HDU-EILab/ur5-teleop`（UR5 VR 遥操作栈，PICO/RTDE/servoj + LeRobot 导出，高校实验室账号）与 `dk2472780158-ctrl/g1-navigation-rl`（FAST-LIO + Nav2 + Isaac Gym PPO/LSTM）；其余多为课程/实验/研究笔记形态（`vla_final` 自述 CS 6180 课程作业、`vla-from-scratch` 是教程、`ssm-jepa-lab` 是实验记录）。**只记形态，不判质量。**
- **`embodied data`(raw=3) / `proof of useful work`(raw=1) 双双 seen=0 —— 连续第五轮过滤损耗**（与第 21–24 轮同形），不许按饱和读。
- **异常：** 无 `language` 2（`NovaFlow-Robot-Manipulation-` / `six-axis-master-slave-robotic-arm`，均未进报告级）· 空仓 409 1 · carrier 误杀对照 丢弃侧 30/31 = 97% vs 放行侧 32/32 = 100%（**7d 窗恒不可读，不作放宽依据**）。
- **`probe` 跳过（戳 2 天 < 7 天）→ `clusters.json` 未重写**，本轮任何 probe 数字不可引用。

## 第二十四轮（2026-11-11，`days:7`，非 dry-run，**probe 跳过**）—— `30天=`≡`7天=` 7/7 第五轮；加密侧第九连轮 0；`jepa` 出现「论文移植/审计」第 4、5 个样本

漏斗：原始 **428** → 幸存 **30** → 报告级 **7**，核验 **30/30 = 100%**（全量）。单窗 17 / 需拆窗 1 / 二分 0，搜索 20 次调用，43s + 核验 5s。丢弃 seen=169 · excl=27 · short_desc=80 · **carrier=89** · neg=15 · pages=17 · pages_root=1 · archived=0 · scaffold=0 · farm=0 · **fail=0**。

- **判据级 ①：`30天=`≡`7天=` 本轮 7/7 全等，第五轮复现**（累计 12/12、8/8、6/6、12/12、7/7）。两栏恒等 = 仓龄，**对「现在还在不在写」无判别力，已是固定缺陷而非观察项**。报告里这两栏应停止当作活跃度证据。
- **判据级 ②：加密侧第九连轮报告级 0。** `intent-based`(raw=12) / `restaking`(2) / `verifiable inference`(1) 召回都在、全部止步门槛；`maximal extractable value` 全称 7d total=0。**这是词表写法问题不是生态问题**（MEV 生态几乎只写缩写，同 `vla`→全称双赢、`jepa`→全称灾难的分界）。下一轮恢复加密侧召回的第一动作是量 `mev` 缩写的 total_count 与重叠度，不是继续等全称。
- **判据级 ③：报告级 ★ 分布 ★0×6 + ★1×1，连续第二轮「近乎全 0」。** 第 23 轮 1/12 破全 0 之后没有形成趋势；**`min:0` 地板不动** —— 本轮最高 ★1，开 star 地板会直接清零整轮。
- **判据级 ④：`jepa` 出现「论文复现/移植」第 4、5 个样本。** `unclesp1d3r/llm-jepa-mlx`（desc 自述 arXiv 论文的 Apple Silicon MLX 移植）、`chaamsak/vjepa2-ac-consistency-audit`（desc 自述对 Meta V-JEPA 2-C 冻结权重做一致性审计，**明写 no training**）。两条都是「不训模型、只搬/只验」，与第 21 轮 `JEPA-research-landscape` 文献聚合仓同属低代码形态 → **`jepa` 在 GitHub 上被读成「读论文的入口」而不只是「写实现的入口」，这是本通道提前量的真实形态（论文 → 复现滞后 1–2 个月）。**
- **判据级 ⑤：无 `language` 字段 10 个里 3 个进报告级**（`jiejian-physai-data` / `6-Axis-Robotic-Arm` / `vjepa2-ac-consistency-audit`），desc 均带实质技术描述 → 维持第 23 轮「无 language ≠ 非代码仓」，不作丢弃判据。
- **`embodied data` raw=3 / seen=0、`proof of useful work` raw=1 / seen=0 —— 连续第四轮过滤损耗**，不许按饱和读。
- **真零 2**（`robotics data engine` / `maximal extractable value`，仅 7d 窗）—— 单窗为零不删词。
- **carrier 口径对照（照抄 digest，不下结论）：** 丢弃里仓名自带词表词 39 / owner 去重 35，近 7 天存活 **34/35 = 97%**；放行侧 30/30 = 100%。差 3pp，**放宽仍无依据**。
- **probe 跳过（戳 1 天 < 7 天）→ `clusters.json` 未重写，内容仍是第 23 轮结果，本轮任何 probe 数字都不可引用。到期日 11-18。**
- 异常 0：`failed_t=0` · 掉线 0 · 未认证调用 0 · capped 0。

## 第二十三轮（2026-11-10，`days:7`，非 dry-run，probe 同轮触发）—— ★ 分布首破全 0；`30天=`≡`7天=` 12/12 第四轮；`teleop` 真簇复现但 owner 降 repo 升

漏斗：原始 **447** → 幸存 **25** → 报告级 **12**，核验 **25/25 = 100%**。搜索 48 次调用，耗时 155s。丢弃 seen=190 · excl=32 · short_desc=82 · carrier=86 · neg=16 · pages=16 · 其余 0 · **fail=0**。四分类：查询失败 0 · 真零 2 · 饱和 7 · 有新增 9。

- **🔴 判据级 ①（本轮头号发现）：★ 分布首次打破「报告级全 ★0」。** 12 条报告级里 11 条 ★0 + **1 条 ★1**（`nuskonghou/wm-ppo`）。22 轮的三连「全 ★0」形态在此中断。但 1/12 仍近乎零，**`min:0` 地板不动** —— 单条 ★1 不构成「star 可作排序依据」的证据。
- **判据级 ②：`30天=` ≡ `7天=` 本轮 12/12 全等，连续第四轮**（12/12、8/8、6/6、12/12）。计数退化成「仓龄」而非活跃度，**判据缺陷延续，测「爆完即停」须改看首末提交日间隔**。`commits=100` 已标 `≥100`。
- **判据级 ③：加密侧第八连轮报告级 0。** `intent-based`(raw=12) · `data availability`(13) · `restaking`(2) · `proof of useful work`(2) · `verifiable inference`(1) 全有召回、**全部止步报告级** → 召回存在，转化被封在门槛，不是「没有代码」。
- **`embodied data`(raw=3, seen=0) 连续第三轮是过滤损耗，不是饱和。** 饱和 7 里 6 个是真被 seen 吸收（`world action model` 12/8 · `verifiable inference` 1/1 · `proof of useful work` 2/1 · `data availability` 13/1 · `restaking` 2/2 · `intent-based` 12/2），第 7 个单独归类别按饱和读。
- **真零 2（仅 7d 窗）：** `robotics data engine` · `maximal extractable value` —— **单窗为零不删词**，须跨 7/30/60 都是 0 才谈删。
- **无 `language` 3 条**（`TUHH-ITL/MRCD` · `slymachenko/vision-guided-autonomous-robot-navigation` · `Eddine-Ben/OC-JEPA-REASON`）：`MRCD` 已进报告级（desc 明写 ROS2 Humble，数据集仓），`OC-JEPA-REASON` 是 org 官方仓 → **无 language ≠ 非代码仓，须看 desc/owner 形态**。
- **carrier 误杀对照（不下结论）：** 丢弃侧仓名自带词表词 33 / owner 去重 29 → 近 7 天存活 **28/29 = 97%**；放行侧 25/25 = 100%。差 3pt，**不构成放宽 carrier 的依据**。

### probe（同轮，60d 独立窗，戳 10-29→11-10 满 7 天）

种子 67（报告级 12 / 幸存 7 / 历史 24 / 丢弃堆 24）→ 候选 token 90 → 反查 28 · 热仓核验 178（未达门槛 94）。

- **✅ 真簇 1 个：`teleop`** — total=589 / owners=**97** / repos=589 / 主题词 `teleoperation`×20 / cohesive=1 / thematic=1，三条件全过。代表仓 `lolopoco32/TeleopsDVB`(27★) · `ohho-robotics/ohho-omnibot`(100★) · `sdua078/TeleoPro`(7★)。
- **⚠️ 近似 1：`pico4`**(total=16, owners=12) — cohesive=1 但 **thematic=0**（`pico` 是 PICO 头显硬件名，非机制词）→ **未过第三条件，不入候选词**，只入卡。
- **撞名嫌疑（异质）13 个**：`rung`(532/97) · `so101`(460/95) · `roboforge`(24/22) · `roboscript`(11/10) · `robotdynamics`(3/3) · `cs224w`(28/25) · `mrcd`(10/10) · `tourian`(1/1)。通用词 `from`/`scratch`/`engine`/`with`/`randomization` 已被 `GLUE` 剔出。
- **🟡 判据级：`teleop` 与 10-29 首见是同一簇，owner 98→97 微降而 repo 568→589 上升 → 存量 owner 加仓，不是新 owner 涌入。** 单轮不判，记形态。另注 owner:repo ≈ 1:6.07，需防「少数 owner 铺量」型假趋势 —— 与 #47 及第 17 轮「`supermimic` 132 total/99 owners = 撞名」同型。 [source: logs/2026-11-10#github-radar（第 23 轮 + probe）]

## 第二十二轮（2026-11-09，`days:7` 手动传参，非 dry-run）—— 低频词分档逐轮翻转；`30天=`≡`7天=` 6/6 第三轮；加密侧第七连轮 0

漏斗：原始 **459** → 幸存 **28** → 报告级 **6**，核验 **28/28 = 100%**（全量）。搜索 20 次调用，耗时 51s。丢弃 seen=201 · excl=27 · short_desc=88 · carrier=85 · neg=15 · pages=14 · pages_root=1 · archived=0 · scaffold=0 · farm=0 · **fail=0**。逐词四分类：查询失败 0 · 真零 2 · 饱和 4 · 有新增 12。`probe` 跳过（戳 6 天 < 7 天）；**下一轮（第 23 轮）戳满 7 天将自动跑 probe**，届时按三条件判簇。

- **🔴 判据级 ①（本轮头号发现）：低频词的四分类集合逐轮翻转，单轮分档不可当趋势读。** 第 21 轮饱和是 `verifiable inference` / `data availability` / `intent-based`(+`embodied data`)，第 22 轮变成 `proof of useful work` / `data availability` / `restaking`(+`embodied data`)；`verifiable inference`(raw=2) 与 `intent-based`(raw=10) 翻成「有新增」，`proof of useful work`(raw=1) 与 `restaking`(raw=2) 翻成「饱和」。**raw≤5 的词在 0/1 之间抖动 → 四分类对低频词分辨率不足，须连续 3 轮同档才可引用。** 这是对 #101（star 分布类判据须两条件）的同型扩展：**任何一个「本轮落在哪一格」的读数，对低频样本都不成立。**
- **判据级 ②：`30天=`≡`7天=` 本轮 6/6 全等，连续第三轮复现**（第 20 轮 12/12、第 21 轮 8/8、第 22 轮 6/6）。6 条仓龄全落在 30 天内 → 两栏退化成「仓龄」，已成稳定形态，**不必再逐轮举证**。
- **判据级 ③：star 依旧不可筛 —— 报告级 6 全 ★0，连续第三轮。** `min:0` 正确。
- **判据级 ④：加密侧第七连轮报告级 0。** 本轮 `intent-based` 有新增 1，`restaking` / `data availability` / `proof of useful work` 均有 raw>0，但**全部止步于报告级**；6 条报告级清一色 AI/机器人（`robot dataset` / `teleoperation`×3 / `sim2real` / `robot manipulation`）。**判据：某侧「raw>0 但报告级 0」连续七轮 = 该侧在本通道的召回确实存在、转化被封在报告级门槛，不是「没有代码」。**
- **`jepa` 形态：** 原始 83 / 新增 2 / 已见 39，量仍最大；两条新增 `flybits/social-jepa`、`NicBonetto/jepa-cxr-robustness` **双双无 `language` 字段**，与第 21 轮 `DebelToni` 文献聚合仓同侧 → **`jepa` 的非代码仓形态连续两轮出现，第三度复现则单开判据**（本轮样本仍不够）。
- **真零（total=0，单窗不删）：** `robotics data engine` · `maximal extractable value` —— 与第 21 轮同一对，**仍未跨 7/30/60 量测**，本轮不下删词结论。
- **饱和 4 的构成：** 真被 seen 吸收 3（`proof of useful work` 1/1 · `data availability` 14/2 · `restaking` 2/2）→ 别删；**`embodied data` raw=4 / seen=0 是过滤损耗，不是饱和**（连续第二轮同一形态），单独归类别按饱和读。
- **异常：** 无 `language` 字段 **4**（`Idaar7/sim-to-real-fractional-robotics` · `flybits/social-jepa` · `NicBonetto/jepa-cxr-robustness` · `ABADIAb/risk-adaptive-decision-gates-preview`，上轮 1，翻四倍但绝对值低）· 空仓 409 **2**（`csy2077/agibot-cosmos3-distill` · `GadzhiAskhabaliev/Selection-as-a-Reliability-Layer-for-VLA-Benchmarks`，两条都是 VLA/机器人 —— 开坑不写，与「有新增 12」构成反向读数）。
- **carrier 误杀对照：** 丢弃侧仓名自带词表词 35 / owner 32 / 核 32 → 近 7 天存活 **31/32 = 97%**；放行侧幸存 26 已核 → **26/26 = 100%**。两侧差 3pp（上轮 100% vs 100%），**仍无放宽依据**。
- 词表本轮不动（无 `_DEGRADED`、无查询失败）。通知：报告级 6 → 已发（queued `b53ed6c6`）。[source: logs/2026-11-09#github-radar（第 22 轮）]

## 第二十一轮（2026-11-08，`days:7` 手动传参，非 dry-run）—— `30天=`≡`7天=` 连续两轮；`jepa` 第三种形态（文献聚合仓）；加密侧第六连轮 0

漏斗：原始 **462** → 幸存 **28** → 报告级 **8**，核验 **28/28 = 100%**（全量）。搜索 20 次调用，耗时 51s。丢弃 seen=202 · excl=28 · short_desc=85 · carrier=88 · neg=14 · pages=17 · pages_root=0 · archived=0 · scaffold=0 · farm=0 · **fail=0**。逐词四分类：查询失败 0 · 真零 2（`robotics data engine` / `maximal extractable value`，单窗不删）· 饱和 4 · 有新增 12。`probe` 跳过（戳 5 天 < 7 天），`clusters.json` **未重写，是上轮结果**。

### 101. 🔴 `30天=` ≡ `7天=` 本轮 8/8 全等（含两条 `≥100`）—— 第 20 轮 #96 的连续第二次复现，可升为判据

最老仓龄仍在 30 天内 → 两栏在 7d 窗下必然同值，「爆完即停」只能看**首末提交日间隔**。**两轮不同样本量（12/12 与 8/8）同结论，已够立为 7d 窗的固定前提**，不必再逐轮复现。 [source: logs/2026-11-08#github-radar（第 21 轮）]

### 102. 🟢 star 依旧不能作筛选 —— 报告级 8 里 7 个 ★0、1 个 ★1

与 #97（12/12 全 ★0）同向，`min:0` 是唯一可用设置。**这是 star 第 N 次失效，不再单独记轮次，只记「7d 窗下 star 恒为空」。** [source: logs/2026-11-08#github-radar（第 21 轮）]

### 103. ⚠️ `jepa` 第三种形态：文献整理仓（不是复现仓，也不是练手仓）

本轮唯一一条 `DebelToni/JEPA-research-landscape`，desc 自述 "Continuously curated ... research with source-grounded findings" —— 是**聚合/索引仓**。第 20 轮 #98 记的是复现/练手仓（5/12），第 33 轮记的是静态站逃逸，三者是不同逃逸路径。**判据：`jepa` 一个词已产不出可用的语义信号，下一轮若同形态再现，应在 `SKILL.md` 侧单开一条「聚合仓」丢弃规则，而不是继续逐轮归类。** [source: logs/2026-11-08#github-radar（第 21 轮）]

### 104. 🔴 加密侧第六连轮报告级 0；本轮 8 条清一色 AI / 机器人

`restaking` 新增 2、`proof of useful work` 新增 1，全部止步于报告级。报告级 8 条：`egocentric` / `sim-to-real` / `world model` / `robot dataset` / `teleoperation`×2 / `jepa` / `vision language action`。**与 arxiv-radar 侧同向连续六轮 —— 两条通道同时空。** [source: logs/2026-11-08#github-radar（第 21 轮）]

### 105. 🟢 carrier 误杀对照：本轮两侧同率 100%，仍不可读

丢弃侧仓名自带词表词 38 / owner 35 / 核 35 → 近 7 天存活 **35/35**；放行侧幸存 26 已核 → **26/26**。两侧同率 → **放宽无依据**，与 7d 窗恒不可读的既有结论一致（#12 系列）。 [source: logs/2026-11-08#github-radar（第 21 轮）]

### 106. ⚠️ `embodied data` raw=3 / seen=0 是过滤损耗，不是饱和

饱和栏 4 个里，3 个是真被 seen 吸收（`verifiable inference` 1/1 · `data availability` 16/2 · `intent-based` 9/1）；**`embodied data` 3/0 = 过滤损耗，须单独归类**，按饱和读会得出「该词热度已耗尽」的错误结论。 [source: logs/2026-11-08#github-radar（第 21 轮）]

## 第二十轮（2026-11-07，**7 天窗首次真正生效**，非 dry-run）—— `30天=` 与 `7天=` 退化同值；报告级 12/12 ★0；`jepa` 独占 5/12

漏斗：`gh-v3` · var=`days:7` · 18 词 · 2019 调用（搜索 20：单窗 17 / 需拆窗 1 / 二分 0）· 耗时 72s。原始 **452** → 幸存 **35** → 报告级 **12**。丢弃 seen=187 · excl=28 · archived=0 · short_desc=85 · carrier=86 · neg=14 · pages=17 · pages_root=0 · scaffold=0 · farm=0 · fail=0。核验 35/35 = 100%，黑名单 3 owner。`probe` 跳过（戳 11-03，4 天 < 7 天），`clusters.json` 未重写。

### 96. 🔴 7 天窗下 `commits_30d` 与 `commits_7d` 逐条相等（12/12）—— 两栏退化成「仓龄」

**这不是数据错，是窗口的数学后果**：报告级最老仓仅 15 天，7 天窗内的候选几乎全是新建仓，`30天=` 与 `7天=` 必然同值。所以第 21 轮立的铁律「30 天提交高 ≠ 现在在写」**在 7 天窗下无法用这两个数分辨**。要测「爆完即停」必须比**首提交日与末次提交日的间隔**，而不是两个计数。**判据级：窗口变短不只改流量分布，还会改判据的可观测性 —— 换窗前要重列哪些判据仍然可读。** [source: logs/2026-11-07#github-radar（第 20 轮）]

### 97. 🟢 报告级 12/12 全 ★0 → 7 天窗下 star 排序必须 `min:0`

与第十一轮「★≥5 只有 1 个」同向且更彻底。**7 天窗里没有任何报告级仓拿到星，任何 star 地板都会把整份名单清零。** star 只能作展示字段，不能作筛选或排序主轴。 [source: logs/2026-11-07#github-radar（第 20 轮）]

### 98. ⚠️ `jepa` 单架构词吃掉 5/12（42%），且多为复现/练手仓

`prh-jepa`（明写 replication）· `kuanjepa` · `SpatialCell-JEPA`（NeurIPS workshop 代码）· `nakka1/World-Models-JEPA`（量子硬件误差缓解，与机器人无关）· `prasad-yashdeep/jepa-world-model-from-scratch`。**这是「一个学术名词在衍生复现仓」，不是多方向扩散**；5 条里只有 2 条属本方向。与第三十一轮「`jepa`+`world model` 双通道退化」判据不同 —— 那轮被证伪是总量口径，这轮是**单词语义质量**，两者不可混为一谈。 [source: logs/2026-11-07#github-radar（第 20 轮）]

### 99. 🔴 加密侧第五连轮近零：报告级 0 条

唯一主动通道 `intent-based` raw=12 / 新=1，但未进报告级；`restaking` raw=1 全饱和；`maximal extractable value` **连两轮 raw=0**；`data availability` raw=15 但新=1。**加密侧在本通道召回连续五轮接近零，与 arxiv-radar 侧同向 —— 两条通道同时空，已成结构性而非轮次波动。** [source: logs/2026-11-07#github-radar（第 20 轮）]

### 100. ⚠️ digest 的「核验 35/35（100%）」与「未核验 1」并列，读起来自相矛盾

两个数都对但量的不是一件事：「100%」是**尝试率**，「未核验 1（`Wang-qishen/PredMind`）」是**没拿到 commits**（限速/空仓）。**修法：拆成 `尝试 X/Y` + `成功 X/Y` 两栏。** 属显示层缺陷，不改脚本（不改脚本铁律）。 [source: logs/2026-11-07#github-radar（第 20 轮）]

## 第三十三轮（2026-11-06，**30 天窗**，非 dry-run）—— 静态站逃逸首现；`teleoperation` 由单轮升为连续两轮；加密侧第四连轮近零

漏斗：原始 **2066** → 幸存 **30** → 报告级 **14**，核验 **30/30 = 100%**（全量）。丢弃 seen=971 · excl=133 · archived=0 · short_desc=361 · **carrier=438** · neg=64 · pages=66 · pages_root=0 · scaffold=0 · farm=3 · fail=0。二分至一页：单窗 13 / 需拆窗 5、二分 4 次、搜索调用 45。耗时 166s（搜索 128s / 核验 4s）。`var` 仍未注入（实吃 30d）。`probe` 跳过（戳 2026-11-03，3 天 < 7 天），`clusters.json` 未重写 —— **digest 里那 14 行是 11-03 旧结果，不能当本轮读**。

### 90. 🔴 静态站逃逸两例：`pages` 后缀规则与 `EXCL` 同时漏

`EGalahad/website`（desc 自述 "Static documentation hub for sim2real and Bolt Runtime"，30d=5 / 7d=5）与 `henrikagreat/soarm101challenge`（desc "Static website for the teleoperation challenge..."）双双被当报告级放行。**根因：`SITE_SUFFIX` 只收 `-website` / `.github.io` 这类后缀形态，`EXCL` 里也没有 `website` / `docs` / `hub` → 覆盖的是「后缀」，不覆盖「名字本身是 website / 站名」的形态。** 这推翻了「站点仓按后缀无条件丢」的覆盖假设。候选修法：desc 侧窄判据（desc 含 `static website` / `documentation hub` / `project page` 且无 `language` → 丢），但**须先量误杀再改**。 [source: logs/2026-11-06#github-radar]

### 91. 🟢 `teleoperation` 连续第二轮是最大报告级入口（6/14），但也是质量最差的口径

11 条新收 → 报告级 6：`Moad-byte/PhantomArm`(9/9) · `PMETGAIC/Pancrazio`(14/8) · `henrikagreat/soarm101challenge`(7/7) · `Bkrakshith/hospital-sim-ros2`(7/4) · `unitreerobotics/R1-7A`(16/2) · `Bkrakshith/g1-webcam-teleop`(5/2)。#87「入口词会换代」**由单轮升为连续两轮**。但 6 条里 1 条静态站、2 条同一 owner（`Bkrakshith`）的 Unitree G1 配套仓、`Pancrazio` 是框架壳 —— **真信号只有 `unitreerobotics/R1-7A`（本体厂官方账号，单/双臂遥操作 + 多相机录制回放），且 30d=16 / 7d=2 → 上月铺完、本周停，按 commits 读不是在做。** 判据：入口词的报告级条数 ≠ 信号量，必须逐条看 owner 与 30d/7d 双读数。 [source: logs/2026-11-06#github-radar]

### 92. 加密侧第四连轮近乎零；唯一幸存是「双满但疑似农场」

唯一加密侧报告级 `VibeHash/vibehash`（★2，30d=≥100 / 7d=≥100，`proof of useful work`，矿工训 AI 模型的 PoUW 测试网）—— **本轮唯一 30d 与 7d 双满且 ★≥2 的仓，但 `commits=100` 是 `per_page` 上限（记 ≥100），农场/镜像形态高危，下轮单独看根目录。** 其余 6 个加密词（`data availability` / `intent-based` / `restaking` / `maximal extractable value` / `verifiable inference` / `world action model`）新收全 0 —— 与 arxiv-radar 加密侧第 38 轮同样零产出**同向**，两条通道同时空，记一次、不作判据。 [source: logs/2026-11-06#github-radar]

### 93. 🟢 carrier 口径第九次同向 → 候选结案

丢弃侧仓名自带词表词 169 个（owner 去重 168），核 146 → 近 7 天存活 **51/146 = 35%**；放行幸存者对照 **29/29 = 100%**。连续九轮同向（35–36% vs 94–100%），**carrier 判别力结论不再每轮重开**；改表仍须走 PR 且改前抽检两行。 [source: logs/2026-11-06#github-radar]

### 94. 词表四分类 8 饱和 / 10 有新增，1 个饱和其实是过滤损耗

查询失败 **0** / 真零 **0** / 全已见 **8** / 有新增 **10**。饱和 7 个真被 seen 吸收（`embodied data` raw12/seen4 · `world action model` 40/33 · `robotics data engine` 1/1 · `verifiable inference` 5/4 · `data availability` 56/2 · `restaking` 4/3 · `intent-based` 55/1），**第 8 个 `maximal extractable value` raw=1 / seen=0 连续第三轮同一读数 → 靶子稳定，延 #85，不判饱和。词表动作：本轮不动**（无真零、无失败格）。 [source: logs/2026-11-06#github-radar]

### 95. ⚠️ 异常形态：无 `language` 3 个、空仓 1 个、farm 黑名单 3 个

无 `language`：`DillanImans/haptic-needle-teleoperation` · `ccfdfvapour/SynthSoM-Twin` · `chrisjcc/cohomology`（后两个 desc 与方向词语义弱相关）。空仓（409）：`Louis-24000614/Dual_Nero_Vla`。`farm` 黑名单命中 3 owner。**`farm` 计数连续两轮为 3，与 #89 的「爆完即停降至 2 个」同属「新仓潮退潮后的长尾」形态。** [source: logs/2026-11-06#github-radar]

## 第三十二轮（2026-11-05，**30 天窗**，非 dry-run）—— 双通道退化判据未成立；加密侧第三连轮零产出

漏斗：原始 **2093** → 幸存 **36** → 报告级 **17**，核验 36/36（全量），黑名单 3 owner。丢弃 seen=977 · excl=132 · archived=0 · short_desc=370 · **carrier=448** · neg=61 · pages=64 · pages_root=2 · scaffold=0 · farm=3 · fail=0。二分至一页：单窗 13 / 需拆窗 5、二分 3 次、搜索调用 43、min:0。耗时 152s（搜索 124s / 核验 8s）。`var` 仍未注入（第 10 连跑）。

### 84. 🟢 #79 的「双通道退化」判据**未成立** —— 两个条件同时反向，结案为单轮回摆

第 31 轮立的标尺是「`jepa` 新收仍 ≥10 而其余 17 词合计 ≤10 → 退化」。本轮 **`jepa` 新收 13 → 7**、其余 17 词合计 **21 → 29**，两个条件都反向；幸存占比也从 40% 回落到 **11/36 = 31%**。**判据：#79 是一次单轮回摆，不是趋势。词表仍在多通道产出，不加词、不裁词。教训是「单轮占比定阈值」本身不够稳 —— 占比类判据至少要两个条件同时成立才可下结论，与本轮 defillama-radar「两轮连续读数才是最短证据」同型。** [source: logs/2026-11-05#github-radar]

### 85. 🔴 `maximal extractable value` 连两轮 raw=1 / seen=0 —— 是「同一个被过滤的仓」而非饱和

第 31 轮记它 raw=1 seen=0 判为过滤损耗；本轮**完全复现同一读数**。含义：它每次都捞到同一个已被过滤的仓，不是新仓在进来。**这条同时修正 #80 的动作建议 —— 过滤损耗不一定等于「词表无效」，也可能是「词有效但靶子稳定」。按三级动作先「换写法」（`ti:"MEV"` 式改写或配 carrier），删词留到换写法后再量一轮。** [source: logs/2026-11-05#github-radar]

### 86. 词表四分类（分开记）：查询失败 0 · 真零 0 · 饱和 9 · 有新增 9

饱和 9 中 8 个确被 seen 吸收且**别删**（`embodied data` 11/5 · `robot dataset` 19/19 · `robotics data engine` 1/1 · `verifiable inference` 6/5 · `proof of useful work` 9/9 · `data availability` 57/2 · `restaking` 4/3 · `intent-based` 57/2）；剩 1 个 `maximal extractable value` 见 #85。**加密侧 4 词 + MEV 全部 0 新收（第三连轮）。** 逐词返回/新收/已见：`world model` 771/4/175 · `jepa` 352/7/159 · `teleoperation` 235/7/170 · `robot manipulation` 159/5/122 · `sim-to-real` 104/2/83 · `vision language action` 94/4/75 · `egocentric` 91/4/73 · `sim2real` 81/2/43 · `world action model` 41/3/31。[source: logs/2026-11-05#github-radar]

### 87. 🟢 `teleoperation` 首次成为单轮最大报告级入口 —— 入口词确实会换代

报告级 17 条词分布：`teleoperation` 4 · `jepa` 3 · `world model` 3 · `egocentric` 2 · 其余各 1。**`teleoperation` 上轮仅 7 新收、报告级 0，本轮报告级 4 条居首。** 验证了「入口词会换代」：判断词表健康要看**谁在贡献报告级**，不能只看 raw 返回量。**注意其 raw 235 只排第三、`world model` 771 是它三倍多 —— 返回量与报告级产出不成比例，答辩/教程类长尾多。** [source: logs/2026-11-05#github-radar]

### 88. 🟢 carrier 误杀第八次同向：丢弃侧 36% vs 放行侧 94%（长窗可读）

丢弃里仓名自带词表词的 174 / owner 去重 172 / 本轮核 146 → 近 7 天存活 **53/146 = 36%**；幸存者对照 **33/35 = 94%**。差 2.6 倍，与 #83（35% vs 94%）逐位吻合。**carrier 判据未证伪，不动；改表仍须走 PR 且改前抽检两行。** [source: logs/2026-11-05#github-radar]

### 89. ⚠️ 「爆完即停」降到 2 个且无大仓；无 language 3 个、空仓 1 个

30d 有量 / 7d 归零 2 个：`cookies060809/mwm-resumption`（30d=49）· `cgznb/breast-mri-jepa-versions`（未进报告级）。上轮 3 个含唯一 ★89，本轮**无大仓** —— 但仍须并排看 30d/7d，star 与单看 30d 都不够（#81 判据不变）。无 `language` 3 个：`linker-bot/SDK`（**进报告级，desc 明写 SDK 目录 → 可能是聚合仓而非页**）· `Zizizi-hao/NegWAM` · `xiaopengyou0000/AERIS`。空仓（409）1 个：`zzzyzh/ReOPD`。**新仓潮第五次，仍按 commits 读。** [source: logs/2026-11-05#github-radar]

## 第三十一轮（2026-11-04，**30 天窗**，非 dry-run）—— 词表疑似退化为双通道；加密侧零新增要拆两种成因

漏斗：原始 **2090** → 幸存 **53** → 报告级 **25**，核验 53/53（全量），黑名单 3 owner。丢弃 seen=964 · excl=129 · archived=0 · short_desc=370 · **carrier=444** · neg=58 · pages=59 · farm=13 · fail=0。二分至一页：单窗 13 / 需拆窗 5、二分 2 次、搜索调用 41、min:0。耗时 141s（搜索 118s / 核验 8s）。

### 79. 🔴 `jepa` + `world model` 贡献 21/53 = 40% 幸存者 —— 集中度首次触及「双通道」阈值

两词合计 raw **1117** = 全轮 2090 的 **53%**。逐词返回/新收/已见：`world model` 769/8/172 · `jepa` 348/13/152 —— 新增也集中在这两个（13 + 8 = 21）。其余 16 词里最高的 `teleoperation` 只有 7。

**判据：若下一轮 `jepa` 新收仍 ≥10 而其余 17 词合计 ≤10，说明词表实际已退化为双通道，需按 arxiv-radar 的「出口分散度」口径复核（几个词在贡献），而不是继续加词。** 这与 #67「`jepa` 是在扩散的写法」同向，但这次量到了幸存集的占比，不只是单词语义。 [source: logs/2026-11-04#github-radar]

### 80. 🔴 加密侧第二连轮零新增，但「饱和」与「过滤损耗」必须分开判 —— 只有后者是删词候选

四个加密词本轮 0 新增，成因不同：

- `restaking` raw=4 / seen=3 · `intent-based` raw=55 / seen=2 · `data availability` raw=57 / seen=2 → **seen 饱和**，话题活着但都见过，**删词会丢覆盖**。
- `maximal extractable value` raw=1 / seen=0 → **被过滤规则整条吃掉**，这才是词表无效候选。

**判据（承 #74 的四分类）：看到「0 新增」先分 `seen` 与 raw 的差值 —— `seen≈raw` 是饱和，`seen≈0 且 raw>0` 是过滤损耗。下轮若要动加密侧，只动 MEV 一个词，且先跨窗量 `total_count`。** [source: logs/2026-11-04#github-radar]

### 81. ⚠️ 「爆完即停」本轮吃掉了全部重点仓，含唯一的 ★89 大仓

30d 有量 / 7d 归零 3 个：`Benjamindaoson/WorldDynamics`（30d=19）· **`NVlabs/Flora`（★89，30d=11）** · `backblaze-b2-samples/aistore-b2-gr00t-robotics-training`（30d=9）。

报告级 25 条里 ★≤3 占 22/25、近 7 天仍在写 22/25，其中 **7d == 30d 的 15 个**（新仓潮第四次）。**判据（承 #68 / #76）：star 与 30d 提交数都不足以判「现在还在写」；唯一可信的是把 30d 与 7d 并排看，7d=0 而 30d 高的就是本轮的「重点仓」，正好也是最该扣分的。** [source: logs/2026-11-04#github-radar]

### 82. ⚠️ 「无 language 字段」的批量出现不等于非代码仓 —— 要看同 owner 形态

本轮 8 个无 `language`：`Kushaldatta17/so101-pick-and-place` · `jutrasd/CPE-595-Project---VLA-Robustness-Under-Environmental-Noise` · `Overdamp/g1_study_101` · `Overdamp/g1_study` · `Milkywayna/RLP-from-goals-to-actions` · `sejmoonwei/ForesightFlow` · `LKVexa/KerJEPA-...` · `ZovdaHub/dm0010-egocentric-physical-interaction-samples`。另有空仓 409 一个：`yadong-cruz/VISTA`。

**注意 `Overdamp` 同 owner 两仓同义名（`g1_study` / `g1_study_101`）—— 正是 gh-v4 要求的「同 owner 多仓」形态，但两仓皆无 language，更像课程/笔记作业而非脚手架，本轮不判正样本。** 这说明 #78 的新判据（同 owner 多仓）单独用也不够，还要叠「是代码仓」这一层。 [source: logs/2026-11-04#github-radar]

### 83. 🟢 carrier 误杀对照在长窗维持：丢弃侧 35% vs 放行侧 94%（第七次同向）

丢弃里仓名自带词表词的 171 个 / owner 去重 167 / 本轮核验 146 → 近 7 天存活 **51/146 = 35%**；幸存者对照 **49/52 = 94%**。两线差 2.7 倍，与第 13 轮的 34/97 同向。**本轮是长窗，指标可读**（7d 窗下两侧恒 100% = 测不到，见 #77）。**判据：#77 的「窄窗测不到」与 #73 的「长窗稳定复现」是一体两面 —— carrier 判据未被证伪，改表仍须走 PR 且改前抽检两行。** [source: logs/2026-11-04#github-radar]

## 第三十轮（2026-11-03，**7 天窗**，非 dry-run）—— 首次真正跑窄窗：窗口改变报告级分布；carrier 指标在窄窗失效

漏斗：原始 **439** → 幸存 **35** → 报告级 **7**，核验 35/35（全量）。丢弃 seen=171 · excl=22 · short_desc=84 · **carrier=96** · neg=13 · pages=16 · pages_root=2 · farm=0 · fail=0。四分类：查询失败 0 · 真零 1（`robotics data engine`）· 全已见 6 · 有新增 11。

### 75. 🔴 7 天窗比 30 天窗**幸存更多、报告级更少** —— 窗口不只是成本旋钮

同一词表下，第 15 轮 30d = 33 幸存 / 9 报告级；本轮 7d = **35 幸存 / 7 报告级**。窗口收窄把长尾老仓挡在外面，报告级集中度反而上升。**与 SKILL「有 seen 后 7d 与 30d 稳态产出相同」不一致，差异来源是 `seen` 尚未覆盖 7 天窗外的新增。判据：窗口既是成本旋钮，也在改变报告级分布 —— 跨窗口的「幸存数/报告级数」不可直接相减。** 与 #43「窗口是流量旋钮不是语义轴」同族，但这次量到的是**报告级分布**，不只是流量。

### 76. 🔴 `commits_7d == commits_30d` 第三次成立，且形式更硬

7 个报告级里 **7/7 满星为零、7/7 两窗数字完全相同** —— 等于仓库全部建在 7 天内。前两轮是 11/12 与 8/9「相等」，本轮是**全部相等**。**新仓潮判据（#68）在窄窗下反而更干净：窄窗本身已筛掉老仓，「相等」只剩一种解释。**

### 77. 🔴 carrier 误杀对照在 7 天窗下恒等于 100%/100% —— 该指标只在长窗可读

丢弃堆里仓名自带词表词 **31/31 = 100%**（近 7 天存活），放行侧 **31/31 = 100%**。与第六次 36% vs 97% 完全反向，但**不是 carrier 变好了**：7 天窗下丢弃堆几乎全是近 7 天新建仓，天然「活跃」→ 指标失去分辨力，与 #52 的「两侧都满格时对照无分辨力」同一机制。**判据：carrier 误杀率只能与 30/60d 长窗的读数比，7 天窗的 100% 是分母效应。** 这条给 #54「跨窗口比必得假信号」补了反方向的例子 —— **窄窗不是「没有误杀」，是「测不到误杀」。**

### 78. 🔴 `supermimic` 从正样本退为「异质撞名」—— gh-v4 的正样本判据要改

probe 种子 65 → 候选 token 108 → 反查 28 · 热仓核验 203（未达门槛 73）→ **0 簇过三条件**。`supermimic` total=**132** 但 owners=**99** —— 短名在通用语境里扩散，不是单一项目簇。**判据：`gh-v4` 的正样本不能只看短名聚合量，要改成「同 owner 多仓」** —— 一 owner 一仓 = 撞名（与 #47 同一结论，这次是从「正样本」侧推翻）。`teleop` 本轮 owners=99 / 平均每 owner 5.8 仓，正是「共享脚手架 owner 黑名单抓不到」的形态，维持撞名嫌疑、不作候选词。

## 第二十九轮（2026-11-02，**30 天窗**，非 dry-run）—— 判据全部维持；`teleoperation` 成新入口

漏斗：原始 **2039** → 幸存 **33** → 报告级 **9**，核验 33/33。丢弃 seen=955 · excl=130 · short_desc=360 · **carrier=431** · neg=56 · pages=60 · pages_root=1 · scaffold=0 · farm=13 · fail=0。

### 70. 🟢 第 14/15 轮连续同形：报告级仍 100% 落机器人侧，加密侧 0

9 个报告级全在机器人/具身侧，与上一轮 12/12 同向。**这是「加密侧在代码通道上稀薄」的第三个连续样本**，但边界不变 —— 只能说明这个 18 词表 + carrier 组合测不到。

### 71. 🟢 入口在换代：`teleoperation` 新收 14 = 最大入口，报告级占 4/9

上一轮的最大入口是 `jepa`（4/12），本轮 `teleoperation` 新收 **14**、报告级 **4/9**；`egocentric` 新收 4、报告级 2。**判据：看「哪个词在贡献报告级」而不是「哪个词返回量最大」** —— 与 #67 的「新收/返回比值」同源。

### 72. 🔴 `commits_7d == commits_30d` 第二轮复现：9 个报告级里 8 个相等

唯一例外 `sdua078/TeleoPro`（★106，30d=7 / 7d=5）。**新仓潮判据（#68）从单轮变两轮连续成立。** 量最大的两个仍是新仓：`Embodied-Scout-PuppyPi`（★0，71/71）、`egoumi`（★1，28/28）。

### 73. 🔴 carrier 误杀第六次：36% vs 97%

丢弃侧近 7 天存活 **52/146 = 36%**，放行侧 **29/30 = 97%**。六轮序列 36/97 → 35/96 → 36/96 → 34/97 → 32/97 → **36/97**。**32–36% vs 96–97%，六轮无一次反向 —— 放宽是唯一还没做的动作。**

### 74. ⚠️ 三个词表分类要分开记（避免「饱和」吞掉过滤损耗）

查询失败 **0** · 真零 **0** · 全已见(饱和) **9** · 有新增 **9**。饱和 9 里 8 个真被 seen 吸收，1 个（`maximal extractable value`，raw=1 / seen=0）是**过滤损耗不是饱和** —— 按 #58 的 `seen < raw 5%` 规则必须单独归因，不能并进饱和。

## 第二十八轮（2026-11-01，**30 天窗**，非 dry-run）—— 加密侧在报告级归零；新仓潮 vs 持续工程

`scan.py ""` → **第 14 轮「日跑 7 天」仍未生效**（`var` 不注入，`scan.py:184` 吃 30d）。

漏斗：原始 **2046** → 幸存 **31** → 报告级 **12**。丢弃 seen=962 · excl=136 · short_desc=363 · **carrier=428** · neg=55 · pages=57 · pages_root=1 · scaffold=0 · farm=13 · fail=0。18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 3 次 · 搜索 43）· 核验 **31/31 = 100%** · 119s。

### 66. 🔴 报告级首次 100% 落在机器人/具身侧，加密侧零 —— 从「顺带」变「零」

12 个报告级全部落在 `manipulation` / `teleoperation` / `sim-to-real` / `JEPA` / `world model`。上一轮 10 个里还有 1 个旁落，本轮 12/12 全在机器人侧；`restaking` 有 1 条新收但没过报告级。**连续两轮同向 ⇒ 「加密侧在代码通道上确实稀薄」不再是单轮噪声，但仍不能推向「加密没有工程量」—— 只是这个 18 词表 + carrier 组合下测不到。**

### 67. 🟢 `jepa` 是在扩散的写法，`world model` 已饱和

`jepa` 单词贡献 **4/12** 报告级（beeJEPA / ijepa-decoder / jepa-mean-collapse / CT_PhysProb_JEPA），7 天新收 7 条（两轮 5 → 7 上行），返回量第二（340）。**反向对照：`world model` 返回 754 却只新收 5** —— 同一赛道上，老词的返回量被历史 `seen` 吃干，新写法还在扩散。**判据：判断一个方向是否还在长，看「新收/返回」比值，不看返回量。** 这与 [第八轮](#第八轮2026-10-25-0645z--词表改全称vla-成功--jepa-惨败) 的「`jepa` 缩写是主流」一致：全称化会杀掉它，缩写保留才对。

### 68. 🔴 `commits_7d == commits_30d` 在报告级 11/12 上成立 —— 那是新仓潮，不是持续工程

十二个里 11 个两列逐位相同（beeJEPA 36/36、Sim-to-Hand 29/29、lifth-pai 23/23、lunar-trn 19/19、ijepa-decoder 17/17、jepa-mean-collapse 9/9、CT_PhysProb_JEPA 9/9、robolink 6/6、X-model 6/6、wildcat 5/5、acwm 5/5）；只有 H1V3 是 19/3（★4，唯一有 star 的，老仓放缓）。**含义：这批仓全部在最近 7 天内建仓或一次性推完。判活跃度必须同时看两列；单看 30d 会把新仓潮读成「在写」，单看 7d 又会把老仓的周期性提交读成死。** 与第十轮判据（7d=0 而 30d 高 = 爆完即停）互为镜像，两条一起才构成完整判据。

### 69. 🔴 carrier 误杀第五次同窗口复现：32% vs 97%

丢弃侧仓名自带词表词 **160 仓 / 157 owner**，核 146，近 7 天存活 **47/146 = 32%**；放行幸存者核 31，存活 **30/31 = 97%**。五轮序列 **36/97 → 35/96 → 36/96 → 34/97 → 32/97**，全部 32–36% vs 96–97%。**放宽已具备动手条件（本轮仍未改脚本）。**

**载噪点（只记不判）**：`animeshdubey6472/RoboFlow-VLA` 爆完即停；无 language 6 个。


## 第十七轮（2026-10-26，60 天窗，probe，dry-run）—— carrier 误杀率首次有同口径对照组：50% vs 50%，无差异

本轮 `var=dry-run days:60 probe`，窗口 `2026-08-27..2026-10-26`，18 词 × **窗自适应（整窗 17 / 拆 3 子窗 1）**。原始 **3818** → 幸存 **51** → 报告级 **11**。核验全量 51/51，耗时 302s。

### 36. 🟢 carrier 误杀率有对照组后归零 —— 第十六轮的「误杀率偏高」作废

脚本首次同时打出两侧：**丢弃侧**仓名自带词表词 346 个（owner 去重 327），核 149 个 → 近 7 天存活 **74/149 = 50%**；**放行侧**幸存者核 24 → **12/24 = 50%**。

**同一比例。** 第十六轮按 12 个样本粗估的「误杀率一半到四分之三、明显偏高」站不住 —— 那个估法没有对照，而「活着」在这个池子里本来就是 50% 的基线。**结论：carrier 不构成对活仓的额外误杀，不放宽。** 这是「抽样前先算分母、量误杀率必须有对照组」这条判据第一次真正执行完。

### 37. 🔴 新回归：自适应开窗省了 2/3 搜索调用，代价是覆盖率跌破 95%

开窗从 `18 × 3 子窗` 改为「整窗 17 / 拆窗 1」（`WIN_SPLIT_TOTAL=1000`，`scan.py:366`）。**`sim2real` 52.7%、`restaking` 83.3% 首次跌破 95%。**

手工复量排除封顶：`sim2real`（`created:>2026-08-27`）`total_count=163`，第 1 页 100 条 + 第 2 页 63 条，**两页零重叠、并集正好 163** —— GitHub 侧完全可分页取尽，52.7% 不是仓库封顶。差额来自整窗单次查询的 `total_count`（169）与实际 `items`（89）不一致。

**口径升级：撞顶 66.5% 不可引用（第十四轮），查询侧 total/items 不一致造成的 52.7% 同样不可引用。** 单轮一个样本，先记不改代码。

### 38. ✅ probe 第三判据（`thematic`）首轮全额生效 —— 3 个假阳性全部拦下

`uniview`(19/18) 仍 `cohesive=true` 但 `thematic=false`（主题词 `hikvision`×5 / `dahua`×4）→ 被词表语义挡掉；`senku` / `pouw` / `eidolon` / `physguard` 本轮全 `cohesive=false`（`pouw` 主题词不再取到 `content`，GLUE 剔除生效）。第十六轮 3 个假阳性回归通过，本轮 **0 个同主题真簇**。

## 第十六轮（2026-10-26，60 天窗，probe，dry-run）—— carrier 丢弃名单上线；同窗口复跑 = 完全重复

本轮 `var=dry-run days:60 probe`。原始 **4004** → 幸存 **49** → 报告级 **10**，与第十五轮（4001 / 49 / 10）逐项几乎相同。

### 39. ✅ 第十五轮记的「carrier 是唯一不落名单的规则」已进代码 —— 审计完整性 3/5 → 5/5

`output/ghradar/dropped.json` = `{carrier: [886 个 repo], short_desc: [744 个]}`。**「每条丢弃规则都要能被审计」这条铁律第一次全量兑现。**

### 40. ⚠️ 拿到 `dropped.json` 第一件事是算分母，不是抽样

我这次先抽了 12 个才去数 190/886 的总量 —— **顺序反了，抽样比例是在不知道总体规模的情况下定的**，直接导致第十六轮的粗估被第十七轮推翻。**新数据集到手：先报总量与分母，再定抽样。**

### 41. 🟡 `cohesive` 不充分 —— probe 判据的第三次修正

`cohesive=true` 只量「簇内自洽」，不量「是否是我们这个词」。本轮 3 个 cohesive 候选全假：`senku` 主题词只有 `with`×11（**连接词不在 `STOPWORDS`**）、`uniview` 是海康大华 NVR、`pouw` 撞荷兰语「货运」。→ **`total` 小是必要、`cohesive` 也不充分，还需第三条：主题词落在我们词表语义内。**

### 42. 🟢 第十五轮留的 `PhysGuard` 悬念关闭：不是占名，是同名死仓

`Data-Driven-Computational-Geotechnics/PhysGuard` created 10-25、pushed 10-26、Python（活着）；`ZhouChaunge/PhysGuard` created 04-30、**pushed 2026-05-05，停摆 5 个多月**。「提前占名 / 搬运」假设不成立。

## 第十五轮（2026-10-26，60 天窗，probe，dry-run）—— 翻页修好，幸存 4→49；下一处同型缺陷是 carrier 的措辞假设

本轮 `var=dry-run days:60 probe`，窗口 `2026-08-27..2026-10-26`。原始 **4001** → 幸存 **49** → 报告级 **10**。核验全量 49/49，耗时 388s。

### 35. ✅ `MAXPAGE` 撞顶已修，且逐仓可验 —— 第十四轮判据当场兑现

`MAXPAGE=3` 降级为「曾撞顶」探测器，实际页数 = `min(MAXPAGE_HARD=10, ceil(total/100))`（`scan.py:303`）。审计自报三个撞顶子窗（`world model` 513 / 497 / 416）并自动加页。

**硬证据（本轮新测）：** 第三子窗 `2026-08-27..2026-09-16`（total=416）star 排序下，`SunCCNY/Embodied-AI` 在**第 4 页** —— 旧 `MAXPAGE=3` 永远取不到，新逻辑取到并进报告级（★0、30d=54、7d=9）。`world model` 覆盖率 66.5% → **≥95%**。**「60 天窗比 30 天窗覆盖率低」作废，60 天窗现在更可用。**

### 36. 🔴 下一处同型缺陷：carrier 假设「desc/topics 里得有机器人词」

carrier 已从 desc 改为 `desc ∪ topics`（`scan.py:336`），本轮 **886 个**被 carrier 丢（22.1%，最大单条规则），其中 **16 个靠 topics 放行**，含报告级第一 `latent-horizon/pytorch-world`（★2、30d=85、7d=47）。

**但两个字段都没有 carrier 词的活仓仍整条丢。标本 `colorHur/world-model-lab`：** ★1、Python、`pushed_at` 距开跑 5 小时、不在 `seen`、7d 满。topics 是 `latent-dynamics / model-based-reinforcement-learning / reliable-horizon / reproducible-research / rollout / world-model`，desc 全句无 `embodied/robot/vla/manipulation/sim2real/teleop/egocentric/action/policy/rlbench/lerobot`。**离线 exec `scan.py` 常量重放确认 DROP，且实测它在子窗第 1 页就被取回 —— 单因 carrier，不是翻页。**

**判据：carrier 的语义是「这个词得配机器人语境才算数」，而世界模型正在往「可复现的 rollout 评测」这类纯 ML 措辞漂移 —— 这是词表级问题，不是参数级。别盲改**（参照 `jepa`→全称 654→35 的灾难，缺「命中率 / 误杀率」双向度量前不动）。

### 37. ⚠️ 可审计性缺口：carrier 与 short_desc 是唯一不落名单的两条丢弃规则

`seen / excl / neg / pages / scaffold` 全打印具体仓名；`carrier` 只累加计数（`drop["carrier"] += 1`），**丢掉谁无从查**。铁律「每条丢弃规则都要能被审计」在代码里只兑现 3/5。**下一轮要量 carrier 误杀率，必须先补 `carrier_dropped` 列表 —— 否则每次都得离线重放并重算全套过滤器。**

**本条对应的自查纠错（防重犯）：** 我曾按「不在 `audit.log` 里 = 不在 carrier 丢弃堆」推了一版，是错的 —— 脚本只打印 carrier 的**放行**名单（`scan.py:575`）。**「审计里没有」≠「没被丢弃」，必须用 total_count 实测页位次才能定论。**

### 38. probe token 泛化仍未修，且这次最像真簇的也是假的

`eidolon` total=98 / owners=74，热仓第一 `Sallyn0225/eidolon-sc`（★242、30d/7d 都满、57MB Python）—— profile 确认是**《偶像大师 闪耀色彩》AI 角色对话分身**，与 world model / embodied 零关系。`senku`（54/40）第一是分子对接实验室工具。**`total` 小只是必要条件，簇内同主题才是充分条件**（`physguard` 已复现三次）。

**新发现的次生缺陷：** `load_history(limit=PROBE_HIST_CAP=200)` 只取最近 200 条，而 `memory/github-candidates.md` 已 335 行 / 321 个仓 → 老仓在窗口内反复当种子，更老的永远不出现。

### 39. star 第七次失效 + 爆完即停首次跌出区间

幸存 49 里 **★0 有 41 个**、★≥5 仅 4 个，最高 ★25（`UCSC-VLAA/ALPS`，30d=1，星与提交完全反向）。报告级 10 里 9 个是 ★0–2。

**爆完即停 4/10 = 40%**，首次跌出稳定四轮的 55–60%。**别当趋势读**：分母从 32 掉到 10，小样本不稳，需连续两轮同窗口才能下判断。

### 40. 两条待观察形态（各有 1 个样本，不写规则）

- **大厂组织号首次进报告级**：`alibaba-damo-academy/RynnUnify`（★15、7/7）。前十四轮报告级全是个人 / 实验室个人号。盯下一轮是否复现。
- **「无 language + 根目录全是 .yaml/.md」的评测集仓**：`humanai2026/3D_Affordance`（129KB、`language=null`、根目录 13 个 `SWM_*.yaml` / `.md`、无 `src`/`package.json`/`pyproject.toml`）。**按第十二轮「无代码骨架 → 页」它该丢，但它不是页，是提示词/评测集仓** —— 与 `scaffold` 相邻但不同类。1/49 的样本量不够定判据。

## 第十四轮（2026-10-26，60 天窗，probe，dry-run）—— 「60 天更全」是反的：`MAXPAGE` 撞顶取代 `PER_TERM_CAP` 成为新的静默丢失源

本轮 `var=dry-run days:60 probe`，窗口 `2026-08-27..2026-10-26`（首次 60 天）。原始 **3474** → 幸存 **4** → 报告级 **1**。核验全量 4/4，耗时 345s。

### 33. 🔴 幸存 4 不是词表饱和，是 `sort=stars` 在子窗内撞 `MAXPAGE=3` 的顶 —— 静默丢失

`scan.py` 把窗口切成 3 个子窗，每子窗最多 `MAXPAGE=3` 页 × 100 = **300 个**，且 `sort=stars`。`world model` 单子窗实测 total_count：`2026-10-06..10-26` **509** / `2026-09-16..10-06` **497** / `2026-08-27..09-16` **416**。**三个子窗全部超过 300。**

复现取第三子窗前 3 页（star 排序 300 个）核实：**`SunCCNY/Embodied-AI`（30d=54、★0、Python、desc 明写 "world modeling in Applied and Embodied AI"）与 `colorHur/world-model-lab`（30d≥100 / 7d=99）都不在这 300 个里，也都不在 `seen` 里。** 它们既没被任何过滤器判掉，也没被 seen 吸收 —— 是搜索取样的静默丢失。

**这是第九轮 `PER_TERM_CAP=25` 造成 3.85× 低估的同型缺陷第二次出现，载体换了：cap 从「每词 25 个」变成「每子窗 300 个」，代价一样。**

### 34. 🔴 窗口越长撞顶越狠 —— 在当前代码里「60 天窗更全」是反的

| 窗口 | `world model` 单子窗 total | 是否撞 300 | 幸存 |
|---|---|---|---|
| 30 天（第十二轮） | ~250 | 否 | 65 |
| 60 天（本轮） | 416–509 | **是** | **4** |

**幸存 65 → 4 不是窗口变长该有的结果，是覆盖率从 ~95% 掉到 66.5% 的结果。** 逐词算：`world model` = 900/1354 = **66.5%（唯一撞顶）**，其余 17 词 83–109%（取尽）。

**判据：`MAXPAGE` 撞顶和 `PER_TERM_CAP` 是同一类错，必须同样对待。** 修法二选一：① `world model` 这类大词按 `sort=updated` 分页取尽（第十三轮已证 `sort=updated` 的 100 个里 76 个不在 seen）；② 子窗按 total_count 动态加页（`ceil(total/100)`，上限设 20 页）。**在修之前，60 天窗不可再用 —— 它比 30 天窗覆盖率更低。**

### 35. 🔴 覆盖率口径要改：撞顶的 66.5% 和「<50% 不可引用」同等不可信

SKILL.md 铁律写「覆盖率必须报，<50% 的绝对数不可引用」。本轮 `world model` 覆盖率 **66.5%**，而报告级 1 个里 0 个来自这一支 —— 但它占了原始量的 26%（900/3474）。**覆盖率不能只报百分比，必须同时报「是否撞顶」**：`raw == 900` 就是撞顶的确定性标志（3 子窗 × 3 页 × 100）。撞顶的覆盖率是**采样后验**，不是真实覆盖率。

### 36. 🔴 「窗口外新增」区间 31 个活仓，26 个（84%）死在 carrier

取 `2026-08-27..2026-09-26`（60 天窗独有、30 天窗看不见）的 `world model` 仓，逐仓核 commits，**31 个 30d≥5**。按 scan 真实顺序复算它们死在哪：

| 死因 | 数量 |
|---|---|
| carrier | **21** |
| short_desc + carrier | 4 |
| excl + carrier | 1 |
| 幸存 | 5（4 个已在 seen，真新增只有 `SunCCNY/Embodied-AI`，且它被 MAXPAGE 切掉） |

按 7d 排前列的全是 ★0–4 真代码仓：`Illuminfti/kizuki`（100/100 ★4，CLI+MCP 本地生活库）· `ilakkmanoharan/rsna-knee-mri-classifier`（100/99）· `colorHur/world-model-lab`（100/99）· `AsProgDojo/LeWorldModel-Reimplementation`（61/61）· `canvascloudai/cwm-bench`（88/30）· `TencentARC/WorldCrafter`（55/15，★538，arXiv 2026 官方实现）。

**carrier 要求 desc 里出现机器人词，而这些仓写的是「world-model rollout / ARC training gym / 分子结构预测」—— 机制正确、措辞不带 carrier。** 第十三轮判据 21（carrier 改为「desc 或 topics 任一命中」）若落地，本轮至少救回 26 个。**这是「已写出的判据不进代码 = 每轮持续损失」的第二次可量化证据（第一次是 pages 根规则，值 7.1%）。**

### 37. 🟡 probe 种子池修法生效，但 token 泛化缺陷未修；`total` 小也不等于专名

种子 36（报告级 1 / 幸存 3 / **丢弃堆 32**）—— 幸存 0 时 probe 照样能跑，第十三轮的修法确实进了代码。20 个反查 token 里**只有 `eumenes` 是真簇**：

| token | total | 实况 |
|---|---|---|
| `eumenes` | 6 | ✅ 真簇，但**同一 owner 5 仓**（见下） |
| `Mirage` | 571 | ❌ 通用词/产品名 |
| `eidolon` | 98 | ❌ 多义 |
| `greentrace` | 12 | ❌ 碳核算课程作业扎堆（6 个 owner 各做一个） |
| `lpds` | 37 | ❌ 与 LPD 工单号、印尼语缩写撞名 |
| `physguard` | 3 | ❌ **3 个互不相干的东西** |

**`physguard` 是最有说服力的反例：`total=3` 看着像小专名，实际是三个不同主题** —— `itz-smarann/physguard-by-quadcore` 是 EV 充电桩物理防火墙（无 language）、`Arkz-Deepak/physguard` 无 desc、`Data-Driven-Computational-Geotechnics/PhysGuard` 才是 NeurIPS 2026 的 PDE 代理论文。**判据：`total` 小只是必要条件，簇内同主题才是充分条件 —— 需要看 desc 相似度，不是 owner 数。**

### 38. 🟡 `eumenes` 是「一人五仓」，不是生态热点 —— probe 簇必须先看 owner 集中度

`ugnoguchigxp` 一个 owner 在 19 天内建了 `eumenes`（★1，172MB TypeScript，根目录有 `AGENTS.md` + `.claude`）、`eumenes_world_model`、`eumenes_memory`、`eumenes_pursuit`（65/65）、`eumenes_agency`（51/51）；另有 `WorldOfEpoch/epoch-connectors`（desc 自称 "Muse Eumenes"）。

**这是第六轮判据 11「单人 + agent」指纹的极端形态：一个人用 agent 铺开 5 个仓。** 按 commits 看很热（65/65、51/51），按生态看是 1 —— **probe 报簇时必须同时给 `owner 数` 和 `repo 数`，单 owner 多仓不构成趋势。** 现有 `owners` 字段能算出来（`eumenes` 那轮 owners=2），但报告层没把它当判据用。

### 39. 🟢 脚本自清 + probe 种子池两项修复的独立验证通过

- **自清**：开跑删掉前十三轮积压 **150 个**一次性脚本，`output/ghradar/` 现在只剩 5 个固定产物。审计行 `🧹 清理 …` 正常打印。**这一条从「模型记得删」变成「代码强制」，第十三轮的建议落地生效。**
- **probe 种子池三级补足**：`probe_stat` 显示 报告级 1 / 幸存 3 / **丢弃堆 32** —— 在幸存仅 4 的情况下 probe 仍然跑满了 36 个种子。**第十三轮判据④（幸存 0 时 probe 静默空转）已修。**

### 40. ⚠️ `409` 触发全局认证降级 —— 第五轮复现，代码仍未修

stderr 打出 `! gh api 放弃: gh: Git Repository is empty. (HTTP 409)`，随后整轮审计写「gh 认证曾掉线 —— 核验完整性存疑」。**但本轮核验只 4 个仓，且耗时 1s，实际影响可忽略；问题是这个告警每轮都出现，会让「完整性存疑」变成背景噪音。** MEMORY 里「单个 409 不能触发降级」这条从第四轮记到第十四轮，`gh_get` 的降级判断仍未加 409 分支。

### 41. 🟡 `maximal extractable value` 第四次读作稀词 —— 稳定在「真稀不废」

跨窗：7d=**0** / 30d=**0** / 60d=**2** / 全期 **48**。与第十三轮、第十轮同。**别删。**


## 第十二轮（2026-10-26，30 天窗，probe，首次非 dry-run）—— pages 根规则终进代码；probe 的 token 泛化是设计缺陷

本轮 `var=days:30 probe`，与第十一轮完全同窗口同参数，唯一差别是非 dry-run。原始 2,236 → 幸存 **65** → 报告级 **32**，核验全量 65/65，耗时 284s。

### 28. 🟢 重叠 65 / 新增 0 / 掉出 5 —— 差集被 pages 根规则一条吃干净

与第十一轮快照求差：**新增 0**（同窗口 + seen 已含第十一轮 dry-run 的 70，这是预期结果，不是「没信号」）。掉出的 5 个：

`BasisResearch/empiric` · `KAI030113/safedojo` · `fffstrong/Grounded-Dreamer` · `qingh097/lacwm-project` · `syaok1/wm-outcome-pilot`

**五个全是第十轮人工发现、第十一轮第二次复现的纯静态站**（`index.html` + `.nojekyll` + 无代码骨架）。**判据从「人工记录」变成「代码执行」的这一刻，正好可以量它值多少：5/70 = 7.1% 的报告级被一个可知的规则污染了三轮。** 这是本项目里「已写出的判据不进代码 = 每轮持续损失」的第一次可量化证据。

### 29. 🔴 probe 的 token 选取只过 STOPWORDS，不要求「是专名」—— 7 个 token 里 5 个是纯噪声

probe 从报告级 top-10 的仓库名切 token，唯一过滤是 `len>=4` + `STOPWORDS` + 非数字。本轮回查 7 个：

| token | total | owners | 未在幸存者 | 真簇？ |
|---|---|---|---|---|
| `supermimic` | 55 | 55 | **53** | ✅ 真簇 |
| `jepa` | 372 | 94 | 100 | ✅ 真簇 |
| `capstone` | 11,036 | 97 | 100 | ❌ 课程作业词 |
| `motion` | 11,009 | 93 | 100 | ❌ 通用词 |
| `circuit` | 4,983 | 69 | 100 | ❌ 通用词（含红石/电路板） |
| `recall` | 3,291 | 94 | 100 | ❌ 通用词 |
| `pera` | 679 | 95 | 99 | ❌ 人名/钱包名 |

**判据：探「词表外的新专名」时，`owners>=3` 完全不构成证据 —— 一个通用词天然有几千个 owner。** 有效的过滤轴是**词表的反面**：token 必须无法用日常词义解释。可自动化的近似：`total` 要小（专名在 60 天窗口内通常 <300），或 token 不含通用学科/课程词。**本轮 5 个噪声 token 共浪费 5 次 search + 20 次 commits 调用，占 probe 预算 70%。**

### 30. 🔴 409 空仓仍会触发全局认证降级 —— 第四轮复现，代码未修

脚本 stderr 打出 `! gh api 放弃: gh: Git Repository is empty. (HTTP 409)`，随后整轮降级到未认证 urllib，审计写「gh 认证已丢失，完整性存疑」。

用 `gh api` 对 32 个报告级逐仓重放：**30/32 的 30d 与 7d 逐字相同**，2 个 7d 差 1–7 笔（`Hchnr/s2a` 8→9、`Kushaan-N/SyncSim` 18→25）—— 是重放时间晚于首跑的时间差，不是降级造成的错误。**结论：本轮数据可用，但「完整性存疑」这个告警是假警报，根因仍是 MEMORY 里那条「单个 409 不能触发降级」没落地。**

### 31. ⚠️ 报告级的两处根目录形态漏洞（第三条判据）

| 仓库 | size | language | 根目录 | 应判 |
|---|---|---|---|---|
| `kevinc-lab/Structured-Latent-Dynamics` | 32,659 KB | HTML | `.gitignore` / `assets` / `index.html` | 项目页 |
| `huangkiki/huangkiki` | 1,427 KB | None | `README.md` / `assets` | 个人主页 |

两者都不带页后缀、也不是同名仓（短名 ≠ owner），所以现有两条规则全部漏网。**待加：`index.html` 存在且根目录无代码骨架 → 页（不要求 `.nojekyll`）。** 注意 `kevinc-lab` 的 desc 明写「Project page for …」，description 也可作为弱判据。

### 32. 🟡 `REPORT_COMMITS=5` 在同一支上已区分不出「在写代码」与「做作业」

`world model` 一支占报告级 25/32 = 78%。其中持续以 5–100 提交进报告级的是学习/作业仓：`PreshenNaidoo/applied-pytorch-bootcamp`（≥100/0）、`Katherine624/Paper_Reproduction`（18/0）、`ideal-sisyphus/embodied-ai-learning`（8/1）、`silvermew/hand-to-robot-cube`（5/0）。**爆完即停 19/32 = 59.4%，四轮稳定在 55–60%（55.2 / 57.1 / 59.7 / 59.4）。** 这个常数说明「30d 有量」本身不是信号；门槛该加的第二维是「7d 仍在动」，而不是提高 30d 阈值。

## 第十一轮（2026-10-26，30 天窗，dry-run）—— 首个 30 天基线；窗口本身就是「新增」的制造机

本轮 `var=dry-run days:30`，窗口 `2026-09-26..2026-10-26`。原始 2,236 → 幸存 **70** → 报告级 **35**，核验全量 70/70。

### 23. 🔴 与上轮求差得到的「新增 44」全是窗口算术，0 个真漏检

与第十轮快照 `out10.json`（7 天创建窗，26 仓）求差：重叠 26、新增 44。按 `created` 拆解：

| 创建时间 | 数量 | 能否被上一轮看到 |
|---|---|---|
| `2026-10-01..10-18` | 39 | **不能** —— 第十轮窗口从 10-19 起 |
| `2026-09-01..09-30` | 5 | 不能 |
| `>= 2026-10-19` | **0** | —— |

**44 个里没有一个是在上一轮窗口内被漏掉的。** 反向也成立：第十轮报的「真新增 26」是 7 天创建窗的产物，同样不可当增量。**判据：跨窗口比较前，必须先把「新增」按 `created` 分到「窗口内 / 窗口外」，否则两轮互为镜像，各报一次虚增。**

### 24. 🟢 30 天创建窗救回 5 个 7 天窗结构上看不到的活仓 —— 这不是「更全」，是「更慢」

7 天创建窗只能看见「这一周诞生的仓」，一个 10-12 建的仓若一直写到现在，它在 7 天窗里永远不出现。30 天窗救回 5 个 7d≥5：

| 仓库 | 30d | 7d | 形态 |
|---|---|---|---|
| `Hostileoracle0606/motion-lab` | 47 | **43** | ★0 Python，`assets/docs/experiments` + `pyproject.toml` |
| `Kushaan-N/SyncSim` | 81 | 18 | RoboTwin 2.0 双臂世界模型训练数据，有 `CLAUDE.md` |
| `sirosiro/SpaceGuidance-FBB` | 41 | 9 | 6-DoF 航天器 GNC sim-to-real，有 `rtl/` `ros2/` |
| `Hchnr/s2a` | 11 | 9 | 世界模型预测态 → 控制指令，有 `AGENTS.md` |
| `Wade-Owo/Rob_Capstone` | 9 | 5 | 根目录只有 `docs/`，无代码 |

**判据：窗口长度是「提前量」与「覆盖率」的取舍轴，不是质量轴。** 7 天窗追「刚出现」，30 天窗追「还在写」，两者测的不是同一件事 —— 用同一个词表跑，结论自然不同。

### 25. 🔴 star 在整轮上彻底失效：报告级 35 个里 34 个 ★0，幸存集最高 ★7

70 个幸存里 ★≥5 只有 1 个（`mayuelala/EgoACT` ★7，NeurIPS 2026 官方实现），**全轮最高 star = 7**。而报告级 35 里 28 个来自 `world model` 一支、全部 ★0。**第九轮 `PER_TERM_CAP` 按 star 抽样的 3.85× 低估，在 30 天窗上是更极端版本：不是抽样切掉 74%，而是整个排序轴与信号轴正交。** 只要 `world model` 这类机制词还在，star 就永远不该出现在排序或采样里。

### 26. 🔴 爆完即停 57.1%：30d 提交在 30 天窗里几乎不携带「现在还在写」

报告级 35 中 **20 个 30d≥5 但 7d=0**（57.1%），与前几轮 55.2%（第七轮）、59.7%（第六轮）同水位。**这个比例跨窗口、跨轮次稳定，说明它是结构性现象（论文/项目页写完即停、作业仓集中提交），不是某一轮的偶然。** 报告级必须双列 30d/7d，7d=0 的照报但不能说「在写」。

### 27. ⚠️ pages 规则漏 3 个纯静态站进报告级 —— 第十轮的自动化判据第二次独立复现

| 仓库 | 30d | 7d | 根目录 | 体积 |
|---|---|---|---|---|
| `syaok1/wm-outcome-pilot` | 5 | 5 | `index.html` + `.nojekyll` + README | 123KB |
| `KAI030113/safedojo` | 14 | 4 | 同上 + `script.js`/`style.css` | 39MB |
| `BasisResearch/empiric` | 25 | 0 | 同上 + `assets/` | 115MB |

**三仓根目录都没有 `src/`/`tests/`/`pyproject.toml`/`package.json`。** 而真正的代码仓（`shangchaohu718/supermimic-pera`：`src+tests+configs+pyproject.toml`；`eshaan2418/Recall`：`android+Dockerfile+Makefile`）一眼可分。**判据「`index.html` + `.nojekyll` 且无代码骨架 → 页」两次独立命中，第三次该进代码了。** 注意 `KAI030113/safedojo` 39MB、`BasisResearch/empiric` 115MB —— **再次验证体量绝不能当页形态的豁免条件。**

### 28. 🟡 SuperMimic：换成 30 天窗后全盲依旧 —— 证明这是词表结构缺陷，不是 7 天窗的副产品

30 天窗内直接搜 `supermimic in:name,description created:>2026-09-26` = **55 仓**，逐仓核验 **30d≥5 25 个 / 7d≥5 25 个 / 7d=0 零个**；18 词只捞到 **2 个**（都是 desc 里恰好写了 "world model" 的）。冠亚军 `sxh-kk/SuperMimic_Recurrence` **85/85**、`QinnyuLan/SuperMimicCarnival` 33/33（**索引仓，须单列**）、`Motphys/Uni-SuperMimic` ★138 22/22。

**第十轮把这个记为「7 天窗下的发现」，本轮证明它与窗口无关。** 词表按机制词组织，抓不到「一个具体工作/方法的名称」—— 而新专名恰恰是「有人在写代码」最强的信号。**唯一仍在生效的兜底是人工反查：从候选仓里挑 star/commit 最高的，搜它的派生簇。**

### 29. 🟡 agent 指纹在 30 天窗开始显形（报告级 3/35），但样本太小

`AGENTS.md`/`CLAUDE.md`/`.clinerules`：幸存 6 个、报告级 3 个（`Hchnr/s2a`、`Kushaan-N/SyncSim`、`YG3-ai/yg3-agent-garden`）。第十轮（7 天窗）报告级 0 个。**方向与第六轮判据 11 一致（单人 + agent），但 3 个不足以推「比例上升」—— 记形态，不记趋势。**

### 30. ⚠️ carrier 丢 479 个（占原始 21.4%）—— 只记数量，不重放净增

本轮 carrier 是最大单条丢弃规则。**不重复第十轮的错误**：只看 carrier 一条会得出「误杀」虚高上界，必须把 EXCL / short_desc / pages / 离题一起重放才有意义。本轮不做净增重放（dry-run 不引入新判据），只记：**discard 量大 ≠ 误杀大。**

## 第十轮（2026-10-26，7 天窗，dry-run）—— 窄窗把稀有词读成「真零」，且词表对一个 55 仓热点全盲

### 18. 🔴 7 天窗会让稀有词系统性读成「真零」—— 判词死活必须跨窗量三个 total_count

本轮首次用 7 天窗（`var=dry-run days:7`）。扫描器报「真零命中」3 个：`verifiable inference` / `proof of useful work` / `maximal extractable value`。逐词跨窗复核（`output/ghradar/terms10.json`）：

| 词 | 7d | 30d | 60d | 判定 |
|---|---|---|---|---|
| `verifiable inference` | 0 | 6 | 7 | **窗口太短**，词没废 |
| `proof of useful work` | 0 | 6 | 13 | **窗口太短** |
| `maximal extractable value` | 0 | 0 | 2 | 真稀（60d 仅 2） |
| `robotics data engine` | 1 | 1 | 1 | 真稀 |
| `restaking` | 1 | 3 | 6 | 稀但在 |
| `intent-based` | 14 | 58 | 116 | 正常 |
| `data availability` | 18 | 65 | 129 | 正常 |
| `vision language action` | 14 | 98 | 200 | 正常 |
| `world action model` | 9 | 55 | 95 | 正常 |

**判据：窄窗只用来追「这一周新增了什么」，不能用来判词表死活。** 上一轮（第九轮）的教训是「有 seen 基线后 0 新增 ≠ 废词」，本轮的教训是**更前置的一条：窗口长度本身就会制造假零**。两者叠加时，一个词在 7 天窗 + 有 seen 基线的情况下读 0 是最弱的信号，必须回退到 30/60 天 total_count 才能分类。

### 19. 🔴 词表对一个真实热点近乎全盲：`SuperMimic` 55 仓，18 词只捞到 2 个

7 天窗内扫 18 词，幸存 26、报告级 5，**7d 提交最高值只有 19**。但直接搜 `"SuperMimic" in:name,description created:2026-10-19..2026-10-26` 得到 **55 个仓**（`total_count` 报 55，实际翻页取到 56 个 item —— 搜索计数是近似值；60 天窗同样 55，整簇都是 10 月新建），逐仓核验 **25 个 30d≥5 提交、25 个 7d≥5 提交**：

| 仓库 | ★ | 30d | 7d | 说明 |
|---|---|---|---|---|
| `sxh-kk/SuperMimic_Recurrence` | 0 | **85** | **85** | 单卡 4090 复现，Ollie 起跳先验 |
| `QinnyuLan/SuperMimicCarnival` | 0 | 33 | 33 | 复现索引仓（≈脚手架，需单独判） |
| `CesarLiu/smimic` | 0 | 31 | 31 | reproducing supermimic |
| `LaoYang1994/SuperMimic-Rep` | 0 | 27 | 27 | |
| `Motphys/Uni-SuperMimic` | 137 | 22 | 22 | UniLab 上的独立复现 |
| `zita-ch/supermimic_vibed` | **553** | 4 | 4 | 自称 "vibe coded within 1h" |

**为什么全盲：热点仓一律把术语写在仓库名/描述里（`SuperMimic`），而词表的 `world model` / `embodied data` / `sim2real` 都不在它们的 desc 里。** 18 词捞到的 2 个（`shangchaohu718/supermimic-pera`、`NJU-R-L-Group-Embodied-Lab/SuperMimic-Repro-Sim2Real`）恰好是描述里写了 "world model" 的那两个。

**这是第八轮 `jepa` 判据的重演，但性质不同：`jepa` 是「通行缩写」，`SuperMimic` 是「10 月才诞生的新专名」。** 判据要扩写：**不只是缩写需要保留，新生的专名（一个具体工作/方法的名称）同样抓不到，而新专名恰恰是「有人在写代码」最强的信号 —— 一个工作刚出论文就有 55 个复现仓。词表按机制词组织，结构上无法覆盖这一类。**

**可操作修法（未实施）：** 词表之外加一路「新专名探测」—— 从上一轮 `github-candidates.md` 里取近期 star 最高的新奇仓库，反查其派生簇（`"<name>" in:name,description`）。本轮 `SuperMimic` 就是从 `CuboiLeo/SuperMimic-Reproduced` 反查出来的。

**注意 `SuperMimicCarnival` / `huangkiki/awesome-supermimic` 是索引/列表仓**，与本 skill 的入场判据同类，不该计入「写代码」。**复现簇里「索引仓」和「复现仓」必须分开数。**

### 20. ⚠️ 评估单条过滤器前必须把其余过滤器一起重放

carrier 本轮丢 123 个。只看 carrier 一条规则，120 个 `world model` 被丢仓里 **43 个是 30d≥5 提交**，看起来是重大误杀。**但按 scan 真实顺序重放过 EXCL / short_desc / pages / 离题判定后，净增只有 1 个报告级**（`DU525/paired-counterfactual-eval` 5/5）：EXCL 挡 11、short_desc 挡 27、后缀挡 7、仍判离题 73。

**判据：评估某条过滤器时不能只排除那一条重跑。** 否则会把「本来就该被别的规则挡掉」的仓记到它头上，得出 43 倍的虚高误杀。第九轮 `PER_TERM_CAP` 的 3.85× 是真误杀（因为它是**排序**，切掉的仓没有别的规则会挡），本轮的 43 是假误杀（因为它们是**被下游规则正确拦截**）。**两者形态相似、结论相反，区别在于被丢样本在完整管线里的存活率。**

### 21. ⚠️ carrier 只看 description，不看 topics —— 真缺陷，但单改会放行列表仓

`UCSC-VLAA/ALPS`（★24）被判离题，因为 desc 只写 "Visual State Encoders for World Models"；但它的 topics 是 `embodied-ai` / `robot-learning` / `libero` / `world-models` —— 教科书级的具身世界模型工作。同类「desc 离题、topics 属机器人」共 **13 个**（多数是 awesome 列表）。

**修法：carrier 判据改为「desc 或 topics 任一命中」。但必须同时确认 EXCL 仍拦得住列表仓 —— 单改 carrier 只会多放进 12 个 awesome/索引仓。**（本轮未改代码，dry-run 保持与上轮可比。）

### 22. 🟢 站点仓「后缀单条件即丢」的反向验证通过

第九轮把 pages 规则改成「后缀命中即丢，不看体量」。本轮丢 17 个，含 **357MB** 的 `mundo-world-model/mundo-world-model.github.io`、102MB 的 `Ephemeral6/awm-site`、34MB 的 `bars-2026-psf.github.io`。**如果「体量小」条件还留着，这三个会全部进报告级。** 第九轮判据 16 得到独立复现。

**但留了一个洞：`syaok1/wm-outcome-pilot`（HTML + `index.html` + `.nojekyll`，纯静态研究站）本轮进了报告级。** 它不匹配后缀（名字不带页后缀）、也不是同名仓。**判据 10 的「根目录形态」检查始终没有进 scan 代码，只靠人工。** 可自动化的判据：`index.html` + `.nojekyll` 且无 `src/`/`tests/`/`pyproject.toml`/`package.json` → 页。

## 第九轮（2026-10-25 07:00Z）—— 抽样低估 3.85×，且切掉的正好是 ★0 域


`scan.py` 的 `PER_TERM_CAP = 25` 按 star 排序取样，本轮只核了 **76/234 (32.5%)**。补全到 **230/234 (98.3%)** 后：

| 指标 | 抽样（76 仓） | 全量（230 仓） | 倍数 |
|---|---|---|---|
| 报告级 | 20 | **77** | **3.85×** |
| 其中 7d 活跃 | 11 | **31** | 2.8× |
| 报告级里来自「被抽样丢掉」的 | — | **57/77 = 74%** | — |
| 7d 活跃里来自「被抽样丢掉」的 | — | **25/31 = 81%** | — |

**被丢掉的 159 个里 `stars >= 5` 有 0 个。** 即 star 排序把整个 ★0 长尾一刀切掉，而报告级和活跃度的四分之三都藏在里面。这是第七轮判据 8（「按 star 分配核验预算会饿死 star 天然低的整个域」）的**第三次复现，第一次量化**。

**判据：核验预算永不按 star 分配。** core quota 5,000/h 与 search 是独立池，200 仓全量只需 ~90 秒。**`PER_TERM_CAP` 存在的唯一理由是省时间，而它一次的代价是把 74% 的报告级藏起来 —— 直接删掉这个 cap，改用全量 + `CHK_CAP` 兜底。**

## 第九轮 —— `seen` 基线的有效性 = 「上一次**非 dry-run**」的幸存集

本轮与 `out8.json` 快照求差：重叠 **169/234 = 72.2%**，真正新增 **65**。而 `seen` 文件显示「新增 238 条」，看起来全是新的 —— **第八轮跑的是 dry-run（`DRY=1` 时 `scan.py` 不写 seen），178 个幸存者一个都没落盘。**

**判据：报「新增 N」前必须与上一轮**快照**求差，不能只看 `seen` 增量。** `seen` 只反映「历史上非 dry-run 跑过什么」，dry-run 轮次的发现会全部重复回捞。**这也是「同一天跑 9 轮」这类密集重跑的主要噪音源 —— 前一轮若是 dry-run，下一轮的有效新增要除以 ~3.6。**

## 第九轮 —— `jepa`：★0 但 commit 最狠，star 与 commits 反相关

真正新增的 65 个**全部**是 `jepa` 词、**全部 ★0**、0 个 ★≥3，但 **26 个报告级、11 个 7d 活跃**，且全轮冠亚军都在这一支：

- `sahiltolani30/learn-a-world` **30d≥100 / 7d≥100**（自博弈学潜空间世界模型）
- `500mhzClub/Go2-JEPA-Navigation` **30d≥100 / 7d=52**（Go2 上 JEPA 表征是否真能导航）

**第八轮的「jepa 换全称损失 94.6%，缩写才是生态写法」成立；但由此推出「jepa 只剩噪音」不成立。** 恰恰相反：它是本轮 commit 密度最高的一支。**star 在这支上完全失效 —— 要跟 JEPA 线只能按 commits 排，按 star 会全部漏掉。** 补充第八轮的结论：`jepa` 该留，但应与 `vision language action` 分开排序/展示，因为它靠 star 永远浮不上来。

## 第九轮 —— `pages` 规则「体量小」条件在巨型静态站上反向失效

第八轮判据 16 定为「名字像页 **+** 体量小」，本轮 19 个页形态幸存、**9 个进报告级**，最大 **304,228KB**：

`le-wam/le-wam.github.io` **297MB** · `liujiting123/morphact-website` 99MB · `DILL-VLA/dill-vla.github.io` 74MB · `PhyLatent/phylatent.github.io` 27MB · `4AxiomRobotics/Axiom0-page` 19MB · `rkdrn79/AnisoWM-page` 11MB。

**「体量小」在静态站上是反向的 —— 论文项目页往往带大图和视频，越大越是页。** 正确判据：**名字/后缀像页 → 单条件成立即丢**（`PAGE_SUFFIX` 已覆盖 `.github.io`/`-page`/`-site`/`-website`），或改用「根目录无 `src/`/`contracts/`/`crates/` 且 `language ∈ {HTML,CSS,JavaScript,TypeScript}`」。**别再用 size 做页形态的正向判据。**

## 第八轮（2026-10-25 06:45Z）—— 词表改全称，vla 成功 / jepa 惨败

第七轮把「缩写必须换全称」列为下一次必改项。本轮执行，结果**不对称**：

| 词 | 口径 | 60d total | 幸存 | 污染 | 报告级 |
|---|---|---|---|---|---|
| `vla` | 缩写 | 3,696 | — | **22.0%** | — |
| `vision language action` | 全称 | 205 | **138** | **1.4%** | **47** |
| `jepa` | 缩写 | 654 | — | 14.5% | — |
| `joint embedding predictive` | 全称 | 35 | **1** | 0% | 1 |

**🟢 `vla` → 全称是净胜，而且两个口径几乎不重叠（138/205 是 `vla` 从没抓到过的）。**
原因：仓库名普遍是 `smolvla` / `InfraVLA` / `TernaVLA` / `Q-VLA-Forge` 这类**合成词**，GitHub 搜索按词切分，独立的 `vla` token 打不中它们；而描述里通常写全称。**换全称 = 同时解决污染和漏检，是罕见的双赢。**

**🔴 `jepa` → 全称是灾难，损失 94.6%（654 → 35）。** JEPA 是 LeCun 家族的**固定缩写**，仓库名一律 `jepa-*`，几乎没人把全称写进 name/description。**规则要分类：术语本身就是通行缩写的（JEPA、VLA 作为模型类别名）必须保留缩写 + NEG 兜底；只有「缩写是习惯简写、全称才是描述主流」的才该换。** 差的不是污染，是**术语在生态里实际怎么被书写**。

**判据：换词前先量两个口径的 total_count 与重叠度。** 只看污染率会误判 —— `vla` 污染 22% 但基数 3,696；`jepa` 换全称污染降到 0，代价是赛道没了。

## 第八轮 —— 共享脚手架簇：黑名单结构上抓不到的一种农场

`seen` 饱和后本轮幸存 178 里，**同一个仓库名 `jepa-world-model-from-scratch` 出现 8 个不同 owner**（`AdrienBarrau` / `yassinzayed` / `amitabhswain` / `Mohan-afk` / `tanghaibao` / `vtnguyen04` / `jsaumil` / `avikds`），**description 逐字相同、根目录相同（`README.md,docs,model.py,scaffold.py`）、commit message 逐字相同（`Step 38: jepa_world_model_experiment`）**。这是教程/课程的共享脚手架，不是 8 个研究组。

**`github-farms.txt` 的黑名单按 owner 匹配，对这种「一 owner 一仓、同名不同人」的结构完全失效**（每个 owner 都只有 1 个仓，`owner≥3` 也命中不了）。**毕业作业簇污染了本轮报告级顶部 —— 7d 排名第一的 `AdrienBarrau`（30d=46 / 7d=30）就是它。**

**可审计的判据（新增，需进 scan）：** 同 repo 名跨 owner ≥3 **且** description 前 80 字符相同 → 判脚手架。三个条件都能一次搜索拿到，不需要额外 API。

## 第八轮 —— EXCL 只查 description，不查仓库名

`scan.py` 的 `if any(x in desc.lower() for x in EXCL)` 只看 description。**名字里带 `awesome` / `website` / `page` 但 desc 不带的直接漏网**，本轮 4 个（`ishandutta2007/Awesome-Vision-Language-Action-Models` 30d=10 甚至进了报告级、`WenhowYu/awesome-embodied-ai-daily`、`kaicheng001/Awesome-Action-Tokenizer`、`irom-princeton/awesome-robotics-video-world-model-papers`）。**判据：EXCL 必须同时查 `repo.split("/")[-1]` 和 description。** 另有 `*-website` / `*-page` / `*-showcase` 三种后缀同理，本轮 7 个页面形态进了报告级。

## 已修复的实现缺陷

1. **农场黑名单从未生效（第四轮）** — `github-farms.txt` 是行内注释格式，`scan.py` 只跳过 `#` 开头的行、不剥行内注释 → 解析出 3 个带注释尾巴的垃圾 key，匹配 0 个 owner，日志却显示 `farm=0`（看起来像「没有农场」）。改法 `l.split("#")[0].strip()`。**第五、六轮回归：泄露 0。**
2. **`owner≥3=farm` 误杀活仓（第四轮）** — 判掉 `rzc156/dreamforge` ★130/21、`Roboparty/P-BFM` ★95、`NEBULIS-Lab/D-JEPA` ★32/68、`liaohello/GigaWorld-Policy-Sim2Real` 18 提交。黑名单文件明写「3 仓不够，要三者同时成立（结构同质+跨赛道+提交极少）」，代码只实现第一条。**改为候选 ∓ 判决后，第六轮这四个全部正确保留。**
3. **`pages` 规则误杀真代码仓（第五轮）** — `short.lower() == owner.lower()` 把 `UniWAM/UniWAM` ★135/20（有 `train/ inference/ models/`）、`dextacwam/DexTacWAM` ★24/26 当列表页丢掉。改法：加 `not language` 条件。**第六轮回归：两仓幸存，pages 丢弃 79 → 15（全是 0–47KB 无语言同名仓）。**
4. **`terms` 多词命中只记首个（第五轮）** — `SmolWAM`/`AffordanceWAM`/`Skel-WAM`/`TrajWAM`/`so101-vla-wam`/`MT-WAM` 6 个 WAM 仓被归到 `robot manipulation`。**第六轮回归：多词命中 67 仓，`world action model` 扫描口径 72 → 95。**

## 未修复（第六轮新发现，第七轮已修）

5. **✅ 已修：单个 409 空仓打掉整个认证态。** `gh_get` 的降级条件是 `r.returncode != 0`，而 `repos/{r}/commits` 对空仓返回 **409「Git Repository is empty」** 也满足它 → `GH = False`，后续全部走未认证 urllib（60/h）。**铁律写着「429 与 409 必须分开」，代码只在返回值里分了，降级判断里没分。** 第七轮改法：`break` 前先判 error 文本含 `409`/`empty`，是则直接返回不降级。**回归通过：本轮 27 个 409 空仓全部正确分类为 `empty`，`GH` 全程未降级，核验 0 失败。**

## 第七轮新发现（2026-10-25 05:55Z）

### 13. 🔴 报告级 89 是 4.5× 低估 —— 全量核验后是 402

连续六轮都写「报告级 89（250 仓抽样下的下限）」。**第七轮用 core quota（5,000/h，与 search 独立池）全量核验 1,251 仓，119 秒完成**：

| 指标 | 抽样（250 仓） | 全量（1,231 仓） |
|---|---|---|
| ≥5 提交/30d | 89 | **402 (32.7%)** |
| ≥1 提交/7d | 未测 | **318 (25.8%)** |
| 30d 零提交 | 45 | **420 (34.1%)** |
| 爆完即停 | 20/51 | **222/402 (55.2%)** |

**抽样偏差量化：第六轮已验的 281 个里 38.4% ≥5 提交；未验的 950 个里 30.9%。** 偏差真实但不巨大 —— 上轮担心的「新仓天然更活跃导致外推失真」被证伪。**教训：当 core quota 有 5,000/h 而幸存集只有 ~1,600 时，「抽样」没有任何理由，直接全量。**

### 14. 🔴 「真零命中」把「全已见」误判成废词 —— 会直接误导删词

`per_term[term]` 只数**新幸存者**。有 seen 基线后，命中的仓若全部已见 → `per_term=0` → 审计打「⚠️ 真零命中」。**第七轮报了 12 个「真零」词，逐词单查 60 天 total_count 后全部非空**：`data availability` **126**、`intent-based` **116**、`egocentric` **141**、`sim-to-real` **166**、`world action model` **99**、`robot dataset` 41、`embodied data` 18、`proof of useful work` 13、`verifiable inference` 7、`restaking` 6、`maximal extractable value` 2、`robotics data engine` 1。

**分类必须四类：A 查询失败 / B 真零命中（total=0）/ C 全已见（total>0 但新=0）/ 有新增。** 「本轮无新增」= **窗口已采尽**，不代表词废。**这推翻前六轮反复出现的「这 4 个加密词该删或换 topic 路由」—— 它们是饱和，不是查不到。**

### 15. 🔴 缩写词子串污染 —— 铁律写着「缩写必然脏」，但词表里就有 `vla` / `jepa`

加深到第 2 页后长尾污染全浮出（第七轮新增集）：

- **`vla` 撞 VLAN（网络工程）与 Vlad（斯拉夫名）：污染 20/91 = 22.0%。** 典型：`valdissor1990-ui/vladossVPN`（★0 但 **30d=100 / 7d=100**，纯 Android VPN 客户端 —— 单仓就能霸榜）、`vedangkolte238-pixel/VLAN-InterVLAN-Routing`、`ondra-jakub/VlakoveCedule`（捷克语列车时刻表）。存量集 21/145 = 14.5%。
- **`jepa` 撞印尼语 `jepang`（日本）与城市 `Jepara`：污染 16/110 = 14.5%。** 典型：`Agung-laksono/centra-cargo-jepara`（30d=28/7d=28，家具货运站）、`kharinsaflaura/kuis-kotoba-jepang-{1,2,3,4}`（日语测验，**同一 owner 7 仓**）。存量集 13/120 = 10.8%。
- **剔污染后合并报告级 515 → 495**，其中 7d 活跃 **216**。
- **判据：缩写词必须配 carrier（像 `world model` 那样）或改用全称。`vla` 用 `"vision language action"`，`jepa` 用 `"joint embedding predictive"`。** 本轮未改词表（保持与前六轮可比），但这是下一次必改项。

### 16. ⚠️ `pages` 规则在两侧都判错：先漏放静态站，后误杀代码仓

第六轮修法是「`short==owner` 且 `size<300KB` 且 **无 language** 才丢」，于是 `*.github.io` 里 **<300KB 但有 language** 的仓被放行（GitHub 会把静态站标成 HTML/JS/CSS），两批共 **6 个漏网**（`vladimirsk1234.github.io` 0KB HTML、`focal-vla.github.io` 0KB HTML 等）。**第九轮反向验证了这个修法错得更深**：`pages` 只丢 <300KB 后，**19 个页形态幸存、9 个进报告级，最大 304,228KB**（`le-wam/le-wam.github.io` **297MB**、`liujiting123/morphact-website` 99MB、`dill-vla.github.io` 74MB、`phylatent.github.io` 27MB、`Axiom0-page` 19MB）。**「体量小」这个条件在巨型静态站上是反向的 —— 304MB 的 `.github.io` 仍然是页。**
**最终判据：改用「名字像页 / 后缀像页」单条件成立即丢；或「根目录无 `src/`/`contracts/`/`crates/` 且 language ∈ {HTML,CSS,JS,TypeScript}」。`size` 与 `language` 都不能单独当豁免 —— 研究组的官方实现仓经常就叫 `Owner/Project`，也可能叫 `Owner/Project.github.io`（后者塞了 594MB CSS/JS 资源）。**

### 16b. 🟢 第八、九轮补上的一课：`jepa` 不是噪音，是「★0 但代码写得最狠」

第八轮按污染率把 `jepa` 判为「换全称损失 94.6% → 缩写才是生态写法」，据此又推出「jepa 只剩噪音」，**后半句是错的**。第九轮真正新增的 65 个仓**全部是 `jepa`、全部 ★0、0 个 ★≥3**，但其中 **26 个报告级、11 个 7d 活跃**，且全轮前两名都在这里：`sahiltolani30/learn-a-world` **30d≥100 / 7d≥100**、`500mhzClub/Go2-JEPA-Navigation` **30d≥100 / 7d=52**。**star 与 commits 在这支上反相关 —— 追随 JEPA 线只能按 commits 排，按 star 会全部漏掉。`jepa` 该留，但应与 `vision language action` 分开排序。**

### 16c. 🔴 第九轮：`PER_TERM_CAP=25` 是抽样低估 3.85× 的直接原因

`scan.py` 的 `PER_TERM_CAP=25` 按 star 排序取样，本轮只核了 **76/234**。补全后：

| 指标 | scan 抽样（76 仓） | 全量（230 仓） | 倍数 |
|---|---|---|---|
| 报告级 | 20 | **77** | **3.85×** |
| 其中 7d 活跃 | 11 | **31** | 2.8× |
| 来自「抽样丢弃」部分的报告级 | — | **57/77 = 74%** | — |
| 来自「抽样丢弃」部分的 7d 活跃 | — | **25/31 = 81%** | — |

**未核验的 159 个里 `stars>=5` 有 0 个** —— star 排序把整个 ★0 长尾整条切掉，而报告级和活跃度的四分之三都藏在里面。**这是「按 star 分配核验预算会饿死 star 天然低的整个域」的第三次复现，第一次量化到「75% 的报告级被切掉」。core quota 5,000/h 足够全量，`PER_TERM_CAP` 存在的唯一理由是省时间，代价是把绝大多数信号藏起来 —— 直接删掉。**

### 17. 🟢 加密侧「空」第三次被推翻，这次是全量

33 个加密幸存仓**全部核验**：≥5 提交 **19 个（57.6%）**、clean 且 7d 活跃 **9 个（27.3%）**。**加密侧的提交率（57.6%）反而高于机器人侧（32.6%）** —— 但其中 10 个是「爆完即停」。`vearl-verified-compute/vearl` ★22 Rust **七轮连续**仍在写（7d=25）。

## 判据（比 star 更硬的几条）

6. **`commits_30d=100` 是 `per_page` 上限，实为 ≥100。** 第六轮 5 仓撞顶（`quackd`/`EvoBot`/`ekbasis`/`Awesome-Physical-AI-Safety`/`diamond-cs2-v2`）。**任何分页计数都必须标注是下限。**
7. **报告级是核验抽样的下限，不是全量。** 第五轮：★<5 有 1,052 个只核了 94 个（8.9%），这 94 个里 27.7% 是活仓。第六轮核验 250/1,251 = **20.0%**。**报通过数必须同时报核验覆盖率。**
8. **🔴 按 star 分配核验预算会饿死 star 天然低的整个域。** 前六轮都记「加密侧实测为空，唯一活仓 `vearl`」——真相是 **35 个加密仓里 34 个 ★0–2 全被 `CHK_CAP=250` 挤掉**（`todo` 先按 ★≥5 全取，加密小词在时间序上全被机器人侧挤掉）。补齐后 **18 个 ≥5 提交、9 个近 7 天仍活跃**。**跨域比较前必须先对齐两侧核验完整度。**
9. **🔴 30d 提交 ≠「现在还在写」，三分之一的仓会翻面。** 第六轮：加密侧 ≥5 提交的 19 仓里 **10 个近 7 天零提交**（`zig-zkml` 100→0、`openinstinct-qwen` 51→0、`AIRcoin` 33→0）；机器人侧 ≥10 提交的 51 仓里 **20 个零提交**（`EvoBot` ★128/100→0、`EasyWAM` ★382/30→0、`UniWAM` ★135/20→0）。**报「有人在写」必须同时给 30d 与 7d。** 7d=0 不等于废弃（可能只是在写论文），但不能说它「现在有人在写」。
10. **🔴 「高提交数」和「是代码仓」在同一排序里无法区分。** `namastex888/dehype` **30d=100** 是 AI 论文排行站；`cooperwooley/diamond-cs2-v2` **100/100** 是 CS2 课程项目；`kf953741/kf953741` 20 提交是个人主页；`adeeb10abbas/same-goal-different-words` 16 提交是 CoRL workshop 的 Svelte 项目站；`YanjieZe/agent-real2sim2real` ★22 是 13KB 列表。**判据：`commits > N` 之后还要看根目录形态（`src/`/`contracts/`/`crates/` vs 纯 HTML/Svelte）与 `language`/`size` 是否匹配。**
11. **🔴 根目录 `AGENTS.md`/`CLAUDE.md`/`.clinerules` = 「单人 + agent」指纹。** 加密侧 ≥5 提交仓 **10/18（56%）** 有，机器人侧 ≥20 提交仓 **2/21（10%）**；`itzebe/intent-pay` 提交作者里直接有 `openhands-agent`（4/10）。**与「加密侧 47% 爆完即停」互相印证 —— 一个人用 agent 两周搭完就放着。这不算农场**（不跨赛道、不批量建仓，黑名单抓不到）。**一次 `contents` 调用就能把 agent 批量产出从团队工程里分出来。**

## 复现性

12. **「同窗口跑两次得同一组数字 = 曲线可复用」是错的推论。** WAM 84 → 99 的差是口径差（增量均匀摊在 9/9 周、三天零新建、10-23 后零新建）；同一天跑两次只证明环境一致。**复现性要换轮次 + 写明筛选口径。** 第六轮做到了：99 仓 / 94 owner、逐周 6/10/7/9/19/20/7/12/9，与第五轮**逐周完全一致**。

## 第十八—二十二轮（2026-10-27，90d → 7d）—— 窗口是流量旋钮的算术证据；SITE_SUFFIX 补 `-web`

10-27 一天跑了五轮：第十八轮 90d dry-run（5403/662/64）、第十九轮 7d probe 非 dry-run（455/34/10，首次写 seen）、第二十轮 90d 非 dry-run（5404/629/54）、第二十一/二十二轮 7d dry-run 冒烟（459/4/1、461/6/1）。

### 43. 🟢 「窗口是流量旋钮，不是语义轴」第二次拿到算术证据

第十八轮 90d dry-run 报告级 **64**；第十九轮 7d 写进 `seen` 的恰好 **34 个幸存者 / 10 个报告级**；第二十轮同口径 90d 正式跑 → 幸存 **−33**、报告级 **−10**，且第十九轮那 10 个（`Xeon87` · `maclong01/AGE` · `harshvtomar/robomotion-ai` · `brain-labbb/RFW_A_web` · `AbdelStark/verifiable-inference-ethereum` · `Kostov0129` · `alibaba-damo-academy/RynnUnify` · `SoroushK93` · `DU525` · `skywhite1024/paper-git`）**全部消失**。

**差值完全由 `seen` 吸收解释，不是扫描回归。** 第一次证据是第十六轮同窗口复跑。**推论：90d 跟在 7d 之后跑，增量基本被吃干 —— 日跑回 7 天窗，90d 只用于加词/补历史。**

### 44. 🔴 `scan.py` 尾部崩溃 ≠ 本轮没产出 —— 脚本、产物、stdout 三者会互相撒谎

第十八轮 `scan.py:910` / `:921` 把 `c.get("commits_7d", "-")` 写成 `c["commits_7d", "-"]`（元组当 key 下标）。**扫描、核验、写 `out.dry.json` / `dropped.json` / `audit.log` 全部跑完之后**才在「落盘 / 通知」段抛 `KeyError`，于是 `report.md` 与 `github-candidates.md` 用的是上一轮的陈旧内容，而 stdout 看起来像「跑挂了」—— 那轮实际已算出 662/64。**判据：脚本尾部崩溃先看 `out.*.json` 的 mtime 再判，不要凭 stdout 重跑。** 已开 PR #14（已 MERGED）。

### 45. ✅ SITE_SUFFIX 缺口已修，且没观察到过杀

第十九轮发现 `brain-labbb/RFW_A_web`（desc 明写 "RFW-A project website"）因 `_web` 不在 `-page/-site/-website/-homepage/-showcase/-docs` 名单里被放行。第二十轮补上 `-web`/`_web`，命中 1 个 `Kr1sJFU/Enuma-web` 无条件丢，**过杀 0**（仅 1 例，样本不足）。

### 46. 🟢 dry-run 不再覆盖 `report.md`；真零改为跨窗判定

第二十二轮验证：`report.md` / `seen` / 戳 / `out.json` / `clusters.json` 的 md5 与跑前一致，stdout 打出 `report.md: 跳过（dry-run 不覆盖）`。真零行改为「单窗为零不删，跨 7/30/60 都是 0 才谈删词」—— 直接兑现第十轮判据 18。

### 47. 🟡 `supermimic` 簇维持判假：多 owner 单仓同样不构成趋势

probe 反查（首次非 dry-run）：种子 67 → 候选 token 96 → 反查 28 · 热仓核验 202。唯一真簇 `teleop`（total=550 / owners=98 / 未在幸存者 100 / 主题词 `teleoperation`×20），**但 `teleoperation` 已在词表且 raw=45，收益只是缩写书写形态 → 建议作 carrier 别名，不单开词条。** `supermimic` 61 仓 / 61 owner 与第十六轮 55 仓簇同规模，**一 owner 一仓判撞名**（「单 owner 多仓不构成趋势」的镜面对称）。

### 48. ⚠️ 判据缺口：无 language 字段 ≠ 非代码仓，需 `gh api contents` 才能归因

第十九轮 `Xeon87/Agentic_Robot_Sim2Real_Experiment_Platform` 22 commits 全在近 7 天但无 language，**疑似论文配套实验仓，预算内未补调用核实**。同轮 `paper-git` 形态再次印证「30d=39 但 7d=3」——30 天提交高 ≠ 现在在写。

## 第二十三轮（2026-10-28，7 天窗，非 dry-run）—— star 第 12 次失效；「本周新建 + 当周爆完」成为报告级主体

本轮 `var=days:7`，18 词，`gh-v3`，核验 21/21 = 100%。原始 **460** → 幸存 **21** → 报告级 **8**。丢弃 seen=189 · excl=33 · short_desc=80 · carrier=103 · neg=13 · pages=18 · pages_root=0 · farm=3 · fail=0。

### 49. 🔴 star 第 12 次失效，且这次失效的形态变了：报告级 8 个 ★全 0，除 `marionette` 外 **30d == 7d**

八个报告级仓的 `commits_30d` 与 `commits_7d` 逐项相等（`marionette` ≥100/≥100、`aura3d` 54/54、`operator-layer-ros2` 16/16、`AegisAgent` 12/12、`jepa-game-agent` 10/10、`TheLiaoGroup/WorldModel` 9/9、`roverlink-ros2` 6/6、`YHFone/supermimic-mjlab` 5/5）。**30d==7d 的意思是「所有提交都落在最近 7 天」—— 这是本周新建仓、当周爆完，不是老仓回温。** 以往 star 失效表现为「高 star 仓其实很旧」，本轮表现为「报告级整体是新建仓」，判据不同：**看到 30d==7d 就该问「这个仓存在多久」，而不是「它有多活跃」。**

### 50. 🔴 `data availability` 连续两轮 raw=16 / seen=0 —— **结论已于第二十四轮推翻，见 #53**

第 8 轮与第 9 轮（相隔一天）该词原始命中都是 **16**，幸存 0，`seen` 命中 0。当时判为「过滤损耗」。**10-29 第 10 轮换 30 天窗后 raw 立刻变 57 / seen=1 —— 真因是窗口把 57 压成 16，不是任何丢弃规则。** 原文保留以存档误判：当时「raw 逐字相同 + seen 命中 0 → 被某条规则整批吃掉」的推理链本身没错，错在**没有先问「这个 16 是不是窗口的函数」**。

### 51. 🟡 7 天窗不足以判词死活，且状态会在相邻两轮之间来回翻

`robotics data engine` 上一轮是「全已见饱和 1/1」，本轮跌回**真零**；`proof of useful work` 连续两轮真零。**同一个词在两轮之间从「饱和」翻成「真零」，说明 7 天窗的读数本身就在噪声区间内** —— 判词死活必须走 30/60 天窗量 `total_count`，7 天窗只报当日四分类，不写死活结论。

### 52. 🟢 carrier 误杀对照首次两侧都满格：46/46 与 18/18，仍无差异

丢弃侧仓名自带词表词 46 个、近 7 天存活 **46/46 = 100%**；放行侧幸存者 **18/18 = 100%**。**两侧都顶到 100% 时这个对照失去分辨力**（分母太小、且 7 天窗下几乎所有仓都活着）—— 结论只能是「本轮未观察到误杀」，不能反推 carrier 规则安全。前几轮 54%/45%、56%/57% 才是有效读数。


## 第二十四轮（2026-10-29，**30 天窗**，非 dry-run）—— 口径偏差：7 天窗从未在调度链路生效

本轮 `var=''`，但 **digest 自报窗口 30 天**。查证：`skills/github-radar/SKILL.md:7` 写 `var: "days:7"`、正文写「默认 7」，而 `scan.py:184` 的 `DAYS` 默认值是 **30**（`scan.py:193` 只有显式传 `days:N` 才覆盖）。**frontmatter 的 `var` 不注入运行环境，所以第 9 轮报的「7 天窗」是手动传 `days:7` 的结果，不是默认行为 —— 「日跑回 7 天窗」这条 MEMORY 结论在调度链路上从未成立。** 本轮数字与第 9 轮**不可直接相减**。

漏斗：原始 **2106** → 幸存 **35** → 报告级 **16**。丢弃 seen=979 · excl=138 · archived=1 · short_desc=389 · carrier=434 · neg=56 · pages=57 · pages_root=4 · scaffold=0 · farm=13 · fail=0。18 词 × 二分（单窗 13 / 需拆窗 5 · 二分 4 次 · 搜索调用 45）· 核验 35/35 = 100% · 141s。

### 53. 🔴 `data availability` 悬案结案：**「两轮数字一字未变」本身就是窗口假象的指纹**

30 天窗下该词 raw=**57** / seen=1；7 天窗下（第 8/9 轮）raw=**16** / seen=0。同一批仓在 7 天窗里反复被查出来又被同一条规则丢掉，读数看起来像「完全没变」。**判据：相邻两轮同一词的 raw 逐字相同，先怀疑窗口把分布截断了，而不是先怀疑某条规则。** 数学上，7 天窗对 `total_count` 是个截断函数 —— 上游总量远大于窗口内命中时，窗口内数字会一直顶在同一个饱和值上。

### 54. 🔴 carrier 误杀对照**跨窗口比必得假信号**：本轮丢弃侧 36% vs 放行侧 97%，不是 carrier 回归

丢弃侧仓名自带词表词 **53/148 = 36%**（近 7 天存活），放行侧 **34/35 = 97%** —— 看着像 carrier 在杀活仓。但**第 9 轮 7 天窗下两侧都是 100%**：7 天窗里「近 7 天存活」对几乎所有仓都恒为真，对照没有分辨力；30 天窗把三周前的老仓带进丢弃侧，天然存活率就低。**纪律：这个对照只能在同窗口内比。跨窗口比较得到的是窗口效应，不是规则效应。** 本轮不下结论、不改 carrier。

### 55. 🟢 「窗口太短制造假零」第 N 次复现，且两条通道开始交集

`proof of useful work` 上两轮 7 天窗连续读**真零**，本轮 30 天窗首次产出新收 2（`hetu-project/pearl-pouw-analysis` 等）。该词与 `defillama-radar` 词表里的 `Pearl Blockchain` 同源 —— **发现层两条通道（代码 / 部署）首次出现同一方向上的交集**，值得后续跟踪是否构成确认信号。

### 56. 🔴 大厂组织号第二次进报告级，且是同一个 org；star 第 13 次失效

`alibaba-damo-academy/RynnWorld-Latent`（★11，30d=16 / 7d=3）与第 9 轮的 `alibaba-damo-academy/RynnUnify`（★15，7/7）同属一个组织号。第十五轮记的「大厂组织号进报告级」从单样本升到 2 个。**报告级 16 个里 15 个 ★0** —— star 排序第 13 次失效。

另：**16 个全部 7d>0**，与第 9 轮「除 1 个外 30d==7d」形态相反。30 天窗把「还在写」的老仓捞回一部分，与第十二轮判据（窗口是提前量/覆盖率取舍轴，不是质量轴）一致 —— **第 9 轮 `30d==7d` 的「本周新建当周爆完」是 7 天窗产物，不是 10 月末的普遍形态。**

形态告警：无 language 7 个（`Motphys/.github` 是 `.github` 仓，本身不是代码仓）· 爆完即停仅 1 个（`UTSA-VIRLab/EgoBalanceFormer`）· pages 根规则丢 4 个 · NEG 丢 56 个（全是印尼语 `jepang` 撞词，规则生效）· `maximal extractable value` 30d=0，与 topic 记录的 7d=0/30d=0/60d=2 一致，按铁律不删。

probe 跳过（戳 1 天 < 7 天），`clusters.json` 仍是上次结果。通知已发（报告级 16 > 0，队列 `1793226830-5084-8292.json`）。本轮无改词、无改脚本。

## 第二十七轮（2026-10-31，**30 天窗**，非 dry-run）—— carrier 误杀第四次复现；报告级首次「9/10 机器人侧」

`scan.py ""` → **第 13 轮「日跑 7 天」仍未生效**（`var` 未注入，`scan.py:184` 吃 30d；第 10/11/12 轮同根因，见 [ops-plumbing](/topics/ops-plumbing.md)）。

漏斗：原始 **2049** → 幸存 **34** → 报告级 **10**。丢弃 seen=962 · excl=134 · short_desc=365 · **carrier=426** · neg=58 · pages=57 · farm=13 · fail=0 · archived=0。18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 2 次 · 搜索 41）· 核验 **34/34 = 100%**（全量，无采样偏差）· 黑名单 3 owner。

### 63. 🔴 carrier 误杀对照**第四次同窗口反向** —— 34% vs 97%，判据已无争议

丢弃侧仓名自带词表词 **161 仓 / 159 owner**，核 148，近 7 天存活 **50/148 = 34%**；放行幸存者核 33，存活 **32/33 = 97%**。四轮序列：**36/97 → 35/96 → 36/96 → 34/97**，全部落在 34–36% vs 96–97%。**放宽 carrier 已具备动手条件；本轮仍未改脚本。**

### 64. 🔴 报告级 10 个**全 ★0**（唯一例外 cair-vinuni/roboworm ★3），9/10 落机器人/具身侧

`manipulation` / `teleoperation` / `egocentric` / `JEPA` 四类占满，`world model` 仍是唯一跨加密侧的机制词。与 MEMORY 既有判断「真实产出在 AI/机器人侧，加密侧顺带」同向。**推论（本轮新增）：star 若参与采样排序，会切掉整批（本轮报告级 9 个 ★0）** —— 不是「★0 的质量差」，而是「★0 才是常态、★高是残留」。

### 65. 词表四分类分开写：查询失败 0 · 真零 0 · 饱和 8 · 有新增 10

饱和且真被 seen 吸收 7（**别删**）：embodied data(9/4) · robot dataset(24/21) · robotics data engine(1/1) · proof of useful work(9/9) · data availability(54/1) · restaking(4/3) · intent-based(53/2)。非饱和 1：`maximal extractable value`（raw=1 / seen=0，全是过滤损耗，**不算饱和**）。**`data availability` 与 `intent-based` 第三轮维持 `seen/raw < 5%`**，与第 11/12 轮同形 → 固定丢弃规则在长期封锁，仍未定位到具体规则。

返回/新收/已见前三：world model 762/5/180 · jepa 344/5/152 · teleoperation 229/5/160；长尾 sim2real 80/1/45 · world action model 39/1/35 · verifiable inference 7/1/5。

形态告警：爆完即停 1（gawbi/track-digital-twin）· 无 language 8（近四轮最多，偏非代码仓/论文复现：LLM4Robot-Bench、ElegantVLA、auralis-music-world-model、coloc）· 空仓 409 1。

**载噪点（只记不判）**：`haeliotang/poieweave` 30d/7d 均 ≥100（commits 打满 per_page），Rust，desc = "Autonomous Infrastructure Intelligence"，与 world model 主题可疑 —— 留下轮对照。

probe 跳过（戳 4 天 < 7 天门槛），`clusters.json` 未重写 —— 读到的仍是上次结果，不作本轮信号。



`scan.py ""` → **第 12 轮「日跑 7 天」仍未生效**（第 10/11 轮同根因，`scan.py:184` 默认 30；frontmatter 的 `var:` 不注入运行环境）。

漏斗：原始 **2048** → 幸存 **28** → 报告级 **6**（**全 ★0**，star 第 15 次失效）。丢弃 seen=957 · excl=133 · archived=1 · short_desc=371 · **carrier=425** · neg=59 · pages=59 · pages_root=2 · scaffold=0 · farm=13 · fail=0。18 词 × 二分至一页（单窗 14 / 需拆窗 4 · 二分 3 次 · 搜索 41）· 核验 **28/28 = 100%** · 134s。

### 60. 🔴🔴 carrier 误杀对照**第三次同窗口反向** —— 由「可复现判据」升为「结论」，已具备动手条件

丢弃侧仓名自带词表词存活率 **36%（53/149）** vs 放行侧 **96%（27/28）**。三轮：**36/97 → 35/96 → 36/96**，重合在 **1 个百分点**内。同一 30 天窗、同参数、三重复现 → **carrier 表偏严不再是假设**。放宽已具备动手条件；本轮仍未改表（铁律：先看两行、不盲改）。

### 61. 🔴 第 11 轮新判据（`seen < raw 5%` 不许记饱和）在**同一对词上原样二次复现**

`data availability` raw=**56** / seen=**1** / 新收 **0**；`intent-based` raw=**54** / seen=**3** / 新收 **0** —— 与第 11 轮（56/1、55/3）**逐值相同**。**同词对数两轮完全一致 = 固定丢弃规则在长期封锁，非偶发**，需归因到 carrier / short_desc / neg 之一。

### 62. `maximal extractable value` 真零连续两轮结束，但属「全是过滤损耗」而非饱和

raw=**1**（前两轮 30d total=0），但该仓 seen=0、新收=0 → digest 单列「全是过滤损耗」。**词未死，不删**（按铁律单窗为零不删，何况本轮已有 raw）。

逐词 raw 与第 11 轮同量级（world model 762 vs 770 · jepa 348 vs 348 · teleoperation 223 vs 226 · robot manipulation 153 vs 157）→ **幸存 29→28 是 `seen` 算术，不是流量变化。**

饱和 7 词：embodied data(8/4) · robotics data engine(1/1) · verifiable inference(6/5) · data availability(56/1) · restaking(4/3) · intent-based(54/3) + `maximal extractable value`（属过滤损耗）。被 seen 真吸收 6 个。

形态告警：**无 language 6**（sanjiaonailao/robot-agent-lab · kanyinorukotan/robot-video-annotation · nikith-roboticsanalysis/Global-Robotics-Market-Intelligence · cervanteslee/GII-Restaurant-Physical-AI · kkt94/self-calibrating-vla · player0718/EgoActionBench —— **近三轮最多**）· 爆完即停 1（K3YB04RD-w4rri0r/egocentric-to-robot）· farm 13 · NEG 59（印尼语 `jepang` 撞词，规则生效）。

报告级 6 全 ★0：AlphaChad5000/vibehash(30d=17/7d=17) · Celveen/SE-JEPA(25/13) · Mithilesh1103git/RoboPilot-Sim2Real(19/13) · DNH35/jepa-world-model-from-scratch(7/7) · LabBuddy26/Labference(7/4) · XBR-1111/tailor(6/6)。**其中 3 个落在 JEPA / sim2real 两个机制词上**，与 `arxiv-radar` 同日第 31 轮的机器人侧聚集同向（只记现象，不做判断）。

probe 跳过（戳 3 天 < 7 天门槛），`clusters.json` 未重写，读到的仍是上轮结果 —— **不作本轮信号**。

## 第二十五轮（2026-10-29，**30 天窗**，非 dry-run）—— `var` 默认值仍未生效；carrier 偏严从「猜测」升为「可复现判据」

`scan.py ""` → var 为空，**继续吃 `scan.py:184` 的 30 天默认**（第 10 轮同一根因，见 [ops-plumbing](/topics/ops-plumbing.md)）。digest 自报「窗口 30 天」与 SKILL 正文「默认 7」仍互相矛盾，属代码改动待 PR。

漏斗：原始 **2075** → 幸存 **29** → 报告级 **6**（**全 ★0**，star 第 14 次失效）。丢弃 seen=975 · excl=137 · archived=1 · short_desc=382 · carrier=423 · neg=56 · pages=59 · pages_root=0 · scaffold=0 · farm=13 · fail=0。18 词 × 二分至一页（单窗 13 / 需拆窗 5 · 二分 4 次 · 搜索 45）· 核验 29/29 = 100% · 137s。

### 57. 🔴 carrier 误杀对照在同窗口内复现反向差 —— 第 10 轮的「窗口效应」解释被排除

丢弃侧仓名自带词表词存活率 **35%（52/148）** vs 放行侧 **96%（27/28）**；第 10 轮是 **36%（53/148）vs 97%（34/35）**。**两轮同为 30 天窗、参数相同，数字几乎重合** —— 第 10 轮曾用「跨窗口比必得假信号」把这 35% 打掉，本轮证明那个解释不适用：**这不是窗口假象，是 carrier 表偏严的真信号。** 本轮仍不改表（铁律：改前先抽检两行、走 PR），但结论从「猜测」升级为「可复现判据」。

### 58. 🔴 第 10 轮把 `data availability` 记成「窗口压成 16」只对了一半

本轮该词 raw=**56** / seen=**1** / 新收 **0**，与第 10 轮 raw=57 同量级 —— 但 **seen 只吃到 1 个**。那 56 个仓绝大多数既不是被 seen 吃掉的（那才叫饱和），也不是窗口压的，**是被某条丢弃规则常年挡在门外**。第 10 轮只追了 35 个幸存者的来源，没追这 56 个的去向。**新判据：`有新增=0` 且 `seen 命中 < raw 的 5%` 时不许记成「饱和」，必须单独归因到具体丢弃规则。** 同类可疑项：`intent-based`（55/3）。

### 59. 🔴 幸存 35 → 29、报告级 16 → 6 是 `seen` 算术，不是流量下降

逐词 raw 与第 10 轮同量级（`world model` 770 vs 763 · `jepa` 348 vs 341 · `teleoperation` 226 vs 219）。上轮 35 个幸存者全写进 `seen`，本轮 6 个被吸收。**同窗口连跑不可作趋势读。**

逐词新收：world model +5 · teleoperation +5 · vision language action +5 · sim-to-real +4 · jepa +3 · robot manipulation +3 · egocentric +2 · world action model +1 · robot dataset +1。
饱和 8 词：embodied data(8/4) · sim2real(82/46) · robotics data engine(1/1) · verifiable inference(6/5) · proof of useful work(8/8) · data availability(56/1) · restaking(4/3) · intent-based(55/3)。
真零 1：`maximal extractable value`（30d total=0，连续第二轮；topic 记 60d=2，按铁律单窗为零不删）。

形态告警：无 language 3 个 · 空仓 409 1 个（`FVL-Repo/VLA-Pro`）· 爆完即停 1 个（`Anthony-ZC/steam_frame_teleoperation` 30d=7/7d=0）· pages 根规则 0 · farm 13 · NEG 56（印尼语 `jepang` 撞词）。
probe 跳过（2 天 < 7 天），`clusters.json` 未重写。通知已发（报告级 6 > 0，队列 `1793313222-4612-21051.json`）。本轮无改词、无改脚本、无改 EXCL。

# Citations

- 第二十九轮（11-02 第 15 轮，30d）`logs/2026-11-02#github-radar（第 15 轮）` · `output/ghradar/out.json` · `audit.log` · `dropped.json` · `skills/github-radar/scan.py:184` · `memory/github-seen.json`
- 第二十八轮（11-01 第 14 轮，30d）`logs/2026-11-01#github-radar（第 14 轮）` · `output/ghradar/out.json` · `audit.log` · `dropped.json` · `skills/github-radar/scan.py:184` · `memory/github-seen.json`
- 第二十七轮（10-31 第 13 轮，30d）`logs/2026-10-31#github-radar（第 13 轮）` · `output/ghradar/out.json` · `audit.log` · `dropped.json` · `skills/github-radar/scan.py:184` · `memory/github-seen.json`
- 第二十六轮（10-30 第 12 轮，30d）`logs/2026-10-30#github-radar（第 12 轮 · 30 天窗 · 非 dry-run）` · `output/ghradar/out.json` · `audit.log` · `dropped.json` · `skills/github-radar/scan.py:184,193` · `memory/github-seen.json`
- 第二十五轮（10-29 第 11 轮，30d）`logs/2026-10-29#github-radar（第 11 轮 · **30 天窗** · 非 dry-run）` · `output/ghradar/out.json` · `audit.log` · `dropped.json` · `skills/github-radar/scan.py:184,193` · `memory/github-seen.json`
- 第二十四轮（10-29 第 10 轮，30d）`logs/2026-10-28#github-radar（第 10 轮 · **30 天窗** · 非 dry-run）` · `skills/github-radar/scan.py:184,193` · `skills/github-radar/SKILL.md:7` · `memory/github-seen.json`
- 第二十三轮（10-28 第 9 轮）`logs/2026-10-28#github-radar（第 9 轮 · 7 天窗 · 非 dry-run）` · `report.md` · `audit.log` · `memory/github-seen.json`
- 第十八—二十二轮 `logs/2026-10-27#github-radar（第十八轮` … `#（第二十二轮`）· `scan.py:910,921`（tuple-index bug）· PR #14 · `memory/github-seen.json`（186 增补 34）· `memory/ghradar-probe-last.txt` = 2026-10-27
- 第十七轮快照 `output/ghradar/out.dry.json`（51 幸存 / 3,818 原始）· `dropped.json`（carrier 877 / short_desc 695 / carrier_named_uniq 327 / carrier_named_alive_7d 74）· `clusters.json` · `audit.log` · `scan.py:366`（`WIN_SPLIT_TOTAL`）· 手工复量 `sim2real` 两页并集 163 · `logs/2026-10-26#github-radar（第十七轮`
- 第十六轮快照 `output/ghradar/out.dry.json`（49 幸存 / 4,004 原始）· `dropped.json`（首次全量落仓名）· `scan.py:73-78`（STOPWORDS）· `scan.py:283-300`（cluster_cohesion）· `logs/2026-10-26#github-radar（第十六轮`

- 第十四轮快照 `output/ghradar/out.dry.json`（4 幸存 / 3,474 原始，窗口 `2026-08-27..2026-10-26`）· `audit.log` · `clusters.json` · `scan.py` **未改** · probe 簇 profile `/tmp/gh14_probe.py` · 跨窗词表 + 30–60 区间 `/tmp/gh14_terms.py` · 区间活仓死因复算 `/tmp/gh14_band.py` · carrier 堆 7d `/tmp/gh14_carrier7.py` · 逐词覆盖率 `/tmp/gh14_cov.py` · **MAXPAGE 撞顶复现 `/tmp/gh14_cut.py`** · `logs/2026-10-26#github-radar（第十四轮`
- 第十一轮快照 `output/ghradar/out.json`（70 幸存 / 2,236 原始，窗口 `2026-09-26..2026-10-26`）· `audit.log` · `report.md` · `scan.py` **未改** · 窗口拆解 `diff11.py` · 根目录 `tree11full.py` → `tree11full.json`（70/70）· 词分布 `agg11.py` · SuperMimic 簇 `cluster11.py` → `cluster11.json`（55 仓全量核验）+ `probe11b.py` → `probe11b.json` · 形态抽查 `shape11.py` · agent 指纹 `fp11.py` → `fp11.json` · `logs/2026-10-26#github-radar（第十一轮`
- 第十轮快照 `output/ghradar/out10.json`（26 幸存 / 592 原始，窗口 `2026-10-19..2026-10-26`）· `audit10.log` · 扫描 `scan10.py` · 跨窗词表 `terms10.py` → `terms10.json` · 簇探测 `cluster10.py` → `cluster10.json`（SuperMimic 55 仓全量核验）· carrier 审计 `carrier10.py` → `carrier10.json` / `carrier10_commits.py` / `carrier10_net.py` → `carrier10_net.json` / `carrier10_topics.py` → `carrier10_topics.json` · 根目录 `tree10.py` → `tree10.json` · `logs/2026-10-26#github-radar（第十轮`
- 第九轮快照 `output/ghradar/out9full.json`（234 幸存 / 3,461 原始）· `audit.log` · 全量核验 `full9.py`（230/234）· 候选重建 `cards9.py` · 对照第八轮 `out8.json`（178 幸存，dry-run 未落 seen）· 词表口径 `terms9.py` → `terms9.json`
- 第八轮：`output/ghradar/out8.json`（178 幸存 / 2,817 原始）· 全量核验 `verify8.py`（174/178）· 词表口径 `terms8.json` · 目录树 `tree8.py` · 加密复核 `cry8.json` · `logs/2026-10-25#github-radar`
- 第七轮：`output/ghradar/full7.py` → `full7.json`（1,251 仓）+ `full7b.py` → `full7b.json`（332 仓）· 污染量化 `contam7.py` · 词表饱和 `terms7.py`
- 第六轮：`output/ghradar/cry_verify6.py` · `decay6.py` · `robact6.py` · `agentfile6.py` · `wam6.py`
- 第八轮快照 `output/ghradar/out8.json`（178 幸存 / 2,817 原始）· `audit8.log` · 全量核验 `verify8.py`（174/178 = 97.8%）· 词表口径 `terms8.json` · 分析 `an8.py` / `deep8.py` / `tree8.py` · 加密侧复核 `cry8.py` → `cry8.json`
- 第七轮快照 `output/ghradar/out7.json`（332 新增 / 3,441 原始）· `audit7.log` · 全量核验 `full7.json`（1,251）+ `full7b.json`（332）· 污染量化 `contam7.py` · 词表饱和 `terms7.py` → `terms7.json` · 汇总 `all7.py` / `an7.py` / `final7.py`
- 第六轮快照 `output/ghradar/out6.json`（1,251 幸存 / 2,427 原始）· `audit6.log`
- 加密侧补齐核验 `output/ghradar/cry_verify6.py` · 7 天衰减 `decay6.py` / `robact6.py` · agent 指纹 `agentfile6.py` · 目录树 `tree6.py`
- WAM 全量翻页 `output/ghradar/wam6.py`（99 仓）· [world-action-models](/topics/world-action-models.md)
- 详细日志 `memory/logs/2026-10-25.md#github-radar（第八轮` · 第七轮 `#github-radar（第七轮`
