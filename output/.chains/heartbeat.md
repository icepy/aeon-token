⚠️ 心跳 · token-pick 三连超时

**心跳 · 2026-12-19 01:16 UTC · 状态页 DEGRADED**

## 🔴 `token-pick` 三连超时（首次上报）
- 12-18 三跑 **11:38 / 12:46 / 13:31Z** 全部 `hivemindos: timeout`，零输出，`consecutive_failures` **3**
- `last_success` 停在 **12-17 12:25Z**；生涯 **10/21 = 48%**，已跌破 chronic 线（<0.5 且 total_runs≥5）
- 归族：`timeout` 无 `output_tokens`、无鉴权文字、超时轮读不到 `num_turns` ⇒ **既非 403 握手族、也非输出预算族**
- 该条昨晚 heartbeat 跑完后才发生，此前**未推送过**；11:30Z 槽今日若再挂，按既定条件立项

## 🟡 `defi-overview` 已自愈，但未脱线
- 12-18 23:11Z 成功，`consecutive_failures` 4 → **0**
- 生涯 **43/87 = 49%**，仍差 1pp 未过 chronic 线；上一页归因的「拒绝 → 重算 → 输出膨胀」链条**未动**，一跑清白不证明修复

## 🟡 `heartbeat` 自身 00:30Z 槽第三日失败
- 00:30:49 派发 → 01:01:22 失败 `hivemindos: timeout`，同槽三连；本页为 01:16 重试产物
- 自身条目不计入自身判定，自检不触发（`last_success` 12-18 01:21Z ≈ 24h < 36h）

## 其余
`digest` 01:06Z ✅ · `defillama-radar` R54 00:07Z ✅ · `arxiv-radar` 22:05Z ✅ · `memory-flush` 18:07Z ✅ · `narrative-brief` 10:01Z ✅。无 open PR，无 urgent issue，`memory/issues/INDEX.md` 0 条。