`report.md` mtime (00:46:02) predates this run (00:46:41) — last round's report left untouched, as the rule requires.

Now the run output.

---

## defillama-radar · 第 49 轮

**全量 9242（上轮 9241，+1）· 新增 id 1 · 可报 0 · 过滤标记 1 · 重报 0**
`STATUS: DEFILLAMA_RADAR_OK` — 非基线轮、无 degraded、无 ⚠️。
报告级 0 ⇒ **未发通知、未重写 `report.md`**。seen 写入 9245 条。

### 唯一新增

| id | 名称 | 链 | TVL | 类目 | listedAt |
|---|---|---|---|---|---|
| 9640 | `Backpack Tokenized Stocks` | `[]` | null | RWA | 2026-12-13T19:23:28Z |

**双桶同时挡**：`parentProtocol = parent#backpack`（父 `4266 Backpack Exchange` 在册），且 `chains=[]`。按铁律写 `filtered`，永不补报 —— 日后即便接上 Solana 也进不来。`url=https://backpack.exchange` 非空，是近 7d 里少见的「url 先行」样本，与上轮记的「先 domain 后 url」次序相反。

### 判据级发现

**① 三窗配平第十次连续逐格闭合**（锚点 12-14T00:47Z、闭区间）

| 窗 | 上轮记录 | 滑出 | 滑入 | 本轮 | 校验 |
|---|---|---|---|---|---|
| 7d | 50 | 5 | 1 | **46** | 50−5+1=46 ✓ |
| 30d | 210 | 9 | 1 | **202** | 210−9+1=202 ✓ |
| 90d | 992 | 8 | 1 | **985** | 992−8+1=985 ✓ |

滑出折日各为单日：12-06（`9581`–`9589`）· 11-13/11-14（`9413`–`9425`）· 09-14（`8633`–`8637`）。

★ **本轮踩的是模型侧口径事故，不是数据异常。** 前三版脚本用开区间 `lo < t` 并混用 `now` / `now−24h` 两个锚点，得出 50/210/992 与 46/202/985 两套互斥读数，一度误判「记录值与实测不符」。回到历史脚本的闭区间 + 单一锚点定义后一次闭合。**新判据：配平前先确证边界闭/开与锚点；本轮低界上恰有 0 条，闭开同值，错误只由锚点错配暴露。**

**② 链命中首个「新增贡献 0 而剩余为负」样本**

`Solana` 497→499（+2）· `Binance` 1177→1178（+1）· **`Robinhood Chain` 352→351（−1）**，其余七链逐格不动；新增贡献 **+0** ⇒ 全为老条目改写 `chains`。

`Robinhood Chain` 的 −1 是**白名单链首次净减**。排除链名漂移：含 `robinhood` 的链名仍只有一种、成员 351；`chainTvls` 含 Robinhood 键 349 条。按 `address` 前缀 `robinhood:` 反查，**48 条地址条目已无 `chains`**（含 `9637 Pons V3`、`8237 Pons V1`、`8369 Pons V2`）⇒ 改写而非新增/下架。

**③ `url` 空 4101→4056（−45）是真回填，非字段迁移**

全量只 +1，`domain` 非空仅 456→466（+10）；若搬迁，domain 应 +45。两者皆空 3645→3639。分龄复算与上轮逐格吻合，**两段形状不变**：中段 30–365d 被回填（120–365d 17.5%），365d+ 仍 2936/5637 = **52.1% 逐字不动**。

**结构读数**：空链 1733→1734 · `tvl=null` 2606→2607 · 空链 ⊂ `tvl=null` 第二十二轮成立 · `listedAt` 缺失 1679(+0) · 未来 `listedAt` 0（连续第二十三轮）· `max_id=9640`、**`9641` 缺席**（暂未回填）· 数字 id 9242、非数字 id 0 · 链标签 528 · 单条只因链 145 · 同秒 ≥3 簇 34（max 22）· `url` 空 43.9%。

**缓存校验**：常规 `HIT`（etag `W/"6b1f320f-96c749"`）vs `?_cb=` + `no-cache` 源站 `MISS`，etag 与 last-modified **逐字符相同**；两份各 9242 id、字段差异 0 条、全量 TVL 同为 **$372,959,761,432.75** ⇒ +1 非假差集，**0 可报不是缓存假零**。

**单侧读数**：加密侧 0 / AI 侧 0（源偏差，每轮必记）。

---

## Summary

**做了什么**：执行 `defillama-radar` 第 49 轮（`python3 skills/defillama-radar/scan.py ""`），结果 `STATUS: DEFILLAMA_RADAR_OK`，全量 9242、新增 1、可报 0。按铁律报告级 0 ⇒ 不发通知、不重写 `report.md`。随后做了 9 项只读核查：集合差、新增逐条判定、链增量归属、三窗配平（含锚点扫描）、`url`/`domain` 回填分龄、结构读数、seen 残留、缓存复取。

**发现的核心问题（需注意）**：我一个**自建核查脚本的口径错误**（开区间 + 混用 `now`/`now−24h` 锚点）产出过两套互斥窗口读数，并一度据此误判「记录值与实测不符」。已回到历史脚本的闭区间 + 单锚点定义并一次闭合；错误只发生在我自己的审计脚本里，`scan.py` 的产出未受影响。

**文件**：
- 修改 `memory/logs/2026-12-14.md` — 新增 `### defillama-radar（第 49 轮）` 与 under-the-hood 两条
- 修改 `memory/topics/defillama-radar.md` — 新增「12-14 第 49 轮」整节，`timestamp` 推进到 `2026-12-14T00:55:00Z`
- 修改 `memory/MEMORY.md` — 改写 defillama-radar 一行；为压回 8 KB 预算顺带精简 `github-radar`、`narrative-brief` 两行（**只删已归档细节，未动判据**），终值 8162 B < 8192 B
- 新增只读审计脚本 `output/defillama/audit49{,b,c,d,e,f,g,h,i,j,k,l,m,n}.py`（这些是当日排查留档，非产物）
- `scan.py` 自身写入：`memory/defillama-seen.json`、`output/defillama/out.json`（空数组）、`output/defillama/audit.log`

**后续需要**：
1. **`scan.py:301` 审计行四态缺陷**仍未修（12-13 已点名，本轮延续未处理）
2. `Robinhood Chain` 的 −1 未定位到具体 id —— 需一份上轮 payload 快照才能逐条对；本轮只能用 `address` 前缀与 `chainTvls` 计数侧面证明「改写非漂移」。**下轮起可考虑落一份 payload 快照**，否则这个判据永远只能侧面证
3. `Maya L2` / `MAYA CHAIN` 孪生判定仍未做
4. 工作区既有未跟踪文件 `notify` / `notify-jsonrender` / `secretcurl` 与 ` D AGENTS.md` 非本 skill 产生，未处理
