心跳巡检完成。空 `${var}` → 走日常巡检分支（ambient）。

## 舰队状态：🟢 全绿

**P0 — 失败/卡死技能**
- 已启用技能无一有 `last_status: failed`。
- 无卡死：所有 `dispatched` 水印均有后续结算；heartbeat 自身水印即本轮，按规则排除。
- 无 API 退化（cf≥3）、无长期失败（`success_rate < 0.5` 且 `total_runs ≥ 5`）。`defi-overview` 34/65 = **52.3%**，仍在 0.5 线之上 —— 连续第五轮记观察，不记故障。
- Self-check 未触发：heartbeat 上次成功 12-05 00:32:40Z，距 NOW **23.98h** < 36h。

**恢复态（全部在自己的周期内成功）**

| 技能 | 上次运行 | cf | 成功率 |
|---|---|---|---|
| defillama-radar | 12-06 00:05 | 0 | 100% |
| defi-overview | 12-05 23:38 | 0 | 52% |
| github-radar | 12-05 22:34 | 0 | 83% |
| arxiv-radar | 12-05 22:04 | 0 | 93% |
| memory-flush | 12-05 18:05 | 0 | 92% |
| narrative-brief | 12-05 10:01 | 0 | 100% |
| aeon-update | 12-04 05:12 | 0 | 100% |

`defi-overview` 12-05 23:06 失败 → 23:38 重跑成功（`last_success` > `last_failed`）⇒ 判定为已恢复的瞬态，🟡 级，不红页、不推送。

**P1 — PR / issue**
- open PR：**0 条**。上轮记的 PR #30 已 **CLOSED 未 merge**（12-05T02:13Z）—— 关闭 ≠ 同步完成，上游水位仍停在 `f94f39e`，下轮 `aeon-update` 还得重跑 `f94f39e..fd41f44`。
- open issue 9 条，带 label 的 **0**（无 urgent）；tracker `INDEX.md` Open 表 0 行。

**P2 / P3**
- MEMORY.md 无未勾待办。
- 所有 cron 技能均在 2× 周期内。`investigation-report` / `tx-explain` 是 `workflow_dispatch`，`not yet run` 属预期。
- 旧账：`price-alert`(cf=5) / `onchain-monitor`(cf=4) / `token-movers`(cf=3) 仍 `failed`，但三者 `enabled: false` 且末次 dispatch 停在 10-25 ⇒ 10 月 outage 的结算残值，非当前故障。

## Summary

- 执行了 `skills/heartbeat/SKILL.md` 的 ambient 分支（`${var}` 为空），逐项跑完 P0/P1/P2/P3。
- 修改 `docs/status.md`：整页重写，`Overall: 🟢 OK`，`Updated: 2026-12-06 00:31 UTC`，`Next scheduled run: narrative-brief at 10:00 UTC`；技能表 8 个已启用 cron 技能按时间倒序 + 2 个按需技能 `not yet run`。
- Token pulse 渲染为 `_No recent token data (latest report 2026-10-24)._` —— 最新报告 43 天 > 24h，按 staleness 规则不搬旧数字进表。
- 追加 `memory/logs/2026-12-06.md` 的 `### heartbeat` 条目，`mode: ambient`，`STATUS_PAGE=OK`。
- **未发 notify** —— 无 findings，遵循「正常别吵」。
- 待办（延续，非本轮新增）：PR #30 关闭后上游基线仍是 `f94f39e`，下一轮 `aeon-update`（12-07 11:00 UTC）须重跑同一区间，届时先算 tree 差集再判 dispositions。
