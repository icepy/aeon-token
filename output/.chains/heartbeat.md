## 心跳巡检报告 · 2026-12-14 01:17 UTC

**`HEARTBEAT_OK · STATUS_PAGE=OK`** — 无当前故障，未发通知。

### P0 — 失败与卡死技能

- 无启用技能处于 hung / stuck 状态，全部技能最新一跑均有终态结论。
- **`heartbeat` 自身 00:30 槽被 30 分钟上限砍掉**：`hivemindos: timeout`、exit 124（超时槽不 failover，等于净丢一次跑 —— 没有状态页、没有日志、没有推送）。本轮即补跑，`consecutive_failures` 归为 1，成功率 91%。按自指规则不染页面。
- 旧账残值 `price-alert`(5 c.f.) / `onchain-monitor`(4) / `token-movers`(3) 仍 failed，但 `enabled: false`、末次 dispatch 停在 10-25 ⇒ 不入 P0。

### P1 — PR 与 issue

- **开放 PR = 0**。12-12 的 `arxiv-radar` 降频 PR #34 已合并，无停滞项。
- 开放 issue = 9，全为 `health:` 机器线程，无 label、无 urgent（新增 #35 `health: picks-tracker`）。

### P2 / P3

- `MEMORY.md` 无未勾项。
- 全部启用技能 `last_success` 均在 2× 间隔内（`aeon-update` 6.6d < 14d）。`tx-explain` / `investigation-report` 为按需触发，无状态条目属正常。

### 数据读数

| 技能 | 最近成功 | 成功率 | 判定 |
|---|---|---|---|
| `defillama-radar` | 12-14 00:53Z | 96% | 第 49 轮，可报 0（按铁律未发） |
| `digest` | 12-14 00:20Z | 67% | RSS 5 主项已发 |
| `defi-overview` | 12-13 23:39Z | 51% | 贴 chronic 门槛未跌破 |
| `token-pick` | 12-13 12:56Z | 50% | 同上，最新一跑成功 |

- 自检：heartbeat `last_success` 12-13T00:33Z ≈ 24.7h < 36h ⇒ 不触发。
- Token pulse：最新 `token-report` 为 2026-10-24，超 24h ⇒ 渲染 `_No recent token data_`。

### 状态页

`docs/status.md` 已整体重写（非追加）：**Overall 🟢 OK**、`Updated: 2026-12-14 01:17 UTC`、`Next scheduled run: narrative-brief at 10:00 UTC`，12 个技能全列，`tx-explain` 显示 not yet run。

## Summary

- 执行了 `heartbeat` 的 ambient 分支（`${var}` 为空），未跑 priority brief。
- 重写 `docs/status.md`：整体 🟢 OK，无 🔴/🟡 项。
- 追加 `memory/logs/2026-12-14.md` 的 `### heartbeat` 条目（`mode: ambient`，含 `STATUS_PAGE=OK`）。
- 通知未发 —— 唯一异常是 heartbeat 自身超时，自指不告警，且该签名 12-11/12-12 已报过（dedup）。
- 后续：若 heartbeat 下一槽（12-15 00:30Z）再被 1800s 砍掉，`consecutive_failures` 将升至 2，届时需改从 `gateway.provider: hivemindos` 的模型上限或 skill 时长上找原因，而不是当单技能回归处理。
