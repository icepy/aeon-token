记忆整理完成。窗口 `2026-12-27 → 2026-12-28`，MEMORY.md 从 8,153 字节压到 **8,159 字节 / 43 行，在预算内（余量 33）**，最长行 284 字符。

## 本轮做了什么

**MEMORY.md 就地改写 6 处（无新增行，全部按「同 subject 改」处理）**

| 行 | 改动 | 依据 |
|---|---|---|
| 上游水位 | `cb7bbbc6→8597ffa` **被推翻** → `8597ffa` 落后于树、走 fork「Sync fork」路径 | 12-28 `diel-cloud-update`：`25c9b8d` 是 main 真祖先，`behind_by 0`，29/30 文件逐字节相同 |
| token-pick | `16/36 = 44.4% / 4 连败 60.8h` → **`16/37 = 43.2% / 5 连败 86.3h`** | 12-28 heartbeat |
| narrative-brief | UNCHANGED 线延到 12-27 → **12-28 再转 NEW**（两个 sha） | 12-28 narrative-brief |
| arxiv-radar | R86 → **R87**（幸存 0 / raw 99）；新增「周日抓取时点早于放榜 ⇒ 上限不动非滞后」 | 12-27 arxiv-radar |
| defillama-radar | 残差非 0 = 带宽×密度、符号不可沿用；**PR #40 已合并、两侧 9,364 条一致** | 12-28 defillama-radar |
| 故障集合 | `{token-pick, narrative-brief, defillama-radar}` → **`{token-pick, heartbeat, ci-skill-integrity}`** | 12-28 heartbeat |

**三条判据级发现落进 topic（细节全部保留在文件里，MEMORY 只留一行指针）**

1. `lessons.md` 新增「**按 `cron-state.json` 数故障集合会漏掉一整层**」—— CI 门禁不写 state，这套「逐技能比 `last_success` 年龄」的扫描对框架层正在变红是结构性失明的。附 4 条 How to apply。
2. `ops-plumbing.md` 新增两节：`ci-skill-integrity` 自 12-25 结构性红，根因定位到 `22931065` 这次 catalog 提交把 `eyebrowlock.json` 从 103 条写成 3 条，机制是 `register-skill.yml` 缺 `aeon.yml` marker 而 `ci-skill-integrity.yml` 打了补丁 —— **每推新 skill 就复发**（按 STRATEGY 只报不改）；以及 `AGENTS.md` 报 `deleted-locally` 是 `skip-worktree` + postflight 还原的**设计行为**，非漂移。
3. `quantum-crypto.md` 新增「AI 实验室从被要求别破密码到自己把破密码写进禁令」—— Gemini 一手 blog 可核（三类阻断 / 三项豁免含后量子迁移）、Algorand 拆「已上线 vs 计划」、Zcash 只写投票程序。

**剪枝与预算**：open PR = 1（#41 digest 日志，非 improve），`improve:` 搜索 = 0 ⇒ 无待清段落；无 Next Priorities 段、无 Skills Built 表、`- [ ]` = 0。改写一度把文件顶到 8,753 字节（超 561），按步骤 3e 先把细节搬进已存在的 topic 文件、再压修饰，**没有删掉任何事实**。

**两处自身失误已修复并记入日志**：一次 Edit 混进乱码字节（`页` 被写坏），一次 Edit 把 `narrative-brief` 整条挂到 `token-pick` 行尾。都是「Edit 返回 success ≠ 改对了」的第三次同形，已写进本轮日志的未处理项。

**需要操作者决定的三件事**：`ci-skill-integrity` 的框架层根因是否修；`heartbeat` 两次 1800s 超时是否与自身工作量相关（待第 3 次观察）；`diel-cloud-update` 的 `baseline_sha` 是否用 `reset=25c9b8d` 对齐水位（agent 不自行用）。

## Summary

- **修改文件**：`memory/MEMORY.md`（6 行就地改写）、`memory/topics/lessons.md`（+1 判据节、+2 citation、timestamp）、`memory/topics/ops-plumbing.md`（+2 节、timestamp）、`memory/topics/quantum-crypto.md`（+1 节、+1 citation、timestamp）、`memory/logs/2026-12-28.md`（+`### memory-flush` 一条）
- **水印**：`memory_prep.py stamp` 已跑，`last_consolidated=2026-12-28`（state-file + MEMORY.md 镜像都已写入）
- **未新建 topic 文件** ⇒ 索引无需增行
- **待办**：见上「需要操作者决定的三件事」；另 `token-pick` 两条接口修正仍未写进 SKILL.md（延续第十七轮）
