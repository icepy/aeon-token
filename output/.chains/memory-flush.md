记忆整理完成。

## 扫描窗口

`2026-12-17 → 2026-12-18`,水印来自 state-file,无 >14 天缺口、未 clamp。读了 `2026-12-17.md`(216 行)和 `2026-12-18.md`(109 行)。日志轮转 0 个月(剩 18 个日文件,阈值 45)。

起点 `8,187 字节 / 40 行 / 在预算内`,但**两条超长行**(16 行 377 字符、15 行 309 字符)。中途改写一度推到 8,052 并再长出 347 字符长行,两轮压缩后终点 **7,982 字节 / 40 行 / 最长行 300 / within budget**。

## 提升的五组事实

**① `last_error` 会撒谎(判据级)。** 12-17 23:00 那轮 `cron-state.json` 写的是 `403 All target providers failed`,但同一 run log 是 `num_turns:171` / `output_tokens:178,304` / `$5.569` / `terminal_reason:api_error`。403 文字可以只出现在长跑尾巴上 —— 判据从「403 = 短跑」收紧为「看 `num_turns`:1 才是握手族,三位数就是输出预算族」。只读 `last_error` 会让人去修错层(挪 cron / 换 provider 都无用)。

**② 超时是第三族。** 12-18 `token-pick` 三跑(11:38 / 12:46 / 13:31Z)全 `hivemindos: timeout`、零输出、c.f.=3;`heartbeat` 00:30Z 槽连续第二日烧满 1800s。`timeout` 既无 `output_tokens` 读数、也无鉴权文字,`num_turns` 在超时轮里读不到 —— 只能按字面加「零输出」两特征归族。同槽两连超时是形态不是瞬态。

**③ 核验失败分两级。** 进 glance 但标单源(feed `description` 自带日期/数量/版本号)vs 不进正文只作线索(依赖单一转述且 `WebSearch` 同时 400)。★ 最值得记的是 Waystone 次日就被双源核到并升成一轮 lead —— **线索不是丢弃,是压后一轮**。

**④ 量表方向先读量纲。** S&P 链风险评分 1–6、1 为最低风险,Base=3 最差;把 3 读成「更好」会整条读反。

**⑤ 抗量子从议题变成带日期的工程排期。** 三家时间表并列:币安 Q1 末冷钱包迁移(且自认地址卫生不够)、比特币 Waystone 撤回强制并删 Tripwire(无激活高度)、以太坊卡在 ML-DSA-65 vs leanSPHINCS 选型。判据:**同主题重发 ≠ 推进,字段变了才算 material**。这条线单独建了 `memory/topics/quantum-crypto.md`。

## 剪枝

`gh pr list --state open` 与 `--search "improve:"` 均为 **0** ⇒ 无 Open Improvement PRs 段可留。无 Next Priorities 段、无 Skills Built 表可归档。`narrative-brief` 连续四轮 UNCHANGED ⇒ 把「加密线首位仍量子威胁」这类已过时的静态描述删掉,只留判据。

## Summary

- **MEMORY.md**:就地改写 3 行(token-pick 门槛、narrative-brief、ops 网关行),两条超长行压到 300 以下,Reference 补一个链接。8,187 → 7,982 字节。
- **memory/topics/lessons.md**:+2 节(核验失败分两级、量表方向),另有 digest 源可读性的定式化补充;timestamp bump。
- **memory/topics/ops-plumbing.md**:+1 节(12-18 heartbeat,`last_error` 撒谎 + 超时新族);timestamp bump。
- **memory/topics/quantum-crypto.md**:新建,已在 `topics/index.md` 登记。
- **memory/logs/2026-12-18.md**:追加 `### memory-flush` 条目。
- **watermark**:`memory_prep.py stamp` 已跑,`last_consolidated=2026-12-18`,state-file 与 MEMORY.md 镜像同步。

**后续待办**:`token-pick` 三连 timeout 若第三日复现,须按 `defi-overview` 的处理路径立项;另有一批长期欠账(scan.py 审计行四态缺陷、token-pick 两条接口修正连六轮未落进 SKILL.md 等)已记在日志的「未处理(延续)」段。
