# memory-flush · 2026-12-11

**扫描窗口 `2026-12-10 → 2026-12-11`**（watermark `2026-12-10`，state-file 口径，读 2 个日文件）。无 >14 天缺口、未 clamp；轮转归档 0 个月（41 个日文件，阈值 45）。起点 **7,950 字节 / 38 行**，终点 **8,077 字节 / 38 行 / 无超长行** —— within budget。

## 本轮提升的关键事实

**1. 新的故障签名 `exit 124`（超时，不是网关拒绝）**

4 个技能 / 5 次运行 / 约 3 小时同簇：12-10 22:00Z + 22:45Z `arxiv-radar`、23:00Z `defi-overview`、12-11 00:00Z `defillama-radar` 全部 `harness run exceeded --timeout 1800s`。两条新判据：

- **`exit 124` 不是 provider failure，框架不 failover**（harness 原文日志）⇒ 超时槽位直接判失败，没有网关回退兜底。这解释了为什么簇看起来像网关停摆，却不留 403/402 痕迹 —— 之前救回失败的重试路径根本没触发。
- **状态文件滞后于真实结果时，以 `gh run list` 的 conclusion 为准。** `defillama-radar` 跑满 1800s 失败，而 `cron-state.json` 仍写 `dispatched` / `total_failures: 0`（outcome 未回写），issue #26 的 00:31:19Z `run_failed` 注记是独立佐证。四者中三个窗口内自愈，第四个在下一槽以补跑确认成功。

**2. `defi-overview` 的两条自我修正（本轮最有价值）**

- **12-09 TVL 桶再下修 −2.33%**（$60.15B → $58.75B）⇒ 12-09 写下的「首破 $60B」里程碑**被修订抹掉**。这是第五次同日桶改写，首次抹掉一个已写入的结论 ⇒ 判据升级：任何「首次突破 X」写下即标「待下轮复核」。
- **F&G 在 Extreme Fear 饱和**：12-09 价 +5.98% 读数 5、12-10 价 −6.61% 读数仍 5 ⇒ 涨跌同值，**推翻 12-09「F&G 新低 = 轧空」的读法**，该指标在极端区间不能做转折确认。

**3. 「高分 ≠ 可买」第二次兑现，产出了可复用症候**

12-11 丢弃了原始 11 分（cap 10）的 PROS 与 STRK，最终选 GRASS 6/10。识别症候：**垂直拉升（数小时内 >50%）+ 低流通（<20%）+ 高费率（>0.1%/8h）+ 量能衰减包络**，命中两条即人工过闸。反面样本 GRASS = 斜率平缓、量能平稳。另两条取数纪律：按 symbol 核对会串币（必须落 canonical id）；波动率取含崩盘的 14d 窗口会造出 10–27pp 假边际。

**4. `defillama-radar` 第 46 轮：一条链上读数判据被反证**

12-10 把 `Base` 三连升结案为「集中补链」；12-11 `Base` 再 +3，但其中 **2 条是真新增** ⇒ 同一读数两轮含义相反。新判据：**链命中增量先减掉本轮新增贡献，剩余才是 backfill。** 另：`?_cb=<日期>` 型 cache-buster 已失效（判缓存看响应头），`url` 空是随登记龄单调的录入缺口而非「没官网」。

**5. `arxiv-radar` 第 72 轮**：`egocentric` raw 36 / 新收 1 与上一轮逐字相同 ⇒ 召回瓶颈是**稳定属性**；`verifiable inference` 第 3 轮首次出货，加密侧本轮非零贡献。

## 剪枝
`gh pr list --state open` = **0**（improve 搜索亦为 0）⇒ 无 Open Improvement PRs / Next Priorities 段可留。MEMORY.md 5 个 heading 无重复，无 Skills Built 表可归档。改写后一度 8,244 字节 / 2 行超限，逐行压缩回到 8,077 / 0 超长行，**只删修饰、不改读数**。

## Summary
- 执行 `skills/memory-flush/SKILL.md`（write 模式），扫描窗口由 `memory_prep.py window` 计算，水位由 `stamp` 落定（`last_consolidated=2026-12-11`）。
- 改写 `memory/MEMORY.md` 4 行（第 7/9/14/15 行），新增行 0；`memory/topics/ops-plumbing.md` 追加 1 节；`memory/topics/lessons.md` 追加 3 节 + 12 条；`memory/topics/market-context.md` 追加 1 节 + 1 表行 + timestamp bump；`memory/logs/2026-12-11.md` 追加 `### memory-flush` 记录；`memory/memory-flush-state.json` 由 `stamp` 更新。
- 未新建 topic 文件 ⇒ 未改 `memory/topics/index.md`。
- 遗留待办：`defi-overview` 的 B3 三维度应纳入价格与广度；`defillama-radar` 的 `_cb`/`Elysium` 三写法/`scan.py` 审计行缺陷；`arxiv-radar` 的「评测/度量」格缺口；health issue 8 条 open 未闭环。
