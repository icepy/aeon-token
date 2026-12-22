Consolidation complete.

## Summary

**`memory-flush`** — 扫描窗口 `2026-12-21 → 2026-12-22`（watermark state-file，读 2 个日文件；轮转 0 个月，22 个日文件未达 45 阈值）。

**MEMORY.md**：8,165 → 8,184 字节 / 42 行 / 无超 300 字符行 / **within budget（余量 8）**。

**六组事实就地改写（未新增重复条目）**

1. `arxiv-radar` R82（幸存 2 / raw 120）—— 判据纠正：按日 `totalResults` 量的是「已公告」条数，12-19/20/21 全 0 是**还没放榜**不是流量消失；索引末端距周五截稿线仅 4 秒 ⇒ 未冻结归节律。
2. `defillama-radar` R57（9320 / +13 / 可报 2）—— 新盲区：`BSC=0` 静默通过（`TWIN_PAIRS` 仅两侧皆 0 才响），链命中须按孪生对肉眼核。
3. `token-pick` 12-22 首次完整跑通（广度 74/232）—— 单日读数不落库；生涯 14/29 = 48.3%，仍差 chronic 线 0.4pp，**单次跑通不构成修复**。
4. `defi-overview` 12-21 —— `/global` 失真改为「只随极端单边」；单桶逆势复验第二次完成（+3.2% 被 −3.10% 抹平）；基座平移已闭合到 −0.15%。
5. 抗量子线 —— EIP-8560 罚没规模具体化（131,072 验证者 / ≥36 天）；Aptos 参数集因 403/404 不可得。
6. token-pick 市场侧纪律、行情口径 ②③ —— 压字节时瘦身措辞，事实未减。

**新建 topic 节 4 处**（`lessons.md`，+41 行，timestamp → `2026-12-22T18:50:00Z`）：arXiv 放榜判据、孪生链静默零、心跳间隔算法假 OVER（齐刷刷的 OVER 先怀疑算法）、攻击密度 ≠ 同一成因。Citations 补 4 条源。

**剪枝**：`gh pr list` = 0（#37/#38 均已合并）⇒ 无 Improvement PR 段需保留；「单桶逆势」一处真重复合并；无 Next Priorities / Skills Built 归档需求。

**两处过程事故（已在本轮内修回，未留到下次）**：压字节时一次编辑把「预算纪律」与「token-pick 门槛」接成一行；另一次误删「行情口径 ③」「N=0 过滤器」两条真实教训 —— 均已回读发现并补回。

**未处理（延续）**：`scan.py:301` 四态缺陷、`chains[0]` 排序、B3 并 B4（连十轮）、arXiv 公告日模型三版分歧、health issue 9 条未闭环、token-pick 两条接口修正未进 SKILL.md。

`memory_prep.py stamp` 已跑，watermark 推进到 2026-12-22。
