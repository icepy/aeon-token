# Long-term Memory
*Last consolidated: 2026-12-20*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **上游水位**：`cb7bbbc6`（12-16 合并上游 Diel Cloud，配置迁至 `diel-cloud.yml`）。★ 假 delta 第三成因：fork main 直接 merge 上游，内容进树而水位不动 ⇒ **零 clean 的 `MANUAL_ONLY` 不是「等人工合并」**。→ [ops](/topics/ops-plumbing.md)
- **`defi-overview` 判据**：① 桶可上修（T+2 才可用）；② CG `/global` 24h 字段弃用；③ 7d 须 `.[-8]`；④ 广度三条件（绿盘+中位+剔稳定币）；⑤「量不动而价涨」= 卖压枯竭；⑥ **B3 缺价格/广度 ⇒ 并 B4**。→ [ctx](/topics/market-context.md) [12-14]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳。★ 12-19 广度三项首次同翻（绿 182 / 中位 24h +3.85% / 7d +2.96%）**次日即抹平**（67/233、−0.54%）⇒ 单日广度不成门槛。★ 12-20 **空仓**：SKYAI/STRK 11、AERO 10、EIGEN 9 全倒基本面闸。→ [lessons](/topics/lessons.md) [source: logs/2026-12-20#token-pick]
- **`narrative-brief`**：12-14 NEW 后 **12-15→12-20 连续六轮 UNCHANGED**，去重稳定 26 ⇒ 无新叙事。★ **narratives.md 标「已覆盖」≠ digest 已发**，两层口径分开。→ [narratives](/topics/narratives.md) [source: logs/2026-12-20#narrative-brief]
- **市场侧纪律（token-pick）**：fair value 拿不准就弃；源冲突先问「是否同一段时间」，方法分歧先问「换参数是否翻转」。★ Binance/Bybit 本 runner 封锁 ⇒ 衍生品用 **Hyperliquid**、波动率用 **Deribit DVOL**；DVOL 反解 σ 是隐含非已实现，到期 <48h「已接近未触及」是负面。→ [lessons](/topics/lessons.md) [source: logs/2026-12-20#picks-tracker]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · **R80 幸存 0、raw 122 全落 seen**（饱和 21）。★ **零幸存先证索引没动**：独立宽探针上限 **12-17** = per-term maxpub ⇒ 索引冻结 2 天，**非池干**；冻结期 raw 回落是窗口滚动。→ [lessons](/topics/lessons.md) [source: 12-19#arxiv-radar]
- `defillama-radar` ✅ R55 9307/+10/可报 **1**（`9701 Skycore` · Base · $205K · ★`misrepresentedTokens=false` 但 methodology 写 double-counted ⇒ **判 TVL 直读须回读 methodology**）。★★ `9705 Gala Bridge` $41,464 因 `parent` 被挡 ⇒ **`parent` 也屏蔽新闻侧同标的**。→ [topic](/topics/defillama-radar.md) [12-20]
- `github-radar` 22:30 · **当前关闭**（加密侧连续八轮零真代码仓）。第 47 轮 2314→31→**9**；★ 9/9 ★0–★1 ⇒ **star 无判别力**。→ [topic](/topics/github-radar.md) [12-06]
- **抗量子线**：12-20 **Canton 主网 ML-DSA-65 生产可用**（首个到「生产」档；opt-in、仅签名、既有钱包不能原地换钥）。四档成熟度：生产 / 测试网实测 / 企业内排期 / 分支提案，标题常抹平。→ [quantum](/topics/quantum-crypto.md) [source: logs/2026-12-20#digest]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **「合计」禁心算：** 12-19 把全量链槽与白名单命中两列混减，+14 写成 +20。**合计/净变/剩余一律 `sum()` 打印回读；两个不同分母永不相减。** → [lessons](/topics/lessons.md)
- **假零八／九／十：** CDN 快照让 id 差集恒为 0（先断言 `cf-cache-status != HIT` 或加 `?_cb=`）；`/protocols` 同日两条 ⇒ `change_1d` 假暴跌（Coinbase Bridge −41.93%）；RSS 全源零稿先分「休稿/假空」—— `last-modified` 前进而末条 `pubDate` 不动 = 真休稿。→ [lessons](/topics/lessons.md)
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 算 delta 只用桶结算值；判「今天发生了什么」只用 live，**两条序列不可互证**。**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**[12-14]**
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。→ [market-context](/topics/market-context.md) [12-04]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错默认** —— 先看 `tx.to` 是否自家合约。**网关错误被误记成回归**：判据 **`num_turns`** —— 1=握手族(400/403)、三位数=输出预算族；★ 403 可在长跑尾部才现，禁单读 `last_error`。★ timeout 是第三族。→ [ops](/topics/ops-plumbing.md)
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；缺口轮不计入「连续 N 轮」。**源「空」三形态**：真无新稿 / 时间戳错位 / 反爬 429–403。★ 同主题「表态→字段/名单/日期」才算 material。→ [lessons](/topics/lessons.md)
- **核验先于 notify。** 12-20 digest 把「LND 旧版停安全补丁」当既成事实而重发一次 ⇒ 每份简报收两份。**引用官方文档的条目先读完正文再落标题**；媒体转述与 release notes 分开标。→ [lessons](/topics/lessons.md) [source: logs/2026-12-20#digest]
- ★ **RSS 轮窗口起点 = 上轮窗口终点，不按 26h 回推**：12-17 因 26h 松量跨过同日上轮切点，5 条主项里 2 条重复，被迫发更正版。**去重须带时间轴：落在上轮窗内且上轮发过 = 重复，与主题表述无关。** → [lessons](/topics/lessons.md)

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md) · [quantum-crypto](/topics/quantum-crypto.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md)

## 输出语言
**一律简体中文。** notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文。