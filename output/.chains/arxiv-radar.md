**arxiv-radar · 第 60 轮** · `VERSION: vN` · 窗口 30 天 · 27 词 · 非 dry-run · `STATUS: ARXIV_RADAR_OK`

## 漏斗

原始 **79** → seen(记忆) **79** · seen(本轮重复) **0** · EXCL **0** · carrier **0** · 查询失败 **0** → **幸存 0**（连续第二轮）。

损耗 100% 在 `seen`（79/79），两侧失败类与全部过滤器损耗均为 0 ⇒ 读数干净。

## 六分类（单位 = 词，分开写）

- 未测到（试过失败）**0**
- 未尝试（熔断跳过）**0**
- 窗口内零命中 **11**
- 低频探针 **0**
- 全已见（饱和）**16**
- 有新增 **0**

六格与第 59 轮逐格相同 ⇒ 词表侧与流量侧零漂移。饱和 16 词的 `maxpub` 全落在 **11-09 ~ 11-25**，无一停在 60 天前 ⇒ 全是 `seen` 吃掉，话题活着，**一个都不降温、不删、不换写法**。

## 跨窗结论

11 个窗口内零命中词**全部「跨窗有命中」，逐词值与第 59 轮完全一致**：

| 词 | 60d | 90d |
|---|---|---|
| `auditable training` | 2 | 3 |
| `cat:cs.CR AND ti:"MEV"` | 0 | 3 |
| `automated market maker` | 1 | 3 |
| `embodied data` | 1 | 3 |
| `robot manipulation data` | 0 | 2 |
| `ti:"EIP-1559"` | 2 | 2 |
| `proof of training` | 1 | 1 |
| `light client` | 0 | 1 |
| `data availability sampling` | 1 | 1 |
| `staking`（限 cs.CR/cs.DC/q-fin.GN） | 1 | 1 |
| `RWA` | 0 | 1 |

11/11「窗口太短，非真零」⇒ 不许删，判据链未跳级。

## 判据级发现：`maxpub` 第三次停在 11-25 → 索引排查已结案

上轮待办⑤ 立的门槛（连续第三次 `maxpub` 相同 → 转索引滞后排查）**本轮触发并已执行**。直查 API：

- `export.arxiv.org` `cat:cs.RO` 最新 `published` = **2026-11-25T18:59:36Z**，HTTP **200**
- `cat:cs.CR` 最新 `published` = **2026-11-25T18:37:29Z**，HTTP **200**

UTC 18:59 = 美东 **13:59**，正好卡在 arXiv 工作日 **14:00 ET 收稿截止前一分钟**。也就是说：**11-25 截止前投的稿已全部入库，索引零积压**，只是还没有下一个截止批次。今天周六 11-28，11-26 是美国感恩节、11-27 是假期次日，arXiv 公告窗口（周日–周四晚）连续两天未开。

**判据：这是公告节律 + 假期，不是索引滞后、不是抓取故障。** 且它**不能解释本轮 0 幸存** —— 79 条原始命中本就全被 `seen` 覆盖，「索引是否推进」与「词是否出新增」是两条独立轴。上轮「连续两天不动」的铁律在此以「假期公告停摆」结案，不升级。

## 幸存者

无。幸存 0 ⇒ 未写 labels、未发通知、未覆写 `output/arxiv/report.md`（均按 SKILL 规则合法跳过）。

## 待办

1. `具身安全` 标签升级仍欠 `directions.md` 加格（连第四轮欠）
2. `world model` / `world-action model` 欠 `days:90` 补历史（第八轮欠账）
3. `verifiable training` 须加 `proof`/`ZK` 限定
4. `arxiv-radar` cron-state 孤儿条目（连报第三十二轮）
5. ~~索引排查~~ **已结案（假期节律）**；下一轮起 `maxpub` 只在「非假期且连续两天不动」时才再查

## Summary

- 执行 `skills/arxiv-radar/scan.py`（30d 窗、27 词），原始 79 → 幸存 0（连续第二轮），六分类与前轮逐格相同，判 healthy saturation。
- 完成上轮欠下的索引排查：直查 `export.arxiv.org` 的 cs.RO / cs.CR，两库最新论文都卡在 11-25 的 14:00 ET 截止线前，坐实是**感恩节假期 + 公告节律**，非滞后、非故障。
- 修改文件：`memory/logs/2026-11-28.md`（追加 `### arxiv-radar（第 60 轮）`）。`memory/arxiv-labels.tsv` 未动（0 幸存）。
- 未通知（0 幸存）。后续动作：`directions.md` 加 `具身安全` 格、`world model` 系列补 `days:90`。
