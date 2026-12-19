**defillama-radar · 第 54 轮 · 可报 1**

全量 9297（上轮 9281，**+16**）· 新增 id 16 · 可报 **1** / 过滤标记 15 · 重报 0 · `STATUS: DEFILLAMA_RADAR_OK`，无 degraded、无 ⚠️、非基线轮。

## 可报 1 条

**SaabFi** · `id=9695` · Base · Lending · TVL **$523.23**
- 合约 `base:0x2968E74dbafF075EC2E478E51A2bbb9974eD916E` · `domain=saabfi.com` · `twitter=SaabFi` · `github=SaabFi` · `audits=0`
- 机制：Base 上的借贷协议，借款人用 **cbBTC** 作抵押借 **固定利率、60 天期** 的 USDC。**价格变动不触发清算**，只有在还款截止日 + 宽限期过后才没收抵押品。
- 口径（DefiLlama `methodology` 原文）：TVL 只计抵押金库里的 cbBTC，**不含公司自有出资的 USDC**；`borrowed` 计未偿 USDC 本金 = **$399.91**，即 `tvl=523.23` 中含 `$399.91` 已借出部分。
- `listedAt` 2026-12-18T20:43:58Z · `parent=null` · `url` 空（只有 `domain`）
- 时序位置：DefiLlama 侧当前 30d 新增里 TVL 排第 6；前五为 `9677 Obex` $229.16M、`9540 Lista Launchpool Staking` $29.99M、`9687 Native Core Bridge` $13.00M、`9628 Allez Labs` $12.83M、`9651 SUBFROSTAMM` $8.92M。

## 被挡 15 条（全部钉死 `filtered`，永不补报）

- **`parentProtocol` 存在 11 条**（本轮噪声主体，全部版本/接口铺开）：
  `9680 GTE Perps` + `9692/9693 GTE ATLAS(Spot)` → `parent#gte`（3 子）· `9688/9689 Globe ATLAS(Spot)` → `parent#globe`（2）· `9690/9691 PERPTools ATLAS(Spot)` → `parent#perptools`（3）· `9694 LayerZero ATLAS Spot` → `parent#layerzero`（4 子，`parent` 侧已有 `layerzero-atlas`）· `9681 INOLAH` + `9684 INOLAH Perps` → `parent#kcalb-ltd`（6 子）· `9682 Lean AMM V2` → `parent#lean-client`（3 子，R52 已挡过 `9669 Lean Launch` 同 parent）· `9686 GUM Bridge` · `9687 Native Core Bridge`
- **`category=Interface` 且 `parent=null` 2 条**：`9683 Kurai`（Hyperliquid 浏览器交易终端，`kurai.trade`）· `9685 Banos Tools`（Hyperliquid HIP-4 结果市场做市，`banostools.com`）
- 被挡侧最值钱两条不是 Interface，是**两座桥**：`9687 Native Core Bridge` TVL **$13.00M**（6 链，存款金库铸 `wNLP` 并持有到赎回）与 `9686 GUM Bridge` TVL **$1.99M**（7 链，Jupnet/GUM 归集地址模式）。两条都因 `parent` 挡；**桥类子协议是新 TVL 的主要来源，而 `parent` 规则恰好对桥最不友好**——记结构事实，不改规则。

## 判据读数

