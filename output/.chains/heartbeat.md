⚠️ 🟡 Heartbeat · defi-overview 连败 2 轮

## 🟡 Heartbeat · 2026-12-01 00:31 UTC

**🟡 WATCH：`defi-overview` 连续第 2 轮失败**

- 11-30 23:45 dispatch → 12-01 00:16 失败
- `last_error`: `hivemindos: timeout`
- `consecutive_failures` = **2**，成功率 29/57 = **51%**（chronic 线 50% 之上）
- 上次成功 11-29 23:13。未到 🔴 门槛（需 cf ≥ 3），若今晚 23:00 那轮再失败即转 🔴。

**其余全绿**

- `defillama-radar` 第 36 轮 00:26 成功，cf=0
- `arxiv-radar` 22:10 · `github-radar` 22:37 · `memory-flush` 18:04 · `narrative-brief` 10:02 · `aeon-update` 11:04（本周周跑已完）
- 无 stuck / 无未解 dispatched 水印

**P1** PR 队列 1 条：#29（`aeon-update` 上游同步，11-30 11:03 开）- 不足 24h，无需动作。
**P2/P3** 无 flag。`price-alert` / `onchain-monitor` / `token-movers` 三条 failed 均为 `enabled: false` 的 10-25 旧账，非当前故障。

来源：`memory/cron-state.json` · `aeon.yml` · `gh pr list` / `gh issue list`