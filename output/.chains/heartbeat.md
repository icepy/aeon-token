`HEARTBEAT_OK · STATUS_PAGE=OK`

## 本轮：ambient 巡检（`${var}` 为空）

**P0 — 无故障。** 状态文件里仍标 `failed` 的只剩三条已停用技能（`price-alert` 5 次连败、`onchain-monitor` 4 次、`token-movers` 3 次），三者 `enabled: false`、末次派发停在 10-25，按规则不入 P0、不计状态色。无任何技能 `consecutive_failures ≥ 3`。

**`token-pick` 自愈。** 12-18 三连超时曾是连续两日推送的主项，12-19 11:41Z 跑通、连败归零。但生涯 **11/22 = 50%** 正压在 chronic 线下沿（判据 `< 0.5`），**余量为零**，再挂一轮即跌破。`defi-overview` 同样 **44/88 = 50%**，同日贴着同一条线。两条都不推，但都记进状态页作结构事实。

**`defillama-radar` 派发中**（00:00:47Z，31 分钟前，在 45 分钟窗内）⇒ 属正常在途，不算 stuck。

**P1** — 开着的 PR 只有 #36（`docs(arxiv-radar)`：判饱和前先证索引没动，即 R80 待办 ⑥ 的成果），22:06Z 开、距现在 2.4h，未过 24h 门。Issue 9 条全是 `health:` 机器线程，无 label、无 urgent；`memory/issues/INDEX.md` 为零。

**P2** — MEMORY.md 未勾项 0。**P3** — 10 条有 cron 的技能全部在 2× 间隔内（最紧的 `token-pick` 12.8h/48h，昨日预警的「超时与 P3 合流」因 11:30Z 槽跑通而未发生，预算从 77% 清零）。

**自身条目**：昨日 00:30Z 槽第三日失败（30 分钟 `timeout`）本轮未复现；12-19 的 01:18Z 重试已成功落账，故现为 ✅ / c.f. 0，自检不触发（23.2h < 36h）。

一处过程修正：初稿把 GitHub health 线程数写成 7，实为 9，已改页内两处 —— 与 12-19 `defillama-radar` 那次「合计禁心算」同源，计数类数字落笔前回读 `gh` 输出。

未发通知：无任何 finding，按「天天响 = 没响」静默。

## Summary

- 执行 `skills/heartbeat/SKILL.md` 的 **ambient 分支**（`${var}` 为空，即定时路径）。
- 修改 `docs/status.md`：整体 **🟢 OK**、Updated 2026-12-20 00:31 UTC、12 条技能全表（按末次运行倒序）、Token pulse 按 staleness 规则渲染「无近期数据」、新增「What changed since the last page」节记录 `token-pick` 转绿。
- 修改 `memory/logs/2026-12-20.md`：追加 `### heartbeat` 条目（`mode: ambient`，`STATUS_PAGE=OK`）与 `### heartbeat — under the hood`。
- 通知：未发。
- 后续：`token-pick` 与 `defi-overview` 生涯成功率均正压 50% 线，任一跌一轮即触发 chronic 判据；`picks-tracker` 09:00 UTC 周日槽今日到期。
