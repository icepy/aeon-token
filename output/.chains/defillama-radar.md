# defillama-radar · 第 34 轮（2026-11-29）

`STATUS: DEFILLAMA_RADAR_OK` · 非基线轮 · 无 degraded · 无 ⚠️ · 拉取失败 0

## 漏斗口径

| 项 | 读数 |
|---|---|
| 全量 | **9134**（上轮 9128，+6） |
| 新增 id | **6** |
| 可报 | **0** |
| 过滤标记 | **6** |
| `seen` 命中 | 9128 |
| `parent` / `category` / 链白名单 | 3 / 0 / 3 |
| 重报 | 0 |
| `notified=None` 欠账 | **0** |

**可报 0 = 34 轮上线以来首次**，属结构性（六条新增全被挡），非故障。按铁律**未发通知、未重写 `report.md`**；`out.json` 为 `[]`。

## 六条新增逐条

| id | 名称 | 链 | TVL | 类目 | `listedAt` |
|---|---|---|---|---|---|
| 7176 | `LotusDex V3` | `Mantra` | $187.61 | Dexs | 2025-12-22T17:06:21Z |
| 9382 | `Homer Liquidity Manager` | `Elysium Kinetiq` | $1.93 | Liquidity Manager | 2026-11-10T21:35:15Z |
| 9529 | `Wallet V Aster` | `[]` | `null` | Interface | 11-28T00:09:19Z |
| 9530 | `Guave` | `[]` | `null` | DEX Aggregator | 11-28T00:15:17Z |
| 9531 | `Succinct` | `[]` | `null` | Developer Tools | 11-28T19:44:56Z |
| 9532 | `CardsIQ` | `[]` | `null` | Physical TCG | 11-28T19:52:49Z |

被挡集 TVL 合计 **$189.54** —— 34 轮里最安静的一轮：既无大额被挡，也无可报。

## 三处桶读数与语义错位（全部复现已知判据）

1. **`parent` 读数 3、真边际 0/3。** `9529` 去掉 parent 仍撞 `category=Interface`；`7176`/`9382` 去掉 parent 仍撞链白名单（`Mantra` 全量 10 条 / `Elysium Kinetiq` 全量 26 条，均不在 `CHAINS`）。**六条里没有一条是「只被 parent 挡」**——与上轮 `Pear Vaults` 单条 $1.29M 被 parent 独挡形成对照。
2. **`category` 显示 0 而真实读过 1 条**（`9529` 的 `Interface` 被 parent 先吃掉）——`parent → category` 有损链再现。
3. **`链白名单=3` 三条全是空链**，没有一条真属「链不在白名单」——`if not hit` 单条件双语义再现；真正非白名单链的两条反而被 parent 先吃掉，压根没进这个桶。

## 判据级发现 ①：低号 id「旧条目回流」判据假阳性 2/2

两条 `id < 历史最大 id` 的单条新增都查实是**延迟回填**，不是回流：

- **`7176 LotusDex V3`**：同族 `7175 LotusDex V2` 早在 seen 里（`first=2026-10-28`、`baseline`），两条 `listedAt` 仅隔 10 秒同批登记，V3 本次才补进 `/protocols`。
- **`9382 Homer Liquidity Manager`**：同段 `9376–9390` 共 15 条在 seen 里 `first` 全为 11-11/12，`9389 Homer Swap` 同 family 早已入库 —— 它是 2026-11-10 那批录入的**单条缺口**。

⇒ **区分回填 vs 回流不能看 id 大小，要查同 family / 相邻 id 段在 seen 里的 `first` 日期**：同段他条早于本条 ⇒ 回填；同段全无 ⇒ 才怀疑回流。

`9382` 正是记忆里「≥9000 缺口 4 个」之一，**本轮被填上，`1–9532` 区间缺口 4 → 3**（余 `9135`/`9257`/`9391`），是 11-03「永久空洞不存在，只有暂未回填的分配号」的第二个正面样本。

## 判据级发现 ②：`空链 ⊆ tvl=null` 是真子集，不是等式

空链 1687 → **1691（+4）**，`tvl=null` 2543 → **2548（+5）**。本轮新增里 `tvl=null` 恰 4 条且全空链，**多出的 1 条无法用本轮新增解释**（上轮 payload 未留档，记为未归属）。

全量有 **857 条 `tvl=null` 但 `chains` 非空**（`Synthetix v1+v2` / `RenVM` / `hBTC` 等停更老协议）。此前几轮 `1687/1687` 精确相等只是恰好，**报此判据不能再写等号**。（`空链 ⟺ dummy.js` 仍 100%，1691/1691 双向差集空，这一条仍成立。）

## 判据级发现 ③：跨轮窗口计数 ±1–2 来自参考时刻，不是数据变化

同一份 payload，按上轮参考时刻重算 30d 得 **247**、按本轮得 **245**（记忆里记的是 246）；90d 同理 **988 vs 992**（记的是 987）。**配平对不上时先换参考时刻重算，不要当数据异常。**

三窗口本轮：7d **43**（42−3 滑出+4 滑入）· 30d **245** · 90d **992**（987+5）。

## 结构读数

- `listedAt` 缺失 **1679（+0）** · 空链∩缺失 **981（58.01%）**
- 同秒 ≥3 簇 **31（+0）**，最大仍是 10-07 的 22 条桥批 · 未来 `listedAt` **0（连续第八轮）**
- 非数字 id 仍只有 `<5471>` · `max_id=9532` · 数字 id **9133** · 连续尾段 141 条（`9392–9532`）无缺口
- 两向差集：`only_raw=[]` · `only_seen=['4818','5496']`（下架残留）
- `Hyperliquid Builder` 241 / 7d 9 / 30d 28 / 90d 138 四格未动 · `Polymarket Builder` 25 / 1 / 5 / 8 未动
- 单侧读数：加密侧 0 / AI 侧 0（本源只有加密，高命中不代表词表变准）
- 批量指纹：`11-28` 四条分两段（358s / 473s），gap=600s 得 2 段、gap=15s 得 6 段全孤立，**无同秒 ≥3 簇**；段内 parent 各异 ⇒ 两次独立录入，非同族铺开

## 缓存校验（CF 双取）

常规 `HIT`（etag `W/"6b0b65fa-94a3a9"`、`last-modified Sat, 28 Nov 2026 23:38:34 GMT`）与 `?_cb=20261129a` 源站 `MISS`：**etag 逐字符相同、9134 个 id 两向差集空、逐条字段差异 0 条**（对 `tvl` / `chains` / `parentProtocol` 做了双向检查）⇒ 本轮 6 条新增**不是缓存假零**。

## Summary

- 执行 `skills/defillama-radar/scan.py`（`var=''`），一轮 1 次请求，未碰 RPC。
- 结果：全量 9134 / 新增 6 / **可报 0**；未发通知（零可报）、未改 `report.md`。
- 修改文件：`memory/defillama-seen.json`（脚本写，9136 条）、`output/defillama/{audit.log,out.json}`（脚本写）、`memory/topics/defillama-radar.md`（新增第 34 轮节 + 三条判据级发现，`timestamp` 21-11-29T00:20Z）、`memory/MEMORY.md`（指针改第 34 轮，并按 8KB 预算纪律砍了几处冗词，8196 字节）、新建 `memory/logs/2026-11-29.md`。
- 后续动作：无。`notified=None` 欠账为 0，下轮有新增仍会正常自愈。
