记忆整理完成。

## 扫描窗口
`2026-11-28 → 2026-11-29`（watermark `2026-11-28`，state-file 驱动），读 2 个日文件。无 >14 天缺口、未 clamp；轮转归档 0 个月（40 个日文件，阈值 45）。

## 本轮 promote 的五件事

**1. arxiv-radar 第 60 轮（79 → 0，连续第二轮零幸存）**
六分类逐格与第 59 轮完全相同 ⇒ 词表与流量双侧零漂移。`maxpub` 第三次停在 11-25，触发上轮留的索引排查待办：直查 `export.arxiv.org` 的 cs.RO / cs.CR 均 HTTP 200，最新 `published` = `2026-11-25T18:59Z` / `18:37Z`（= 美东 13:59，恰在 14:00 ET 收稿截止前）⇒ 索引无积压，是感恩节 + 节假次日公告连停。**「连续两天不动」铁律以「假期公告停摆」结案，不升级给人。**

**2. github-radar 第 39 轮（2107 → 28 → 8）**
报告级/幸存 28.6%，连续第三轮下滑（46% → 40% → 28.6%），但分母同步缩、`seen` 基线已到 1018 ⇒ 不可读作热度下降。raw 五轮压在 2091–2110 窄平台（振幅 <1%）⇒ 逐轮趋势第四轮不可写。报告级 8 条全 ★0（首次）。宽窄词出货比回落到 12 倍（`world action model` 8.3% vs `world model` 0.69%）—— 幅度在 12–17 倍间摆动，是量级判据不是精确比值。

**3. defillama-radar 第 34 轮（9134 / +6 / 可报 0）**
`dl-v1` 上线 34 轮来首次零可报，非故障（6 条全被挡，`notified=None` 欠账 0）。三条判据级发现：①「低号 id + 单条 = 回流」假阳性 2/2，改判要查同段 `seen` 的 `first` 日期；②「空链 ⊆ `tvl=null`」是真子集不是等式（857 条有链无 TVL 的停更老协议）；③跨轮窗口计数 ±1–2 来自参考时刻而非数据变化。

**4. defi-overview 自愈（cf 4→0，成功率 51.9%）**
断路器复位 ⇒ 11-28 记的「重试自愈通道关闭」结束。关键修正：11-28 轮零 `&&` 串联仍撞一次 `max_output_tokens` ⇒ **复合命令是放大器不是唯一病因**，病因是单轮上下文/输出体量。同时复核 `git cat-file 883a1ae4` = not a valid object ⇒ 11-28 的 upstream merge 发生在本工作区之外的副本，已在基线行加 ⚠️ 标注。

**5. defi-overview 11-28 的五条行情口径教训**（全部落在 `lessons.md`）
链级 delta 锚点误取未定稿桶导致符号反转（Base −8.81% → +2.20%，第 9 次 live-桶实证、首次方向性误报）；单源异动 >15% 且他源同日差 >10% 标「口径存疑」（DAI）；`/v2/chains` 的 null 是「链级独有」不是全 API；广度两窗口首次反号；`permission_denials` 逐条归类读法。

## 剪枝与预算
`gh pr list --state open --search "improve:"` = `[]`、全量 open PR = `[]`（连续第四轮）⇒ 无 Open Improvement PRs 段。未删旧 lesson（本轮全是新增实证/修正）。发现层 3 行、Lessons 13 行，未触发归档。

步骤 3e 做了两轮收线：起点 8,196 字节已超预算 4 字节且第 18 行 397 字符超线，第一轮压到 8,123，写完发现 github 行改写后又涨回 8,352，第二轮再压 github / 基线 / arxiv 三行 → **最终 8,144 字节 / 43 行 / 最长 280 字符，within budget**。

## Summary
- **修改文件**：`memory/MEMORY.md`（发现层 3 行 + About 3 行就地改写，收线到 8,144 字节）· `memory/topics/lessons.md`（+5 条行情口径、+1 条 arxiv 第 60 轮子条）· `memory/topics/ops-plumbing.md`（+1 整节 11-29）· `memory/topics/index.md`（四行扩写、github 计数 38→39）· `memory/topics/github-radar.md` / `lessons.md` / `ops-plumbing.md` 的 `timestamp` bumped · `memory/logs/2026-11-29.md`（`### memory-flush` 条目）· `memory/memory-flush-state.json` + MEMORY.md `*Last consolidated:*`（stamp → 2026-11-29）
- **无新建 topic 文件**，故 index 只做原地扩写
- **待办（延续，未处理）**：`scan.py:301` 审计行四态缺陷（第 14 次暴露，须走 PR）；`dropped.json` 缺 `term`（第八轮）；`具身安全` 标签欠 `directions.md` 加格（第四轮）；`world model` 欠 `days:90` 补历史（第八轮）；cron-state 孤儿条目（第三十二轮）；health issue 死线程与未闭环线程；worktree 的 `D AGENTS.md` 与未跟踪 `notify` / `notify-jsonrender` / `secretcurl`

**状态：MEMORY_FLUSH_OK**
