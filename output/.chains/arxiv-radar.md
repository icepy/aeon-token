## arxiv-radar 第 74 轮

**VERSION** `vN` · **窗口** 30 天 · **词** 27 · 索引最新收录 **2026-12-10**（周四，距今 2 天，节律正常，非滞后）

**漏斗**：raw **100** → seen(记忆) 丢弃 **100** · 本轮重复 0 · EXCL 0 · carrier 0 · 查询失败 0 → **幸存 0**

**六分类（单位=词）**：未测到(试过失败) **0** · 未尝试(熔断跳过) **0** · 窗口内零命中 **9** · 低频探针 **0** · 全已见(饱和) **18** · 有新增 **0**

**幸存者**：无。零命中是结构性结果，不是故障 —— 100 条全部已在记忆里，18 个饱和词的 maxpub 全落在 2026-11-23 → 2026-12-10，无一停在 60 天前，纯 seen 效应。

**跨窗结论（30/60/90）**：9 个零命中词中 **8 个跨窗有命中**（`auditable training` 0/0/3 · `proof of training` 0/0/1 · `proof-of-useful-work` 0/2/2 · `MEV` 0/0/3 · `automated market maker` 0/1/2 · `embodied data` 0/0/1 · `robot manipulation data` 0/0/2 · `EIP-1559` 0/1/2）⇒ 窗口太短，一个不删。剩 1 个 `light client` 0/0/0。

### 判据级发现

**① `light client` 待决点已结清（连续 3 轮只记录不动作后的落地）**
第六轮 win/60d/90d = **0/0/0**，同义写法三次量完（`cross-chain light client verification` 全 0、`client-side validation` 90d=1 且已在见、复数形式 0）⇒ 换写法一级走尽。30d 以上无更宽档，所以「无档可比」不等于「跨窗皆 0」—— 判死只能靠同义写法量完，已量完。

动作取梯子**第二级（降频）**，不跳删词：词留在 `TERMS` 继续测、在 `LOW_FREQ` 标记，审计归入「低频探针」格。已开 PR **#34**（`chore/arxiv-light-client-lowfreq`），`py_compile` 通过，dry-run 六分类由 零命中 9 变为 **零命中 8 / 低频 1**。下一动作判据：再连续两轮 0 → 随方向下线。

**② 差集连续两轮归零。** `egocentric` 34/0（上轮 36/0）、`hand-object` 9/0、`robot data` 6/0 —— 饱和不是单轮噪声。判「话题是否活着」只能靠 maxpub（均 12-09）。`verifiable computation`(11-29)、`restaking`(11-23)、`staking`(11-24) 三条 17–18 天，仍未到 60 天，降温继续挂起。

**③ raw 波动是索引回刷，不是降温。** raw 104 → 100，降幅全在已见池；本轮无词出现「长期 0」形态，召回自检不需改词。

### 待办
- `world model` 仍欠 `days:90` 补历史（连续多轮）
- 「评测/度量」列仍缺（连续多轮）
- `light client` 下两轮确认 0 后随方向下线
- PR #34 待合入

## Summary
- 跑 `skills/arxiv-radar/scan.py`（30d，144s）：raw 100 → 幸存 0，零命中为结构性（全部已在 seen）
- 落地遗留 3 轮的 `light client` 待决点：降为低频探针，改 `skills/arxiv-radar/scan.py`（`TERMS` 加注释 + `LOW_FREQ` 新增条目），开 PR **#34**
- dry-run 复验词表改动：六分类正确变为 零命中 8 / 低频 1
- 日志已写入 `memory/logs/2026-12-12.md` 的 `### arxiv-radar（第 74 轮）`（由 workflow 的 Commit results 提交）
- 未发通知（幸存 0）、未写 labels（幸存 0）
- 后续：合 PR #34；补 `world model` 的 `days:90`；两轮后再判 `light client` 去留
