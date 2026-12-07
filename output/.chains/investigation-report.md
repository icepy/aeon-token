No subject address was supplied for this dispatch — I confirmed it three ways: the workflow event payload (`inputs.var` absent), the injected `SKILL_VAR` environment variable (length 0), and `aeon.yml` (`investigation-report` is `workflow_dispatch` with `var: ""`). Per the skill's contract, an empty subject means **log `REPORT_NO_TARGET` and exit cleanly, with no notify**. No token address was invented and no onchain calls were made.

# Investigation Report — 无标的（REPORT_NO_TARGET）

**End-state: `REPORT_NO_TARGET`**

本次为 `workflow_dispatch` 手动触发，但未提供调查标的。`skills/investigation-report/SKILL.md` 规定：标的地址为空时记录 `REPORT_NO_TARGET` 并干净退出，不发通知。

## 触发链路核对

| 检查点 | 值 | 说明 |
|---|---|---|
| 工作流 payload `inputs.var` | 不存在 | `.github/workflows` 的 `aeon.yml` 只传入 `skill`/`model`/`harness`，无 `var` |
| 运行环境 `SKILL_VAR` | `""`（len=0） | 由 `aeon.yml` 的 `SKILL_VAR: ${{ inputs.var }}` 注入，确认为空 |
| 仓库配置 `aeon.yml` | `{ enabled: true, schedule: "workflow_dispatch", var: "" }` | 无 cron，无预设标的 |
| `memory/logs/` 历史 | 无 `### investigation-report` 记录 | 这是该技能**首次**运行，不属于"重复调查"场景 |
| `output/.chains/` | 无 `investigation-report.md` | 无上游链式技能传入标的 |

## 未执行的动作（有意为之）

- **未发起任何 Etherscan / Base RPC 调用**：六项检查（rug / contract / deployer / holders / honeypot / lp）全部以 `$TOKEN` 为锚，无标的时逐项调用只会产生假数据。
- **未 notify**：技能明文规定标的为空时不发送。
- **未自写 `memory/logs/`**：本技能为 `mode: read-only`，日志条目由工作流从本输出回填，自写会造成重复。

## 正确用法

在 GitHub Actions 的 **Run workflow** 对话框里填 `var`（或者在 `aeon.yml` 把 `investigation-report` 的 `var:` 写上默认值）：

```
<0x开头的40位合约地址> [--checks=rug,contract,deployer,holders,honeypot,lp] [--depth=quick|deep]
```

- 仅地址 → 六项全跑，deep，合成一份报告。
- `0xToken --checks=honeypot` → 只跑蜜罐模拟，输出蜜罐专属 end-state（`HONEYPOT_OK`/`HONEYPOT_FLAGGED`/`HONEYPOT_INCONCLUSIVE`）。
- `0xToken --checks=rug,lp --depth=quick` → 快速路径：rug 评分 + LP 锁仓定性。

`ETHERSCAN_API_KEY` 与 `BASE_RPC_URL` 本轮均已注入（可走带速率上限的 keyless 兜底），所以只要补上地址即可立刻出完整报告。

---

### investigation-report
- Subject: 无（`var` 为空）| checks: 未执行 | depth: n/a
- End-state: REPORT_NO_TARGET —— `workflow_dispatch` 未带标的地址，按技能契约干净退出
- Sources: none（未发起网络调用）

## Summary

- 读取并执行了 `skills/investigation-report/SKILL.md`；前置读取 `memory/MEMORY.md` 与近期日志。
- 三处交叉核对确认本次调度**未提供标的地址**（事件 payload / `SKILL_VAR` 环境变量 / `aeon.yml` 配置），与 `memory/logs/` 历史一致（首次运行）。
- 按技能规定输出 `REPORT_NO_TARGET`，未发通知、未写日志（read-only 由工作流回填）、未发起任何链上/explorer 调用。
- 文件改动：无。
- 后续动作：需要在 **Run workflow** 的 `var` 字段填入 Base 合约地址后重跑，即可得到完整六项调查报告。
