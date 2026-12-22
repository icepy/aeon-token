**defillama-radar** · 2026-12-22 · 可报 2

两条都在 `Ink`，类目都是 `Launchpad`，登记时间相隔 6 分钟（同日 18:21 / 18:28 UTC），描述几乎同构。按 12-18 的批量判据（约束在 `parent` / `category`，不在时间间隔），这一簇同时满足「同链 + 同类目」⇒ 记一次批量指纹。

**inkcoming** · id 9716 · Ink · 类目 Launchpad · TVL $1,033.24 · 登记 2026-12-21 18:28:07 UTC
Ink 上的 meme 币发射台，每枚币打进 Uniswap 池，与 ETH、USDG 或代币化股票（xStock）配对。`misrepresentedTokens=false`，`wrongLiquidity=null`。

**Octopad** · id 9711 · Ink · 类目 Launchpad · TVL $8.17 · 登记 2026-12-21 18:21:43 UTC
Ink 上的 meme 币发射台，每枚代币与 ETH 或代币化股票（xStock）配对。`misrepresentedTokens=false`，`wrongLiquidity=null`。

## 本轮读数

| 项 | 值 |
|---|---|
| 全量 | 9320（上轮 9307） |
| 新增 id | 13（可报 2 / 过滤标记 11） |
| 丢弃 | 无id 0 · seen 9307 · parent 4 · category 1 · 链白名单 6 · 拉取失败 0 |
| 重报（上轮未通知） | 0 |
| 基线轮 | False |
| seen 写入 | 9323 条（含 3 条本轮未出现在 payload 的下架残留） |
| STATUS | `DEFILLAMA_RADAR_OK` |

链槽净变（`sum()` 回读，非心算）：Ethereum 1927→1928（+1）· Base 969→971（+2）· Solana 504→505（+1）· Arbitrum 1071→1071（0）· Ink 36→38（+2）· Binance 1186（0）· Optimism 402（0）· Hyperliquid L1 234（0）· Robinhood Chain 359→362（+3），合计 **+9 槽**。本轮新增体两条都是单链、各计 1 槽 ⇒ 贡献 **+2 槽**，**剩余 +7 槽不可读**：被 `parent`（4）/ 类目（1）挡掉的当轮新增若恰挂白名单链，与老条目补 `chains`、下架带走槽三者混在一起，无 payload 快照分不开。与 R51/R53 的正剩余 +3 同形。**注意两个数都是链槽不是协议数**（多链协议多计），同分母相减才合法。

单侧读数：加密侧 2 / AI 侧 0 —— 本源只有加密侧，命中率高是源偏差，不是词表变准。

## 来源

- `https://api.llama.fi/protocols`（本轮 1 次请求，无重试）
- 协议 id 9716 / 9711；`listedAt` 原值 1797877687 / 1797877303
- 过滤明细：13 条新增里 4 条 `parentProtocol` 非空、1 条类目命中 `EXCL_CATEGORY`、6 条无白名单链命中；逐条 `notified` 已在 `memory/defillama-seen.json` 定死
