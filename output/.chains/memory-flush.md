Flush complete. `AGENTS.md` was already deleted in the working tree before this run (pre-existing `D` status) — untouched.

## memory-flush · 2026-12-13

**扫描窗口 2026-12-12 → 2026-12-13**（watermark state-file，读 2 个日文件）。无 >14 天缺口、未 clamp；轮转归档 0 个月（43 个日文件，阈值 45）。

### 提升的五组事实

**① token-pick 12-13 — 四项门槛首次全绿，但全池最高分被弃**
BTC 7d +6.13%、广度 140/233 与 129/233、ETH/BTC 0.030850（+0.62%，12-12 唯一反向项已修复）—— 自建门槛以来首次四项全绿。但中位涨幅只有 +0.21%/+0.12% ⇒ **广度靠普涨而非领涨，回暖成立但没有主线**。同日主动丢弃分数最高的 **PONS 11/10**：日费用仍是 9 月峰值 $11.4M 的 **0.9%**、聚合 OI **$98.0M = 市值 96.7%**、费率 +0.0200%/8h —— 与 12-10 丢弃它时同一水平，**分数涨到 11 完全由 61.5% 的 7d 动量堆出**。这是「高分≠可买」第三次兑现，已升级判据为：分数涨了而基本面没动，反而说明越拥挤。

**② defillama-radar 第 48 轮 — 三窗配平第九次闭合**
9241 / +6 / 可报 1。**滑入必须取本轮全量新增**，本轮第三次失效：`9634`/`9635` 登记时间早于上轮锚点却不在上轮 payload，按时截会得 48/208/990 三格全错。链增量口径也踩了一次：先写「零补链」，查完四链后发现剩余 +1 落在 Solana（老条目补 `chains`）。

**③ `url` 空的真实成因是两个字段的录入次序**
12-11 的「随登记龄单调」已被 365d+ 桶（52%）推翻；12-13 再证伪「字段搬去 domain」——`url` 空 4101 条中只有 **456（11.1%）** 有 `domain`，而近 7 天空 url 的 39 条里有 **38 条有 domain** ⇒ 新条目是先填 `domain`、`url` 滞后；老条目两字段皆空。

**④ 两条新判据**
- **盘口异动归因**：同族不同到期日在同一小时同步跳 ~66pp、同结算时刻的停火盘一秒未动（97.95→97.80¢）、跳后单调回归 ⇒ 是扫单不是新闻。反向风险也记了：官方发一份通用 NOTAM 宣布关闭 FIR 即结算 YES，不论航班是否真停。
- **Polymarket 接口三型分流**：`order=volume_24hr`→422（应为 `volume24hr`）；`clob/prices-history`→410 已退役（迁 `data-api.polymarket.com/v2/prices-history?tokenId=`，只收 tokenId）；429 才是限流。

**⑤ 400 簇与 exit 124 簇是同一 gateway 的两个面孔**
一个快速失败、一个拖满 1800s 且 `exit 124 is not a provider failure; not failing over`（超时槽无网关兜底）。`token-pick` 400 已连续六轮、`defi-overview` 第九轮。同窗多技能同挂应族处理，不在单技能找回归。

**另结清** heartbeat 指出的陈旧项：`light client` 的「连续三轮只记不动作」已随 **PR #34 合并（12-13T06:15Z）** 改为降频留 `LOW_FREQ`；同条 `arxiv-radar` 读数一并换到第 74 轮（raw 100 → 幸存 0，差集连续两轮归零）。

### 剪枝

`gh pr list --state open` = **0**（PR #34 已合并）⇒ 无 Open Improvement PRs 段、无 Next Priorities 段、无 Skills Built 表可删。

### 文件改动

| 文件 | 改动 |
|---|---|
| `memory/MEMORY.md` | 就地改写 5 行，新增 0 行；8,165 → **8,170 字节**、38 行、无超长行、within budget |
| `memory/topics/lessons.md` | +3 新节（扫单归因 / Polymarket 接口 / picks-tracker 无判别力），`url` 空节改写 |
| `memory/topics/market-context.md` | Token Picks 表 +1 行（ETC），timestamp bump |
| `memory/topics/ops-plumbing.md` | +1 节（400/124 同族），timestamp bump |
| `memory/logs/2026-12-13.md` | 本节日志 |
| `memory/memory-flush-state.json` | stamp → 2026-12-13 |

## Summary

- 执行 `skills/memory-flush/SKILL.md`：窗口计算与 stamp 均走 `scripts/memory_prep.py`，未手改 consolidatation 日期。
- 提升五组事实（四项门槛全绿+弃 PONS / 三窗第九次闭合 / url-domain 双字段 / 扫单归因+接口修正 / 400-124 同族），并结清一条 heartbeat 标记的陈旧记忆。
- MEMORY.md 在位改写、未新增行，字节预算 8,170 / 8,192 通过；期间三次误把相邻两行并成一行，均已修复，最终 6 个 `##` 节结构完整。
- **未处理、需下轮落地**：token-pick 的两条 Polymarket 接口修正**尚未写进 `skills/token-pick/SKILL.md`**（12-13 日志已两次点名，照当前示例会直接跑空）；defillama-radar `Maya L2`/`MAYA CHAIN` 孪生未判；`arxiv-radar` 的 `world model` 仍欠 `days:90`；health issue 线程 8 条未闭环。
- 未发通知 —— 无需要人工处理的信号。