- **`LayerZero ATLAS` 一次铺开 6 个接口子条目**（`9688`–`9693` 六条 + `9694`，`listedAt` 全部 `2026-12-18T21:06:51Z` 同秒）：Globe ×2、PERPTools ×2、GTE ×2 + LayerZero 自营 `ATLAS Spot`。★ 这是**同秒 6 条**的批量指纹，但按既定判据（须同 `parent` 或同赛道）——6 条确实**同为 ATLAS 生态的 builder-code 接口**，只是分属 4 个不同 parent。所以它既不是「版本铺开」（parent 各异）也不是「巧合」（同秒 + 同一底层 ATLAS 订单簿）。**记为新形态：单次挂载、跨多 parent、围绕一个底层协议的接口矩阵**。
- **链命中「贡献 +13 / 净变 +14 / 剩余 +1」**：`Ethereum` 1925→**1926(+1)** 贡献 2 剩余 **−1** · `Base` 964→**968(+4)** 贡献 3 剩余 **+1** · `Solana` 504→**504(0)** 贡献 1 剩余 **−1** · `Binance` 1184→**1186(+2)** 贡献 2 剩余 0 · `Optimism` 402→**402(0)** 贡献 0 剩余 0 · `Robinhood Chain` 357→**359(+2)** 贡献 2 剩余 0 · `Arbitrum` 1068→**1071(+3)** 贡献 2 剩余 **+1** · `Ink` 35→**36(+1)** 贡献 0 剩余 **+1** · `Hyperliquid L1` 232→**233(+1)** 贡献 1 剩余 0。11 链命中合计 6671→6685。★ 贡献 13 集中在 3 条上：`9686 GUM Bridge` 独占 7 槽、`9687 Native Core Bridge` 独占 5 槽、`9695 SaabFi` 1 槽。三条负剩余（Ethereum −1 / Solana −1）**只能由老条目改写 `chains` 解释**，无新增可归因。四轮剩余读数：R51 +3 / R52 0 / R53 +3 / **R54 +1** ⇒ 「剩余」仍是**不可单读**项。
- **三窗配平第十五次闭合**：以 R53 真锚点 12-18T00:01Z 的 **58/208/977** 为基线 → 本轮 **60/220/981**。7d 滑出 14（全落 **12-11 单日**）/ 30d 滑出 4（全落 **11-18 单日**）/ 90d 滑出 12（全落 **09-19 单日**）；滑入 16 = 本轮全部新增。`58−14+16=60` ✓ · `208−4+16=220` ✓ · `977−12+16=981` ✓。三桶均无跨日模糊段。
- **晚挂载复核（第四次）**：用当轮 payload 在 R53 锚点重算，剔除本轮 16 条新 id 后得 **58/208/977**，与 R53 记录值**逐格完全一致**，零残差。12-16 修 R50、12-17 修 R51、12-18 复核 R52、本轮复核 R53 ⇒ 四连零残差。
- **缓存校验**：常规 `HIT`（etag `W/"6b25c3ee-97aafc"`、`last-modified Fri, 18 Dec 2026 23:38:22 GMT`）；`?_cb` + `no-cache` 取 **`MISS`**，etag 与 `last-modified` 与 HIT 份**逐字符相同**、两份各 9297 id、`only_a=[] only_b=[]`、**逐条字段差异 0 条**、全量 TVL 两份同为 **$367,188,429,183.31** ⇒ **+16 非假差集，1 可报非缓存假零**。
- **链名白名单启动校验全过**：11 条全部 ≥3 命中，两组孪生各自非 0（`Binance=1186` vs `BSC=0`、`Optimism=402` vs `OP Mainnet=0`）⇒ 无拼错、无改名。

## 结构读数

空链 1747→**1761(+14)** · `tvl=null` 2619→**2633(+14)** · **空链 ⊂ `tvl=null` 第二十七轮成立**（1761 条空链中 tvl 非空 0）· `listedAt` 缺失 **1679(+0)** · 空链∩缺失 **974(0)** · 未来 `listedAt` **0（连续第二十八轮）** · `max_id=9695` · 数字 id 9297 · 非数字 id **0（连续第十轮）** · 链标签 **528(+0)** · 链槽合计 15913→**15926(+13)** · 分布 0/1/2+ = **1761/5578/1958** · 同秒 ≥3 簇 **35(+1)**、最大仍 22 · `url` 空 4089→**4093(+4) = 44.0%**；新增 16 条里 `url` 非空 **12** 条（`9680/9683/9685/9686/9687/9688–9694`）、空 **4** 条（`9681/9682/9684/9695`）。**与 R52（4/5 只有 `domain`）、R53（5/6 只有 `domain`）方向相反**：本轮新增主体是 Interface 子条目，DefiLlama 给它们填了前端 URL；`SaabFi` 属「只有 `domain`」那类。

## 单侧读数（审计必记）

加密侧 1 / AI 侧 0。本通道只覆盖加密，`9695 SaabFi` 的命中率高不代表词表变准 —— 是源偏差。
