**defillama-radar · 第 48 轮** · 可报 **1** / 新增 6

**goton** · Robinhood Chain · TVL **$27.32** · Launchpad · `listedAt` 2026-12-11T20:51:17Z · `parentProtocol=null` · `url=''`（`domain=https://goton.fun`）· twitter `gotonfun` · github `Goton-Labs` · audits 0
Robinhood Chain 上的自托管代币发射台：代币走联合曲线，毕业后进入 Uniswap v4 池且流动性永久锁定；自定义 v4 hook 在发射时固定创作者税，带防狙击和费用分成。同一套合约也部署在 Arc 与 Elysium，但那两处直接进 Uniswap v4，TVL 计入 Uniswap v4 不入本条。本条 TVL 只算尚未毕业的联合曲线里的 ETH。

**被过滤 5**（首次出现即钉死 `filtered`，永不补报）
- `9634 Mine Drops` — 链白名单（`Wax`）· Gamified Mining · $0.57
- `9636 MeritSwap` — 链白名单（`chains=[]`）· Bridge Aggregator
- `9637 Pons V3` — `parent#pons` · Launchpad
- `9638 Bloxwap Papertrade` — `parent#bloxwap` · Interface
- `9639 SoneVibe V3` — `parent#sonevibe` · Dexs · $1,832.87（Base+Binance 在册，但 parent 先丢）

**读数** · 全量 9241（上轮 9235，**+6**）· seen 写入 9244 · 重报 0 · 非基线轮 · `STATUS: DEFILLAMA_RADAR_OK`，无 ⚠️、无 degraded。
链命中三链各 +1：`Base` 958→959（`9639`）· `Binance` 1176→1177（`9639`）· `Robinhood Chain` 351→352（`9635`）· `Solana` 496→**497**。新增 6 条对白名单贡献 **+4**，故剩余 **+1 全落在 `Solana`**，而本轮无新增挂 Solana ⇒ **一例老条目补 `chains`**（12-10 / 11-27 同族）。其余 7 链逐格不动。

**三窗配平第九次闭合**：上轮 53 / 217 / 991 → 本轮 **50 / 210 / 992**（滑出 9 / 13 / 5，滑入 6 / 6 / 6，逐格 `prev−out+in=now` 全部相等）。
★ 新坑：滑入**不能按 `listedAt` 与本轮锚点截**——6 条新增里 `9634`/`9635` 登记时刻（12-11T20:43/20:51Z）早于上轮拉取锚点却不在上轮 payload 里，按时截只得 4 条滑入、三窗成 48/208/990 全错。

**缓存校验**：常规 `HIT`（etag `W/"6b1dd27c-96a546"`、`last-modified` 12-12T23:02:20Z、age 299）；随机 token + `no-cache` 取 **`MISS`**，etag 与 last-modified 与 HIT 份逐字符相同，两份各 9241 id、`only_a=[] only_b=[]`、7 字段差异 **0 条**、链标签 528=528 ⇒ +6 非假差集。

**结构读数**：空链 1733(+3) · `tvl=null` 2606(+3) · 空链 ⊂ `tvl=null` 第二十一轮成立 · `listedAt` 缺失 1679(+0) · 空链∩缺失 976(+0) · 未来 `listedAt` 0（连续第二十二轮）· `max_id=9639` · 数字 id 9241 · payload 侧非数字 id 0（连续第四轮）· 链标签 528(+0) · 单条只因链 145(+0) · 同秒 ≥3 簇 34(+0)、最大仍 22 · `url` 空 4101/9241=44.4%。

★ **`url` 空率新读数**：`url` 空但 `domain` 非空仅 **456 条（11.1%）**，3645 条两者皆空 ⇒ 空 `url` 基本不是「字段搬去了 `domain`」；近 7 天空 `url` 39 条里 38 条有 `domain`，说明**新条目是先填 `domain` 后补 `url` 的录入次序问题，老条目则从未录入**。

**方向**：本轮唯一可报是 Robinhood Chain 上的 Launchpad —— 与最近两轮同一主线（该链 350→351→352）。加密侧 1 / AI 侧 0（源偏差，必记）。
