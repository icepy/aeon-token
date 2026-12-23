**defillama-radar** · 第 58 轮 · 可报 3（Ethereum 1 · Solana 2）

全量 9333（上轮 9320，**+13**）· 新增 id 13（可报 3 / 过滤标记 10）· 重报 0 · `STATUS: DEFILLAMA_RADAR_OK` · 非基线轮。数据源：`https://api.llama.fi/protocols`。
**CF 双取校验通过**：常规取 `cf-cache-status HIT`（etag `W/"6b2b09f5-984975"`、`last-modified Tue, 22 Dec 2026 23:38:29 GMT`、age 273），`?_cb=<epoch>` 取到 **MISS**，两份各 **9333** id、`onlyA=[] onlyB=[]`、`tvl/chains/url` 逐条差异 **0**、全量 TVL 同值 **$376,280,342,947** ⇒ **13 条新增不是缓存假零，也不是同一份边缘快照的重复读数。**

## 可报 3 条

1. **AlphaGrowth Structures**（`9722`）· Ethereum · Dexs · TVL **$1,287,368** · listedAt `2026-12-22T17:16:45Z` · https://structures.alphagrowth.io
   为 RealFi 的 USDrf / sUSDrf 跑 Uniswap v4 hook 池。两次 swap 之间，池子金库把 USDC / USDrf / sUSDrf 借给 Aave（waCoreUSDC）与 Euler v2（eUSDrf-1/2、esUSDrf-1）吃利息，有 swap 进来时再抽回做即时流动性 ⇒ LP 同时赚 swap 费与借贷收益。`misrepresentedTokens=false`，methodology 明写只算两个 hook 池金库的资产，未提重复计。audits **0**、无 github。

2. **Gabox**（`9730`）· Solana · Launchpad · TVL **$188** · listedAt `2026-12-22T18:37:42Z` · url 空
   Solana 上的 gacha（抽卡）发射台：每个币一台独立机器，用户开包抽该机器的代币，或自己上线一台机器发新币，新币在 Meteora 联合曲线上交易。TVL 口径是每台 Gabox 机器（Pool / TokenMachine 账户）里的币储备。audits 0、twitter/github 均无。

3. **SPDR**（`9731`）· Solana · Staking Pool · TVL **$0** · listedAt `2026-12-22T22:07:12Z` · https://spdr.live
   SPDR 代币的单币质押池，锁 6 / 12 个月提高奖励份额。**TVL=0 是口径结果不是故障**：methodology 明写池子里只装 SPDR 自己，计价后为空。`gecko_id=spiderswap`、`twitter=SPDRhub`、audits 0。

## 被挡 10 条（不进报告，只记分布）

- `parent` 挡 **8**：`9719 Avant avkBTC`（Ink · $10.90M · 挂白名单链但 `parent#avant-protocol`）· `9723 otomate.fun` · `9724/9725/9726 Trench Launchpad/Locker/Lending`（三条同 `parent#trenchdex`、同秒 `18:59:53Z`、链全是 `Pulse` 非白名单）· `9727/9728 Totalis Outcome/Combos`（`parent#totalis`，其中 Combos 挂 `Hyperliquid L1`、$180K）· `9729 Hex Bond Lending`（`parent#hex-bond` · Pulse · $64.2K）。★ **被挡侧 TVL $11.14M 是可报侧 $1.288M 的 8.65 倍**，其中 $10.90M 全部来自单条 `9719`。
- `链白名单` 挡 **2**：`9720 Speculate`（Gaming · chains `[]`）· `9721 CardBox`（Physical TCG · chains `[]`）。
- ★ `9728 Totalis Combos` 是**既有已知缺陷的又一例**：它过了链白名单（`Hyperliquid L1`），只因 `parentProtocol` 存在被丢 —— 与 12-19 记的 `9705 Gala Bridge` 同形，结构事实，不改规则。

## 判据读数

- **四桶闭合**：无id 0 · seen 9320 · parent 8 · category 0 · 链白名单 2 = 10 = 过滤标记数 ✓。
- **链命中净变 +15，新增贡献仅 +5，剩余 +10。** 逐格：Ethereum +2（贡献 1）· Base +2（0）· Solana +3（2）· Ink +2（1）· Binance +1（0）· Optimism +1（0）· Hyperliquid L1 +3（1）· Robinhood Chain +1（0）· Arbitrum/BSC/OP Mainnet 0。新增 13 条里只有 **5 条**挂了白名单链、共 **5 个槽**（`9719` 的 Ink 槽被 parent 挡在报告外，但仍计入链命中；`9728` 的 Hyperliquid L1 槽同理）。
- ★★ **「剩余」的机制本轮被坐实为老条目 backfill，但本轮那 10 槽无法单独钉死 —— 因为没存 R57 的逐 id chains 快照。** 用 R55 存的 `cb/chains-r55.json.gz`（逐 id chains，9307 条）与当轮 payload 对差，跨 R55→R58 三天口径如下：
  - 白名单链集合发生变化的 pre-R55 id **只有 7 条**，全部**新增链、零删除**，合计 **+15** 槽：`7730 TxFlow Bridge`（+Base/Binance/Ethereum/Hyperliquid L1/Optimism/Solana **六槽**,老条目一次性补齐多链）· `9330 ALPHA Launchpad`（+Hyperliquid L1/Ink）· `8318 Sherwood`（+Ethereum/Solana）· `8589 Bucket Shop`（+Base/Robinhood Chain）· `4436 Iskra Fi`（+Base）· `7923 3F`（+Base）· `9325 CoinLotto`（+Robinhood Chain）。
  - R55 之后才入 seen 的 **26 条**（= R57 的 13 + R58 的 13）当前共挂 **9** 槽。
  - 配平：R55 合计 **6688** + 9 + 15 = **6712** = 本轮 11 链合计（`sum()` 回读）。**残差 0。**
  ⇒ 三天里白名单链多出的 24 槽，**15 槽来自 7 条老条目的 backfill（单条 `7730` 就占 6）**、9 槽来自新 id。**这证明「剩余」的主因是老条目改写 `chains` 而非新增被过滤后的残影**；但 R57 那 +9 与本轮 +15 的切分**没有快照可拆**，所以本轮「剩余 +10」本身仍不可逐条归因 —— 只能说同族，不能说就是这 10 条。★ 若要下轮可拆，须每轮落一份 `cb/chains-rNN.json.gz`。
