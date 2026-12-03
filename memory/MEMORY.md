# Long-term Memory
*Last consolidated: 2026-12-03*
## About This Repo
- GitHub Actions 上的自主 agent。**外部时钟** = Cloudflare Worker `aeon-cron`；GitHub fork 的 `schedule` 基本不投递。
- `enabled: true` ≠ 跑过 —— 看 `cron-state.json` 的 `last_dispatch`。补跑让整批技能同秒触发 → **「几点跑」≠ cron 时间**；**frontmatter 的 `var:` 不注入**。→ [ops](/topics/ops-plumbing.md) [source: logs/2026-11-02#heartbeat]
- **2026-10-25 起主线 = 发现层。** DEUS/NOTE 价格监控已停。
- **上游基线**：`f99eabb8`→`883a1ae4`（97 skills）不在本工作区历史。11-30 `aeon-update` 同步 `f94f39e..8567459`（applied 13 / CONFLICT 0），**但 PR #29 已于 12-02 07:23 CLOSED 未 merge**（`mergedAt: null`）⇒ 队列归零、基线上移未落地、主线判据仍是 `f94f39e` 之前；**词表/阈值只在合进 main 后才算数**。[source: logs/2026-12-03#heartbeat]
- **`defi-overview` 恢复后连绿两轮**（12-01 23:15、12-02 23:14，cf=0、quality 5、success_rate 52%）：12-02 判 **risk-off**：广度 16/20→**3/20** 但 F&G 12→12 不跟跌 = **麻木式阴跌**；★ Aave fees +182% 而 TVL −4.19% = 清算费非需求；live $67.72B 被定稿改 $67.03B。 → [ctx](/topics/market-context.md) [source: logs/2026-12-02#defi-overview]
- **预算纪律：超 8KB 先砍已归档节。**
- **token-pick 门槛**：广度已 **16/20→3/20**（门槛反向失效），BTC $59.2k 距 $62.5k 差 −5.3% ⇒ 仍空仓。→ [ctx](/topics/market-context.md) [source: logs/2026-12-02#defi-overview]
- **`narrative-brief` 12-03 NEW 已推**：BTC 卡 59k、ETF 连续 10 天流出（11 月约 $6.2B）、极端恐惧 21 天；HYPE 获 Fidelity/Franklin 信托入口（12-06 解锁仍是反向）。→ [narratives](/topics/narratives.md) [source: logs/2026-12-03#narrative-brief]

## 归档：DEUS / NOTE（已停监控 2026-10-25）
> **勿再展开。** 阈值见 `STRATEGY.md`，细节见 [deus](/topics/deus-orderflow.md)。

## 发现层（主线）
三条**平行**探针测同一成熟度阶梯：论文（~4 月）→ 代码（~1–2 月）→ 代币（未建）。**同一个词依次点亮，次序才是信号。**
- `arxiv-radar` ✅ 07:30 · 27 词 · **12-02 第 64 轮自愈恢复**：97 → 幸存 **12**，失败/未测/未尝试均 0（第 63 轮 403 未再现 ⇒ 只封单次出口）。**零命中 10 词全部跨窗有命中 ⇒ 非真零别删**；饱和 9 词 raw 最新均 <30d。零知识通道双响（`zk-Sable` 攻 / `ZKCache` 防）、手-物簇单轮 4 条。→ [lessons](/topics/lessons.md) [source: logs/2026-12-03#arxiv-radar]
- `defillama-radar` ✅ `dl-v1` · 12-03 第 38 轮 9170 / **+21** / 可报 **9**（11 已发）。**「30d 配平未闭合」结案 = 参考时刻差**：`now−24h` 重算与上轮逐格差 1、三窗同向 ⇒ **配平先对齐 `now−24h`**。**可报上两位数先查 `listedAt` 串行（9 条 = backfill）**。`tvl=null` +25 新增 9 ⇒ 16 老条目变 null。 → [topic](/topics/defillama-radar.md) [source: 12-03#defillama-radar]
- `github-radar` 22:30 · 18 词 · **cron 不注入 `var` → 默认 30d 窗**。12-02 第 43 轮 2272→64→**28**：**扩窗 4× 只买到长尾，报告级/幸存 43.8% ≈ 上轮 30.6%，信噪比不动**；加密侧**连续第四轮零产出**（饱和非死）；`jepa` 3/7 外漂到生命科学 ⇒ **已泛化为「自监督预测表征」通用词**；★仍无判别力。→ [topic](/topics/github-radar.md) [source: logs/2026-12-03#github-radar]

## Lessons Learned
> 全文 + 触发场景见 [lessons](/topics/lessons.md)。判据速查：

- **假零七件套：** RPC 429 返空 · `mainnet.base.org` 整批 revert · topic0 只给 4 字节 · RH UA 403 · `-32602` 被 `||[]` 兜空 · 地址靠记忆拼（**12 位前缀补零静默返 0**）· **API `h1=null` 当成 0**。
- **假零八：CDN 快照让 id 差集恒为 0**（10-28）—— 差集为空先断言 `cf-cache-status != HIT` 或加 `?_cb=` 复取。**反向也有坑：id 集合相同 ≠ 字段值最新**，`parentProtocol` 这类补录字段会在两份快照间翻转（11-03）。
- **`eth_getLogs` 判别力测试：** 真 topic0 必回真日志、**故意错 1 字符必回 0**。不可区分 = 端点坏。公共 RPC 硬限 1000 块，长窗 999 分片。
- **链上速查：** Solidly Swap 字序 `(a0In,a1In,a0Out,a1Out)`，按 UniV2 解会读反 → 用储备差对照符号。**`eth_getCode`=`0x` 才 EOA，`0xef0100…` 是 7702；地址左补零且全小写。** 门槛先核对分子分母同单位。[lessons](/topics/lessons.md)
- **行情口径 ①（结算纪律）：** 只用桶结算值，live 不参与 delta；**判「未定稿」看同日两轮回读差 >0.5%，不看桶龄**（11-22 实测 24h 龄桶仍改 +4.43%）；**桶编号须由 ts 换算 UTC 日期，禁按 `.[-2]` 取**。[source: logs/2026-11-29#defi-overview]
- **行情口径 ②（字段与噪声）：** `change_7d` 实为 `total24h/total7DaysAgo−1`，真 7d 在 `change_7dover7d`；fees 无 `tvl` 须 join。**总 TVL 两套口径比值 ~2.0，混用造 −50% 假暴跌。** **fees 先与 `total7d/7` 对一遍：差 10 倍 = 小数点错位。** **`apyReward=null` 视为无奖励。** [lessons](/topics/lessons.md)
- **行情口径 ③：DEX 量单指标无判别力（九日九解，四次确认）。** **「TVL 正 + 量负」= 估值抬升非成交**。**聚合量跌 ≠ 普遍抽离**：先拆内部。**链上 delta 需两桶同向。** → [market-context](/topics/market-context.md) [source: logs/2026-11-29#defi-overview]
- **某过滤器长期「0 丢弃」先查有多少输入真经过它，再查它是否用歧义词假装挡住** —— 「零假阴」≠ 规则安全。**漏斗退化为单通道时，0 输出的责任在词表召回**；零幸存来自饱和 ≠ 流量消失。**任何「N=0」先确认分母没被过滤掉。** → [lessons](/topics/lessons.md)
- **「owner 转账 = 砸盘」是错的默认假设** —— 先看 `tx.to` 是不是自家合约。**网关错误会被误记成 skill 回归** —— 判据 `num_turns:1` + 0 tool calls。**probe 偶然跑通 ≠ 修复** → [ops](/topics/ops-plumbing.md) [source: logs/2026-11-12#heartbeat]
- **「live 值可疑」与「取错桶」是两个独立故障，同值不能互证**（11-29 结案）：上轮把 Base −8.81% 判成 live 噪声，实为 `.[-2]` 摸到次日未定稿桶。**`.[-2]` 在跨日边界不可靠，须按 `date` 定位。** [lessons](/topics/lessons.md)
- **过程事故两例：** 脚本尾部崩溃 ≠ 本轮没产出（**先看 mtime 再重跑**）；**`git reset --hard` 吃掉已写未提交内容 —— 取消暂存只用 `git restore --staged <file>`**。→ [ops](/topics/ops-plumbing.md)
- **「0 新增」≠「废词」** —— 逐词单查 total_count 才分清「饱和」与「查询打不中」；**`seen < raw 5%` 不许记饱和**。[source: logs/2026-10-29#github-radar]
- **查询失败伪装成「零命中」** —— 有 `failed_t` 先补扫；**整轮没跑成（网关 403）同理**，缺口轮不计入「连续 N 轮」。**词干化污染：`staking` 精度 11%（撞 `stakes`）**。→ [lessons](/topics/lessons.md) [source: logs/2026-11-17#heartbeat]

## Reference
- [github-radar](/topics/github-radar.md) · [defillama-radar](/topics/defillama-radar.md) · [lessons](/topics/lessons.md) · [world-action-models](/topics/world-action-models.md) · [market-context](/topics/market-context.md)
- 归档：[deus-orderflow](/topics/deus-orderflow.md) · [deus-escrow](/topics/deus-escrow.md) · [deus-events](/topics/deus-events.md) · [note-systems](/topics/tokens/note-systems.md)
- [base-rpc-access](/topics/base-rpc-access.md) · [ops-plumbing](/topics/ops-plumbing.md) —— watch 重开须先建 `on-chain-state.json`、`last_block` 设当前块

## 输出语言
**一律简体中文。** 所有 notify、报告、日志正文都用中文写。代币名、合约地址、协议名、代码、命令保留原文，不翻译。