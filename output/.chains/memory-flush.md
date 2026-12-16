memory-flush 完成。窗口 `2026-12-15 → 2026-12-16`,读 2 个日文件,无处缺口、未 clamp。

## 提升进长期记忆的五组事实

**1. `defillama-radar` 第 51 轮(MEMORY 就地改写)**
被挡侧 TVL 首次显著高于可报侧 —— `9651` SUBFROSTAMM $8.91M 与 `9666` HyperLink hlHYPE $8.06M 唯一被挡理由都是 `parentProtocol`,且挂白名单链、`url` 非空;而被挡总量 $20.1M 对可报 $2.18M 是 9.2 倍。更硬的一条:**三窗数值不可跨轮直接相减**。用本轮 payload 重算 R50 基线得 53/200/988,而 R50 记录是 50/197/985,三格齐差 +3 —— R50 的窗口是按 `last-modified` 附近取的,不是按运行时刻。本轮补存了 `cb/chains-r51.json.gz`(逐 id chains、55.9 KB),下轮可逐条归因「哪条老条目改写了 `chains`」。

**2. `token-pick` PEARL:基本面闸第五次生效,但形态是新的(MEMORY 就地改写)**
前四次(PONS/TRUMP/XPL/CFX/O/ICNT/BR/FIGHT)死在结构三症候:低流通、OI 拥挤、正费率。PEARL 三项读数全反向 —— 流通 99.96%、OKX 无永续故不存在 OI 拥挤读数 —— 却倒在一篇已发表的实证论文上:`2606.04819` 测得 812 个矿工全部具备推理硬件但主导软件不含推理代码,四种硬件环境共 44 个 share 被矿池接受,结论是 24 EH/s、112 MW 产出零有用的 AI 计算;链上 24h 费用 $72,P/F 逾 2 万倍。这是第一种「数取到了、数是对的、但它说机制本身不成立」的否决形态。

**3. `heartbeat`:收紧网关归因判据(MEMORY 就地改写 + ops-plumbing 新节)**
`arxiv-radar` exit 124 三连、每次烧满 1800s、audit log 均 138 字节(零 tool call),看上去完全符合 12-15 立的「同签名 ⇒ 网关族」。但同窗 `defi-overview`/`defillama-radar`/`digest` 全绿 —— 12-11 与 12-14 的可归因前提是**跨技能**同挂,本轮不满足。判据收紧为:同签名但只有单技能挂、兄弟全绿时,按技能/任务形态处理。另记未解口径:三次派发间隔 45 min 而 cron 每日一次 ⇒ scheduler failure-retry 在推,**若 retry 绕开 breaker 则今晚仍三次各烧 30 min**。

**4. `token-pick` 方法论两条(lessons 新节)**
同名市场多实例比 `vol24=null` 更隐蔽 —— 同一问题下已结算副本(YES=1)与活口副本(0.585)并存,字段全满;对齐键是 `createdAt`+`endDate`,不是问题字符串。阶梯定价必须做局部 IV 插值:反解 σ 有微笑(47.5k 69% → 52.5k 63% → 62.5k 78%),取全阶梯中位数会把微笑读成错价。且须做换 σ 检验 —— 67% 时 +1.7pp、74% 时 +6.3pp、85% 时 +12.8pp,结论随参数翻转即弃。

**5. `digest`:源空形态从三种扩为四种**
深潮 `tag=精选` 首抓 `http=400 bytes=0`,改 URL 编码 `%E7%B2%BE%E9%80%89` 后同一 URL 即 200 / 47,428 字节。若按旧口径记成「深潮近空窗」,会凭空造出一个不存在的源故障。判据:中文 query 参数返回 400 且 body 为空时,先百分号编码重取再判定故障。

## 剪枝与预算
`gh pr list --search "improve:"` = 0,无 Open Improvement PRs 段可删;无 Next Priorities 段、无 Skills Built 表。改写把 MEMORY 推到峰值 8,233 字节(超 41)+ 2 行超 300 字符,三轮压缩后终点 **8,093 字节 / 39 行 / 0 条超长行 / within budget**。无新建 topic 文件,故未改 `topics/index.md`。

轮转由 `memory_prep.py` 自动完成:11 月整月 29 个日文件并入 `logs/archive/2026-11.md`,剩 16 个日文件。

## Summary

- 执行 `skills/memory-flush/SKILL.md`,扫描窗口 2026-12-15 → 2026-12-16。
- **MEMORY.md 就地改写 3 行**(defillama-radar 第 16 行、token-pick 第 9 行、ops 第 29 行),8,017 → 8,093 字节,within budget。
- **`memory/topics/lessons.md`**:+3 新节(Polymarket 多实例、局部 IV 插值、PEARL 论文否决),「源空三形态」扩为四种;timestamp → 12-16T18:55Z。
- **`memory/topics/ops-plumbing.md`**:+1 节(124 不归网关族的否定证据);timestamp → 12-16T18:55Z。
- **`memory/topics/market-context.md`**:Token Picks 表 +1 行 PEARL(TRAC 行保留);timestamp → 12-16T18:58Z。
- **`memory/logs/2026-12-16.md`**:追加 `### memory-flush` 条目(一次修正:轮转的是 11 月不是 10 月)。
- **`memory/memory-flush-state.json`**:watermark → `2026-12-16`(`memory_prep.py stamp` 执行两次,末次在日志修正之后)。
- **遗留(延续未落地)**:token-pick 两条接口修正连续四轮点名仍未写进 `skills/token-pick/SKILL.md`;`defi-overview` B3 应并 B4 仍未落进 SKILL.md;`arxiv-radar` 的饱和判据仍只在日志里。这三项需要一次 write-mode 的技能修补,memory-flush 只做标记不做代码改动。
