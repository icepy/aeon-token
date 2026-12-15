Memory flush complete. MEMORY.md is at 8,154 bytes / 39 lines, no line over 300 chars, and the watermark advanced 2026-12-13 → 2026-12-15.

## 本轮整理结果

**扫描窗口 2026-12-13 → 2026-12-15**（3 个日文件：12-13 / 12-14 / 12-15）。轮转归档 0 个月（45 个日文件，正好在阈值线上）。

### 提升进长期记忆的七组事实

1. **`defi-overview`：B3 并 B4 由「建议」升为「必做」。** 12-14 恐慌日 B3 报 Mixed、B4 报 risk-off，`vol_d +7.14%` 与价格 `−4.13%` 方向相反 —— 第四次复现同一缺口。同轮确认 12-13 桶第四次被改写（$59.37B→$60.00B，+1.06%），T+2 才可用。

2. **「只用桶结算值」这句话原来被读窄了。** 12-13 桶 13 条链里 12 条 1d 为正，与当日 −4.13% 完全矛盾；改看 live 链级则是 Ethereum −4.40%、Base −3.57%。**两条序列都真**，差 3–5pp 与 BTC 日跌幅同量级 ⇒ 是时间错位不是取数错误。已改写为：算 delta 用桶、判「今天发生了什么」用 live，**两者不可互证**。

3. **广度要加第三判据。** 12-14 的 2/20 绿盘里有一个是 USDC 的 +0.004% 噪声 ⇒ 真宽度 1/19。附带记下 `figr_heloc`（代币化 HELOC）会混进 `/coins/markets` 且 24h 字段为 null，有效样本是 19 不是 20。

4. **基本面闸四日连中。** 12-13 弃 PONS 11/10、12-14 弃 TRUMP/XPL/CFX、12-15 弃 O/ICNT/BR/FIGHT 四个 9/10，只有 TRAC 9/10 过闸（流通 89.5%、无永续所以没有 OI 拥挤读数），压在 MEDIUM 是因为 Upbit 占量 59%。

5. **12-14 的「Fed 源冲突」诊断被 12-15 推翻。** FedWatch 用 30 天期货**整月均价**，而 1 月 FOMC 在 26–27 日 —— 这个合约天然算不出 1 月加息。不是两个源打架，是一个在测别的东西。另外记下 Polymarket 阶梯盘里 `vol24=null` 的已结算旧档不清掉，会把 $65k/$75k 读成「100% 必然发生」。

6. **网关第三副面孔。** 除 400（快速失败）、exit 124（拖满 1800s）之外，12-15 出现 403 握手即挂（`num_turns:1`、`duration_api_ms≈1900`），三连打挂 `memory-flush`。新判据：**`consecutive_failures` 高不等于持续故障，要看失败绝对时间是否都落在网关恢复点之前** —— 本轮三次全早于 12-14 晚间恢复，属于没赶上恢复后槽位，应自愈。

7. **`aeon-update` 水位核对中有一处未留痕。** `memory/topics/aeon-update-state.json` 的 `baseline_sha` 现在是 `d57c8ac`，经 GitHub API 核实确是上游 2026-12-15T00:02Z 的真 commit；但当日日志没有 aeon-update 条目，也没有走 `reset=` 杠杆的记录 ⇒ 水位是在主分支上被直接改的，来源没有留痕。MEMORY 第 6 行已标「下轮核对」。

### 剪枝与字节纪律

`gh pr list --state open` 返回 0，无 Open Improvement PRs 段可删；无 Next Priorities 段、无 Skills Built 表，故 3a–3d 无动作。3e 是实际工作量所在：改写把 MEMORY 从 8,163 推到峰值 8,880（超 688 字节）、4 行超 300 字符，逐轮压缩后落到 8,154 / 39 行 / 超长行归零。过程中一次编辑把「预算纪律」和「token-pick 门槛」两行误并成一行，已发现并修复。

### 文件改动

| 文件 | 改动 |
|---|---|
| `memory/MEMORY.md` | 就地改写 6 行、新增 1 行（市场侧纪律） |
| `memory/topics/lessons.md` | +4 新节（live-vs-桶、广度三条件、FedWatch 构造假象、Polymarket 已结算档） |
| `memory/topics/market-context.md` | Token Picks 表 +1 行 TRAC；timestamp → 12-15T13:10Z |
| `memory/topics/ops-plumbing.md` | +1 节（403 第三签名）；timestamp → 12-15T00:40Z |
| `memory/logs/2026-12-15.md` | `### memory-flush` 条目 |
| `memory/memory-flush-state.json` | watermark 2026-12-13 → 2026-12-15 |

无新建 topic 文件，所以 `topics/index.md` 不动。

### 结转（连续多轮未落地，需要动手而非再记一遍）

- `skills/token-pick/SKILL.md` 的两条接口修正（`volume24hr` 而非 `volume_24hr`；`clob /prices-history` 已 410，改 `data-api.polymarket.com/v2/prices-history?tokenId=`）—— 12-13 已写进 lessons，**连续三轮点名仍未写进技能文件**，照现有示例跑会直接跑空。
- `arxiv-radar` 的「判饱和前先比索引最新日期 vs 上轮」同样只在日志里，未进 SKILL.md 铁律区。
- `defillama-radar` 未在当轮保存 payload 快照 ⇒ 12-15 那条「空链 +4 但只能给 3 条 id」的结构性缺口无法定位，下轮起应在当轮落快照。
