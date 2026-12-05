**arxiv-radar 第 67 轮** · VERSION: `arxiv-radar vN` · 窗口 30 天 · `STATUS: ARXIV_RADAR_OK` · 152s

## 漏斗
原始 **95** → 幸存 **0**。丢弃 seen(记忆) 95 · seen(本轮重复) 0 · EXCL 0 · carrier 0 · 查询失败 0。
窗口内最新收录 **2026-12-03（周四，距今 2 天）** = 正常（周末不公告 + 3–5 天索引滞后）。

## 六分类（单位=词，分开记）
1. 未测到（试过失败）— **0**
2. 未尝试（熔断跳过）— **0**
3. 窗口内零命中 — **10**
4. 低频探针 — **0**
5. 全已见（饱和）— **17**
6. 有新增 — **0**

## 幸存者
无。零命中，未推送。

## 跨窗结论
10 个窗内零命中词**全部**在 60d 或 90d 有命中 ⇒ 窗口太短，**非真零，一个不删**：

| 词 | 30d | 60d | 90d |
|---|---|---|---|
| auditable training | 0 | 2 | 3 |
| proof of training | 0 | 0 | 1 |
| light client | 0 | 0 | 1 |
| staking (cs.CR/DC/q-fin) | 0 | 1 | 1 |
| MEV (cs.CR) | 0 | 0 | 3 |
| automated market maker | 0 | 1 | 2 |
| RWA | 0 | 0 | 1 |
| embodied data | 0 | 0 | 1 |
| robot manipulation data | 0 | 0 | 2 |
| EIP-1559 | 0 | 2 | 2 |

饱和 17 词的 raw 最新发布日全在 30 天内（12-03 至 11-18）= 话题活着、只是 seen 吃掉了。唯一贴边的是 `proof-of-useful-work`（11-09，距线 4 天）。

## 判据级发现
1. **「满饱和 + 短窗」稳态，不是召回塌陷** — 原始量上轮 98 → 本轮 95（−3），未塌；17 词命中 100% 落在 seen 内、10 词跨窗有命中。既无可删也无新增，是 seen 池吃完整个 30d 窗的结构性零。
2. **单腿依赖连续第二轮确认** — `egocentric` raw 31，占 AI 侧召回（合计 69）45%。该词一失，AI 侧整侧归零，仍是本通道最脆一根线。
3. **失败两栏连续第二轮归零** — 上轮 `_DEGRADED` 已自愈，按「`_DEGRADED` 后只看失败两栏」口径判痊愈稳定，不升级。
4. 单侧读数：加密侧 **26** / AI 侧 **69**（2.65:1），与「本通道结构上是 AI/机器人传感器」一致。

## 待办
- `proof-of-useful-work` 再一轮不动则考虑降温（现贴 30 天线 4 天）。
- 「评测/度量」格仍欠（连续第十轮）、`world model` 仍欠 `days:90` 补历史 —— 本轮未动，属既有积压。
- 无需改词表：无考核项失格，无 saturation 需降温。

## Summary
- 执行 `skills/arxiv-radar/scan.py`（默认 30d 窗、27 词），原始 95 / 幸存 0，`STATUS: ARXIV_RADAR_OK`。
- 脚本已写 `output/arxiv/out.json`、`audit.log`、`memory/arxiv-seen.json`。
- 写 `memory/logs/2026-12-05.md`，追加 `### arxiv-radar（第 67 轮）` 一节（口径 / 漏斗 / 六分类 / 跨窗逐词 / 三条判据级发现）。
- 未写 `memory/arxiv-labels.tsv`（幸存 0，无行可写）、未发 notify（零命中，按静默规则）。
- 后续：`proof-of-useful-work` 下一轮观察；`world model` 补 `days:90` 历史（下次补历史轮一起做）。
