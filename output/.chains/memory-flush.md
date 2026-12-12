Memory flush complete.

## 本次 consolidate 的四个事实组

**1. token-pick：LTC 10/10 首次过基本面闸（12-12）**
四周来第一次高分不只是动量堆出来的。三条 PONS 症候逐条反向：台阶式推进（非两小时 +55%）、全流通 99.997%（非 13.6%）、负资金费率 −0.0156%/8h 且 OI 仅市值 0.56%（非 +0.127%、19× 现货）。新判据：三项同时成立，纯动量高分才进候选池。

**2. 门槛首次双项翻正，但结论只能是「信号成立」**
BTC 7d 由 −7.12% 转 **+7.58%**、广度 24h 由 60/232 到 **125/239**；唯一反向项 ETH/BTC **−1.44%**。且领头的是 LTC 这类 2 倍 beta 老币 ⇒ 资金在轮动到高 beta，不是全面 risk-on。判据：多判据门槛必须逐项列正负，汇总分不做好坏裁定。

**3. arxiv-radar 第 73 轮：`egocentric` 差集首次归零**
raw 与上轮逐字相同（104），但新收 1→0 ⇒ 旧判读「召回瓶颈稳定」须改写：瓶颈不是难捞，而是**捞到的都已在 `seen` 里**。判话题死活只能靠 maxpub（12-09，仍活）。加密侧靠 `RWA` 单点（上次 2026-10-26），是偶发不是趋势。

**4. defi-overview B3/B4 规则冲突第二次复现**
横盘日 B3（只含 TVL/量/稳定币）给字面 Risk-off，B4 全信号读 chop。缺主导维度（价格/广度）时普跌与横盘都会被误标。同节收拢 `.[-7]`→`.[-8]`（符号会反）与 CG `/global` 的 24h 字段与自身总量互斥（自算 +0.35% vs 字段 −3.58%）。

另补 digest 的 Hylo 事件判据：叙述单源（深潮 403）+ 数值双源（DefiLlama TVL −24.66%、hyUSD −67.9%）；`api.llama.fi/hacks` 索引只到 12-08 ⇒ **索引滞后 ≠ 事件不存在**。

## Summary

- 扫描窗口 `2026-12-11 → 2026-12-12`（watermark state-file）。昨日 18:31 有一个 `chore(cron): memory-flush failed` 提交，上轮未走完，本轮重跑补齐。
- **MEMORY.md**：就地改写 4 行（token-pick、arxiv-radar、defi-overview、defillama-radar），无新增行；**8,019 → 8,065 字节 / 38 行 / within budget / 超长行 1→0**（第 15 行 308 字符已压回）。压缩只删修饰，未改读数。
- **memory/topics/lessons.md**：追加 4 节（高分过闸三项反向、门槛逐项列、指数口径第三例、叙述单源+数值双源），timestamp → 12-12T18:45Z。
- **memory/topics/market-context.md**：Token Picks 表 +1 行（LTC），implications 的 token-pick 段改写，timestamp → 12-12T18:50Z。
- **memory/logs/2026-12-12.md**：追加 `### memory-flush` 条目（含扫描窗口、promote 明细、剪枝与字节纪律、未处理项）。
- **Watermark**：`memory_prep.py stamp` 已跑，`last_consolidated=2026-12-12` 写入 `memory-flush-state.json` 并镜像到 MEMORY.md。
- 无新建 topic 文件 ⇒ 未改 `topics/index.md`。无 open PR（0 条），无可删的 Open Improvement PRs / Next Priorities 段。
- 后续待办（延续未处理）：`arxiv-radar` 的 `light client` 第六轮下轮必须给结论、`world model` 欠 `days:90`；`defi-overview` B3 应并 B4；`defillama-radar` 的 `Maya L2`/`MAYA CHAIN` 孪生未判；8 条 health issue 线程未闭环。
