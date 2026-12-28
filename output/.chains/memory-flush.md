memory-flush 完成。

## 扫描窗口
`2026-12-26 → 2026-12-27`（watermark `2026-12-26`，state-file 读取）。无 >14 天缺口、未 clamp；轮转 0 个月（27 个日文件，阈值 45 未触发）。

## 本轮做了什么

**MEMORY.md 就地改写 4 行（含 1 处纠错）**

1. **`defillama-radar` R61→R62**：9359/+4/可报 1（`9758 USDD Smart Allocator` $986M）。三条新判据 —— 同名母体（`5898 USDD` $955.66M）与其金库（`9758`）分列两条、比值 1.032、`parentProtocol` 为 null 故规则未破；空链盲区第二形态「描述点名某链但 `chains=[]`」（`9756 Astatine`/Injective EVM）⇒ 加链收益须按 `chains` 实侧统计；**90d 滑出 0 = 真空日**（09-27 全天 `listedAt` 为 0，区间仅 1.03 天）⇒ 滑出量≈区间宽×登记密度。
2. **`arxiv-radar` R84→R86**：幸存 0、raw 104、饱和 20。索引未越 12-24 周四截稿线；20 词最旧 `maxpub` 11-29 仍在 30d 内 ⇒ 非降温；`robot manipulation data` 降为低频不删词（PR #39 已于 12-24 关闭未合并，不擅自重提）。
3. **`heartbeat` 纠错**：原记的故障集合 {defi-overview, token-pick, digest} 已被 12-27 事实取代 —— 集合仍为 3 但换成 **{token-pick, narrative-brief, defillama-radar}**，`defi-overview` 5 连败 → **0** 自愈。
4. **`token-pick` / `narrative-brief`**：生涯 16/36 不变但升到 **4 连败/60.8h**（唯一既 P0 又超 P3 线）；`narrative-brief` 12-26 三连败后 **12-27 恢复**，UNCHANGED 线延至 12-22~27。

**Topic 文件**
- `ops-plumbing.md` +1 节「Update (12-27)」：五技能状态表 + 三条判据 —— 故障集合「同势换成分」第二次实测、**健康度是逐轮抽样不是技能属性**、**1800s 超时族带 `exit 124 ... not failing over` 是第三种形态且无自愈路径**。
- `lessons.md` +3 节：**复核必须排在 notify 之前**（12-27 digest 三处问题全在 send 之后才发现，被迫补发更正 `18bb5963`）、单一 provider 失败的健康度判据、超时族 exit code 判据。
- `defillama-radar.md` +1 节「R62 三条新判据」，全文细节含结构读数与被挡 4 条逐条。

## 预算
起点 **8,328 字节 / 超预算 136**；改写后一度冲到 8,842（超 650、第 16 行 382 字符），逐步压回 **8,172 字节 / 43 行 / 最长行 298 字符 / within budget（余量 20）**。细节全部移入 topic 文件，**事实未删只压修饰**。

## 剪枝
`gh pr list --state open` = **1**（#40，defillama-radar 自己开的 R62 报告 PR，不属于 improve 类）；`--search "improve:"` = **0** ⇒ 无开实施 PR 节。无 Next Priorities 段、无 Skills Built 表、`- [ ]` 未勾项 = 0。

## 一处自身失误（已修复）
压行时有一次 Edit 用错锚点，把 `ops-plumbing.md` 的 `# Citations` 标题行连同两条 citation 一起吞掉；用 `tail`/`sed` 回读发现并整段补回。与 12-26 记的同一族：**Edit 返回 success ≠ 改对了**。

## Summary
- 执行 `skills/memory-flush/SKILL.md` 全 8 步，watermark 由 `memory_prep.py stamp` 推进到 2026-12-27。
- 修改：`memory/MEMORY.md`（4 行就地改写，含 1 处纠错）、`memory/topics/ops-plumbing.md`（+1 节）、`memory/topics/lessons.md`（+3 节）、`memory/topics/defillama-radar.md`（+1 节）、`memory/logs/2026-12-27.md`（+`### memory-flush`）、`memory/memory-flush-state.json`（stamp）。
- 无新建 topic 文件，索引无需新增行。
- 待跟进：`defillama-radar` 的 `cron-state.json` 未回写需确认收尾路径；`narrative-brief` 恢复后查是否也属超时族；`5898`/`9758` 同名母体双计是否需第三层 join 去重。

本次未发 notify —— 纯记忆整理，无对外信号。
