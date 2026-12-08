⚠️ 心跳：2 个已启用技能失败

## 🔴 心跳：两个已启用技能处于失败态

**`defi-overview`** - 12-07 23:52 UTC 失败（cf=**2**，成功率 51%）
- 错误签名：`Claude's response exceeded the 128000 output token maximum`
- 与 11 月那轮 7 连败同一族：单轮输出撞上限，非网关拒绝
- 12-06 23:11 曾成功 ⇒ 未恢复，`last_failed` > `last_success`

**`token-pick`** - 12-07 12:31 UTC 失败（cf=**3**，成功率 **25%**，4 跑 1 成）
- 错误签名：`hivemindos: 403 All target providers failed`
- 12-07 的 3 次失败（11:31 / 12:03 / 12:31Z）已由 memory-flush 记入日志；本轮新信号是 **cf 已到 3 的降级阈值且无恢复**

## 🟢 其余正常

- `defillama-radar` 12-08 00:06 第 43 轮成功（100%）
- `digest` 12-08 00:21 成功（50%，6 跑 3 成，未到 chronic 线）
- `arxiv-radar` 12-07 22:05 · `memory-flush` 12-07 18:04 · `aeon-update` 12-07 11:05 · `narrative-brief` 12-07 10:03
- 无 stuck、无 open PR；`picks-tracker` 12-07 09:37 启用、周日槽位，首跑 12-13 属预期

**状态页：🔴 DEGRADED**（`docs/status.md` 已重写）