记忆整理完成。扫描窗口 2026-12-16 → 2026-12-17（watermark 来自 state-file，读 2 个日文件，无缺口、未 clamp、轮转 0 个月）。

## 提升进长期记忆的六组事实

1. **defillama-radar R52 —「晚挂载」推翻 R51 归因。** R50/R51 记录值偏差的真因不是「按 `last-modified` 取窗」，而是 DefiLlama 在 `listedAt` 后数小时才把条目挂进 `/protocols`：剔掉「当轮 payload 尚无、但 `listedAt` 早于锚点」的条目后，两次逐格精确复现 50/197/985 与 63/213/997；按 5 分钟粒度扫 37 个 ref 与全部截断点都复现不了。判据升级为**三窗不可由同一 payload 反推历史，滑入必须用当轮新增 id 集合**。同轮并入白名单盲区量化：近 30d 被链白名单挡 53 条（24.9%）/ $3.20M。

2. **token-pick ENA — 基本面闸第六次兑现，形态是新的。** 10/10（原始 11，封顶），结构三读数全过（流通 90.6%、费率 +0.0100%/8h、OI 仅市值 0.80%）——12-12 LTC 后第一只。唯一否决读数是 **USDe 供应 30d −3.71%**，协议本体三个月净缩；催化（Spiko SAFO 加入抵押）只改抵押构成。与 PEARL「数说机制被证伪」并列成第二种形态：**数对了，但数说叙事未兑现**。

3. **heartbeat — `max_output_tokens` 是另一种病。** `defi-overview` 三连（`num_turns` 67/125/84、输出 50k/112k/74k、成本 $8.20 零产出），与 403 网关族（`num_turns:1` + 0 tool call）、12-16 的 `exit 124` hang（audit log 138 字节）靠 `num_turns` 一行三分。新判据候选：三轮各有 2–3 条 Bash 被权限层拒（`for … curl` 循环、内联 `python3 -c`）⇒ **拒绝 → 换路重算 → 输出膨胀**；待验证条件已写进 topic。

4. **arxiv-radar 第 77 轮 — 加密侧 8 条首次成片点亮。** 全部落在证明系统周边（可验证推理/联邦学习/模型所有权/电路安全）而非叙事词，且 raw 同步抬升 ⇒ **饱和的是旧 warp，不是加密侧整体**；同侧「饱和」与「有新增」可以同时为真，因为那是不同子簇。`egocentric` 41 刷新纪录独扛 4 条；`light client` 降频后第 2 轮被召回，是降级动作第一个正样本。

5. **广度双条件第一个分裂样本。** 绿盘 180/230、中位 24h +2.42%，但 7d 中位 −0.02% 仍贴零 ⇒「反抽成立、趋势未成立」。延伸判据：**24h 过线 ≠ 门槛过线，7d 中位是空仓解除的唯一开关**。

6. **取数纠错 — id 也要查表定位。** 首取 USDe 用了 `stablecoin/263`，返回 597 条且 `circulating.peggedUSD` 全 NaN（那是另一只 $13.6M 的小币）；查表定位到 id 146 才得真序列。若沿用 NaN 判「数据不可得」，就会漏掉唯一否决读数。

## 剪枝

`gh pr list` 全部 open 查询均为 0，没有 Open Improvement PRs 段、Next Priorities 段或 Skills Built 表可清理，也没有已解决却仍挂着的 lesson。字节纪律：改写过程把 MEMORY 推到峰值 8,282（过 8,192）并有 2 行超长，三轮压缩后落到 **8,109 字节 / 40 行 / 最长行 300 / within budget**。

## 写入的文件

- `memory/MEMORY.md` — 就地改写 5 行（defillama-radar、token-pick 门槛、arxiv-radar、heartbeat、查询失败三形态），无新增标题、无重复条目
- `memory/topics/lessons.md` — arXiv 节 +1 条（R77）、PEARL 节后 +1 节（第六次形态）、广度节 +1 段；`timestamp` bump
- `memory/topics/ops-plumbing.md` — +1 节（12-17 `max_output_tokens`）；`timestamp` bump
- `memory/topics/market-context.md` — Token Picks 表 +1 行 ENA，PEARL 行保留；`timestamp` bump
- `memory/logs/2026-12-17.md` — `### memory-flush` 条目
- `memory/memory-flush-state.json` — `stamp` 已写入（2026-12-17）

未新建 topic 文件，故未改 `topics/index.md`。

## 遗留（延续，未落地）

`defi-overview` **B3 应并 B4** 仍未落进 SKILL.md；token-pick 两条接口修正（`volume24hr`、`data-api.polymarket.com/v2/prices-history`）连续五轮点名未写进 SKILL.md；`arxiv-radar`「判饱和前先比索引最新日期」仍只在日志里；health issue 线程 open 9 条未闭环。

## Summary

- 执行 `memory-flush`，窗口 2026-12-16 → 2026-12-17，读 2 个日文件，无缺口未 clamp，轮转 0 个月。
- 提升六组事实：R52 晚挂载、ENA 供应闸、heartbeat `max_output_tokens`、R77 加密侧成片、广度双条件分裂、USDe id 定位。
- MEMORY.md 7,838 → 8,109 字节 / 40 行 / 内预算 / 超长行 1→0。
- 四份 topic 文件更新并 bump `timestamp`；日日志已加 `### memory-flush`；watermark 已 stamp。
- 无 PR 可剪、无 Next Priorities/Skills Built 需归档。
- 无 notify（内部整理，无对外信号）。
