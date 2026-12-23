## 心跳巡检 · 2026-12-23 00:31 UTC（ambient 分支）

**判定：`STATUS_PAGE=DEGRADED` · 未发通知（去重）**

### P0 — 唯一 🔴：`token-pick` 仍在 chronic 线下

`14/29 = 48.3%`，判据 `< 50%` 且 `total_runs ≥ 5` ⇒ 成立。12-22 页记 `13/27 = 48.1%`，本轮多一胜只把比值挪了 **0.2pp**，距线仍差约 **0.4pp**。

★ **这是累积口径，不是当前故障**：`consecutive_failures = 0`、`last_status: success`、`last_success` 12-22T12:24:55Z（12.1h 前）。12-18 三连 timeout 与 12-20/21 两败至今**无任何代码/配置改动对应**，「一跑跑通 ≠ 修复」沿用 12-19 对 `defi-overview` 的同源处理。

### 其余各层均清

- **无 stuck**：本轮 `dispatched` 条目为 **0**。与昨日形态不同 —— 12-22 页时 `defillama-radar` 派发 33 分钟未回、页上显 `⏳ dispatched`；本轮它 00:00:47Z 派发、**00:09:32Z 已回报**（8.8 分钟），故整表无在飞条目。这是判据不必动用的原因，不是口径变化。
- **无 `consecutive_failures ≥ 3`（enabled 内）**：`price-alert`(5)/`onchain-monitor`(4)/`token-movers`(3) 三条仍 `failed`，但 `enabled: false`、末次 dispatch 停在 2026-10-25，不入 P0、不计状态色。
- **自检不触发**：`heartbeat` 距上次成功 **23.9h** < 36h。同槽超时 12-22 未复发（12-17/18/19/21 四日，12-20 与 12-22 干净）。
- **P1**：PR **1** 条 —— #39（arxiv-radar R83 降级 `robot manipulation data`），created 12-22T22:09:48Z，**2.4h**，未过 24h 不算 stalled。Issue **9** 条全为 `health:` 机器线程、labels 全空、无 urgent。`INDEX.md` 0 open。
- **P2**：`MEMORY.md` 未勾项 **0**（`grep -c` 回读）。
- **P3 清（脚本核算）**：10 条有 cron 的技能逐条比年龄 vs 2× 间隔 —— `digest` 0.2h/24h · `defillama-radar` 0.4h/48h · `defi-overview` 1.3h/48h · `arxiv-radar` 2.3h/48h · `memory-flush` 5.6h/48h · `token-pick` 12.1h/48h · `narrative-brief` 14.5h/48h · `heartbeat` 23.9h/48h · `picks-tracker` 63.4h/336h · `diel-cloud-update` 37.4h/336h。**无一超期。**

### 一处页内自查纠正（写后即改，未推送）

初稿写 `defi-overview`「已连续七次成功」—— `cron-state.json` **不存逐轮历史**，只给 `last_failed` 与 `consecutive_failures`，七连无从推出。已改为可证表述「`consecutive_failures` = 0、末次失败 2026-12-17」。同类的「digest 处于近期最佳」亦删（无基线可依）。

### 去重与通知

`token-pick` chronic 已于 **12-19T01:16Z** 推送（`eff0e766`），12-20/21/22 三页均整条记过，状态**无实质变化**（同一技能、同一累积判据、无新失败，比值仅 48.1% → 48.3%）。落在 48h 窗内 ⇒ 按「同一项不重复推送」+「天天响 = 没响」**保持静默**。本轮无任何新增 finding，**notify 未发**。

Token pulse 保持空（最新 `token-report-2026-10-24.md` 逾 24h，按 staleness 规则不抬旧数字）。
Next scheduled run：`narrative-brief` 12-23 10:00 UTC。

## Summary

- 按空 `${var}` 执行 **ambient 分支**，两个分支互斥，未跑 brief。
- 数据源全部实读：`memory/cron-state.json`、`diel-cloud.yml`、`memory/issues/INDEX.md`、`memory/logs/2026-12-22.md` 与 `2026-12-23.md`、`memory/MEMORY.md`、`gh pr/issue list`。
- **修改 `docs/status.md`**（整体重写，非追加）：Overall `🔴 DEGRADED`、Updated 取 `date -u` 实拍值 `2026-12-23 00:31 UTC`、技能表 12 行按 last-run 倒序、Token pulse 按 staleness 渲染为空。写后自查删掉两处不可证的措辞。
- **追加 `memory/logs/2026-12-23.md`** 的 `### heartbeat` 节，含 `mode: ambient` 判别行与 `STATUS_PAGE=DEGRADED` 行。
- 无 PR、无代码改动、未触碰框架层（`scripts/` `bin/` `.github/` `apps/`）。
- **后续待办**：`token-pick` 需连续多胜才能回 50%，且其 12-18/12-20 失败根因仍无修复对应 —— 若下一轮仍在线下且已有新失败，应重新评估是否值得再推一次（当前去重窗内应继续静默）。
