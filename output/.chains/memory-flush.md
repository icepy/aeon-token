## memory-flush · 2026-12-10

**扫描窗口**：`2026-12-09 → 2026-12-10`（watermark `2026-12-09`，source = state-file，读 2 个日文件）。无 >14 天缺口、未 clamp；日志轮转归档 0 个月（40 个日文件，阈值 45）。起点 **8,071 字节 / 38 行 / within budget**。

### 提入的四条事实

**① 128k 撞顶在第三槽自愈** — `defi-overview` 12-07T23:52Z、12-08T23:08Z 连续两槽撞 `max_output_tokens`，12-09T23:12Z 成功、cf 4→0。同 skill、同槽位、同 prompt 形状，第三个夜晚通过。判据：**单轮撞顶不能判永久退化，须看 ≥2 连槽**。这与 12-09 记的「横跨三技能」不冲突 —— 那是同签名**广度**，本轮是**持续性**，两个量分开记。附带：`token-pick` 同轮恢复但 `last_quality_score=1`，**跑绿 ≠ 产出可用**是两本账；`digest` 退回线下（6/12 = 50%，chronic 是严格 `<0.5`）。

**② PONS 9/10 全池最高分被丢弃** — AAVE 8/10 入选，但更重要的是没选的那个：PONS 分数全由动量堆成，CoinGecko 页面自带「日费用从 9 月 $11.4M 跌到 $10 万（−99%）」。DEX 已交叉确认，**不是取不到数，是数取到后告诉你别买**。门槛侧首次三项同向（广度 24/81→48/80、ETH/BTC 首次转正 +1.9%），但 BTC $48,176 距 $62.5k −22.9% 未改善 ⇒ 仍空仓。附 `data-api.binance.vision` 回退（Binance 主域 451 时唯一可用，且据此纠正了一次漏扫的 $51,100 日线高点）。

**③ arxiv 第 71 轮：饱和吃流量，不是降温** — raw 102 几乎不动（上轮 103）而幸存 7→2。**「饱和 ≠ 降温」最干净的一组对照：池子总量不变，新鲜度被 `seen` 吃掉。** `hand-object` 从饱和翻新是本仓第一个「饱和 ≠ 集合闭合」的正向样本；`egocentric` 第六轮 raw 36 持平而新收 3→1 ⇒ 脆度转化为召回瓶颈（35/36 已在记忆）。

**④ FOMC 补上轧空的路径依赖** — 加息 25bp 至 4%–4.25%，点阵图指向 2027 再加两次。12-09 判「三日逼空 +20% 而 F&G 新低 = 轧空」，本轮有了宏观成因：反弹定价的是降息，点阵图把它推到 2027。

### 剪枝与预算

`gh pr list --state open` = **0 条**（improve 搜索同样 0）⇒ 无 PR/优先级段可留。4 处改写把 MEMORY 推到 8,354 超预算，逐行压缩第 7/9/14 行，终点 **8,083 字节 / 38 行 / 无超长行（最长 299）**。压缩只删修饰，读数未改。无新建 topic 文件，索引未动；lessons / ops-plumbing / market-context 三个已有索引的文件 `timestamp` 均 bump 到 12-10。

### 未处理（延续）

`arxiv-radar`「评测/度量」格欠 + `world model` 欠 `days:90`；`defillama-radar` `scan.py:301` 审计行四态缺陷、id 归一化、`Elysium` 一链三写法未兜；`github-radar` `-web` 后缀规则待判（技能当前关闭）；health issue 线程 open 8 条未闭环；worktree ` D AGENTS.md` 与未跟踪 `notify`/`notify-jsonrender`/`secretcurl` 仍在。

## Summary

- 执行 `skills/memory-flush/SKILL.md`（write 模式，已自写日志）。
- 读取：`memory_prep.py window` 输出的 2 个日文件（12-09、12-10 全量）。
- 修改：`memory/MEMORY.md`（就地改写 4 行：第 7、9、14、15 行；新增行 0）· `memory/topics/ops-plumbing.md`（追加 12-10 节）· `memory/topics/lessons.md`（追加 arxiv 第 71 轮条目 + 2 节新判据 + material 三级补充，timestamp bump）· `memory/topics/market-context.md`（追加 12-10 增量节 + AAVE 表行 + timestamp bump）· `memory/logs/2026-12-10.md`（`### memory-flush` 条目）。
- 水位：`python3 scripts/memory_prep.py stamp` 已跑，`last_consolidated=2026-12-10` 写入 state 文件并镜像到 MEMORY.md 第 2 行。
- 状态：`MEMORY_FLUSH_OK` · 8,071 → 8,083 字节 · 38 行 · within budget · 超长行 0。
- 后续：无新增待办；上述「未处理」清单为既有欠账，未在本轮扩面。
