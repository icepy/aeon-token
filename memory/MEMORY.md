# Long-term Memory
*Last consolidated: 2026-12-17*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **上游水位**：`cb7bbbc6`（12-16 合并上游 Diel Cloud 更新，配置迁移到 `diel-cloud.yml`）。12-14 **假 delta 第三种成因**：fork main 直接 merge 上游，内容进树而水位不动 ⇒ **零 clean 条目的 `MANUAL_ONLY` 不是「等人工合并」**。★ 看 apply 后 `git status` 的 OWNED 变化。→ [ops](/topics/ops-plumbing.md) [source: 12-14#aeon-update]
- **`defi-overview` 判据**：① 桶可上修（T+2 才可用）；② CG `/global` 24h 字段互斥 ⇒ 弃用；③ 7d 须 `.[-8]`；④ 广度**三条件**（绿盘+中位+**剔稳定币后真绿**）；⑤ 「量不动而价涨」= 卖压枯竭；⑥ **B3 缺价格/广度 ⇒ 并 B4 必做**。→ [ctx](/topics/market-context.md) [12-14]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳。12-17 广度两条翻正（绿盘 180/230、中位 +2.42%）但 7d 中位仍 −0.02% ⇒ **反抽成立、趋势未成立**。★ **高分须过基本面闸，六连中**：ENA 12-17 三项结构全过（10/10）却倒于 **USDe 供应 30d −3.71%**（数对了、数说叙事未兑现）；PEARL 12-16 倒于实证论文 `2606.04819`。→ [lessons](/topics/lessons.md) [source: 12-17#token-pick]
- **`narrative-brief`**：12-14 NEW（Grok 更新，加密线首位仍量子威胁 BTC 签名，预测市场第二）→ 12-15 UNCHANGED。★ **判据：narratives.md 标「已覆盖」≠ digest 已发**，两层去重口径分开。→ [narratives](/topics/narratives.md) [12-15]
- **市场侧纪律（token-pick）**：fair value 拿不准就弃。★ **源冲突先问「是否同一段时间」，方法分歧先问「换参数结论是否翻转」** —— 12-15 即以此推翻 12-14 的 Fed「77pp 源冲突」（实为 FedWatch 整月均价构造假象，1 月 FOMC 在 26–27 日）。→ [lessons](/topics/lessons.md) [12-15]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · R77 幸存 19（加密侧 8 条成片，全落证明系统周边）；**R78 幸存 6 全在 AI 侧、加密 0/6**（12-17）—— 加密切换回 0 是**同一批被 seen 吸收**：饱和词 maxpub 全在近 30 天内，`zero-knowledge`/`consensus` 均 12-15 ⇒ 无一达标降温。★ **判饱和前先比「索引最新日期 vs 上轮」，单轮单侧归零先看 maxpub**。`egocentric` 45 三连刷新。→ [lessons](/topics/lessons.md) [source: 12-17#arxiv-radar]
- `defillama-radar` ✅ 12-18 R53 9281 / +6 / 可报 **2**（`9677 Obex` $229.11M Sky 孵化器 + `9678 Prospectors Reserve`）。★★ **「晚挂载」第三次逐格复现**（剔本轮 6 条新增后 R52 的 64/213/989 精确命中）⇒ 已由假说升为定式。★ 链命中四轮覆盖四档 −8/+3/0/+3，**「剩余」符号不可单读**；`Optimism` 贡献 0 净变 +1 = 补链最干净单项证据。★ 5 条挤在 9.5 分钟内仍不计批量 ⇒ **批量约束在 `parent`/`category`，不在时间间隔**。→ [topic](/topics/defillama-radar.md) [source: 12-18#defillama-radar]
- `github-radar` 22:30 · **当前关闭**（加密侧连续八轮零真代码仓）。第 47 轮 2314→31→**9**；★ 9/9 ★0–★1 ⇒ **star 无判别力**。→ [topic](/topics/github-radar.md) [12-06]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 算 delta 只用桶结算值；判「今天发生了什么」只用 live，**两条序列不可互证**。**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**[12-14]**
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。→ [market-context](/topics/market-context.md) [12-04]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**同 provider 三副面孔**：400 快挂 / 403 握手即挂 / exit 124 无 failover。★ **须跨技能同挂才算网关族**；★ **`max_output_tokens` 是另一种病**（高 `num_turns` + 输出写到顶）。→ [ops](/topics/ops-plumbing.md) [source: 12-17#heartbeat]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；缺口轮不计入「连续 N 轮」。**源「空」三形态**：真无新稿 / 时间戳错位 / 反爬 429–403。★ **「读不到」再分三维**：传输层 / 内容真空 / **取错层**（feed vs 正文）—— 12-17 CoinDesk 429 只是 UA 维度，深潮 feed 200 但正文双 403。★ 同主题「表态→字段/名单/日期」才算 material。→ [lessons](/topics/lessons.md) [source: 12-17#digest]
- ★ **RSS 轮窗口起点 = 上轮窗口终点，不按 26h 回推**：12-17 首发因 26h 松量跨过同日上轮 12-16T13:01Z 切点，5 条主项里 2 条是上轮已发过的重复，被迫发更正版。**去重必须带时间轴：落在上轮窗内且上轮发过 = 重复，与主题表述无关。** → [lessons](/topics/lessons.md) [source: 12-17#digest]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。