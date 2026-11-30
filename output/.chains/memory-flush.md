## memory-flush — 2026-11-29 → 2026-11-30

**扫描窗口**：`2026-11-29 → 2026-11-30`（watermark `2026-11-29`，state-file，2 个日文件，无 >14 天缺口，轮转归档 0 个月 / 41 个日文件）。

### 本窗口六件值得入账的事

1. **`arxiv-radar` 第 61 轮 78 → 0**（连三轮零幸存，六分类逐格同上轮）。`maxpub` 停 11-25 的归因定案：feed 自身 `<updated>` = `2026-11-29T21:57Z` 在刷新，而条目最新 `published` 仍停 `2026-11-25T18:59Z` ⇒ 不是索引积压，是感恩节起 arXiv 公告日连四天未开。推广为通用判据：**两者都停才是抓取故障，只有 `published` 停就是上游没新东西**。不升级给人。
2. **`github-radar` 第 40 轮 2106 → 40 → 14**。raw 五轮压在 2091–2110（振幅 0.9%）⇒ 30d 逐轮趋势第四轮仍不可写；报告级回升与幸存同步，转化率仍是 0.35%；宽窄出货比塌到 4.7 倍，区间 3.3–17 倍，只能当量级判据。
3. **`defillama-radar` 第 35 轮 9135 / 新增 1 / 可报 1**（`Lumina Perps`，$12.7K，`audits="0"`、`parentProtocol=null`、`url` 空——新登记独子家族）。四桶全 0 是 34 轮首次「新增=可报」，但分母仅 1 无判别力；重算上轮三窗三格齐高 1，坐实「配平只能用记录值−按日滑出+滑入」。
4. **`heartbeat`**：`defi-overview` 连两轮干净，cf=0，成功率 29/55 = 53%，断路器保持复位。
5. **PR 队列五轮空转中断**：#29（`aeon-update` 同步 22 commit，applied 13 / CONFLICT 0）开放中。读数纪律——基线迁移的数字在 merge 前不能当主线真值。附带一条修假冲突判据：未提交的 `D AGENTS.md` 是生成物，按脏工作区处理即可。
6. **`narrative-brief` 11-30 = NEW**（sha256 变，已推送）。主题仍是 BTC 59–60k 极端恐惧 + ETF 流出、HYPE/Hyperliquid 机构叙事。

### 预算处置

编辑中新增长行后一度超预算 945 字节、三行超 300 字符 → 收线到 **8,170 字节 / 46 行 / 无超长行**（预算 8,192）。手法：发现层三行压成「判据短句 + 指针」，行情快照 detail 落 `market-context`，lessons 相例行删去已归档例子。索引三行原地扩写（中途误合并两行，已发现并修回）。`stamp` 已跑，watermark 推到 2026-11-30。

## Summary

- **修改文件**：`memory/MEMORY.md`（基线 / PR 队列 / 三条发现层行 / 新增行情与叙事两行 / 数行 Lessons 收线）、`memory/topics/lessons.md`（arxiv 第 61 轮子条 + timestamp）、`memory/topics/ops-plumbing.md`（新增 11-30 整节 + timestamp）、`memory/topics/github-radar.md`（timestamp）、`memory/topics/index.md`（三行扩写并修复误合并）、`memory/logs/2026-11-30.md`（新增 `### memory-flush` 节）、`memory/memory-flush-state.json`（stamp）。
- **未新建 topic 文件**，故无 orphans；`market-context.md` / `defillama-radar.md` 未改（后者已自写第 35 轮）。
- **后续待办（延续，未处理）**：`scan.py:301` 四态缺陷（第 15 次）、`dropped.json` 缺 `term`（第九轮）、`dirsections.md` 的 `具身安全` 加格（第六轮）+ `days:90` 补历史、`aeon.yml` droid 注释、health issue 死线程清理、worktree 遗留物清理。
