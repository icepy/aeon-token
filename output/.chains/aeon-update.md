ℹ️ aeon-update · 38 commits → PR #32

## aeon-update · 2026-12-07

**已同步 38 个上游 commit → PR #32**

上游 `aeonfun/aeon` 区间 `f94f39e..5ff405b`（11-24 → 12-06）。6 个文件自动三方合并、0 冲突，基线推进到 `5ff405b`。

值得注意：这 38 个 commit 的实质内容本地树里早就有了（逐个比对 blob sha 与上游 HEAD 全等），本轮真正变动的只有水位文件。所以这是个**补水位**的 PR，不是内容同步。

- **新增第十个 harness：`droid`（Factory Droid CLI，`FACTORY_API_KEY`）**
- **`skill-scan` 连补 7 处**：凭证上传 / env 倾倒 / `/dev/tcp`、base64 管道执行、nc·socat·解释器反弹 shell、持久化后门（authorized_keys、cron、shell rc、systemd），并加 SARIF + Security-tab advisory 工作流
- **`validate-pack` 新增「代码超出声明能力」告警**
- 本地定制全部保留：`messages.yml` 的 `BASE_RPC_URL`/`RH_RPC_URL` 与 1200s 超时、`.gitignore` 的 dry-run 快照条目

**待人工**：`aeon.yml`（上游把 harness 注释补到 ten，纯注释）与 `catalog/skills.json`（本地陈旧，按设计不复制，需要时跑 `bin/generate-skills-json`）。

`pending_conflicts` 6 → 2：`docs/examples/README.md`、`docs/skill-packs.md` 仍属本地定制，建议加进 `keep_local` 免得每轮重现。

PR: https://github.com/icepy/aeon-token/pull/32

🔗 https://github.com/icepy/aeon-token/pull/32