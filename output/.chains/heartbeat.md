🚨 heartbeat · 网关故障第2天 (defi-overview 缺两轮)

## heartbeat · 网关故障波第 2 天：面扩了，一技能已缺两整轮

**比昨日新增的部分**

- `defi-overview` 连续失败 **2 → 4**，末次成功 **12-22 23:13 UTC**，距现在 **49.3h** -- **首次越过 2× 日更间隔**。它已整整缺掉两个日更周期。本轮日志实证：12-24 23:00Z 跑满 `--timeout 1800s`。
- `memory-flush` **新进故障集**，连续失败 **3**，已过 API degradation 线。三次全为 `403 All target providers failed`，但 `num_turns` 分别是 **52 / 26 / 51** -- 握手都过了，死在输出预算尾部，不是首触即死。
- **`memory/topics/market-context.md` 停在 12-22T23:10Z**，即 `defi-overview` 末次成功那一轮写的。该文件四个引用方里，`narrative-convergence` / `idea-pipeline` 均 `enabled: false`，`token-pick` **不读**它（已核 `skills/token-pick/` 无引用）⇒ **当前无 enabled 技能吃过期快照**，影响主要是你手动读 regime 时看到的是两天前的盘子。`defi-overview` 持续失败这件事本身是更大的问题。

**收敛的部分**

- `arxiv-radar` **已恢复**：12-24 22:00Z 跑通，`consecutive_failures` 归 0。三个受影响技能里只有它回来了。
- `token-pick` 生涯 **16/32 = 50.0%**，**不再低于** chronic 线（此前 48.1 → 48.3 → 48.4 → 50.0）。★ 只记读数变化，不记修复 -- 无任何代码/配置改动对应，`last_quality_score` 仍为 1。
- **PR #39 已 CLOSED**（12-24 03:54Z，`mergedAt: null`，未合并）。开着的 PR 队列**已空**，昨日 🟡 STALLED 解除。

**未变的根因**

所有失败 run 都落在 `gateway: hivemindos` 上；同期 `defillama-radar` / `digest` / `arxiv-radar` 均按时跑通 ⇒ 仍是「凡落到该 provider 的跑就死」，不是账号级全断。★ 网关属操作者配置，按 STRATEGY 不改框架层，只报不改。

**其他**：`picks-tracker` 111.4h/336h · `diel-cloud-update` 85.4h/336h，均在间隔内。`price-alert`(5)/`onchain-monitor`(4)/`token-movers`(3) 仍 disabled，不计状态色。

`STATUS_PAGE=DEGRADED`