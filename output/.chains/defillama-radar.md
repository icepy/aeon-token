第 50 轮完成。以下是本轮报告。

---

# defillama-radar 第 50 轮

**全量 9249（+7）· 新增 id 7 · 可报 0 · `STATUS: DEFILLAMA_RADAR_OK`**

报告级 0 ⇒ 未发通知、未重写 `report.md`。`out.json` 为空数组。seen 写入 9252 条。

## 7 条新增，全部被过滤

| id | 名称 | 类目 | parent | chains |
|---|---|---|---|---|
| 9641 | Kalos Launch | Launchpad | `parent#kalos` | Elysium Kinetiq · **Robinhood Chain** · **Base** · **Binance** · **Hyperliquid L1** |
| 9642 | Qubyt DEX | Dexs | `parent#qubyt` | Starknet |
| 9643 | HERMES | Derivatives | — | `[]` |
| 9644 | Doggy Diamondz Vault | Indexes | `parent#doggy-diamondz` | **Base** · **Arbitrum** · **Robinhood Chain** · **Hyperliquid L1** |
| 9645 | Doggy Diamondz Lockz | Token Locker | `parent#doggy-diamondz` | **Arbitrum** · **Robinhood Chain** · **Base** |
| 9646 | Comet | Launchpad | — | `[]` |
| 9647 | Hypurr Desk | **Interface** | — | `[]` |

## 判据级 ①：`parent` 桶首次成为主因

7 条新增 4 条被 `parentProtocol` 挡。其中 `9641`/`9644`/`9645` 三条**合计挂 11 个白名单链槽**（Base 3 · Robinhood Chain 3 · Arbitrum 2 · Hyperliquid L1 2 · Binance 1），且都已有真实 TVL：$27,990.66 / $45.75 / $10.31。被丢掉的正是最像信号的三条。

`9642` 双桶同挡（parent + Starknet 不在白名单）；`9643`/`9646` 单因空链；`9647` 是本轮 `EXCL_CATEGORY` 唯一真实命中。这是版本号铺开规则的既定代价，不是故障——但这三条若要进报告，只能靠父条目重新登记，实际等于永久排除。

## 判据级 ②：三窗配平第十一次连续闭合，7d 首次净增

锚点 12-15T00:01Z、闭区间 `lo ≤ t ≤ ref`：

| 窗 | 记录 | 滑出 | 滑入 | 预测 | 实测 |
|---|---|---|---|---|---|
| 7d | 46 | 3 | 7 | 50 | **50** ✓ |
| 30d | 202 | 12 | 7 | 197 | **197** ✓ |
| 90d | 985 | 7 | 7 | 985 | **985** ✓ |

7d 是三窗里唯一净增（+4）。7 条新增有 6 条挤在 12-14T16:38–17:47 的 69 分钟内，但跨 5 个 category、分属 4 个 parent 或独立条目 ⇒ 按 12-07 判据不算批量指纹。30d 滑出 12 条为近十三轮最高，仍逐格闭合。

## 判据级 ③：链命中首次「贡献 +11 / 净变 +3 / 剩余 −8」

| 链 | R49 | R50 | Δ | 新增贡献 | 剩余 |
|---|---|---|---|---|---|
| Base | 961 | 961 | 0 | +3 | **−3** |
| Arbitrum | 1067 | 1067 | 0 | +2 | **−2** |
| Hyperliquid L1 | 231 | 231 | 0 | +2 | **−2** |
| Binance | 1178 | 1178 | 0 | +1 | **−1** |
| Robinhood Chain | 351 | **354** | **+3** | +3 | 0 |

三项排除：非链名漂移（含 robinhood 的链名仍只一种，Elysium 写法稳定）；**非 `chains`/`chainTvls` 脱节**（9 条白名单链「chainTvls 有非零量但 chains 缺槽」全为 0 条，该假设彻底否掉）；非 parent 子卡下架（三个 parent 全部在册）。

⇒ 只能归**老条目直接改写 `chains`，净丢 8 个白名单槽**。本轮 6 条白名单链 Δ 为 0，其中 4 条实为「+贡献 −改写」相消——**Δ=0 从此完全不可读，必须逐轮拆新增贡献。**

## 判据级 ④：`url` 空率高龄段三轮逐字冻结

`url` 空 4056→4063(+7) · `domain` 非空 466→473(+7) · 两者皆空 **3639(+0)**。7 条新增 7/7 `url` 为空、7/7 有 `domain`（kalos.fun、qubyt.fun、hermesliquid.xyz、vault/lockz.diamondz.one、comet.space、hypurr.app）。

分龄复算：120–365d 17.5%（与 R49 同）· **365d+ 2936/5637 = 52.1%（连续第三轮逐字相同）**。⇒ 老条目永不补 `url`，R49 的 −45 回填本轮未延续——**「回填」是事件不是趋势**。

## 结构读数

空链 1734→**1738(+4)** · `tvl=null` 2607→**2611(+4)** · 空链 ⊂ `tvl=null` 第二十三轮成立 · `listedAt` 缺失 1679(+0) · 未来 `listedAt` 0（第二十四轮）· `max_id=9647`、**`9648` 缺席** · 数字 id 9249、非数字 id 0（第六轮）· 链标签 528(+0) · 单条只因链 145(+0) · 同秒 ≥3 簇 34(+0) · 链槽合计 15869(+15)。

**新记口径缺口**：空链 +4 但新增只占 3 条，第 4 条来自老条目改写而本轮无法给 id——`output/defillama/cb/` 只有 10-28 旧档（8919 条、`max_id=9312`），没有 R49 payload 快照。要定位单轮结构性 ±1，必须在当轮存快照。

## seen 与缓存

`<5471>` 非数字键仍在；`4818`/`5496` 连续第二轮不在 payload（下架未回流）。`notified is None` 计数 0。

常规与随机 `?_cb` + `no-cache` **两份均 `MISS`**（源站 12-14T23:02:19 刚更新）。etag 同为 `W/"6b20757b-96e2dd"`、各 9249 条、`only_a=only_b=[]`、字段差异 0 条、全量 TVL 两份同为 **$362,313,675,124.41** ⇒ +7 非假差集，0 可报非缓存假零。双 `MISS` 不是异常：内容逐字相同即证源站稳定。

**单侧读数**：加密侧 0 / AI 侧 0（源偏差，每轮必记）。

## Summary

- 执行 `skills/defillama-radar/scan.py`（无 var，正式轮），一次 `GET /protocols`，未碰 RPC。
- 结果：全量 9249 / 新增 7 / 可报 0 / `DEFILLAMA_RADAR_OK`；**未发通知**（报告级 0 铁律），`report.md` 未重写，`out.json` 为空数组。
- 写入：`memory/defillama-seen.json`（脚本写，9252 条）、`output/defillama/audit.log`、`memory/topics/defillama-radar.md`（新增第 50 轮节 + frontmatter 摘要与 `timestamp: 2026-12-15T00:20:00Z`）、`memory/MEMORY.md`（`defillama-radar` 行更新，压缩回 8163 字节）、`memory/logs/2026-12-15.md`（新建）。
- 审计脚本留在 `output/defillama/audit50a–k.py`。
- 后续：若要定位单轮结构 ±1，需改为每轮落 payload 快照（属 `skills/` 内改动，未动框架层）。
