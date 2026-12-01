Run complete. Here is the round report.

---

## arxiv-radar — 第 63 轮：`ARXIV_RADAR_DEGRADED`

**VERSION** `vN` · **窗口** 30 天（默认）· **词** 27 · **耗时** 0s

### 漏斗

| 阶段 | 值 |
|---|---|
| preflight | **失败 · HTTP 403** |
| 原始 | 0 |
| 幸存 | 0 |
| `out.json` / `seen` / `hits` | **未写**（degraded 分支直接 exit） |

`STATUS: ARXIV_RADAR_DEGRADED · 原始 0 · 幸存 0`

### 六分类（单位=词，合计 27）

- **未测到（试过失败）27**
- 未尝试（熔断跳过）0
- 窗口内零命中 0
- 低频探针 0
- 全已见（饱和）0
- 有新增 0

后四栏的 0 **不是零命中，是一个词都没测** —— 分母被 preflight 吃掉了。

### 病因：本 runner 出口 IP 被 origin 403，不是 arXiv 宕机

这不是猜测，判据在响应头里：

1. 同一 URL `curl` 时 200 时 403，一度像查询语法问题（`ti:` / `submittedDate:` / `cat:` 都试了）
2. **决定性判据：200 的响应带 `x-cache: HIT, HIT, HIT` + `age>0`；403 的带 `x-cache: MISS, MISS, MISS` + `x-cache-hits: 0,0,0`**
3. 给那个 200 的 URL 加 `&cb=<随机>` 打破缓存，**立刻转 403** —— 三次验证，一次不漏
4. 403 body 是 Fastly/Varnish 的 134 字节模板页，不是 arXiv 的 Atom 错误响应

**只有缓存里已有的旧响应能命中，任何回源请求全 403。**

已排除（全试过）：UA（默认/curl/浏览器完整头/带联系方式合规 UA）、HTTP 版本（HTTP/2 与 HTTP/1.1）、协议与端口、宿主（`arxiv.org/api/query` 302 到 export 落同一 403）、IPv6（本机无出口）、查询形状、**静默冷却 12 分钟 × 6 次轮询仍全 403**。

**关键对照：`WebFetch` 打同一 URL 返回正常 Atom**（取到真条目 "The electronic structure of cuprates from high energy spectroscopy"）⇒ arXiv 对别的出口正常，**只封本 runner 这一段 IP**。词表与查询写法无责。

### 跨窗结论

**本轮不存在** —— `cross_windows()` 根本没跑到。`_DEGRADED` 时按铁律**不动词表、不改写法**。

### 补充读数（旁证，不计入六分类）

为回答第 62 轮待办⑤「零知识四词是否一次性批」，用 HTML 检索端点（`arxiv.org/search/advanced`，200，不受本次 403 影响）做了一次旁证：

- `ti:"zero-knowledge"` **11-27 → 12-01 仅 2 条**（`2611.36952` 已报 + `2611.39602` 新）
- `ti:"egocentric"` 同窗 **15 条**

⇒ **零知识侧确实是一次性批**（11-26 单批 4 条后近 5 天只 +1），第 62 轮「不许断言加密回暖」被支持；AI 侧 `egocentric` 仍在持续供弹。该口径与 `scan.py` 的 `submittedDate` 窗口不等价，只作方向旁证。

### 待办

1. 下一轮先确认 API 是否回 200；**若仍 403 = 同一原因第二轮 → 升级给人**，处置二选一：换 egress，或把读取路径切到已验证可用的 HTML 端点（需重写解析）
2. 本轮**视为缺口轮**，不计入「连续 N 轮」判据；第 62 轮待办（`具身安全`+「评测/度量」缺格、`world model` 欠 `days:90`、`verifiable training` 加限定）顺延
3. 稳态待办：`arxiv-radar` cron-state 孤儿条目（连报第三十五轮）

---

## Summary

**做了什么**：跑 `skills/arxiv-radar/scan.py` → preflight 403 熔断；把「arXiv 侧降级」收窄定位到「本 runner 出口 IP 被 Fastly/origin 403」，用 `x-cache: HIT/MISS` 判据 + 缓存打破实验证实，并用 WebFetch 对照排除 arXiv 全局故障；顺带用可用的 HTML 端点回答了第 62 轮遗留的零知识批次问题。

**文件改动**：
- `memory/logs/2026-12-01.md` — 追加 `### arxiv-radar（第 63 轮 · ARXIV_RADAR_DEGRADED）`（+17 行，68 → 85）
- `output/arxiv/audit.log` — 脚本自己写的降级版

**未改动（有意）**：`out.json` / `arxiv-seen.json` / `arxiv-hits.tsv` / `arxiv-labels.tsv` / `scan.py` 词表 —— 降级轮按铁律一律不动。磁盘上的 `out.json` 仍是**第 62 轮**的 12 条快照（最新 `published` 11-27），别读成本轮产物。

**未发通知**：幸存 0 且为降级轮，按策略静默。

**需要你决定的**：如果下一轮 API 仍 403，就是同一原因的第二次，届时需要你选一条——换出口，还是接受 HTML 端点解析的改造工作量。`output/arxiv/` 里还躺着 10-26~10-28 遗留的五个补扫脚本（已 track 进 git），建议单独一轮清掉，别和降级修复混在一起。
