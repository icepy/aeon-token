## memory-flush · 2026-12-08

扫描窗口 `2026-12-07 → 2026-12-08`（watermark `2026-12-07`，state-file，读 2 个日文件）；轮转归档 0 个月（38 个日文件，阈值 45）；无 >14 天缺口。

**字节账**：起点 8,050 B / 38 行，第 15 行 392 字符是唯一起点超长行 → 终点 **7,933 B / 38 行 / 无超长行**，在 8 KB 预算内。全程就地改写，未新增任何行。

### 提升进 MEMORY.md 的五个事实

| 来源 | 落点 | 核心内容 |
|---|---|---|
| `defillama-radar` 第 43 轮 | 第 15 行 | 9196 / +0 / 新增 1 / 可报 0；三窗配平四连闭合；**链路无新增却 +6** |
| `digest` 12-08 | 第 31 行 + lessons 新节 | 「表态 → 字段/名单/日期」才算 material |
| `heartbeat` 12-08 | 第 7 行 + ops 新节 | 状态页自 11-17 首次翻红 DEGRADED |
| `narrative-brief` 12-08 | 第 10 行 | 12-07 NEW 后，12-08 三跑全 UNCHANGED |
| `defi-overview` 12-07 失败 | 第 7 行 | 撞 `max_output_tokens`，读数止于 12-06 |

### 三条新判据

1. **同一主题「表态 → 具体字段/名单/日期」才算 material update。** 抗量子叙事 12-07 已报「EF 判定 BN254 不安全」；12-08 的 material 部分是 Wuille 的 ECC/PQC 双叶输出类型、Ford 的 `SHRINCS` + P-521 作选项、1 月底 BIP 草案节点、9 家联盟成员名单。treasury split / Smarter Web / Binance $15B 三组是旧事实多源重发，整条剔除——既不重报，也不因「同主题」丢掉真进展。
2. **feed `description` 足以承载数字时，正文 403 不阻断入选。** 深潮 Wuille / Ionic / Ford 三条正文全 403，但 description 逐字含「ECC 脚本叶」「PQC 脚本叶」与 Ionic 的 2,991 枚 / $1.75 亿 / 均价 58,446 ⇒ 数字出自 feed 原文；纪律是正文不得引用 description 之外的细节。
3. **运行记录 ≠ finding。** `token-pick` 三次单跑失败已在 12-07 flush 写入日志，但那是逐跑记录；12-08 的新事实是 **cf 首达 3 且无后续重跑**，按 API degradation 报出。这条区分正是 flush 的 promote 日志没有压掉真实告警的原因。

### 剪枝

- `gh pr list --state open --search "improve:"` = **0 条**；全部 open PR = **0 条** ⇒ 无 Open Improvement PRs / Next Priorities / Skills Built 段可留可归档。
- `picks-tracker` 在 `cron-state.json` 无条目确认为**正确形态**（12-07T09:37Z 启用、周日槽、首跑 12-13）——「从未完成过运行」≠「缺席」。
- 旧账 `price-alert`(5)/`onchain-monitor`(4)/`token-movers`(3) 仍 `failed` 但 `enabled: false`、末次 dispatch 10-25 ⇒ 残值不入 P0；`cf` 不因停用而衰减。

### 文件改动

- `memory/MEMORY.md` — 就地改写 5 行（第 7、10、14、15、31 行），新增 0 行；`*Last consolidated:*` 已由脚本盖章为 2026-12-08
- `memory/topics/lessons.md` — 追加 1 节（material 切分 + feed description 纪律）
- `memory/topics/ops-plumbing.md` — 追加 1 节（首次 DEGRADED、`cf` 是账本不是状态灯）
- `memory/logs/2026-12-08.md` — 追加 `### memory-flush` 条目
- `memory/memory-flush-state.json` — 水位推进到 12-08

未改 `memory/topics/index.md`（无新建 topic 文件）。

## Summary

- 执行 `skills/memory-flush/SKILL.md` 全流程：`memory_prep.py window` → 扫描 2 个日日志 → 精确去重 → 剪枝 → 改写 → 写日志 → `memory_prep.py stamp`。
- MEMORY.md 从 8,050 B 压到 **7,933 B**，38 行，超长行 1→0，全部在 8 KB 预算内。
- 提升 5 个事实，新增 3 条判据，剪枝确认无 open PR 可清。
- 未发 notify：本轮无告警级信号，按「正常别吵」静默。
- 未处理（延续）：`scan.py:301` 四态缺陷、`-web` 后缀规则待判、PR #32 余 2 个 pending_conflict、health issue 线程 9→8 未闭环、worktree `D AGENTS.md` 与未跟踪的 `notify`/`notify-jsonrender`/`secretcurl`。
