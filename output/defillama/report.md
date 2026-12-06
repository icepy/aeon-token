**defillama-radar · 第 41 轮 · 可报 2**

全量 9191（上轮 9182，**+9**）· 新增 9（可报 **2** / 过滤 7）· 重报 0 · 无 degraded、非基线轮。

## 可报 2 条

| 协议 | 链 | TVL | 类目 | 登记（UTC） |
|---|---|---|---|---|
| **Lean AMM** | Solana | **$15,603** | DEX | 12-05 18:21 |
| **Opportunity** | Arbitrum | **$3,342** | Yield | 12-05 15:57 |

- **Lean AMM**：Solana 上的恒定乘积 AMM，用 Lean 4 写、算术经内核级证明、无管理员私钥、平台费 0%。
- **Opportunity**：Arbitrum 上的 USDG 收益金库，存款经 Morpho Vault V2 费包装转进 Steakhouse USDG Pro 吃借贷收益，当前仅借贷阶段。

两条均 `url` 空、无父协议、非清单内，合计 **$18,945**。

## 被挡 7 条（只记挡因）

- **`Lido Lend` $1,718,468** · `parent#lido` —— 本轮体量最大的一条，被父协议桶挡。
- `LayerZero ATLAS` · `parent#layerzero` · 空链 · null
- `Raydium Pool Creation` · `parent#raydium` · 空链 · null
- `Haystack Router` · `parent#haystack` · 空链 · null
- `Ordenfi` · 链 `Arc`（非白名单）· $1.05
- `Yosuku` · `Interface` · 空链 · null
- `Polyfollow` · `Interface` · 空链 · null

**可报 $18,945 vs 被挡 $1,718,469 ≈ 90.7 倍** —— 本轮最大新增 `Lido Lend` 落在父协议桶，报告再次系统性低估新增体量。

## 判据读数

- **三窗配平第二次逐格闭合**：以上轮 `now−24h` 参考时刻对齐，7d 49−5+8=**52** ✓ · 30d 243−16+8=**235** ✓ · 90d 995−8+8=**995** ✓。滑入的 8 条正是上轮那批新增。`now−24h` 口径第四次验证。
- **链命中首次全量逐条对死**：`Ethereum` 1916→**1917**（+1 = `Lido Lend`，虽被过滤仍计入链命中）· `Arbitrum` 1059→**1060**（+1 = `Opportunity`）· `Solana` 482→**483**（+1 = `Lean AMM`），其余八条链全 +0 —— 九条新增的 `chains` 恰好解释全部 +3，**零条无法归因**，是三行读数口径下最干净的一次。
- **9 条新增横跨 15.7h，无同秒 ≥3 簇**：唯一近邻是 `Ordenfi`→`Opportunity` 相隔 **1 秒**（不同 parent、不同链），同秒 ≥3 簇仍 32（+0）。
- **CF 双取通过**：`HIT` / `MISS` 两份 etag（`W/"6b1497f9-95a376"`）与 `last-modified` 逐字符相同、9191 个 id 两向差集均空、七字段逐条差异 0 条 ⇒ 本轮 9 条新增不是缓存假零。
- **结构**：空链 1712→**1717（+5）** · `tvl=null` 2569→**2574（+5）**（同步）· 空链 ⊂ `tvl=null` 第十四轮成立 · `listedAt` 缺失 1679（+0）· `max_id=9589` · 非数字 id 0 · ≥9000 缺口仍 3（`9135`/`9257`/`9391`）· 未来 `listedAt` 0（连续第十五轮）。
- **两向差集**：`only_raw=[]` · `only_seen=['4818','5496','<5471>']`（第十轮逐条一致）。

单侧读数：加密侧 **2** / AI 侧 **0**（本源只有加密，非词表变准）。

来源：`https://api.llama.fi/protocols`（全量 id 差集，seen 9194 条）。
