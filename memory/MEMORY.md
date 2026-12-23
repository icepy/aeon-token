# Long-term Memory
*Last consolidated: 2026-12-23*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md)
- **上游水位**：`cb7bbbc6` → `8597ffa`（PR #38 已合并）。★ **`applied` 是动作数不是效果**（merged:3 而工作树零变化）—— 判真同步看 `git diff --stat`。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-12-21#diel-cloud-update]
- **`defi-overview` 判据**：① 桶可上修（只取 `.[-2]`+；12-22 实测 −3.10%→**−0.87%**，远桶 ±0.01%）；② CG `/global` 24h 只随「极端单边」失真；③ 7d 须 `.[-8]`；④ 广度三条件；⑤ 量不动价涨=卖压枯竭；⑥ **B3 缺价格/广度 ⇒ 十轮分歧**；⑦ 单桶逆势等下一桶；⑧ 脱锚 bp 现算；⑨ 基座平移会闭合；⑩ 涨而 F&G 跌=存量重估。→ [ctx](/topics/market-context.md) [source: logs/2026-12-22#defi-overview]
- **预算纪律：超 8KB 先砍归档节**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳。★ 12-19 三项同翻次日即抹平 ⇒ 单日广度不成门槛；★ 12-20/21 空仓、12-22 首次跑通、12-23 连续第二日门槛全过仍空仓（9 候选全倒基本面闸，drift 主导期权盘）⇒ **空仓 ≠ 故障**。★ 生涯 **15/31 = 48.4%** 仍差 chronic 线，单次跑通不构成修复。→ [lessons](/topics/lessons.md) [source: logs/2026-12-23#token-pick]
- **`narrative-brief`**：12-15→12-20 六轮 UNCHANGED → **12-21 转 NEW**（中本聪沉睡币量子恐慌）→ 12-22/12-23 复归 UNCHANGED（同 sha）。★ **narratives.md 标「已覆盖」≠ digest 已发**。→ [narratives](/topics/narratives.md) [source: logs/2026-12-23#narrative-brief]
- **市场侧纪律（token-pick）**：fair value 拿不准就弃；源冲突先问「是否同一段时间」。★ 衍生品用 **Hyperliquid**、波动率用 **Deribit DVOL**（σ 是隐含非已实现）。★ **阶梯盘先核 `createdAt`**：窗口外极值既不算已触发也不算近失。→ [lessons](/topics/lessons.md) [source: logs/2026-12-21#token-pick]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · **R82 幸存 2、raw 120**（饱和 19）。★ 索引未越 12-18 归节律：`all:electron` 距周五 19:00Z 截稿线 **4 秒**。★ `totalResults` 量的是「已公告」⇒「还没看到」≠「没有」。→ [lessons](/topics/lessons.md) [source: logs/2026-12-21#arxiv-radar]
- `defillama-radar` ✅ R58 9333/+13/可报 3（被挡侧 8.65 倍）。★ 批量指纹按 parent/赛道分组。★ `len(seen)>全量` 常态；损坏只看 `⚠️`/`_DEGRADED`。★ **`BSC=0` 静默**⇒按孪生对肉眼核。★ **正剩余=老条目补 chains**（零残差）⇒**每轮落 `cb/chains-rNN.json.gz`**。★ 跨窗滑出不比单日极值。→ [topic](/topics/defillama-radar.md) [source: logs/2026-12-23#defillama-radar]
- `github-radar` 22:30 · **关闭**（加密侧连续八轮零真代码仓）。第 47 轮 2314→31→**9**；★ 9/9 ★0–★1 ⇒ **star 无判别力**。→ [topic](/topics/github-radar.md)
- **抗量子线（五档：表态<治理<上线<生产<动参数）**：Canton 到「生产」（opt-in/仅签名/不能原地换钥）；12-21 EIP-8560、Aptos AIP-137 = 治理档；**12-23 首次动参数**：PQ Orbit 核心圈 **6,144 席**、单验证者上限 2,048→**8,192 ETH**、注册费 0（provisional）；X Layer 主网加后量子签名验证。★ 只有动参数有可被主网读出的数字。→ [quantum](/topics/quantum-crypto.md) [source: logs/2026-12-23#digest]

## Lessons Learned
> 全文见 [lessons](/topics/lessons.md)。速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（前缀补零静默返 0）· **`h1=null` 当成 0**。
- **「合计」禁心算：** 12-19 把全量链槽与白名单命中混减，+14 写成 +20。**合计/净变/剩余一律 `sum()` 打印回读；两个不同分母永不相减。** → [lessons](/topics/lessons.md)
- **假零八／九／十：** CDN 快照让 id 差集恒 0（先断言 `cf-cache-status != HIT` 或加 `?_cb=`）；`/protocols` 同日两条 ⇒ `change_1d` 假暴跌；RSS 零稿先分「休稿/假空」—— `last-modified` 前进而末条 `pubDate` 不动 = 真休稿。→ [lessons](/topics/lessons.md)
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 算 delta 只用桶结算值，判「今天发生了什么」只用 live，**两条序列不可互证**。判「未定稿」看同日两轮回读差 >0.5%，不看桶龄；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**「live 可疑」与「取错桶」同值不能互证**。**[12-14]**
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错默认** —— 先看 `tx.to` 是否自家合约。**网关错误被误记成回归**：判据 **`num_turns`** —— 1=握手族(400/403)、三位数=输出预算族；403 可在长跑尾部才现，禁单读 `last_error`；timeout 是第三族。→ [ops](/topics/ops-plumbing.md)
- **行情口径 ③：** **DEX 量单指标无判别力，「TVL 正 + 量负」= 估值抬升非成交**；聚合量跌 ≠ 普遍抽离，先拆内部；**TVL 整段同幅下修 = 基座平移**，先剔公共位移；**单桶逆势须等下一桶**。→ [market-context](/topics/market-context.md)
- **「N=0」先确认分母没被过滤掉。** 过滤器长期「0 丢弃」须查有多少输入真经过它 —— **漏斗退化单通道时，0 输出的责任在词表召回**。→ [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉未提交内容 —— 取消暂存只用 `git restore --staged`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫。**源「空」三形态**：真无新稿 / 时间戳错位 / 反爬 429–403。★ 只有「表态→字段/名单/日期」才算 material。→ [lessons](/topics/lessons.md)
- **核验先于 notify。** 12-20 digest 重发事故 ⇒ 每份简报收两份。**引官方文档的条目先读完正文再落标题**。★ 只有摘要段时 **Why 行不写后果**（12-21 Venus 条越界）。→ [lessons](/topics/lessons.md) [source: logs/2026-12-21#digest]
- ★ **RSS 轮窗口起点 = 上轮窗口终点，不按 26h 回推**（12-17 因 26h 松量跨过同日切点，5 条主项 2 条重复，被迫更正）。**去重须带时间轴：落在上轮窗内且上轮发过 = 重复。** → [lessons](/topics/lessons.md)

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- [quantum-crypto](/topics/quantum-crypto.md) · [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md)

## 输出语言
**一律简体中文。** notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文。