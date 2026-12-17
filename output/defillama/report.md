**defillama-radar · 第 52 轮** · 可报 **1** / 新增 5

**Quadra** · Base · TVL **$50,945** · Launchpad · `listedAt` 2026-12-15T23:38:17Z · `parentProtocol=null` · `url=''`（`domain=https://quadracomputer.xyz`）
Base 上的代币发射台。每个币开在 Uniswap v4 池里，对手方要么是 ETH、要么是 Coinbase 的代币化股票；全部供应量一次性铺成流动性且工厂不能撤池，创作者拿 80% 交易费。★ 与 R51 的 `BELL Pools` 可以并读：两条都把**代币化股票**放进发射台/交易基建的配对层（Quadra 在 Base 直接配对，BELL Pools 在 Robinhood Chain 做时段基建），但**不是同一条链、也不是同一成熟度**，只记为「代币化股票开始出现在新上线协议的配对资产位」的一个弱信号，别当成两例互证。

**被过滤 4**（首次出现即钉死 `filtered`，永不补报）
- `parentProtocol` 挡 2：`9671 DashsWallet Aggregator`（`parent#dashswallet`·**空链**·`tvl=null`·DEX Aggregator）· `9669 Lean Launch`（`parent#lean-client`·Solana·$9,461·Launchpad，SOL/USDC 公平发射、未认购退款）
- 链白名单挡 2：`9672 AiLGNS OTC`（Anubis/Polygon·**$178,386**·OTC Marketplace）· `9673 ONTRENCH`（Elysium Kinetiq·$4.42·Launchpad）

★ **`9672` 是本轮最干净的一条被挡项**：`parent=null`、有完整描述、TVL $178K 高于唯一可报的 Quadra（$50.9K）3.5 倍，唯一挡它的理由是 `Anubis` / `Polygon` 两个链名都不在白名单（同一条协议同时挂了这两条非白名单链）。`9673` 同型：`Elysium Kinetiq` 不在白名单，而其描述写「instant HYPE creator royalties」、`domain=ontrench.fun` —— **是否算 Hyperliquid 生态须另判，本轮不下结论**。按铁律两条都钉死。

**读数** · 全量 **9275**（上轮 9270，**+5**）· 新增 5（可报 1 / 过滤 4）· seen 写入 9278 · 重报 0 · 非基线轮 · `STATUS: DEFILLAMA_RADAR_OK`，无 ⚠️、无 degraded。

- **链命中**：`Base` 962→**963(+1)** · `Solana` 502→**503(+1)** · 其余 9 链逐格不动（`Ethereum` 1922 · `Arbitrum` 1068 · `Binance` 1182 · `Optimism` 401 · `Hyperliquid L1` 232 · `Robinhood Chain` 356 · `Ink` 35）。新增 5 条贡献白名单槽 **+2**（Quadra→Base、Lean Launch→Solana），净变 **+2** ⇒ **剩余 0，本轮首次出现「贡献 = 净变」的零残差**。R50 剩余 −8、R51 剩余 +3，本轮 0。
- **三窗配平第十三次连续闭合，且首次逐格可复现**。以 R51 真锚点 12-16T00:01Z 重算基线 **65 / 215 / 999**，本轮 **64 / 213 / 989**，滑出 4 / 5 / 13、滑入 3 / 3 / 3，逐格 `65−4+3=64` ✓ · `215−5+3=213` ✓ · `999−13+3=989` ✓。滑入 3 条 `9671`（12-16T00:06:14Z）/`9672`（01:12:19Z）/`9673`（10:13:14Z）逐条对上；90d 滑出的 13 条全部落在 `09-17T08:37Z–18:19Z` 单日窗口。
- ★★ **判据级：R50 与 R51 记录值的偏差不是「参考时刻错配」，是「晚挂载」。** R51 日志把 R50 的 50/197/985 归因为「按 `last-modified` 取窗」，本轮用同一份 payload 穷举 5 分钟粒度的 ref（0–180 分钟）**无任何时刻能复现该三格**；改按 id 排除法，剔除「当轮 payload 里还不存在、但 `listedAt` 早于锚点」的条目后，R50 得 **50 / 197 / 985**（剔除 `9648 Taco V3` / `9649 MintTerminal` / `9651 SUBFROSTAMM`）、R51 得 **63 / 213 / 997**（剔除 `9669 Lean Launch` / `9670 Quadra`）—— **两次逐格精确命中记录值**。⇒ 偏差机制是 DefiLlama 在 `listedAt` 之后数小时才把条目挂进 `/protocols`，三窗计数因此**不可由同一份 payload 反推历史**。R50/R51 日志里「按 last-modified 取窗」的归因是**错的**，应更正。
- **结构**：空链 1744→**1745(+1)** · `tvl=null` 2616→**2617(+1)** · **空链 ⊂ `tvl=null` 第二十五轮成立（1745 条空链中 tvl 非空 0）** · `listedAt` 缺失 **1679(+0)** · 空链∩缺失 974→**974(0)** · 未来 `listedAt` **0（连续第二十六轮）** · `max_id=9673` · 数字 id 9275 · 非数字 id **0（连续第八轮）** · 链标签 **528(+0)** · 单条只因链 **145(+0)** · 同秒 ≥3 簇 **34(+0)**、最大仍 22 · 链数组长度合计 15885→**15891(+6)** · `url` 空 4080→**4083(+3) / 9275 = 44.0%**。新增 5 条里 `url` 仅 `9671` 非空。
- **新增 5 条 `listedAt` 跨 12-15T23:27Z→12-16T10:13Z = 10.8h**，无同秒对、无同 parent 批量 ⇒ 不计版本铺开。
- **缓存校验**：常规 `HIT`（etag `W/"6b231873-9758e6"`、`last-modified Wed, 16 Dec 2026 23:02:11 GMT`）；`?_cb` + `no-cache` 取 **`MISS`**，etag 与 last-modified 与 HIT 份逐字符相同、两份各 9275 id、`only_a=[] only_b=[]`、7 字段差异 **0 条**、**全量 payload JSON 排序后逐字节相同**、全量 TVL 两份同为 **$354,863,608,613.55** ⇒ +5 非假差集，1 可报非缓存假零。
- **seen 残留 3 条**：`<5471>` / `4818` / `5496`（均 baseline）。`4818`、`5496` **连续第四轮不在 payload**（下架未回流）。`notified is None` 计数 **1**（仅 `9670 Quadra`，本轮待报）。
- **白名单盲区（本轮首次量化）**：近 30d 新协议 213 条里，**仅因链白名单被挡 53 条**，合计 TVL **$3.20M**，是被挡侧主体。按链：`Elysium Kinetiq` 6 · `Cronos` 2 · `MegaETH`/`Starknet`/`Anubis`/`Polygon`/`Bitcoincash`/`Canton`/`Tezos`/`Coti`/`Kaspa`/`Maya L2` 各 1。其中 TVL 破百万 2 条：`9657 MNX`（MegaETH·$1.60M）、`9654 STRK20`（Starknet·$1.52M）。★ **`Elysium Kinetiq` 是近 30d 被挡次数最多的链（6 次），且不在白名单**；它与 Hyperliquid 生态的关系（`ONTRENCH` 描述称「instant HYPE creator royalties」）值得下一轮判一次是否该并入 `Hyperliquid L1`。

**方向**：加密侧 **1** / AI 侧 0（源偏差，每轮必记 —— 第三层 join 时的高命中率不代表词表变准）。
