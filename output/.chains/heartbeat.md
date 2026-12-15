⚠️ Heartbeat · memory-flush 网关 403 三连挂

## 🔴 P0 - memory-flush 连续三次失败

`memory-flush` 12-14 三轮全挂（18:00 / 18:45 / 19:30 UTC），`consecutive_failures: 3`，最后一次成功停在 **12-13 19:37 UTC**，此后未恢复。

**错误签名统一**：`hivemindos: Failed to authenticate. API Error: 403 All target providers failed.`（`num_turns: 1`、0 tool calls、`duration_api_ms ≈ 1900` - 是网关握手就挂，不是技能跑错）。

**这不是技能本身的问题。** 同一窗口内 403 集群打穿了多个技能：
- `digest` 48h 内 6 跑 5 挂（12-14 12:15 / 13:00 / 13:30）
- `token-pick` 48h 内 5 跑 3 挂（12-14 11:30）

两项**现已自行恢复**：`digest` 12-15 00:17 成功、`token-pick` 12-14 12:28 成功，`consecutive_failures` 均归 0。12-14 22:00Z 之后调度的技能（`arxiv-radar`、`defi-overview`、`defillama-radar`）全部正常 ⇒ 网关已恢复。

**`memory-flush` 只是没赶上恢复后的槽位。** 下一次调度 **今日 18:00 UTC**，按当前网关状态应自愈。若无人工介入的必要，**只需盯今晚这一槽**：再挂就说明不是网关而是技能自身，需要单独查。

---
STATUS_PAGE=DEGRADED（`memory-flush` c.f.=3 命中 API 降级线）