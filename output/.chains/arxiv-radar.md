Scan complete. Zero survivors, verified structurally.

## arxiv-radar · 第 86 轮

**口径**：`vN` · 窗口 **30d** · 词 **27** · 默认模式（非 dry-run）

**漏斗**
| 阶段 | 数 |
|---|---|
| 原始 | 104 |
| 丢弃 seen（记忆） | 104 |
| seen（本轮重复） | 0 |
| EXCL / carrier / 查询失败 | 0 / 0 / 0 |
| **幸存** | **0** |

**六分类（单位＝词）**
- 未测到（试过失败）**0** · 未尝试（熔断跳过）**0** —— 本轮无降级，读数可信
- 窗口内零命中 **6** · 低频探针 **1**（`restaking`）
- 全已见（饱和）**20** · 有新增 **0**

**窗口内最新收录**：2026-12-24（周四），距今 2 天。周五 12-25、周六 12-26 为制度性无公告日。

### 跨窗结果

- **窗口太短、非真零、别删（5 个）**：`auditable training`(90d=2) · `proof of training`(90d=1) · `proof-of-useful-work`(60d=1/90d=2) · `automated market maker`(90d=2) · `ti:"EIP-1559"`(90d=2)
- **跨窗皆 0、先换写法（1 个）**：`robot manipulation data`(0/0/0)

### 判据级发现

**① 零幸存是节律，不是滞后。** 宽探针（与词表无关）`all:electron` 倒排 20 条，最新 `submittedDate` = **2026-12-24T18:54:27Z**，距周四 19:00Z 截稿线 **6 分钟** ⇒ 那批已收满、索引未被掐。按日 `totalResults`：12-24 = **40**、12-23 = **68**。今日周六无新公告。这是第四次同形态实证（R81 距线 2 分 / R82 距线 4 秒 / R84 距线 10 分 / 本轮 6 分）。

**② raw 112 → 104 是窗口滚动，不是降温。** 30d 窗起点从 11-25 推到 11-26，最旧一天出窗；同期索引未越 12-24 —— 按铁律「索引确未推进时任何 raw 回落都是窗口滚动」，不得读成降温。

**③ 饱和 16 → 20 是 R85 幸存者进池，不是话题变冷。** 20 个饱和词里最旧 `maxpub` 是 `data availability sampling` **11-29（27 天）**，次旧 `ti:"latent dynamics"` 12-04（22 天）、`ti:"human data"` 12-06（20 天）、`RWA` 12-10（16 天）—— **全部落在 30 天内，一个都不删**。

**④ R85 欠的同义写法测量已结清。** `ti:"manipulation dataset"`：7d=0 / 30d=1 / 60d=2 / 90d=4，30d 已见 **0/1**，领域命中 **3/3**（HuGEM / DexHLM / GazeAct）。60d=2 低于采用带 5–60 ⇒ 不采用；按三级梯子落**第二级「降级为低频」**，不跳到删词。

**⑤ 该动作正是 PR #39 的内容，而 #39 已于 2026-12-24T03:54:02Z 关闭未合并**（`mergedAt: null`、零评论、无理由）。故本轮**不擅自重提同一 PR**；`scan.py` 的 `LOW_FREQ` 仍是 4 项，不含 `robot manipulation data`。

### 产物与通知

- **labels 未写**（幸存 0，无行可写）；**notify 跳过**（零命中，按「正常别吵」静默）
- 脚本已写：`output/arxiv/out.json`（`[]`）· `audit.log` · `memory/arxiv-seen.json`

### 待办

1. `robot manipulation data` 的降频 PR #39 被关闭未合并 —— 需人工确认是重提还是作废，下轮不自动重来。
2. `EmbodiedPerf` / `SC3` 两条 `?` 在 R85 已连续一轮落空；若下轮仍 `?`，方向表应考虑新增「具身评测」格。
3. 公告日模型三版分歧仍未统一（连续多轮）。

## Summary

- 执行 `skills/arxiv-radar/scan.py`（第 86 轮，默认 30d 窗口，27 词）。
- 结果：原始 104 → 幸存 **0**，六分类为 0/0/6/1/20/0，无降级、无查询失败。
- 跑了与词表无关的宽探针（`all:electron` 倒排 + 按日 `totalResults` 12-23/12-24），证明索引停在 12-24 批、已收满，零幸存属公告节律。
- 结清 R85 欠账：量完 `ti:"manipulation dataset"` 同义写法，结论是落「降级为低频」；因 PR #39 已被关闭未合并，未改 `scan.py`、未开新 PR。
- 修改文件：`memory/logs/2026-12-26.md`（追加 `### arxiv-radar（第 86 轮）` 与 under-the-hood 节）。
- 未写 `memory/arxiv-labels.tsv`、未发 notify（均因幸存为 0，符合技能规则）。
- 后续需人工决定 PR #39 的处置。
