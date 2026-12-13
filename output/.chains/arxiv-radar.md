## arxiv-radar · 第 75 轮

**口径** `vN` · 窗口 **30 天** · 词表 **27** · 索引最新收录 `2026-12-10`（周四，距 3 天，节律正常）

### 漏斗
raw **99** → 丢弃 seen(记忆) **99** · 本轮重复 **0** · EXCL **0** · carrier **0** · 查询失败 **0** → **幸存 0**

### 六分类（单位 = 词）
| 类别 | 数量 |
|---|---|
| 未测到（试过失败） | 0 |
| 未尝试（熔断跳过） | 0 |
| 窗口内零命中 | 8 |
| 低频探针 | 1 |
| 全已见（饱和） | 18 |
| 有新增 | 0 |

### 幸存者
无。

### 跨窗结论
8 个零命中词**全部**跨窗有命中，无一是真死词：

- `auditable training` 60d=0 / 90d=3
- `proof of training` 0 / 1
- `proof-of-useful-work` 2 / 2
- `cat:cs.CR AND ti:"MEV"` 0 / 3
- `automated market maker` 1 / 2
- `embodied data` 0 / 1
- `robot manipulation data` 0 / 2
- `ti:"EIP-1559"` 1 / 2

⇒ 窗口太短，别删。`light client` 降频后第 1 轮仍为 0（再两轮 0 则随方向下线）。

### 判据级发现
**① 差集连续第三轮归零。** raw **99** 是连续三轮首次跌破 100（74 轮 100、73 轮 104），但饱和侧 `egocentric` 34 / `hand-object` 9 / `robot data` 6 与上轮逐字持平 —— 微降全在长尾已见池，不是降温。18 个饱和词 maxpub 全落在 `2026-11-23 → 2026-12-10`，无一停在 60 天前 ⇒ 纯 seen 效应。

**② 零命中连续三轮 ⇒ 责任在词表召回，不在窗口。** 本轮不再重复记零，改为量两个长期只有借词或零词的方向缺口：

- `ti:"teleoperation" AND cat:cs.RO` — 7d **0** / 30d **18** / 60d **41** / 90d **67**，已见 0/18、领域命中 14/18。60d 41 落在采用带（5–60）内且已见为 0，是合格候选；但 7d=0 近期无稿，且需先建 robot carrier 映射。
- `ti:"dexterous" AND cat:cs.RO` — 7d **17** / 30d **72** / 60d **127** / 90d **213**，已见 12/72、领域命中 65/72。**60d 127 超采用带上限**，日常 30d 会一次灌约 60 条 unseen ⇒ 不许静默加，须收窄或单跑 `days:90` 补历史。

⇒ `遥操作` 与 `灵巧操作` 在论文侧长期只有借词（`hand-object`）或零词，而真实流量在（30d 18 / 72）。这是**词表覆盖缺口**，不是话题死。

### 待办
1. `teleoperation`：建 robot carrier 映射后再 check 一次确认
2. `dexterous`：量收窄写法 `ti:"dexterous" AND ti:"manipulation"`（判据 60d 5–60）
3. `world model` 仍欠 `days:90` 补历史
4. 「评测/度量」列仍缺（连续多轮）

### labels
本轮无写入（幸存 0）。通知未发（零命中不推）。

## Summary

- 执行 `skills/arxiv-radar/SKILL.md` 第 75 轮：`python3 skills/arxiv-radar/scan.py "days:30"`，`STATUS: ARXIV_RADAR_OK`，raw 99 / 幸存 0 / 耗时 155s。
- 零命中连续第三轮，按铁律判定为**词表召回问题**，用两次 `check:` 量了 `teleoperation`（60d 41、已见 0，合格候选）与 `dexterous`（60d 127，超带宽，须收窄）两个方向缺口 —— 因此本轮不重报零、而是产出可执行的加词路径。
- 文件修改：`memory/logs/2026-12-13.md` 追加 `### arxiv-radar（第 75 轮）` 一节（漏斗 + 六分类 + 跨窗 + 两条判据级发现 + 待办）。脚本产物 `output/arxiv/{out.json,audit.log}` 已由其自身写入；`memory/arxiv-labels.tsv` 未动（幸存 0）。
- 后续：下轮须给 `teleoperation` / `dexterous` 落结论（加词或收窄），`light client` 再两轮 0 后下线。
