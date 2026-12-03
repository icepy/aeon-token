第 65 轮：**arXiv 出口被拒，全 27 词未测到**。

## arxiv-radar（第 65 轮）· `ARXIV_RADAR_DEGRADED`

**口径** `vN` · 默认 30 天窗 · 27 词 · 非 dry-run

**漏斗** 原始 0 → 幸存 0（熔断，preflight 失败）

**六分类（词为单位，分开记）**
- 未测到（试过失败）：**27**
- 未尝试（熔断跳过）：0
- 窗口内零命中：0
- 低频探针：0
- 全已见（饱和）：0
- 有新增：0

这六个 0 里只有第一个是实数 —— 其余五个的分母被 preflight 吃掉了，**不是零命中，是一个词都没测**。

**跨窗结论** 本轮不存在（`cross_windows()` 没跑到）。无判死、无降温、无补历史。

**幸存者** 无。

**判据级发现**

1. **同一机制、换了状态码。** 第 63 轮是硬 403，本轮是 429，但出口判据完全复刻：缓存里已有的旧响应回 200（`x-cache: MISS,HIT,HIT`、`age: 24`、`x-cache-hits: 0,15,1`），任何回源请求一律 429（`x-cache: MISS,MISS,MISS`、`x-cache-hits: 0,0,0`）。`all:astrophysics`（无缓存）立即 429，`all:electron`（有缓存）200 —— **Fastly 只发得出缓存副本，origin 全程拒绝本 runner 出口。**
2. **不是秒级瞬时限流。** preflight 内建 2 次重试（各等 10s）+ 外部再加一次 100s 冷却重跑 = **三次全 429**。比第 63 轮更接近「整段出口被掐」。
3. **对照证明词表无责。** WebFetch 打同一 `export.arxiv.org/api/query` 正常返回 Atom（`all:electron` → "The electronic structure of cuprates from high energy spectroscopy"，total 189,854）⇒ arXiv 对别的出口正常。

**产物状态（易踩坑）** `audit.log` 已由本轮 degraded 分支重写（22:05:15Z）；`out.json` / `seen.json` / `hits.tsv` 时间戳仍是 22:01:02，**是第 64 轮遗留快照，别读成本轮结果**。

**为什么不发通知** 幸存 0 且 `_DEGRADED`，按铁律不动词表、不改写法、不写 labels。无信号不推送。

## Summary

- **执行**：`python3 skills/arxiv-radar/scan.py ""` 共 3 次（首次即失败，另含 100s 冷却后重跑），**全部在 preflight 阶段 429 熔断**，27 词零测试。
- **诊断**：缓存 200 / 回源 429 的 Fastly 签名 = 本 runner 出口被 origin 拒绝；WebFetch 走别的出口正常，确认非词表、非查询写法、非 arXiv 全站故障。
- **未做**：未改词表、未写 `arxiv-labels.tsv`、未发通知 —— 均为 `_DEGRADED` 下的正确行为。
- **写入**：`memory/logs/2026-12-03.md` 追加 `### arxiv-radar（第 65 轮 · ARXIV_RADAR_DEGRADED）` 一节。脚本自动写了 `output/arxiv/audit.log`。
- **待办**：① 这是「出口拒绝」原因的第 1 轮，**下一轮若仍 DEGRADED 则连续两轮，需升级上报**，并考虑固定出口 IP（`API` 在 `scan.py:60` 写死，无备用宿主）；② 延续项：`evaluation/metrics` 方向格连第九轮欠、`world model` 欠 `days:90`、`output/arxiv/` 遗留脚本待清。
