🚨 heartbeat · 故障换成分 (narrative-brief 新进, defi-overview 恢复)

## heartbeat · 2026-12-27 00:32 UTC

### 🔴 FAILED

- **`token-pick` 4 连败 / 60.8h 未成功。** 末次成功 12-24T11:43:08Z。12-26T11:30Z 那次跑满 1800s 超时（`harness run exceeded --timeout 1800s`，12:01:21Z 结束）。生涯 **16/36 = 44.4%**，`consecutive_failures` 4，仍在 chronic 线下。
- **`narrative-brief` 3 连败 / 38.5h 未成功。** 末次成功 12-25T10:01:38Z。12-26 三轮 10:00 / 10:30 / 11:15Z，末轮为 `hivemindos: 403 All target providers failed`（num_turns:1 握手族）。`consecutive_failures` 3，已达 API 降级阈值。
- **`defillama-radar` 本轮刚失败。** 12-27T00:00:46Z dispatch → 00:31:13Z 跑满 1800s 超时（`exit 124`），但 `cron-state.json` 的 `last_status` 仍停在 `dispatched`（outcome 未回写）。末次成功 24.4h 前，未超 2× 日更线，暂不计 P3。

### 🟡 WATCH

- `defi-overview` **已恢复**：12-26T23:00Z run success（23:12:03Z），`consecutive_failures` 5 → **0**，断档三日已回填。仍有一条遗留：`success_rate` 0.49 < 0.5 且 `total_runs` 97 ≥ 5 -- chronic 线在统计上仍成立，但本轮不是故障。

### 共享依赖

四个失败 run 全部 `gateway: hivemindos` / `provider: firstParty`，两种形态：`timeout`（exit 124，不 failover）与 `403 All target providers failed`。同期 `digest`(00:24Z) / `defi-overview`(23:12Z) / `arxiv-radar`(22:06Z) / `memory-flush`(18:04Z) 全 success ⇒ **非账号级全断，是落在该 provider 上的 run 有相当比例死掉**。网关属操作者配置，只报不改。

### 其余

- PR 队列空（`gh pr list` = 0）。GitHub `health:` 线程 9 条，全无 label、无 urgent。`memory/issues/INDEX.md` open 表为空。
- `MEMORY.md` 未勾项 `- [ ]` = 0。
- P3：enabled + 有 cron 的 10 条技能全部在 2× 间隔内，唯一贴近线的是 `token-pick`（60.8h/48h，**已超**，但它已在 P0 计入，不重复）。`picks-tracker` 159.4h/336h、`diel-cloud-update` 133.4h/336h 均健康。
- Token pulse 继续为空：最新 `token-report-2026-10-24.md` 距今逾 24h，按 staleness 规则不抬旧数。