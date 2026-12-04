ℹ️ aeon-update: 30 commits → PR #30

**aeon-update - 2026-12-04**

同步 30 个上游 commit → [PR #30](https://github.com/icepy/aeon-token/pull/30)

上游 `aeonfun/aeon` 领先 **30** 个 commit（`f94f39e..fd41f44`，11-24 → 12-03）。6 个文件 CLEAN-MERGE，**0 个冲突需人工**。

**这轮的实质是"上移水位线"，不是搬内容：** 上游改动 239 个路径，本仓已有 **231 个与上游 HEAD 逐字节相同**--6 个 merge 文件在盘上零改动，PR 里只有 state 文件（4 增 33 删）和基线 `f94f39e → fd41f44`。

原因：上一轮 PR #29 在 **12-02 07:23 被关闭、未 merge**，基线没动，所以这 30 段要重走一遍。

**值得看的三类内容**（都已在 main 上）：
- **第十个 harness `droid`**（Factory Droid CLI）--`run-harness` + 两个 workflow 注入 `FACTORY_API_KEY`
- **OpenRouter 归因**：请求带 `x-session-id: aeon:<skill>:<run id>`
- **`skill-scan` 三项新高危模式**：凭证文件上传 / `set|export -p` 外传 / `/dev/tcp` 裸 socket

**需要你动手的：** `aeon.yml` 上游只改了注释（加 `droid`、"All ten run through"），想一致就手合，无功能影响。`docs/examples/README.md`、`docs/skill-packs.md` 两条老冲突仍未解--反复出现的话加进 state 文件的 `keep_local` 就永久消掉。

🔗 https://github.com/icepy/aeon-token/pull/30