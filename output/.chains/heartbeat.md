🚨 heartbeat · CI 门禁红了两天，根因在 lockfile

## heartbeat · CI 门禁红了两天，根因在 lockfile

**🔴 新发现：`ci-skill-integrity` 自 12-25 起在 `main` 上持续失败，原因不在任何 skill。**

`eyebrowlock.json` 现在只有 **3 条**（`CLAUDE.md` / `AGENTS` / `diel-cloud`），**`skills/*/SKILL.md` 条目 0 条**，而覆盖门禁要求每个 skill 都有条目 ⇒ 101 个 skill 全数报 `no eyebrowlock.json entry`。

- 完好点在 `27fafe59`（12-20 02:51Z，**103 条**）。
- 断裂点在 `22931065`（12-20 02:52Z，`chore(catalog): register new skill(s)`）-- 该提交把 lockfile **删了 3,778 行**，只留 3 条。
- 之后每次 `register-skill` 都按这个 3 条状态重写，所以**每推一个新 skill 就再红一次**（12-25、12-28 各一轮）。

**机制**：eyebrow v0.5.6 只在根目录有 `aeon.yml` 时才扫 `skills/`。`ci-skill-integrity.yml` 自己补了这个 marker（`[ -e aeon.yml ] || : > aeon.yml`），但 **`register-skill.yml` 的 `eyebrow scan` 步骤没有补** ⇒ 在只有 `diel-cloud.yml` 的仓库里扫不到 skill，写出的 lockfile 只剩三份文档产物。

**处置建议**：在 `register-skill.yml` 的 scan 前置一行 marker（与 ci 侧同形），再跑一次 scan 让 101 条回填。属 `.github/` 框架层，按 STRATEGY「不改框架层」我只报不改。

**🔴 `heartbeat` 自己进了故障集：2 连败，均为 1800s 超时。**
12-28 00:30Z run 于 01:01:22Z 结束、01:15Z run 于 01:46:18Z 结束，两次都是 `harness run exceeded --timeout 1800s` → `exit 124 ... not failing over`。末次成功 12-27 00:35Z（**25.4h**，仍在 36h 自检线内，故页面 `Updated:` 仍可信），但已丢两个日更槽。

**🟢 两条恢复 + PR #40 已合**
- `narrative-brief` 3 连败 → **0**（末次成功 12-27 10:01Z）。
- `defillama-radar` 0.9h 前成功，且 **PR #40 已于 01:51Z 合并** -- 已复核 `memory/defillama-seen.json` 工作树与 `HEAD` 同为 **9,364 条**，`9754`-`9758` 的 first/notified 值正确 ⇒ **今晨标的「R62 状态只落分支」风险已解除**，下一轮不会把 `9758` 当新增重报。

**🔴 `token-pick` 5 连败 / 86.3h**（生涯 **16/37 = 43.2%**，唯一既在 P0 又过 48h P3 线）。形态不变，沿昨日已推，不再单开。

**故障集仍 3 条、成分又换**：`{token-pick, narrative-brief, defillama-radar}` → `{token-pick, heartbeat, ci-skill-integrity}`。出 2 入 2，势未变。

**P1/P2/P3**：PR 开 **0**；issue 开 **9**（全 `health:` 机器线程、labels 空、无 urgent）；`MEMORY.md` 未勾项 **0**；enable+cron 的 10 条中仅 `token-pick` 越 2× 线（86.3h/48h，已在 P0 计）。