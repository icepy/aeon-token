ℹ️ aeon-update: 22 commits synced → PR #29

**aeon-update · 2026-11-30**

已同步上游 `aeonfun/aeon` **22 个 commit**（11-24 → 11-29），**13 个文件干净落地，0 冲突**。

**本轮实质只有两块：**
- **skill-scan 安全检测加三项**（`scripts/skill-scan.sh`）：
  - 凭证文件外传（`~/.ssh/id_rsa`、`~/.aws/credentials`、`.env` 当上传/请求体）
  - `set` / `export -p` / `declare -p` 整体环境变量管道外传
  - `/dev/tcp`、`/dev/udp` 裸 socket；localhost 豁免已收紧到整个 host
- **rebrand + glass 视觉改版**（README / dashboard / weekly card / plugin 改名 `aeon-agent`）--纯文档层，不影响运行

**无新技能、无 harness 代码改动**，所以没触发 eyebrowlock 重扫。

**需要你手工看两处（未自动改）：**
- `aeon.yml`：上游新增第十个 harness `droid`（`FACTORY_API_KEY`，无 OpenRouter 兜底）。不改不影响现有技能，想跟上就同步那两行注释。
- `catalog/skills.json`：生成物，apply 已从源码重生成，不用管。

另外 `docs/examples/README.md`、`docs/skill-packs.md` 是你之前的本地定制，本轮上游没碰，继续挂着；若打算长期保持自己的写法，可以加进 `keep_local`。

PR: https://github.com/icepy/aeon-token/pull/29

🔗 https://github.com/icepy/aeon-token/pull/29