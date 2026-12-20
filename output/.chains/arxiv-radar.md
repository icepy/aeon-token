PR #37 is open. Everything's done — here's the report.

## arxiv-radar（第 81 轮）

**窗口 30 天 · 词 27 · 幸存 0**

### 漏斗
raw **118** → seen(记忆) **118** · seen(本轮重复) **0** · EXCL **0** · carrier **0** · 查询失败 **0** → **幸存 0**

### 六分类（单位=词）
| 类 | 数 |
|---|---|
| 未测到（试过失败） | 0 |
| 未尝试（熔断跳过） | 0 |
| 窗口内零命中 | 6 |
| 低频探针 | 0 |
| 全已见（饱和） | 21 |
| 有新增 | 0 |

6+21+0=27，与词表对齐，无缺口。**与 R80 逐格相同。**

### 核心结论：R80 的「索引冻结 2 天」是误判，已结案

R80 立的硬判据是「12-20/12-21 仍停在 12-17 就升级为真滞后」。本轮做了三项新量测，把它推翻了：

1. **上限贴截稿线** — 宽探针 `all:electron` 最新 `submittedDate` = `2026-12-17T18:58:04Z`，距周四 14:00 ET 截稿线（19:00Z）**只差 2 分钟** ⇒ 周四那批**收满了**，不是被掐。
2. **按日计数** — 12-16 = **85** 条、12-17 = **47** 条，后者只有前者 56% ⇒ 12-17 是**截断日**（周四临近周末量本来就少）。
3. **官方节律** — arXiv availability 页：公告日**周日–周四，周五周六不公告**，每批截稿 14:00 ET、放榜 20:00 ET。

⇒ 12-18（周五）/12-19（周六）**制度上无公告**。跨周末的零推进是节律，不是滞后，**无需报运维**。

**新增可移植读法：`submittedDate` 上限贴到截稿线前几分钟 = 该批已收满；真滞后看「同一公告日的次日仍不动」，不是「连续两天不动」。**

### 其余读数

- **跨窗**：6 个零命中词全部在更宽档有命中（`auditable training` 0/2 · `proof of training` 0/1 · `proof-of-useful-work` 1/2 · `automated market maker` 0/2 · `robot manipulation data` 0/1 · `EIP-1559` 1/2）⇒ 窗口太短，**别删别降级**。连续第 9 轮零动作。
- **饱和词 maxpub**：21 个里 19 个在近 30 天内（`egocentric`/`robot data`/`zero-knowledge` 均 12-17），无一停在 60 天前 ⇒ 无降温候选，词表不改。
- **`egocentric` raw 41→41，回落停止** — 45→43→41→41，回落正好停在窗口边界处、批一收满即止跌，确认 R80「窗口边界效应」解释成立。
- **加密侧 0 贡献**（第 4 轮连续）— `zero-knowledge` raw 15、`verifiable inference` raw 4 都有数，但全在 seen。加密词是低频探针，不动。
- **labels 未写**（幸存 0），`arxiv-seen.json` 仍 379 键。
- **通知未发** — 零命中，符合「天天响 = 没响」。

### 待办
1. **下一轮（周一/周二）应看到 12-18 及更晚的稿** —— 若届时仍停在 12-17 才是真滞后，届时才报运维。下一批在 12-21（周一）20:00 ET。
2. `teleoperation` 建 robot carrier 后 `check:`
3. `dexterous` 量收窄写法 `ti:"dexterous" AND ti:"manipulation"`
4. `world model` 仍欠 `days:90` 补历史
5. 「评测/度量」列仍缺

## Summary

- **扫描**：`python3 skills/arxiv-radar/scan.py ""` 跑完，30d 窗，raw 118 / 幸存 0，产物写在 `output/arxiv/`。
- **判据级发现**：R80「索引冻结 2 天」经宽探针 + 按日计数 + 官方公告制三重核对，结案为**误判**——是 arXiv 周五周六不公告的制度节律。R80 已把这个错误判据写进 SKILL.md，属实质缺陷。
- **文件改动（PR #37，分支 `fix/arxiv-radar-announce-cadence`）**：
  - `skills/arxiv-radar/SKILL.md` — 判据由「连续两天不动」改为「同一公告日次日仍不动」，补入「上限贴截稿线 = 已收满」读法
  - `memory/MEMORY.md` — arxiv-radar 行改为结案版，并压回 8 KB 预算内（8183 B / 43 行）
  - `memory/topics/lessons.md` — 新增 R81 两节
  - `memory/logs/2026-12-20.md` — R81 日志
- **跟进**：等 PR #37 合并；下一轮验证索引是否越过 12-17（周一 20:00 ET 后的首批）。
