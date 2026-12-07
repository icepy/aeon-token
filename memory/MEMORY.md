# Long-term Memory
*Last consolidated: 2026-12-06*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **2026-10-25 起主线 = 发现层。** DEUS/NOTE 价格监控已停；12-05 读数：DEUS **$0.008054**（24h −0.29% / 7d −23.75%）、**ATL 三刷 $0.007499**（12-05T13:10Z）、距 $0.012 **−32.9%**、距 $0.041 **−80.4%** ⇒ **无动作**；量 $29.6k 续缩 ⇒ 从「价格低」变「卖不掉」。★ DEUS −0.29% vs BTC −5.11% ⇒ **相对强度转正**，但薄量下二级 20% 门槛更实操难。 [source: 12-05#defi-overview]
- **上游基线仍 `f94f39e` 未推进**：PR #29/#30（`f94f39e..fd41f44`，30 commits）**双双 CLOSED 未 merge**（#30 于 12-05T02:13Z）⇒ 下轮重跑同一区间。★ 先算 tree 差集再看 dispositions。**关闭 PR ≠ 同步完成，只有 merge 推水位。** → [ops](/topics/ops-plumbing.md) [source: 12-05#aeon-update]
- **`defi-overview` 12-05 恢复**：**capitulation → fading**：BTC **$42,572**（−5.11% / 7d −27.49%）、ETH −7.06%、TVL $56.43B、广度 **4/20**、F&G 6→**9**、DEX 量 +127%→**−7%** ⇒ 恐慌退潮。**★ TVL 12-04 桶被上游改写 $60.33B→$63.83B（真跌 −3.99%）⇒「同值=定稿」被推翻。** → [ctx](/topics/market-context.md) [source: 12-05#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC **$42,572** 距 $62.5k 差 **−31.9%**、广度非稳定币 3/15（12-05）⇒ **仍空仓**。**须见 BTC 止跌、广度回到非稳定币多数、ETH/BTC 企稳才算建仓形态。** [source: logs/2026-12-05#defi-overview]
- **`narrative-brief` 12-03 NEW 已推**：BTC 卡 59k、ETF 连 10 天流出、极端恐惧；HYPE 获 Fidelity/Franklin 信托入口。12-04/05/06 **三轮均 UNCHANGED**（sha 逐字相同）⇒ Grok 侧无更新。→ [narratives](/topics/narratives.md) [source: 12-06#narrative-brief]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · 27 词 · **12-05 第 67 轮**（原始 95 / 幸存 0）：95 条全落 seen ⇒ **满饱和 + 短窗稳态，非召回塌陷**（原始量未塌）；17 词饱和、10 零命中词跨窗全有命中（一个不删）。★ **AI 侧召回 `egocentric` raw 31/69 = 45%，单腿依赖连续第二轮**。失败两栏连续第二轮归零 ⇒ 判痊愈稳定。→ [lessons](/topics/lessons.md) [source: 12-05#arxiv-radar]
- `defillama-radar` ✅ `dl-v1` · 12-07 第 42 轮 9196 / **+5** / 可报 **0** / 过滤 **5**。**三窗配平三连闭合（90d 滑出仅 1 仍平）**；★ **链命中全 +0 两义**（自洽 vs 抵消）；★ **同秒簇首次簇内不齐**（4 条仅 2 条同 parent）；★ 体量 $405 近零 ⇒「可报 ≠ 体量」**不适用**；`tvl=null` +9 ≠ 空链 +4，脱钩重扩 +5。 → [topic](/topics/defillama-radar.md) [source: 12-07#defillama-radar]
- `github-radar` 22:30 · 18 词 · **cron 不注入 `var` → 默认 30d 窗**。12-05 第 46 轮 2297→25→**14**（1.09%）：**加密侧连续第七轮零真代码仓**（6 词 4 饱和）；★ 12/14 ★0、最高 ★1 ⇒ **star 仍无判别力**；★ **`-web` 后缀首命中 4 个全丢，后 3 个疑真代码仓** ⇒ 下轮决定收窄。carrier 误杀未扩大（55% vs 92%）。→ [topic](/topics/github-radar.md) [source: 12-05#github-radar]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**，`parentProtocol` 这类补录字段会在两份快照间翻转（11-03）。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA，`0xef0100…` 是 7702。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 只用桶结算值，live 不参与 delta；**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**暴跌日 live 与已结算桶可彻底脱节 ⇒ 挂单判读只看 live。** **★12-05：连续两轮同值 ≠ 定稿 —— 12-04 桶两轮逐值相同后仍被上游改写（$60.33B→$63.83B，真跌幅 −3.99% 非 −9.26%）。须等次日桶出现且前一日不再变。** [source: 12-05#defi-overview]
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** **`apyReward=null` 视为无奖励。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力（十一日十一解，六次确认）。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。**12-04 解除保留：两口径首次同向（聚合 +127% / parent 求和 +91%）⇒ 放量为真。** → [market-context](/topics/market-context.md) [source: 12-04#defi-overview]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**probe 偶然跑通 ≠ 修复** → [ops](/topics/ops-plumbing.md) [source: 11-12]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；整轮 403/429 同理，缺口轮不计入「连续 N 轮」。**词干化污染：`staking` 精度 11%（撞 `stakes`）**。→ [lessons](/topics/lessons.md) [source: 11-17#heartbeat]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- 归档：[deus-orderflow](/topics/deus-orderflow.md) · [deus-escrow](/topics/deus-escrow.md) · [deus-events](/topics/deus-events.md) · [note-systems](/topics/tokens/note-systems.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开须先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。