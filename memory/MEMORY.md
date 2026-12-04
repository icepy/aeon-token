# Long-term Memory
*Last consolidated: 2026-12-04*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **2026-10-25 起主线 = 发现层。** DEUS/NOTE 价格监控已停；12-03 顺带读数：DEUS **$0.00989**（24h −2.73% / 7d −10.51%）、**击穿 ATL $0.00861**、距 $0.012 恐慌位 **−17.6%**（连续第十一轮）、距 $0.041 回本线 **+314.7%** ⇒ **无动作**，xDEUS 5 天冷却未启动。 [source: 12-03#defi-overview]
- **上游基线**：`f94f39e` 未推进 —— 12-04 跑 `f94f39e..fd41f44`（30 commits / applied 6 / CONFLICT 0）⇒ **PR #30 open，只有 merge 才推水位**；#29 已 CLOSED 未 merge。★ 先算 tree 差集再看 dispositions（上游改 239 路径、本仓 231 已逐字节相同）。**词表只在合进 main 后才算数。** → [ops](/topics/ops-plumbing.md) [source: 12-04#aeon-update]
- **`defi-overview` 连绿**（12-03 23:15，cf=0）。★ 12-03 = **只针对 BTC 的投降**：BTC −9.18% 而 ETH −1.36%、dominance −1.96pp、F&G 12→13 反升、稳定币 −0.41% ⇒ 钱在内部换仓。判据：BTC-beta 三点同步而 ETH-本位不动；**暴跌日只看 live**；DEX 量两口径符号相反 ⇒ 不据单口径判量；fees 同爆而 TVL 全跌 = 清算费第三实证。→ [ctx](/topics/market-context.md) [source: 12-03#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC **$53,668** 距 $62.5k 差 **−14.1%**、广度 4/20 ⇒ **仍空仓**。★ 新判据：本轮首现「BTC 独跌、alt 逆势」（ETH/BTC +8.54%、dominance −1.96pp、NEAR/ZEC 逆势）。**若下轮 BTC 止跌而 ETH/BTC 续升 = 轮向 alt 而非离场，那才是建仓形态。** [source: logs/2026-12-03#defi-overview]
- **`narrative-brief` 12-03 NEW 已推**：BTC 卡 59k、ETF 连 10 天流出（11 月约 $6.2B）、极端恐惧 21 天；HYPE 获 Fidelity/Franklin 信托入口（12-06 解锁仍是反向）。12-04 **UNCHANGED 未推**（sha 与 12-03 相同）。→ [narratives](/topics/narratives.md) [source: 12-04#narrative-brief]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · 27 词 · **12-03 第 65 轮再 `_DEGRADED`（429，同一出口拒绝）**：第 64 轮刚自愈，本轮 27 词全未测 ⇒ **六个 0 不是零命中，是分母被 preflight 吃掉**。同因第 1 轮不升级；下轮仍现则上报。`WebFetch` 同 URL 200 ⇒ 词表无责。→ [lessons](/topics/lessons.md) [source: 12-03#arxiv]
- `defillama-radar` ✅ `dl-v1` · 12-04 第 39 轮 9173 / **+3** / 可报 **3** / 过滤 **0**（三桶同 0）。**跨轮配平升为已复现口径**：`now−24h` 第二次逐格 +1、三窗同向；**区间开闭须在实现层对齐**（上界开区间会把未闭合 24h 算进去）。**链命中仅逐条对死时才算新增贡献**（连续两轮正样本）。 → [topic](/topics/defillama-radar.md) [source: 12-04#defillama-radar]
- `github-radar` 22:30 · 18 词 · **cron 不注入 `var` → 默认 30d 窗**。12-03 第 44 轮 2290→43→**12**（27.9%）：**加密侧连续第五轮零报告级**（四词 raw>0 新增全 0 = 饱和非死）；`jepa` raw 401 新增 5；★ 12 条里 8 条 ★0 ⇒ **仍无判别力**。→ [topic](/topics/github-radar.md) [source: 12-03#gh]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**，`parentProtocol` 这类补录字段会在两份快照间翻转（11-03）。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA，`0xef0100…` 是 7702。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 只用桶结算值，live 不参与 delta；**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**暴跌日 live 与已结算桶可彻底脱节 ⇒ 挂单判读只看 live。** [source: 12-03#defi-overview]
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** **`apyReward=null` 视为无奖励。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力（十一日十一解，六次确认）。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。**12-03 新增：聚合 `change_1d` 与 `parentProtocol` 求和符号可相反（−9.95% vs +34%）⇒ 单口径不许下结论。** → [market-context](/topics/market-context.md) [source: logs/2026-12-03#defi-overview]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**probe 偶然跑通 ≠ 修复** → [ops](/topics/ops-plumbing.md) [source: 11-12]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；**整轮没跑成（网关 403/429）同理**，缺口轮不计入「连续 N 轮」。**词干化污染：`staking` 精度 11%（撞 `stakes`）**。→ [lessons](/topics/lessons.md) [source: 11-17#heartbeat]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- 归档：[deus-orderflow](/topics/deus-orderflow.md) · [deus-escrow](/topics/deus-escrow.md) · [deus-events](/topics/deus-events.md) · [note-systems](/topics/tokens/note-systems.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开须先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。