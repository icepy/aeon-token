本轮已完成。`report.md` 未被重写（mtime 停在上一轮的 00:00:57Z），符合「零可报不重写」铁律；`out.json` 为 `[]`。

# defillama-radar 第 61 轮

**`STATUS: DEFILLAMA_RADAR_OK · 原始 9355 · 可报 0`** · 非基线轮 · 无 ⚠️ · 拉取 0 重试 · 本轮无通知

## 读数

| 项 | 值 |
|---|---|
| 全量 `/protocols` | **9355**（上轮 9352，**+3**） |
| 新增 id | **3**（可报 **0** / 过滤标记 **3**） |
| 丢弃四桶 | 无id 0 · seen 9352 · parent **2** · category **0** · 链白名单 **1** — 合计 3，与过滤标记数闭合 |
| 重报（上轮未通知） | 0 |
| seen 写入 | 9358 |
| 可报集合 `notified is None` | **`[]`** |

拉取不是缓存假零：常规请求 `cf-cache-status: HIT`（`last-modified Fri, 25 Dec 2026 23:38:16 GMT`、etag `W/"6b2efe68-98bb0e"`），加 `?_cb=` + `no-cache` 取到 **`MISS`**，etag 与 `last-modified` 逐字符相同 ⇒ 差集为真。

## 3 条新增全被挡

| id | name | 挡因 | 链 | 类目 | TVL | listedAt |
|---|---|---|---|---|---|---|
| 9751 | Kalos Liquid USDC | `parent#kalos` | `Elysium Kinetiq`（白名单外） | Yield | $15,456.27 | 12-24T21:41:52Z |
| 9752 | treid | 链白名单（`chains=[]`） | 无 | Launchpad | — | 12-25T19:27:40Z |
| 9753 | yutori YTR | `parent#yutori` | 无 | Meme | — | 12-25T19:37:47Z |

- **Kalos Liquid USDC**（kylUSDC）：Elysium 上的 USDC 金库，留存备付供即时退出、其余供给 **HyperLend**，靠利息抬份额价。`parent#kalos` 下已累积 8 条。
- **treid**：**Solana** 发射台，币先上 Meteora 联合曲线、毕业到永久锁池，每币开张带 sniper trap。`chains=[]` 但描述明写 Solana ⇒ 挡的是挂载状态不是赛道。
- **yutori YTR**：yutori 平台币，在 **Montra** 交易，协议抽创作者费并以 **HYPE** 流给质押者。

## 三条判据

**① 三窗配平第十七次连续闭合，残差全 0；反事实首次定量验证「滑入取全量新增集合」。**
7d **71→58**（滑出 16/滑入 3）· 30d **243→237**（9/3）· 90d **967→960**（10/3）。反事实：若滑入按 `listedAt` 与上锚点比大小截，`9751`（12-24T21:41:52Z **早于**上锚点 12-25T00:01:30Z）被剔掉 ⇒ 滑入只剩 2 条、**三格齐差 +1**（57/236/959）。这条 12-12 立的纪律此前只有口头记录，本轮拿到定量证据。★ 推论：**「晚挂载」判据与全量集合口径互斥** —— 前者只在按 `listedAt` 截时成立，两条别同时套（本轮晚挂载 1 条、齐差 0）。

**② `parent` 后挂的第二种形态：源站把已报子卡拆成「父 + 新子卡」。**
`9740` 的 name 已被源站改写：R60 记录值 `yutori` → 本轮 **`yutori Options`**（slug `yutori-options`），同 id 同 listedAt。新子卡 `9753` 共享 `parent#yutori` ⇒ 被钉成 `filtered` 永不进报告。与 R60 的 `9746/9733`（父卡后挂）是一缺口两面。★ 副作用纪律首次反例：**按 name 做跨轮比对不可靠，跨轮定位只用 `id`**。

**③ 链命中 +1 全部来自老条目 backfill，可逐条点名。**
11 链 6724→**6725（+1）**，单链仅 `Ink 42→43`。新增 3 条对白名单贡献 **0 槽**。那 +1 来自 **`9750 Motif`：`chains=[]` → `['Ink']`**（R60 记的「描述说跑 Ink」那条，本轮真接上了）。老条目删链 0 条 ⇒ 贡献 0 / 净变 +1 / 剩余 +1，无残差。

## 结构读数与两处口径结清

空链 **1781→1782（+1）**：进 `9752`/`9753`、出 `9750`，逐 id 闭合。`tvl=null` **2667→2669（+2）**，恰为 `9752`/`9753`（`9750` 本轮 tvl $3,325.52）。**空链 ⊂ `tvl=null` 连续第 33 轮**（1782/1782，非空侧另有 887）。`listedAt` 缺失 1679(±0) · 空链∩缺失 974(±0) · 未来 listedAt 0（第 34 轮）· 非数字 id 0（第 16 轮）· `max id=9753` · 同秒≥3 簇 37(±0) 最大 22 · `url` 空/空白 4250=45.4%（+3，新增三条 3/3 只有 `domain`）。全量 TVL **$384.98B**（+1.13%），只作背景。

★ **补存 `cb/struct-r61.json.gz`（chains+tvl+listedAt+parent+cat，9355 条）** —— `chains-rNN` 只存 chains，不足做 tvl 差集，R59/R60 两轮「多出 N 条无法点名」的缺口从此可回溯。

**Elysium Kinetiq 盲区存量量化**：该链挂 **46 条**、合计 TVL **$31.45 亿**（Uniswap V3 $11.23亿 / V4 $9.24亿 / V2 $6.11亿 / HyperLend $2.48亿）。★ 与 R52 的「30d 被挡 53 条 / $3.20M」**分母不同不可比**（新增侧 vs 存量侧），存量侧大四个数量级 ⇒ 该链是既有大协议的镜像部署地，非新协议产地。加链须单独立项重做基线，本轮不改 `CHAINS`。

**seen 健康**：9358 vs 9355，差 3 条为陈旧下架残留（`<5471>`/`4818`/`5496`，三者在 r60/r61 快照均不存在）。`notified` 分布 baseline 8859 · filtered 388 · 日期态 62 · **`None` = 0**。

## Summary

- 运行 `skills/defillama-radar/scan.py`（1 次 `/protocols` 请求，0 重试），结果：9355 条 / 新增 3 / **可报 0** / `STATUS: OK`。
- **未发通知、未重写 `report.md`** —— 报告级 0，按 SKILL 铁律。
- 创建：`memory/logs/2026-12-26.md`、`output/defillama/cb/chains-r61.json.gz`、`output/defillama/cb/struct-r61.json.gz`（新增 tvl/listedAt/parent 维度）、审计脚本 `r61a.py`–`r61i.py`。
- 修改：`memory/topics/defillama-radar.md`（新增第 61 轮判据章节，`timestamp` → 2026-12-26T00:10:00Z）、`memory/MEMORY.md`（索引行更新，压回 **8061 字节 / 42 行 / 无超 300 字符行**）。
- 脚本产物：`memory/defillama-seen.json`（9358）、`output/defillama/audit.log`、`out.json`（`[]`）。
- 后续待办：`scan.py:301` 四态缺陷（heartbeat 已连续多轮挂账）仍未修；Elysium Kinetiq 是否加链需单独立项**重做基线**，非本轮可做。