- **三窗配平闭合（跨两天窗，序号不续记）**：以 R56 锚点 `12-21T00:46Z` 重算本轮 payload 并剔除 R56 之后新增的 26 条 ⇒ **65 / 219 / 979**，与 R56 记录值**逐格一致**（「晚挂载定式」第七次零残差复现）。本轮实测（参考时刻 `12-23T00:02Z`）⇒ **61 / 237 / 980**：滑出 **30 / 8 / 25**、滑入 **26 / 26 / 26**。
  `65 − 30 + 26 = 61` ✓ · `219 − 8 + 26 = 237` ✓ · `979 − 25 + 26 = 980` ✓
  ★ 序号不续记的原因：上一组落库序号是 R54 的「第十六次」，R57 无记录、R55 亦未编号 ⇒ 连号已断，不臆造新序号。
  ★★ **滑出 30 / 滑入 26 的量级是「跨两天」的口径产物，不是异常、也不是记录。** 中间那一轮 R57（12-22）**没有留下三窗记录**，所以上一组可对账的读数仍是 R56；本轮锚点距 R56 实际 **≈47.3 小时**，两天的登记量在 7 日窗上一起滑出/滑入。前一轮的单日滑出区间是 1–17，按 47h 折算量级自洽。**读法：此处的 30 不可与单日轮次的历史极值横向比。**（要恢复单日粒度，须每轮都落一组三窗读数。）
  滑出全为单日落点、无跨日模糊段：7d 那批集中在 `12-14T04:29Z → 12-15T23:54Z`（`9641`–`9670` 号段，30 条），是 12-14/15 两天批量登记的整段滑出 7 日窗；30d 八条为 `9486`–`9493`（`11-21T02:35Z`–`11-22T22:26Z`）；90d 二十五条为 `8715`–`8741`（`09-22T00:57Z`–`09-23T23:30Z`）。滑入 26 条最早 `12-19T18:11Z`。
- **孪生对逐个目眼核（因 `BSC=0` / `OP Mainnet=0` 不告警，见下）**：`Binance=1187` / `BSC=0` ✓ 映射工作；`Optimism=403` / `OP Mainnet=0` ✓。11 链全部 ≥3 命中（除两个孪生零侧），无拼错、无改名。
- **`seen` 9336 > 全量 9333**，差 3 条仍是 `4818` / `5496` / `<5471>` 三条 10-28 基线残留 —— seen 只增不减，符合设计，非损坏（无 `⚠️`、`STATUS` 为 `OK`）。`notified is None` 恰为 3，即本轮可报集合，计数闭合。
- 结构读数：空链 **1774(+9)** · `tvl=null` **2658(+19)** · 空链 ⊂ `tvl=null` **第三十轮成立**（1774 条里非空 0）· `listedAt` 缺失 **1679(±0)** · 空链∩缺失 **974(±0)** · 未来 `listedAt` **0（连续第三十一轮）** · 非数字 id **0（连续第十三轮）** · `max id=9731` · 链标签 **528(±0)** · 同秒 ≥3 簇 **37(+1)**，最大仍 22（`2026-10-07T13:38:45Z`）· `url` 空 **4119 = 44.1%（+18；另有 45 条是纯空格 `' '`，按同一口径不计入；若计入按 44.6%）**，13 条新增里 4 条有 url。
- **批量指纹**：`Trench Launchpad / Trench Locker / Trench Lending` 三条**同秒 `18:59:53Z`**、同 `parent#trenchdex`、同链 `Pulse` ⇒ 版本铺开，按 12-18 判据（约束在 `parent`/`category` 而非时间间隔）计一次批量指纹，且整组被 `parent` 挡。另 `9727/9728 Totalis` 两条相隔 43 秒同 parent，亦为一次铺开。
- 全量 TVL **$376.28B**（R56 $367.65B，**+2.35%**）。本轮新增体量仅 $1.29M，该变化几乎全来自存量，只作背景、不进判断。
- 单侧读数：加密侧 3 / AI 侧 0。**本通道只覆盖加密，零命中不代表任何一侧没动静。**
- 已通知 2026-12-22 的 2 条（`9716 inkcoming` / `9711 Octopad`）本轮不再出现，`notified` 日期态生效。
