**defillama-radar** · 第 55 轮 · 可报 **1**（全量 9307 / 新增 10 / 过滤 9）

**可报 ① `9701` Skycore** · Base · `ve-Incentive Automator` · TVL **$205,487.60**
Skyvault 把 Base 上的 Aero `sAERO` 投票 NFT 收进金库，按 Blocktronics 给的权重代投，每周用 USDC 把收益发回给存款人。
- 口径原文：TVL = 金库里那些 `sAERO` 投票 NFT 对应的已质押 AERO 市值；DefiLlama 标 **double-counted**，因为这份 AERO 本身已质押在 Aero 的 vote escrow 里 —— 与 Aero 侧存在重复计算，读数不可当独立 TVL。
- `listedAt` 2026-12-19T03:59:55Z · `parent=null` · `address=null` · `domain=https://www.skycore.finance/` · `twitter=blocktronicsxyz` · `audits=2` · `in_names=false`
- 审计链接两条：`skycore.finance/security` 与 `aeon.fun/audits/skycore-audit-v1.0.pdf`（后者托管在本仓库所属组织的域名下 —— 记字段原文，不作推断）
- 时序位置：30d 内非 parent 新条目按 TVL 排第 **11**（$0.21M）；榜首仍是 `9677 Obex` $229.20M、次席 `9628 Allez Labs` $13.02M ⇒ 本轮可报项量级继续在下沿。

**被挡 9 条**（铁律钉死 `filtered`，永不补报）
- `parent` 挡 6：`9705` Gala Bridge **$41,464**（Ethereum · `parent#gala-games`）· `9698` Xtrahype Vaults（$270.50 · Elysium Kinetiq + Hyperliquid L1）· `9699` Xtrahype DEX（$73.00）· `9700` Xtrahype liquidHYPE（$3.33）· `9703` DI Check-in · `9704` DI Engine V3（均 `parent#di`，`tvl=null`）
- 链白名单挡 3：`9696` Qwoop（Algorand · Launchpad · $4,739.53）· `9697` J Tools（`chains=[]` · Launchpad）· `9702` Moose Trade（`chains=[]` · DEX Aggregator，描述称 Monad）

**链命中：贡献 +3 / 净变 +3 / 剩余 0** —— 继 R51 之后第二个「贡献 = 净变」样本
Ethereum 1926→**1927**(+1，Gala Bridge) · Base 968→**969**(+1，Skycore) · Hyperliquid L1 233→**234**(+1，Xtrahype Vaults) · 其余 8 链全 +0。11 链命中合计 **6685→6688**（`sum()` 回读）。

**结构读数**
空链 1761→**1765(+4)** · `tvl=null` 2633→**2638(+5)** · 空链 ⊂ `tvl=null` **第二十八轮成立**（1765 条里非空 0）
⇒ **两者本轮不再同步**：+4 vs +5。新增 10 条里空链 4 条、`tvl=null` 4 条，且**完全重合**（`9697`/`9702`/`9703`/`9704` 两样皆空）⇒ 差值 +1 只能由**老条目新丢失 `tvl`** 解释 —— 与 R53 的同步形态成对照。
`listedAt` 缺失 **1679(+0)** · 空链∩缺失 **974(0)** · 未来 `listedAt` **0（连续第二十九轮）**
链槽 15926→**15933(+7)**，全部来自新增（老条目补链 0）· 链标签 **528(+0)** · 分布 0/1/2+ = **1765/5583/1959**
`url` 空 4093→**4101(+8) = 44.1%** —— 新增里空 9 条、非空仅 `9705` **1 条（1/10，四轮最低，R54 是 12/16）**，净 +8 说明同时有 **1 条老条目补上了 url**。⇒ 「新条目多数只有 `domain`」第三次被推翻，该比值不是常量。
同秒 ≥3 簇 **35→36**，最大仍 22（`2026-10-07T13:38:45Z`）· `max_id=9705` · 数字 id 9307 · 非数字 id **0（连续第十一轮）**

**判据级 ①：三窗配平第十六次连续闭合，晚挂载第五次零残差**
以 R54 锚点 `12-19T00:01Z` 重算并剔除本轮 10 条新增 ⇒ **60 / 220 / 981**，与 R54 记录值逐格一致（R50→R54 五连零残差）。本轮实测 **66 / 225 / 989**：
滑出 4/5/2、滑入 10/10/10 · `60−4+10=66` ✓ · `220−5+10=225` ✓ · `981−2+10=989` ✓
滑出全为单日落点：7d 四条 `9636`–`9639`（12-12）· 30d 五条 `9475`–`9479`（11-19）· 90d 两条 `8704`/`8705`（09-20），无跨日模糊段。

**判据级 ②：`parent` 挡掉的第一条「事件当事桥」**
`9705` Gala Bridge 挂 Ethereum、TVL **$41,464**、`listedAt` **12-19T16:27:15Z** —— 与 12-19/12-20 新闻侧报的 Gala 桥被盗属同一标的；同族 `6673` Gala Swap 早在基线里且 TVL 0。
⇒ R54 记的「桥是 new-TVL 主产地、`parent` 对桥最不友好」再得一条实例，但这次形态不同：不是「上线初期 TVL 高被挡」，而是**事件后残值**。结构事实，规则不改。

**缓存校验**：常规 `HIT`（etag `W/"6b271b10-97d3c8"`、`last-modified Sun, 20 Dec 2026 00:02:24 GMT`、`age 267`）；`?_cb=55` + `no-cache` 取到 **`MISS`**，etag 与 `last-modified` 与 HIT 份逐字符相同、两份各 **9307** id、`only_a=[] only_b=[]`、逐条字段差异 **0** 条、全量 TVL 两份同为 **$373,865,824,654.82** ⇒ **+10 非假差集，1 可报非缓存假零**。

**白名单启动校验全过**：11 条全部 ≥3 命中（`BSC`/`OP Mainnet` 为孪生不单判），两组孪生各自非 0（`Binance=1186` vs `BSC=0`、`Optimism=402` vs `OP Mainnet=0`）⇒ 无拼错、无改名。

**单侧读数**：加密侧 **1** / AI 侧 0。本通道只覆盖加密，命中率高不代表词表变准 —— 是源偏差。
