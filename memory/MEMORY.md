# Long-term Memory
*Last consolidated: 2026-12-13*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **上游基线 12-07 推进到 `5ff405b`**（PR #32）；#29/#30 closed-unmerged 不推水位。★ **tree 已含内容而水位陈旧 = 假 delta** ⇒ 看 apply 后 `git status` 有无 OWNED 变化。**`deleted-locally` 先查 `git ls-files`。** → [ops](/topics/ops-plumbing.md) [source: 12-07#aeon-update]
- **`defi-overview` 判据**：① 桶可上修；② **CG `/global` 24h 字段与总量互斥 ⇒ 弃用**；③ 7d 须 `.[-8]`；④ 广度回暖走**双条件**（绿盘数+中位涨幅），12-12 16/20 & +1.22% 首例；⑤ **「量不动而价涨」= 卖压枯竭**；⑥ B3 缺价格/广度 ⇒ 应并 B4。★ fees-beating-TVL 无判别力，降为注释。→ [ctx](/topics/market-context.md) [source: 12-12#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳。**12-13 四项首次全绿**（BTC 7d +6.13%、广度 140/233、ETH/BTC +0.62%），但中位仅 +0.21% ⇒ **普涨无主线**。★ **高分须过基本面闸（三次生效）**：12-13 弃全池最高 **PONS 11/10**（费用仍峰值 0.9%、OI=市值 96.7%、正费率）。垂直拉升/低流通/高费率/OI 拥挤，中两条即人工核。 [source: logs/2026-12-13#token-pick]
- **`narrative-brief`**：12-08→12-13 五跑全 UNCHANGED（sha256 四节未动）⇒ 加密线首位仍是量子计算威胁 BTC 签名，预测市场第二。★ **判据：narratives.md 标「已覆盖」≠ digest 已发**，两层去重口径分开。→ [narratives](/topics/narratives.md) [source: 12-13#narrative-brief]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · **第 74 轮 raw 100→幸存 0**。★ **差集连续两轮归零**（`egocentric` 34/0、`hand-object` 9/0）⇒ 池已饱和，瓶颈是**捞到的都在记忆里**；判死活靠 maxpub。★ 加密侧靠 `RWA` 单点 ⇒ 偶发。★ `light client` 六轮 0 **已结清**：降频留 `LOW_FREQ`（**PR #34 合并**），再两轮 0 下线。→ [lessons](/topics/lessons.md) [source: logs/2026-12-12#arxiv-radar]
- `defillama-radar` ✅ 12-13 第 48 轮 9241 / **+6** / 可报 **1**。★ **三窗配平第九次闭合**（50/210/992）。★ **滑入取本轮全量新增，不按 `listedAt` 截**（第三次失效：按时截得 48/208/990 全错）。★ **链增量先减新增贡献再谈补链**（本轮剩 +1=老条目补链，勿先写「零补链」）。★ **`url` 空 ≠ 搬去 `domain`**。→ [topic](/topics/defillama-radar.md) [source: 12-13#defillama-radar]
- `github-radar` 22:30 · 18 词 · **cron 不注入 `var` → 默认 30d 窗**。12-06 第 47 轮 2314→31→**9**（1.34%）：**加密侧连续第八轮零真代码仓**；★ 9/9 ★0 或 ★1 ⇒ **star 无判别力**；★ `jepa` 3 新仓同题材横向铺开 ⇒ 名字簇待 probe；★ `-web` 后缀 4 全丢待判收窄。carrier 未扩大（55% vs 97%）。→ [topic](/topics/github-radar.md) [source: 12-06#github-radar]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**，`parentProtocol` 这类补录字段会在两份快照间翻转（11-03）。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA，`0xef0100…` 是 7702。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 只用桶结算值，live 不参与 delta；**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**暴跌日 live 与已结算桶可彻底脱节 ⇒ 挂单判读只看 live。** **★12-05/12-06 连两轮推翻「同值=定稿」：12-04 桶 $60.33B→$63.83B、12-05 桶 $56.43B→$57.71B（+2.26%）—— 连续两轮同值仍会被改写，须等次日桶出现且前一日不再变。** [source: 12-07#defi-overview]
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** **`apyReward=null` 视为无奖励。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力（十一日十一解，六次确认）。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。**12-04 解除保留：两口径首次同向（聚合 +127% / parent 求和 +91%）⇒ 放量为真。** → [market-context](/topics/market-context.md) [source: 12-04#defi-overview]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**400 与 exit 124 是同 provider 两副面孔**（快速失败 vs 拖满 1800s 不 failover），同窗多技能同挂按网关族处理。**probe 跑通 ≠ 修复** → [ops](/topics/ops-plumbing.md) [source: 12-13#heartbeat]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；整轮 403/429 同理，缺口轮不计入「连续 N 轮」。**源「空」分三种：真无新稿 / feed 时间戳错位(Blockworks 2026-01) / 反爬 429–403（下轮可 200 ⇒ 只记该轮）**。**词干化污染：`staking` 精度 11%**。★ **同主题「表态→具体字段/名单/日期」才算 material**；feed `description` 有数字时正文 403 不阻断。→ [lessons](/topics/lessons.md) [source: 12-08#digest]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开须先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。