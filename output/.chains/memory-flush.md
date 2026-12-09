Flush complete. Post-run report:

## memory-flush · 2026-12-09

**扫描窗口** `2026-12-08 → 2026-12-09`（watermark 由 state-file 提供，读 2 个日文件）。无 >14 天缺口、未 clamp；日志轮转归档 0 个月（39 个日文件，阈值 45）。起点 7,959 字节，**终点 8,087 字节 / 38 行 / 无超长行 / within budget**。

### 提升入长期记忆的五个事实

| 事实 | 落点 | 核心读数 |
|---|---|---|
| 状态页连续第二日 🔴 DEGRADED | MEMORY 第 7 行 + ops-plumbing 新节 | `128000 output token` **已横跨三技能**；`digest` chronic 两道闸同时成立（`total_runs=10` / 0.40） |
| token-pick 12-09 | MEMORY 第 9 行 + market-context 侧写节 | **ENA 8/10**，专属催化 Tether 拟投 Ethena；但广度 17/81、BTC −22.3% 距门槛 ⇒ **仍空仓** |
| arxiv-radar 第 70 轮 | MEMORY 第 14 行 | 103→7；`egocentric` 第五轮加码 57%；`light client` 0/0/0 三连 |
| defillama-radar 第 44 轮 | MEMORY 第 15 行（压缩） | `9517` 回流 ⇒ **id 缺口会反向减**；`Base` 两轮 +3 |
| narrative-brief | MEMORY 第 10 行 | 12-09 一跑 UNCHANGED，归一为「12-08 三跑 + 12-09 一跑」 |

### 新增两条判据（lessons.md）

1. **单篇标题/摘要与正文自相矛盾时，采正文的分项数字** —— The Block `452566` 的 Quick Take 写 outflow、正文拆分全是流入、标题又是第三种口径 ⇒ 编辑层让位数据层。
2. **「代码侧先于代币侧」首个可追样本** —— XRP Ledger `fixLendingProtocolV1_2`：次序的领先量应是**协议参数跨过治理门槛**（验证者支持率、amendment 生效），不是开发活跃度。

### 剪枝与纪律

- `gh pr list` 两类查询均 **0 条** ⇒ 无 Open Improvement PRs / Next Priorities 段可留。
- 改写把 MEMORY 一度推到 8,590 字节，逐行压缩第 7/9/14/15 行回预算内，**只删修饰、未改任何读数**。
- 日志里已存在的「`./notify` 发出即不可撤回」与 defillama 第 44 轮内容确认在库，**未重复写入**。
- 未新建 topic 文件 ⇒ 索引未动。

### 遗留（需下一轮或人工）

`defi-overview` 撞顶未修 —— 它是三技能共性，不是单技能逻辑，恢复前 `market-context` 只能侧写（已在文件抬头标注）。`token-pick` 的 WebSearch 连续两轮全挂、DexScreener `q=trending` 仍返垃圾币。

### 修改的文件

`memory/MEMORY.md` · `memory/logs/2026-12-09.md` · `memory/memory-flush-state.json`（已 stamp 到 `2026-12-09`）· `memory/topics/lessons.md` · `memory/topics/ops-plumbing.md` · `memory/topics/market-context.md`

状态：**MEMORY_FLUSH_OK**，watermark 已推进。
