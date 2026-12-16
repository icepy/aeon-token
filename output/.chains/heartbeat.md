⚠️ Heartbeat · arxiv-radar 三连超时

## 🔴 arxiv-radar 三连超时（当前唯一故障）

**12-15 三次调度全部撞满 30 分钟墙**：22:00 / 22:45 / 23:30 UTC，签名一致 `harness run exceeded --timeout 1800s` → `hivemindos: timeout` → exit 124。末次成功停在 12-14 23:32 UTC，`consecutive_failures=3`。

**判 hang，不判技能变重**：
- 三次 run 的 audit log 都只有 **138 字节** -- 零 tool call、零产出。300s 的活干不出 30 分钟的静默。
- arXiv 源本身此刻 **42ms 返 200**；上一成功轮（第 76 轮）**4 分 49 秒**跑完。
- `exit 124 is not a provider failure; not failing over` -- 超时槽位直接判死，无网关回退。

**不是 12-11 那种网关簇**：同窗口 `defi-overview`(23:30, 10min) / `defillama-radar`(00:00, 8min) / `digest`(00:15, 4min) 全绿。故障锁在 arxiv-radar 自己的派发窗口，不是全会话级。

**下一步看什么**：连败 3 次已过 `BREAKER_THRESHOLD=3`，今晚 22:00 槽应被熔断跳过（cooldown 360min），不再白烧 30 分钟。**判据分界 = 冷却后首次 probe 是否成功** -- 成功算一次性抖动结案；再超时则要动 skill（拆窗口 / 砍 90d 回补），不该继续等自愈。

## 🟡 defi-overview 单发 403（已自愈）

23:00 UTC 一次 `403 All target providers failed`（与 12-14 簇同签名），23:30 重跑成功。单次，不入 🔴。

## 其余

- PR **0**，Issue 9 条全 `health:` 机器线程、无 urgent、无 label。
- heartbeat 自检 last_success 12-15 00:34Z ≈ 24.0h < 36h，不触发。
- `price-alert` / `onchain-monitor` / `token-movers` 仍带 failed，但 `enabled: false`、10-25 起未派发，属结账记录。
- `docs/status.md` 已重写 → **DEGRADED**，Next: narrative-brief 10:00 UTC。