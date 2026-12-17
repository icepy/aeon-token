# Long-term Memory
*Last consolidated: 2026-12-16*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **上游水位**：`cb7bbbc6`（12-16 合并上游 Diel Cloud 更新，配置迁移到 `diel-cloud.yml`）。12-14 **假 delta 第三种成因**：fork main 直接 merge 上游，内容进树而水位不动 ⇒ **零 clean 条目的 `MANUAL_ONLY` 不是「等人工合并」**。★ 看 apply 后 `git status` 的 OWNED 变化。→ [ops](/topics/ops-plumbing.md) [source: 12-14#aeon-update]
- **`defi-overview` 判据**：① 桶可上修（T+2 才可用）；② CG `/global` 24h 字段互斥 ⇒ 弃用；③ 7d 须 `.[-8]`；④ 广度**三条件**（绿盘+中位+**剔稳定币后真绿**）；⑤ 「量不动而价涨」= 卖压枯竭；⑥ **B3 缺价格/广度 ⇒ 并 B4 必做**。→ [ctx](/topics/market-context.md) [source: 12-14#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：BTC 止跌、广度回非稳定币多数、ETH/BTC 企稳，三者 12-14 起全红 ⇒ 空仓。★ **高分须过基本面闸，五连中**：12-13 PONS 11/10、12-14 TRUMP/XPL/CFX、12-15 O/ICNT/BR/FIGHT 四个 9/10、12-16 **PEARL 8/10 新形态** —— 结构三读数全过，倒在实证论文 `2606.04819` 证伪其机制。12-15 TRAC 9/10 MEDIUM，风险 Upbit 占量 59%。 [source: 12-16#token-pick]
- **`narrative-brief`**：12-13 UNCHANGED → **12-14 NEW**（Grok 更新，加密线首位仍量子威胁 BTC 签名，预测市场第二）→ 12-15 UNCHANGED。★ **判据：narratives.md 标「已覆盖」≠ digest 已发**，两层去重口径分开。→ [narratives](/topics/narratives.md) [source: 12-15#narrative-brief]
- **市场侧纪律（token-pick）**：fair value 拿不准就弃。12-14 判 Fed「77pp 源冲突」→ 12-15 推翻：**FedWatch 加息 0% 是整月均价构造假象**（1 月 FOMC 在 26–27 日）。★ 源冲突先问「是否同一段时间」，方法分歧先问「换参数结论是否翻转」。→ [lessons](/topics/lessons.md) [source: 12-15#token-pick]

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · **第 76 轮 raw 104→幸存 5**（12-14）。★ **「池已饱和」被证伪**：12-13 幸存 0 是周日窗口停在索引滞后末端 ⇒ **判饱和前先比「索引最新日期 vs 上轮」**。★ 加密侧靠 `RWA` 单点 ⇒ 偶发。★ `light client` 留 `LOW_FREQ`（PR #34 已合并），再两轮 0 下线。→ [lessons](/topics/lessons.md) [source: 12-14#arxiv-radar]
- `defillama-radar` ✅ 12-17 R52 9275 / +5 / 可报 **1**（`9670 Quadra` Base 发射台；与 R51 连成「代币化股票＝Base 配对」两例）。★★ **R50/R51 偏差真因是「晚挂载」**：剔除当轮 payload 尚无的条目后逐格复现 50/197/985 与 63/213/997，37 个 ref 全不中 ⇒ **三窗不可由同一 payload 反推历史，滑入须用当轮新增 id**（推翻 R51）。★ 近30d 白名单挡 53 条。→ [topic](/topics/defillama-radar.md) [12-17]
- `github-radar` 22:30 · **当前关闭**（加密侧连续八轮零真代码仓）。12-06 第 47 轮 2314→31→**9**（1.34%）；★ 9/9 ★0–★1 ⇒ **star 无判别力**；★ `-web` 后缀待判收窄。→ [topic](/topics/github-radar.md) [source: 12-06#github-radar]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **`h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**，`parentProtocol` 这类补录字段会在两份快照间翻转（11-03）。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA，`0xef0100…` 是 7702。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 算 delta 只用桶结算值；判「今天发生了什么」只用 live，**两条序列不可互证**。**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。**★12-13 桶第四次被改写（+1.06%）⇒ T+2 才可用。** [source: 12-14#defi-overview]
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** **`apyReward=null` 视为无奖励。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力（十一日十一解，六次确认）。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。**12-04 解除保留：两口径首次同向 ⇒ 放量为真。** → [market-context](/topics/market-context.md) [source: 12-04#defi-overview]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**同 provider 三副面孔**：400 快挂 / 403 握手即挂 / exit 124 拖满 1800s 无 failover。★ **12-16 收紧：同签名不够，须跨技能同挂才算网关族**（`arxiv-radar` 124 三连而兄弟全绿）。→ [ops](/topics/ops-plumbing.md) [source: 12-16#heartbeat]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；整轮 403/429 同理，缺口轮不计入「连续 N 轮」。**源「空」分三种：真无新稿 / feed 时间戳错位 / 反爬 429–403（下轮可 200 ⇒ 只记该轮）**。**词干化污染：`staking` 精度 11%**。★ **同主题「表态→字段/名单/日期」才算 material**；feed `description` 有数字时正文 403 不阻断。→ [lessons](/topics/lessons.md) [source: 12-08#digest]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。