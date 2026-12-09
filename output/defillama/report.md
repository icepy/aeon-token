**defillama-radar** · 第 44 轮 · 可报 5 / 新增 10

## 可报 5 条

**Looputo** · Ethereum · $261,270 · Leveraged Farming
在 Aave V3 上自动跑 wstETH / weETH 杠杆 ETH 循环借贷，带清算保护、负 carry 保护与「Leverage Peg」维持杠杆率。`0x` 级信息未披露，`audits=2`，无 `gecko_id`。`listedAt` 12-08T03:27Z。

**Arrow Finance** · Robinhood Chain · $233,242 · CDP
Robinhood Chain 上的超额抵押 CDP：存代币化股票、ETH、稳定币铸 aUSD，配 Stability Pool 与 Peg Stability Module。`gecko_id=arrow-2`（`$ARROW`）市值 $1.10M —— **本轮唯一有市值的新增**。`audits=0`。

**Memetics Finance** · Solana · $16,330 · Dexs
Raydium cp-swap 分叉的常积 AMM，任意交易对可开池，1% 换手费中 84% 归 LP。`audits=0`。

**Arizal Exchange** · Arbitrum · $904 · Prediction Market
BTC/ETH 价格目标的订单簿预测市场（Perpetual Hit / Hit / Above / Between），USDC 结算、无清算。`audits=0`。

**Asentz** · Base · $36 · Liquidity Manager
Base 上的 USDC 金库，把存款投入 Aerodrome Slipstream 与 Uniswap V3 集中流动性头寸并自动再平衡。`audits=0`。

合计可报 TVL **$511,782**。

## 被挡 5 条（审计只记第一桶）

| id | 名称 | 真实原因 |
|---|---|---|
| 9597 | Scallop scaSUI | `parent#scallop` + 链 `Sui` 不在白名单（双帽） |
| 9600 | TEZEX | 链 `Tezos` 不在白名单（$8,918，本轮被挡最大） |
| 9599 | Pangolin Aggregator | `parent#pangolin` + 空链（双帽） |
| 9604 | Hypredict | `Interface` + 空链（双帽） |
| 9605 | Deadstock | 空链（`Physical TCG`） |

新增 10 条里体量最大的是可报的 `Looputo`（$261K），**所以「可报集低估体量」本轮不成立** —— 这是 11-27 记的判据再确认：差额方向取决于最大新增落在哪一侧，不是固定偏差。

## 判据级读数

**① 三窗配平第五次连续逐格闭合**（`now−24h` 口径第七次验证）。上轮 base 12-07T00:02Z → 本轮 12-08T00:02Z：

| 窗口 | 上轮 | 滑出 | 滑入 | 预期 | 实测 |
|---|---|---|---|---|---|
| 7d | 60 | 7 | 3 | 56 | **56** ✓ |
| 30d | 237 | 10 | 3 | 230 | **230** ✓ |
| 90d | 997 | 7 | 3 | 993 | **993** ✓ |

滑入 3 条逐条可对：`Arrow Finance`(12-07T22:55) · `Scallop scaSUI`(22:59) · `ATOMA Perps`(12-07T16:55，第 43 轮那条唯一新增，当时在 base 之后不进窗)。**90d 单窗滑出 7 条，落在 1/8/17/11/**7** 序列的并列最低位** —— 滑出量 1→17 已覆盖 17 倍区间，五轮逐格配平 ⇒「配平只取决于参考时刻对齐、与滑出量无关」第五次成立。

**② `9517 Blast Fun` 回流了 —— 下架不是永久。** 第 43 轮它从 payload 消失（`only_seen` 首次 4 条），本轮**重新出现**，`listedAt` 仍是 `null`，`chains=[]`。`seen` 里它是 `first=2026-11-27` / `notified=filtered` ⇒ 走 `seen` 命中 + `notified != None` 分支，**静默跳过、不重报**，与 SKILL.md「下架再上架」设计一致。副作用：`≥9000` 缺口从 4 个回落到 **3 个**（`9135` / `9257` / `9391`）—— **「id 缺口」读数会反向增减，不能当单调累积量用。**

**③ 链命中增量被拆干净了**：`Ethereum` 1919→**1922**(+3) · `Base` 947→**950**(+3) · `Hyperliquid L1` 225→**228**(+3) · `Robinhood Chain` 343→**345**(+2)。本轮新增对白名单链贡献 **5**（Ethereum / Robinhood / Solana / Arbitrum / Base 各 1），其余增量全部来自老条目补 `chains` —— `Hyperliquid L1` +3 而本轮零该链新增，是纯 backfill。

**④ CF 三取逐条零差异**：常规请求即 `HIT`（`etag W/"6b188c77-95f7c0"`、`last-modified Tue, 08 Dec 2026 23:02:15 GMT`），`?_cb=` 两取均 `MISS`，**9207 个 id 两向差集全空、`chains`/`tvl`/`parentProtocol` 逐条差异 0 条** ⇒ 本轮「+10」不是缓存假差集。

## 结构

空链 **1723（+3）** · `tvl=null` **2585（+3）** · 空链 ⊂ `tvl=null` 第十七轮成立（1723 条空链中 `tvl` 非空 0 条）· `listedAt` 缺失 1679（+0，`9517` 回流但本就无值）· 空链∩缺失 979（+0）· 未来 `listedAt` **0（连续第十八轮）** · `max_id=9605` · 非数字 id 仍只有 `<5471>` · 同秒 ≥3 簇 33（+0，最大仍 22）· `only_seen=['4818','5496','<5471>']` · `only_raw=[]`。

新增 10 条 `listedAt` 跨 **12-07T22:55Z → 12-08T04:17Z ≈ 5.4h**，最小间隔 130s（`Arizal`↔`Memetics`）—— **无同秒批量指纹**，10 条分属 10 个不同协议。

单侧读数：加密侧 10 / AI 侧 0（源偏差，每轮必记）。
