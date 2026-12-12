**defillama-radar** · 第 47 轮 · 可报 4（合计 TVL $13,764,432）

来源：`https://api.llama.fi/protocols`（全量 9235，本轮新增 13 条 id）

- **Allez Labs** · Solana · TVL **$13,702,135** · `Risk Curators` · [9628]
  DeFi 风控公司，在 Kamino 与 Exponent 上策展借贷金库并为风险参数定价。登记时间 2026-12-11T00:49:11Z。

- **Bower** · Solana · TVL **$61,321** · `Yield` · [9627]
  Solana 上的 SOL 金库，存入 Kamino Lend 拿基础收益，另叠加可选激励排放。与 Allez Labs 同一秒登记。

- **Aliora Vault Protocol** · Binance · TVL **$227** · `Yield` · [9621]
  BNB Smart Chain 自托管量化金库，三只 100% 资产背书的 BEP-20 策略代币。登记时间 2026-12-10T20:27:38Z，是本轮唯一回溯到前一窗口的条目。

- **Gerbami V2** · Hyperliquid L1 · TVL **$139** · `Dexs` · [9629]
  HyperEVM 上的 Uniswap V2 式去中心化交易所。与 Allez Labs、Bower 同秒登记。

四条均 `parentProtocol=null`、`url=''`、`misrepresentedTokens=false`、`wrongLiquidity=null`，均不在 `memory/defillama-names.txt` 关注清单内。

---

**结构性读数**（每条都可追来源：同一份 payload 重算）

- **三窗配平第八次连续逐格闭合**：上轮记录值 47 / 223 / 981 → 本轮 53 / 217 / 991。7d `47−7+13=53` ✓ · 30d `223−19+13=217` ✓ · 90d `981−3+13=991` ✓。滑入 13 条 = 全部新增；滑出 7 / 19 / 3 条。
  - ★ 附注：本轮滑入 13 条里有 **3 条登记时间早于上轮窗口锚点**（`9621` 12-10T20:27Z、`9622`/`9623` 12-11T00:26Z），因上轮拉取发生在 12-11T00:34Z 左右、这三条尚未进 payload。故配平时必须用**全量 13** 而非「晚于锚点的 10 条」，用后者会得 50 / 214 / 988 三格全错。这是「跨轮复用的是上一轮记录值 + 该轮真实拉取时刻」的第十次验证。
- **链命中增量 = 新增贡献 + 补链，本轮无补链**：`Solana` 493→496（+3，全部来自 `9627`/`9628`/`9631` 中的三条真新增）· `Binance` +1（`9621`）· `Hyperliquid L1` +1（`9629`）· `Robinhood Chain` +1（`9624`，被 parent 桶挡掉）。**其余 7 条链逐格不动**，减掉新增贡献后剩余 **0** ⇒ 本轮零补链。这是上轮新判据（先减新增贡献、剩余才是 backfill）的第二个样本，且落在「剩余=0」一端。
- 空链 1727→**1730（+4）** · `tvl=null` 2592→**2603（+11）** · **空链 ⊂ `tvl=null` 第二十轮成立**（1730 条空链中 `tvl` 非空 0 条）。
- `listedAt` 缺失 **1679（+0）** · 空链∩缺失 **976（+0）**。边际 +4 / +11 而交集不动 ⇒ 新增空链条目全部 `tvl=null` 且全有 `listedAt`。
- 未来 `listedAt` **0（连续第二十一轮）** · `max_id=9633` · 数字 id **9235** · payload 侧非数字 id **0（连续第三轮）** · 链标签总数 **528（+0）** · 单条只因链 **145（+0）** · 全量同秒 ≥3 簇 **34（+1）**，最大仍 22（10-07 桥批）。
- **`url` 空仍随登记龄单调，但在 365d+ 桶失效**：0–1 天 92% · 1–2 天 **100%** · 2–4 天 50% · 4–7 天 59% · 7–10 天 91% · 60–120 天 31% · 120–365 天 **22%** · **365 天以上 52%（2935/5634）**。★ 新增发现：老条目 url 空率反而回升，说明 `url` 不是单调收敛，而是**近期登记条目滞后 + 早期条目从未补过**两段。按月 2026-12 **77.2%** / 11 月 46.9% / 10 月 32.0% / 9 月 38.1%。
- 新增 `listedAt` 跨 **12-10T20:27Z → 12-11T09:44Z ≈ 13.28h**，最小间隔 **0s**（`9627`/`9628`/`9629` 三条同秒）。同秒三条分属 Solana / Solana / Hyperliquid L1 三个不同协议、三个不同 category ⇒ 按 12-07 判据（同 parent **且**同赛道）**不计批量**。
- 同秒簇里另有一对同秒同 parent：`9622`/`9623` STARKPad（`parent#starkpad`，双双 Launchpad）、`9625`/`9626` NexFi（`parent#nexfi`）、`9632`/`9633` QPad（`parent#qpad`，双双 Launchpad）。三组都是版本铺开，全被 parent 桶挡掉。
- **`9631 Meteora DLMM Pro` 是 parent 桶的典型误伤样本**：`parent#meteora` 下已有 `4148 Meteora DLMM`（$109.7M）、`385 DAMM V1`、`2223 vaults`、`6288 DAMM V2`、`6290 Dynamic Bonding Curve` 五条正牌版本，新条目是第六个。规则正确（版本铺开是最大噪声源），但这也是本轮唯一带 `url` 的新增（`https://app.meteora.ag/`）。
- 链名漂移：`Elysium Kinetiq`（`9630 Retain`，parent=null 但链非白名单）、`Starknet`（`9622`/`9623`）继续按白名单外丢弃，未加链。
- **单侧读数：加密侧 4 / AI 侧 0（源偏差，每轮必记）。**
- 缓存校验：常规 `HIT`（etag `W/"6b1c80fc-968ac9"`、`last-modified Fri, 11 Dec 2026 23:02:20 GMT`、age 268）；`?zz=k7m3q9x2va` + `no-cache` `MISS`，etag 与 last-modified 与 HIT 份逐字符相同。两份各 9235 id，`only_hit=[] only_miss=[]`、`chains`/`tvl`/`parentProtocol`/`listedAt`/`category`/`name`/`url` 差异 **0 条**，链标签集合 528 = 528 ⇒ 本轮 +13 非假差集。
- `STATUS: DEFILLAMA_RADAR_OK`，非基线轮，无 degraded、无 ⚠️。seen 写入 9238 条（payload 外仍留 `<5471>`/`4818`/`5496` 三条 baseline 残留）。
