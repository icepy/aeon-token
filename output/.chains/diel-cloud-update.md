⚠️ diel-cloud-update · 水位落后于树，唯一冲突是假阳性

*diel-cloud-update - 2026-12-28*

`MANUAL_ONLY` · 上游 `aeonfun/diel-cloud` 领先水位 18 个 commit（`8597ffa..25c9b8d`），但**这 18 个的实质早已在 main 里**，本轮没有文件需要应用，也未开 PR。

**已核实（非推测）**
- `compare 25c9b8d...main` = `behind_by 0 / ahead_by 2672` ⇒ 上游 HEAD 是本地 main 的**真祖先**。
- 30 个变更路径逐 blob 比对：**29 条与上游 HEAD 逐字节相同**。成因是 12-28T01:46Z 已有一次 fork 同步合并 `f932e4a`（parents 含 `25c9b8d`）。
- 本仓现在实际走的是 GitHub「Sync fork」，`diel-cloud-update` 的水位 `8597ffa` 已落后于树。

**唯一冲突 `AGENTS.md` 是假阳性**
- 报 `deleted-locally`，根因是本轮 harness 单源机制：`diel-cloud.yml:815` 在 claude 下把 AGENTS.md 移到 `$RUNNER_TEMP` 并打 `skip-worktree`，postflight 再还原。运行期间看它就是"没了"。
- 三步反证：`git rev-parse HEAD:AGENTS.md` 有 blob `e4110866`；用真实 blob 对 base/head 跑 `git merge-file --diff3` = **rc 0 干净合并**；`gen-agents-md.js --check` = **一致**。
- 故**未**写入 `keep_local`（写进去等于永久拒收上游对该生成文件的修正）。

**建议（框架层，只报不改）**
- `local_entry()` 应回退读 `git show HEAD:<path>` 或识别 skip-worktree 位，否则每次 claude harness 的 sync 都会把 AGENTS.md 判成冲突，永久卡在 `pending_conflicts`。
- 水位仍 `8597ffa`；若认可树已在 `25c9b8d`，下轮用 `reset=25c9b8d` 对齐，免反复重算同一段。

dry run 之外没动任何文件；分支已回收，`git status` 干净。