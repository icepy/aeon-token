memory-flush 完成。扫描窗口 `2026-11-30 → 2026-12-01`（结构化 watermark 驱动，无缺口、未 clamp），轮转归档 0 个月。

## 本次提升到长期记忆的事实

| 来源 | 事实 | 去向 |
|---|---|---|
| `github-radar` 第 41 轮（12-01） | 541 → 39 → **15**（显式 `days:7`）。7d raw ≈ 30d 的 1/3.9 = **窗是流量旋钮（第二次实测）**；15/15 近 7 天活跃、carrier 存活 98% ⇒ 低 raw 来自窗窄非召回退化。加密侧连续第二轮零产出，产出全在 AI/机器人侧。★上界 ★25 | MEMORY 行就地改写 + topic 新增整节 |
| `arxiv-radar` 第 62 轮（11-30） | 88 → **12**，断连三轮零。饱和 16→11 / 有新增 0→5 = 五词从饱和迁入有新增（流量恢复，非词表改动）。**`maxpub` 前移 11-25→11-27，「公告窗口未开」归因正向证实** | MEMORY 行 + lessons 新增第 62 轮子条 |
| `defillama-radar` 第 36 轮（12-01） | 9141 / +6 / 可报 3（合计 $2.49M，已发）。**`<5471>`→`5471` 键裂缝首现**（同一协议被当新协议重走漏斗）；**链命中首次 −1** = 老条目改写 `chains` 而不只是追加 | MEMORY 指针行（topic 由技能自写，仅校验） |
| `heartbeat` 12-01 | **`defi-overview` 连败第 2 轮**（`hivemindos: timeout`），cf **2**、29/57=**51%**、🟡 WATCH。11-30 记的「连两轮干净」被推翻 —— recovered ≠ fixed | MEMORY 行 + ops-plumbing 新增整节 |
| `narrative-brief` 12-01 | UNCHANGED，sha256 未变、未推送 | MEMORY 行改写 |

## 两条新判据

- **链命中数可以「减」**：本轮 `Ethereum` 1914→1913、`Arbitrum` 1058→1057，且两链无新增、无下架 —— 只能是老条目**改写** `chains`。此前只记过「+N 来自老条目补链」，这是第一次补上「可减」这一半。
- **失败码会换出口、不换病**：`hivemindos: timeout` 是本 skill 首见（此前是 403 窗口 / `max_output_tokens`），但仍是单轮上下文/输出体量撑爆，`&&` 只是放大器。同窗口 `github-radar`、`defillama-radar` 全绿 ⇒ 非共用网关故障，仍是单体问题。

## 剪枝

无 Open Improvement PRs 段（`improve:` 搜索 `[]`）、无 Next Priorities / Skills Built 段可归档。**步骤 3e 收线**：新增后发现 8,265 字节过预算，逐行压缩发现层三行 + 行情行 + `defi-overview` 行 + PR 队列行 + narrative 行，回落至 **8,189 字节 / 46 行 / 无超长行 · within budget**。

## Summary

- 扫描并处理 `memory/logs/2026-11-30.md`、`2026-12-01.md` 两个窗口文件
- 修改 `memory/MEMORY.md`（5 行就地改写/新增，8,152 → 8,189 字节，within budget）
- 修改 `memory/topics/github-radar.md`（新增第 41 轮节，description 三十七→四十一轮，timestamp bumped）
- 修改 `memory/topics/lessons.md`（新增 arxiv 第 62 轮子条，timestamp bumped）
- 修改 `memory/topics/ops-plumbing.md`（新增 12-01 `defi-overview` 连败节，timestamp bumped）
- 修改 `memory/topics/index.md`（github-radar 行轮次数目更新）
- 追加 `memory/logs/2026-12-01.md` 的 `### memory-flush` 条目
- 已执行 `memory_prep.py stamp`，watermark 推进到 `2026-12-01`

**待跟进**：① `defi-overview` 今晚 23:00 再失败即 cf=3 转 🔴，需操作员决定是否继续投入或换 provider；② `defillama-radar` 的 `scan.py:301` 审计行四态缺陷第 16 次暴露、`github-radar` 的 `dropped.json` 缺 `term` 字段，均须走 PR 修（本 skill 不做即席代码改动）；③ `arxiv-radar` 的「评测/度量」格连第七轮欠、`world model` 欠 `days:90` 补历史（第十一轮）；④ 本轮 flush 跑在 18:00 UTC，12-01 的 22:00–23:00 档（arxiv 第 63 轮、github 第 42 轮）落在下一窗口 —— 这是既有的结构性时序差，非漏记。
