本次 consolidation 完成。

## 扫描窗口与预算

窗口 **2026-12-23 → 2026-12-25**（watermark 来自 state-file），轮转 0 个月。MEMORY.md 起点 **8,172 字节 / 42 行**（余量 20），终点 **8,091 字节 / 41 行**（余量 101），无超 300 字符行。

## 提升的事实（六组）

1. **`chain_hits` ≠ 可报分母** — R60 有 4 条新增贡献 4 个链槽，可报却只有 3 条（`9746` 被 parent 挡仍计入 chain_hits）。按槽数反推会多算一条。
2. **晚挂载伪装成「三窗配平差 +N」** — 三格齐高且方向一致时，查「本轮新增里 `listedAt` < 上一锚点」的条数，那个数就是 N。R60 是 2 条，扣掉残差 0，第十六次连续闭合。
3. **累计回购是存量，回购能力是流量** — PUMP 累计回购 $525M，但 `dailyRevenue` 从 60–120 日前的 $1,305k 单调滑到近 7 日 $745k。报累计数必须同报最近一段收入。
4. **事件级成交量过闸 ≠ 每档过闸** — BTC 阶梯盘事件 vol24 $267k，仅 ↑50,000 单档 $61k 过半。另：`closed=true, px=1` 的档位是窗口极值的免费读数。
5. **`len()` 是字符，`wc -c` 是字节** — 12-25 digest 把 3,453 字节当字符判超限，来回压四轮，实际 1,796 字符。
6. **网关故障波 + 中段不落两族** — `hivemindos` 上首次跨技能故障波（`defi-overview` 4 连败 49.3h 首越 2× 日更线、`memory-flush`/`token-pick` 各 3 连败、`arxiv-radar` 自愈）。`num_turns` 26–52 不落在已立的「1=握手 / 三位数=输出预算」两族里 ⇒ 只描述事实，不为归类拉伸定义。

另两条降级为 `lessons.md` 判据：**八源标题交叉成立 ≠ 事实成立**（Injective IIP-729 八家标题全中而正文全不可取）、**写影响链前先 grep 引用方**（`token-pick` 不读 `market-context.md`）。

## 剪枝

`gh pr list --state open` = 0（#39 已 12-24 关闭未合并）⇒ 无 Open Improvement PRs 段可清。无 Next Priorities 段、无 Skills Built 表、`- [ ]` 未勾项 0。第 30 行合并时压掉了修饰词，事实未删。

`token-pick` 生涯比值按 `cron-state.json` 回读改为 **16/35 = 45.7%**，并写明「因 12-25 三连败重回 chronic 线下」—— 12-24 页记的 16/32 = 50.0% 过线是真实发生过的，未被覆盖。

## Summary

- 修改文件：`memory/MEMORY.md`（6 行就地改写，未新增 bullet）、`memory/topics/lessons.md`（+5 节 + Citations 3 条）、`memory/topics/ops-plumbing.md`（+1 节，含故障波按族分的表）、`memory/topics/quantum-crypto.md`（待核区 +1 条）、`memory/logs/2026-12-25.md`（+`### memory-flush`）、`memory/memory-flush-state.json`（watermark → 2026-12-25）。
- 未新建 topic 文件 ⇒ `topics/index.md` 无新增行；bump 了 lessons / ops-plumbing / quantum-crypto 三处 `timestamp`。
- 主动报告一项延续缺口：`defi-overview` 连续 4 轮失败已缺两个日更周期，`memory/context.md` 恢复后需补 12-23/24/25 三段或按「基座平移会闭合」只补最新一段并注明断档。
- 未提交 git —— 本 skill 未要求 commit，改动留在工作区待框架层处理。
