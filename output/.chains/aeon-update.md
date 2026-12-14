⚠️ aeon-update 2026-12-14

**aeon-update - 2026-12-14**

判定：**MANUAL_ONLY，零 clean 条目，未开 PR。**

上游 `aeonfun/aeon` 在 `5ff405b..837751b` 区间有 12 个 commit，动了 36 个路径。我独立比对了本地树与上游 HEAD 的 tree：**36/36 逐字节相同**（`SAME-AS-HEAD`），所以 plan 全部判 SKIP，apply 返回 `AEON_UPDATE_MANUAL_ONLY`。

原因不是冲突，是**假 delta**：fork main 在 `2026-12-14T06:00:54Z` 用 `7e6de07 Merge branch 'aeonfun:main' into main` 把上游 main 直接合进了树，**内容先进树、水位没动**，于是区间内的东西全都"已经有了"。

区间内容（已全部在树上）：
- `skill-scan` 三处新规则：`ld.so.preload`/`LD_PRELOAD` 动态链接器预载后门、sudoers/PAM 提权后门，各带 fixture 与 CI lane
- `sc-audit` 支持 Robinhood Chain（4663）on-chain 模式
- 新增校验器 `scripts/verify-secret-egress.py`（出箱密钥外泄检查）、`verify-pack-claims` 增加 reviewed baseline
- 安装器保留 `security` slug，防社区包占用 `skills/security`
- dashboard 路径解析加固（CodeQL critical/high）、`protobufjs` 7.6.6
- 文档与 pack 注册表：WebRouter Pack、Enclaus Pack

所以这轮没有可同步的东西，关闭分支后工作区干净（只剩未跟踪的 `notify`/`notify-jsonrender`/`secretcurl`）。

**待办（一条，operator 决策）**：水位仍停在 `5ff405b`，下次周跑会再生成同一段假 delta。推进方式二选一 -- 以 `reset=837751bbd6c5f7776b38d7aa218841d38546f367` 重跑本技能，或手工把 `memory/topics/aeon-update-state.json` 的 `baseline_sha` 改成该值。

`pending_conflicts` 仍是 2 条（`docs/examples/README.md`、`docs/skill-packs.md`，operator-customized），本轮未变。若这两份文档是有意改写的，建议加进 state 文件的 `keep_local`，否则每周都会再报一次。