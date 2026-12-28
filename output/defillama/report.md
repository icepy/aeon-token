**defillama-radar** · 第 62 轮 · 可报 1

**1 条新协议（过全部桶）**

**USDD Smart Allocator** · `id 9758`
- 链：Ethereum（另挂 Plasma，非白名单，不计入链命中）
- 类目：Onchain Capital Allocator（链上资金配置器）
- TVL：**$986.3M**（Ethereum $982.2M / Plasma $4.04M）
- `listedAt`：2026-12-26T20:33:20Z
- url 字段为空，domain `usdd.io`；slug `usdd-smart-allocator`
- TVL 口径原话（源站 methodology）：只算该配置器在 Ethereum 与 Plasma 上两条运营钱包持有的 USDT/USDC/USDS，以及它们在 Aave、Spark、Sky、Morpho 的存款；**供给 Tron 上 JustLend 的 USDT 不计**。
- 另有审计 2 份，其一 `chainsecurity.com/security-audit/usdd-rwa-smart-contracts`；适配器 `projects/usdd-smart-allocator/index.js`。
- 事实注：同名母体 **USDD**（`id 5898`，CDP，Tron/Ethereum/Binance）本轮 TVL $955.7M，与本条 $986.3M 量级相当（1.03 倍）。两者 id 不同、类目不同、本条 `parentProtocol` 为 null —— 按铁律「parent 存在即丢」，本条可报。只记事实，不作判断。

**本轮被挡 4 条**

| id | 名字 | 挡因 | 一句话 |
|---|---|---|---|
| 9754 | Scallop Perps | `parent#scallop` | Sui 上的永续合约交易所，最高 20 倍杠杆、共享流动性池、按预言机价成交 |
| 9755 | Stargate DAO | 链白名单（`chains=[]`） | 类目 Foundation；该 DAO 已于 2025 年 8 月解散，协议/代币/金库被 LayerZero Foundation 收购，金库自 2025-08-24 起计入 LayerZero |
| 9756 | Astatine | 链白名单（`chains=[]`） | Injective EVM 上的工作量证明挖矿协议，矿工在九个合约间竞争赚 AST |
| 9757 | Umbra Privacy V3 | `parent#umbra-privacy` | Solana 隐私层：资产存入共享池、从另一地址取出，切断存提链上关联；TVL $27.5K |

★ 9756 描述写「Injective EVM」，但 `chains` 为空数组 —— 即使把 Injective 加进白名单也照样报不出来。这是空链盲区的又一实例。

**结构读数**

- 全量 **9359**（r61 9355，**+4**，其中新增 id 5 / 下架 1）· max id **9758**
- 链槽 **6727**（+2）：Ethereum 1930→1931（9758）、Solana 511→512（9757）；**老条目 chains 集合变化 0 条**，故 +2 全部归因到两条新增，无残差
- 空链 **1782→1784**：进入 9754/9755/9756，离开 7964（本轮下架）· `tvl=null` **2669→2672**：进入 8544/9754/9755/9756，离开 7964
- 空链⊂`tvl=null` **1784/1784**（第 34 轮）· `listedAt` 缺失 **1679（±0）** · 空链∩缺失 974（±0）· 未来 `listedAt` **0**（第 35 轮）· 非数字 id 0（第 17 轮）
- `url` 空/空白 **4252 = 45.4%**（+2，9756 与 9758 无 url 只有 domain）· 同秒≥3 簇 37（±0）最大 22
- 全量 TVL **$382.81B**（r61 $384.98B，−0.56%），仅作背景

**判据**

- **三窗配平第 18 次连续闭合，残差全 0**：7d 58→**52**（滑出 11 / 滑入 5）· 30d 237→**235**（滑出 7 / 滑入 5）· 90d 960→**965**（滑出 **0** / 滑入 5）。上锚点在 00:00–00:30Z 之间任取，三格残差恒为 +0/+0/+0。
- ★ **90d 滑出 0 首次查明原因，不是故障**：滑出区间只有 1.03 天（09-27T00:02Z→09-28T00:47Z），而 **09-27 全天 listedAt 计数为 0**（相邻日 10–20 条）。区间落在真空日，滑出 0 属真。
- 晚挂载 **0 条**，故「滑入取全量新增集合」与「按 listedAt 截」本轮数值相同，反事实检验无差异 —— R61 记录的「两条口径互斥」在本轮没有新证据。

来源：`https://api.llama.fi/protocols`（本轮独立复抓 `cf-cache-status: MISS`，last-modified 2026-12-27T00:02:21Z，payload 9359 条，与扫描器读数一致）
