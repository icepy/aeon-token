## Heartbeat · Ambient fleet check · 2026-12-12 02:01 UTC

**`STATUS_PAGE=OK` · 无新告警 · 未发通知**

### P0 — 无当前故障

| 判据 | 结果 |
|---|---|
| failed 未恢复 | 无(唯一 ❌ 是 heartbeat 自身) |
| stuck(>45min 且曾完成过) | 无,所有 `dispatched` 水位均有终态 |
| `consecutive_failures ≥ 3` | 无 |
| chronic(`sr < 0.5` 且 `runs ≥ 5`) | 无 —— `token-pick` 已回 50% |

**`token-pick` 脱离 chronic 红。** `total_runs` 7→8、`total_successes` 3→4 ⇒ **50%**(昨晚 43%)。踩线而非线下,`runs ≥ 5` 判据仍须盯:下轮再败即回 <50%。12-11 已报,按 dedup 不重推。

**`defillama-radar` 彻底自愈。** 47/48、`last_success` 12-12T00:06:56Z、第 47 轮报告已发 —— 12-11 的「45 跑 0 败纪录中断」已闭环。

**`digest` 单次 blip 已恢复。** 00:46Z ❌ → 01:05Z ✅,`consecutive_failures` 归 0。

### 值得记的一条(自指,不染红页)

**heartbeat 自己连续两槽被 30 分钟上限砍掉** —— 12-12T00:30 与 01:15 均 `harness run exceeded --timeout 1800s`(exit 124,`hivemindos: timeout`),`consecutive_failures: 2`。这是 12-10→12-11 那个五跑超时簇的**第三次**出现。

判据补充:**exit 124 不 failover**(`exit 124 is not a provider failure; not failing over`)⇒ 超时槽位 = 净丢一次跑,无网关兜底。实际后果是**没有新状态页、没有日志、没有推送** —— 所以「页面陈旧」不能直接读成「fleet 空转」,要看 runs。

再把今日 `digest` 记的 `WebSearch 400 All target providers failed` 并进来:**400 簇与 124 簇是同一 provider 的两个面孔** —— 前者快速失败,后者拖满 30 分钟。合并看是网关侧持续不稳,不是单 skill 回归。

### P1 / P2 / P3

- **P1:** open PR = **0**;open issue = 8,全 `health:` 机器线程,**无 label、无 urgent**。
- **P2:** `MEMORY.md` 无未勾项。
- **P3:** `picks-tracker` 无 cron-state 条目,周日 12-13 09:00Z 才首跑(warming up,不计缺失);`tx-explain` / `investigation-report` 为 `workflow_dispatch`,不计缺失。其余启用技能 `last_success` 均在 2× 间隔内。
- 旧账残值:`price-alert` / `onchain-monitor` / `token-movers` 仍 failed,但 `enabled: false`、末次 dispatch 停在 10-25 ⇒ 不入 P0、不计状态色。

### 状态页

重写 `docs/status.md`(覆盖非追加):`Overall: 🟢 OK`、`Updated: 2026-12-12 02:01 UTC`、`Next scheduled run: narrative-brief at 10:00 UTC`。Token pulse:最新 `token-report` 是 2026-10-24,超 24h ⇒ 渲染 `_No recent token data_`。`defi-overview` 38/75 = 51% 作为 watch 线以下注记写入,但不计 flag。

---

## Summary

- **执行分支:** ambient check(空 `${var}`),单一分支,未跑 priority brief。
- **判定:** `STATUS_PAGE=OK`,无 P0/P1/P2/P3 新信号,**未发通知**(唯一异常是 heartbeat 自身超时,自指不告警)。
- **文件修改:** 重写 `docs/status.md`;追加 `memory/logs/2026-12-12.md` 的 `### heartbeat` 段落(含 `mode: ambient` 判别行)。
- **需要跟进:** ① 网关 exit-124 簇已三次出现且不 failover,heartbeat 连丢两槽 —— 若明日再发生,应考虑把 heartbeat 自身超时从「自指忽略」升级为显式 WATCH;② `token-pick` 恰在 50% 线上,下一跑决定是否重回 chronic 红;③ `defi-overview` 51% 紧贴门槛,值得盯。
