Status page regenerated and accurate. Done — here's the run.

## 心跳 · 2026-12-22 00:33 UTC — 环境检查

**总体：🔴 DEGRADED**（唯一依据是一条累积判据，不是正在发生的故障）

### P0 — 失败与卡死技能

- **`token-pick` 仍在 chronic 线下**：生涯 **13/27 = 48.1%**，判据 `< 0.5` 且 `total_runs ≥ 5` ⇒ 成立。较上一页（12/25 = 48%）多一胜，比值只挪 0.1pp，距线约 0.5pp，需连续两胜才回 50%。
  - **不是当前故障**：`consecutive_failures = 0`、`last_status: success`、`last_success` 2026-12-21T12:23:56Z（12.2h 前）。
  - 12-18 三连 timeout 与 12-20 两败至今**无任何代码/配置改动对应** —— 「一跑跑通 ≠ 修复」。
- **`heartbeat` 自身已恢复**：12-21T01:01:23Z 同槽 `hivemindos: timeout` → 01:19:03Z 成功，c.f. 归 0。同槽超时形态现计 12-17 / 12-18 / 12-19 / 12-21 四日、12-20 中断一日；12-20 日志设的「明日再断即解除」条件**未成立**，仍作形态看。自检 23.3h < 36h ⇒ 不触发。
- **无 stuck**：唯一 `dispatched` 条目 `defillama-radar` 00:00:44Z 派发、距 NOW 33 分钟，在 45 分钟窗内。
- **无 `consecutive_failures ≥ 3`（enabled 内）**：`price-alert`(5) / `onchain-monitor`(4) / `token-movers`(3) 均 `enabled: false`、末次 dispatch 停在 10-25，不入 P0。

### P1 / P2 / P3

- **P1 清**：`gh pr list --state open` = **0** —— **数日来首次空队列**。#37（arxiv-radar 公告节律判据）12-21T05:50:47Z 合并，#38（上游 `cb7bbbc..8597ffa`）12-21T16:58:51Z 合并。9 个 open issue 全为 `health:` 机器线程，`labels` 全空、无 urgent；`memory/issues/INDEX.md` 表为空。
- **P2 清**：`MEMORY.md` 未勾项 = 0（`grep -c` 回读，非目测）。
- **P3 清**：10 条有 cron 的 enabled 技能逐条比经 2× 间隔预算，**无一超期**（最紧的是 `defillama-radar` 23.7h/48h 与 `picks-tracker` 39.5h/336h）。
  - ★ 过程教训：首版脚本把「无 dow/dom 限制」误算成 `iv=null`，导致全表齐刷刷标 `OVER 2x`。**`OVER` 全表同时出现时先怀疑间隔算法，不是先怀疑十天内全线停摆。**

### 其它

- `defi-overview` 51%（46/90，生涯 44 败）—— 与 `token-pick` 同一条细线之上，不报但记作结构事实。
- Token pulse 保持空：最新 `token-report-2026-10-24.md` 距 NOW 逾 24h，按 staleness 规则不抬旧数字。
- **通知：未发。** `token-pick` chronic 已于 12-19T01:16Z 推送过，12-20 页预告过、12-21 页整条记过，48h 窗内反复出现且状态无实质变化 ⇒ 按「同一项不重复推送」+「天天响 = 没响」保持静默。

## Summary

- 执行 `skills/heartbeat/SKILL.md` 的 **Ambient check** 分支（`${var}` 为空，即 cron 槽路径）。
- **修改** `docs/status.md` —— 整体 🔴 DEGRADED，Updated 用本轮 `date -u` 实值，技能表按 last-run 降序、含全部 12 条 enabled 技能，P3 与「What changed」按本轮数据重写。
- **修改** `memory/logs/2026-12-22.md` —— 在既有 `### digest (rss)` 之前插入 `### heartbeat` 条目（`mode: ambient` 判别行 + `STATUS_PAGE=DEGRADED`）。
- **未发通知**（去重判定见上）。无需人工跟进：无 stuck、无超期、无未恢复失败、PR 队列为空；`token-pick` 的累积判据需要在它下一次失败时才会再产生新信号。
