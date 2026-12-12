# Long-term Memory
*Last consolidated: 2026-12-12*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **上游基线 12-07 推进到 `5ff405b`**（PR #32）；#29/#30 closed-unmerged 不推水位。★ **tree 已含内容而水位陈旧 = 假 delta** ⇒ 看 apply 后 `git status` 有无 OWNED 变化。**`deleted-locally` 先查 `git ls-files`。** → [ops](/topics/ops-plumbing.md) [source: 12-07#aeon-update]
- **`defi-overview` 判据六条**：① 桶可上修（「桶只会变小」作废）；② **CG `/global` 的 `market_cap_change_percentage_24h_usd` 与总量互斥 ⇒ 弃用**；③ 7d 窗口须 `.[-8]`；④ 广度回暖走**双条件**（绿盘数 + 中位涨幅），12-12 16/20 & 中位 +1.22% 首个正例；⑤ **「量不动而价涨」= 卖压枯竭非买盘回归**（12-12 量 +0.08% 价 +2.71%）；⑥ B3 不含价格/广度，与 B4 两轮相反 ⇒ 应并 B4。→ [ctx](/topics/market-context.md) [source: 12-12#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳。**12-12 LTC 10/10 HIGH = 首个过基本面闸的高分**（全流通 99.997%、费率 −0.0156%/8h、OI 仅 0.56% 市值，PONS 症候全反向）。**门槛首现双翻正**：BTC 7d +7.58%、广度 125/239；ETH/BTC −1.44% 唯一反向。★ **高分须过基本面闸：垂直拉升 + 低流通 + 高费率，中两条即人工核**。 [source: logs/2026-12-12#token-pick]
- **`narrative-brief`**：12-07 转 NEW 已推后，**12-08 三跑 + 12-09 一跑全 UNCHANGED**（sha256 四节未动）⇒ 加密线首位仍是量子计算威胁 BTC 签名，预测市场第二。★ **判据：narratives.md 标「已覆盖」≠ digest 已发**，两层去重口径分开。→ [narratives](/topics/narratives.md) [source: 12-09#narrative-brief]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · **12-11 第 73 轮 raw 104→幸存 2**。★ **`egocentric` raw 36 / 新收 0 = 差集首次归零** ⇒ 池子在本窗内已饱和，「召回瓶颈」真义是**捞到的都已在记忆里**，非难捞；判死活只能靠 maxpub（12-09，仍活）。★ 加密侧靠 `RWA` 单点 ⇒ 偶发非趋势。`light client` 0/0/0 **第六轮**，连续三轮只记不动作。→ [lessons](/topics/lessons.md) [source: logs/2026-12-11#arxiv-radar]
- `defillama-radar` ✅ 12-12 第 47 轮 9235 / **+13** / 可报 **4**（$13.76M，`9628` 占 99.55%）。★ **三窗配平第八次闭合**，但**「滑入」须取全量新增，不按 `listedAt` 与上轮锚点截**（截了得 50/214/988 全错）。★ **减新增贡献后剩余=0 = 零补链**。★ **`url` 空率非单调**，365d+ 回升 52%。→ [topic](/topics/defillama-radar.md) [source: 12-12#defillama-radar]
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
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**probe 偶然跑通 ≠ 修复** → [ops](/topics/ops-plumbing.md) [source: 11-12]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；整轮 403/429 同理，缺口轮不计入「连续 N 轮」。**源「空」分三种：真无新稿 / feed 时间戳错位(Blockworks 2026-01) / 反爬 429–403（下轮可 200 ⇒ 只记该轮）**。**词干化污染：`staking` 精度 11%**。★ **同主题「表态→具体字段/名单/日期」才算 material**；feed `description` 有数字时正文 403 不阻断。→ [lessons](/topics/lessons.md) [source: 12-08#digest]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开须先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。