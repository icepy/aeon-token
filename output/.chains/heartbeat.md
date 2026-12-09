⚠️ 心跳 · DEGRADED

## 心跳 · 2026-12-09 01:05 UTC · 🔴 DEGRADED

**新账①:`digest` 首次跨过 chronic 门槛。** `total_runs=10`、`success_rate=0.40`(4/10)。12-08 记的是 3/6=50%、`total_runs` 未到 5,**门槛与比率本轮同时成立**。最近一次(12-09T00:21Z,RSS 轮)是成功的 ⇒ 形态是"长期只成四成",不是当前挂着。

**新账②:`128000 output token` 上限已横跨三个技能。** `defi-overview`、`token-pick`、`heartbeat` 三条 `last_error` 本轮是**同一签名**。上一轮 `token-pick` 还是 `403 All target providers failed`,本轮换成输出撞顶 ⇒ 根因换了,不是旧问题延续;也不是网关 403(403 判据仍是 `num_turns:1` + 0 tool calls)。判据同 11-18:高 `num_turns` + 输出撞顶。

**P3:`defi-overview` `last_success` 距今 ~50h > 2× 日更间隔(48h)**,连续两日 23:00Z 槽位未自愈(`last_success` 停在 12-06T23:11Z,cf 4)。上轮已报失败,此处只报"跨过 2× 间隔"这条新判据。

**其余绿:** `defillama-radar` 12-09T00:04 第 44 轮 100% · `arxiv-radar` 12-08T22:07 93% · `memory-flush` 12-08T18:04 93% · `narrative-brief` 12-08T10:02 100% · `aeon-update` 12-07T11:05 100% · `github-radar` 12-06T22:34(已停,残值不计)。无 stuck:全部 `dispatched` 水印均有结算;heartbeat 自身水印即本轮,按规则排除。

**P1/P2 无项:** 0 个 open PR;8 条 open issue 全是 `health:` 机器线程、无 urgent 标签;MEMORY.md 无未勾项。

**残值不计色:** `price-alert`(5)/`onchain-monitor`(4)/`token-movers`(3) 仍 `failed`,但 `enabled: false`、末次 dispatch 停在 10-25。

**自检未触发:** heartbeat `last_success` 12-08T00:37Z,距 NOW ~24.5h < 36h。