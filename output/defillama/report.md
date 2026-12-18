**defillama-radar 第 53 轮** · 可报 2 · 全量 9281（+6）

## Obex

- 链：`Ethereum` · 类目：Onchain Capital Allocator · TVL **$229.11M**
- 一句话：Sky 生态的机构级稳定币孵化器，$2.5B 授权额度；TVL 是 Obex ALM 代理持有的 syrupUSDC 与 USDC
- `listedAt` 2026-12-17T03:12:34Z · `slug=obex` · `domain=obex.xyz` · `twitter`/`url` 均为空
- ★ 本轮 TVL 最高的新增，且是近 30 天新增里的第一（第二 `9540 Lista Launchpool Staking` 仅 $34.43M，**6.7 倍差**）
- ⚠️ 双计标注：DefiLlama 自述 `syrupUSDC` 与 Maple 的列表重复计算（`misrepresentedTokens=false` 但 methodology 里写了 doublecounted）—— 读数按原值带，不做校正

## The Prospectors Reserve

- 链：`Robinhood Chain` · 类目：Reserve Currency · TVL **$658.74**
- 一句话：以 USDG 金库为背书的储备货币，`$PROSPECT` 可按份额向金库赎回，游戏收入也注入金库
- `listedAt` 2026-12-17T03:16:44Z · `slug=the-prospectors-reserve` · `domain=prospectorsreserve.xyz` · `twitter=ProspectorsRsv` · `url` 为空

## 被挡 4 条（已钉 `filtered`，永不补报）

- `9674 Ether Share` · 空链（描述写 Robinhood Chain，但 `chains=[]`）· Launchpad · `parent=null` · 12-17T03:07:15Z
- `9679 Vanta Network` · 空链 · Decentralized AI · Bittensor Subnet 8 · `parent=null` · 12-17T21:28:05Z
- `9675 Brasil Bitcoin` · CEX 类目 · 15 链 · TVL $2.69M · 12-17T03:09:46Z（`EXCL_CATEGORY` 挡）
- `9676 Kuantum` · `Kadena` 不在白名单 · Wallets · TVL $431.52 · 12-17T03:11:29Z

## 读数

- 丢弃：seen 9275 · category 1 · 链白名单 3 · parent 0 · 无 id 0
- `STATUS: DEFILLAMA_RADAR_OK` · 非基线轮 · 无 ⚠️ · 链名启动校验全过（11 条白名单无低命中、两组孪生各自非 0）
- 单侧读数：加密侧 **2** / AI 侧 0（源偏差，别把高命中读成词表变准）
- 缓存校验：常规 `HIT`（etag `W/"6b2469fd-9767f0"`、`last-modified Thu, 17 Dec 2026 23:02:21 GMT`、`age 205`）；`?_cb` + `no-cache` 取 **`MISS`**，两份各 9281 id、`only_a=[] only_b=[]`、逐条字段差异 **0**、全量 TVL 同为 **$368,543,333,137.84** ⇒ +6 非假差集，2 可报非缓存假零。
