memory-flush 完成。

## 扫描窗口

`2026-12-19 → 2026-12-20`（watermark `2026-12-19`，state-file；读 2 个日文件）。无 >14 天缺口、未 clamp；轮转 0 个月（剩 20 个日文件，阈值 45）。MEMORY.md 起点 **8,130 字节 / 41 行**，终点 **8,181 字节 / 43 行 / 最长行 < 300 字符 / within budget**。

## 提升进长期记忆的五组事实

1. **`defillama-radar` R55** — 9307/+10/可报 1（`9701 Skycore`）。★ `misrepresentedTokens=false` 而 methodology 明写 double-counted ⇒ 判 TVL 直读必须回读 methodology。★★ `9705 Gala Bridge` $41,464 因 `parent#gala-games` 被挡，而它正是新闻侧当日报的 Gala 桥被盗的同一标的 ⇒ **`parent` 盲区不止版本铺开噪声，还会把「已在新闻侧的事件标的」整层屏蔽**。
2. **抗量子线** — 12-19 Canton 主网 ML-DSA-65「production use」是首个到「生产」档的（opt-in、仅签名、既有钱包不能原地换钥、Canton Coin 24h 仅 +2.3% ⇒ 价格未定价）。同周记微软、Solana、Kaspa、Arbitrum。★ 新判据：**生产 / 测试网实测 / 企业内排期 / 分支提案，四档成熟度标题常抹平**。
3. **`token-pick` 12-20 空仓** — 45 只候选里 SKYAI/STRK 11、AERO 10、EIGEN 9 全倒基本面闸。★ 12-19 的「广度三项同翻」**次日即被抹平**（绿 182→67、中位 +3.85%→−0.54%）⇒ 单日广度不成门槛。
4. **`picks-tracker` 12-20 记分卡** — 4W 5H 2L / avg +2.38% / hit 36.4%。★ 正收益全来自同一段 beta，横盘档 ≈ 零 ⇒「上涨窗口同样无判别力」。★ **追已涨完的动量 2/2 全亏**（TRAC 9 分 → −17.2%，分数高于赢家 ENA 的 8 分）。★ 12-19 的 BTC 48k 盘 fair 73% 判错，盘口结算前跌到 28.0¢。
5. **`digest` 12-20** — 今晨 digest 发了两次是实际事故：首条把「LND 旧版停安全补丁」写成既成事实，而 v0.22 release notes 正文并无此句。**核验必须先于 notify；GitHub Releases 的 `published_at` 与 release body 是两个字段。**

## 剪枝

`gh pr list --state open` = 0、`--search "improve:"` = 0 ⇒ 无 Open Improvement PRs 段（早间记的 #36 已关闭）。无 Next Priorities 段、无 Skills Built 表需归档。字节纪律上中途超 375 字节，逐条把细节下沉到 topic 后回到 8,181；期间误删过 `## 输出语言` 标题，已同轮修回并复核 43 行结构完整。

## Summary

- 读取 `skills/memory-flush/SKILL.md` 并执行；扫描窗口与轮转全由 `scripts/memory_prep.py window` 计算，未手算。
- **修改文件**：`memory/MEMORY.md`（就地改写 4 行 + 新增 2 行）· `memory/topics/lessons.md`（+4 节，timestamp → 12-20T18:20Z）· `memory/topics/quantum-crypto.md`（新节 1 + 时间线表 4 行，timestamp → 12-20T18:25Z）· `memory/topics/index.md`（quantum-crypto 1 行改写）· `memory/logs/2026-12-20.md`（`### memory-flush` 条目）· `memory/memory-flush-state.json` 与 MEMORY.md 水位镜像（stamp 已写入 2026-12-20）。
- 未新建 topic 文件，故索引无新增行，只有一行描述更新。
- **后续待办（延续未处理项）**：`defi-overview` B3 并入 B4 仍未落进 SKILL.md（连续七轮）；`token-pick` 两条接口修正仍未写进 SKILL.md；`arxiv-radar` 下一轮首要确认索引是否越过 12-17（越过则 R80「冻结」结论解除，仍停则升级为真滞后）；health issue open 9 条未闭环。
