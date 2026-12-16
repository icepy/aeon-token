---
name: narrative-brief
description: 检查 Grok 自动化 crypto-narrative-brief-7day 写入的 narratives.md，有新内容才推送，推送前按每节 sha256 和重复标签去重。
metadata:
  title: Narrative Brief
  category: crypto
  var: ""
  tags:
    - crypto
    - research
  capabilities:
    - external_api
    - sends_notifications
---

> **${var}** — 可选。`dry-run` 不发 notify、不写 seen、不覆盖 `report.md`。**原样传给脚本，不要自己解析。**

转发层。判断在 Grok 自动化 `crypto-narrative-brief-7day` 里已经做完，写进 `memory/topics/narratives.md`。本 skill 只回答一件事：这份正文是不是新的，是就原样推过来。

**已启用，每天一次。** `diel-cloud.yml` 里 `enabled: true, schedule: "0 10 * * *"`（UTC）= 北京时间 18:00。**不写 `var`**（走 metadata 的空串）。

**为什么是 18:00。** 正文由 Grok 自动化 `crypto-narrative-brief-7day` 写，写入时刻不受本仓控制。2026-10-29 实测：本 skill 在 23:46Z（07:46 北京）跑时文件还是旧节，Grok 在 00:50Z（08:50 北京）才写入 —— 跑在写之前，那一天静默丢掉。放到 18:00，当天写入早已落盘，且留出整天余量，不必卡着 Grok 的时刻猜。代价是简报晚上才到，早上 9 点看的是前一天那份。

**同一个 skill 不能写两条 `schedule`。** 调度器按名去重、后写覆盖前写，写两条只剩后一条，且不报错。以后真要一天两次，第二个点得走 `chains` 单步链。

选每天而不是每周：Grok 每周写一次，本 skill 每天探一次，写入当天就能推出去。UNCHANGED 轮几乎零成本（一次 curl、一次哈希，不发通知、不写 seen、只落一行日志）。改成每周排班会让写入和推送之间最多多出 6 天空档，且撞上 Grok 当轮失败就是整周静默。

**不改 `narratives.md`。** 那个文件归 Grok。覆盖写还是改成 append，都不在这里动。

## 铁律

- **预算：全程 1 次工具调用。** 就是下面那条 python。digest 在 stdout，正文也在 stdout。不要再 Read 文件、不要 `cat`、不要自己抓 URL。
- **不许现写 `python3 -c`。** 去重、哈希、空文件、已推过，全在 `check.py`。
- **不要重写脚本。** 只有去重规则错了才 Edit `check.py`。改完先跑一次 `--self-test`（零网络、30+ 断言，覆盖去重幂等、dry-run 隔离、notify 缺失→pending→commit-sent）；它自带 `--root` / `--file` 可以在临时目录里跑全流程。
- **不要改写通知。** 脚本拼好的正文就是推送正文。不要缩写、不要加观点、不要重排。
- **空的、只有日期的、整份已经推过的：脚本不发，你也不要补发。** 正常就是安静。
- **同一【】节里重复的「标签」只留先出现的一条。** 另一【】节里的同名标签留下。`变化` / `反身性` / `对我持仓的意义` 不是标签，不许删。
- **同一日期节内，去掉编号后正文完全相同的条目只留一条**（跨【】节也算）；**不同日期节之间不并**。
- **`标签：` 是全角冒号，承重。** Grok 若改成半角 `标签:`，`ITEM_RE` 不匹配 → 去重与重编号**静默失效**（条目不报错、直接透传）。
- **已推过按节 sha256 记**，在 `memory/narrative-brief-seen.json`。近 3 天日志里 `推送: yes` 的 sha 也算推过。`dry-run` 不算。
- **跨轮次按条目「标签」去重，14 天 TTL。** Grok 会回头重写旧日期节，只靠 sha 会把整节当新内容重推。标签命中即丢弃该条目，整节条目全被丢就不发。`--bootstrap-labels` 只把当前文件的标签记为已见，不推送。
- **标签 TTL 14 天是硬边界。** 超过 14 天的标签会被 `load_labels` 丢弃；Grok 停摆超过两周后恢复时，仍在窗口内的旧内容会整份重推一次。这是取舍，不是故障。
- **改 `split_briefs` / `canonical` 的规范化方式会让所有 sha 位移。** 改完必须把新 sha 补进 `memory/narrative-brief-seen.json`（`date` 照抄、`notified_at` 填改的时间），否则下一轮会把已推过的整份重推一遍。先 `--file memory/topics/narratives.md` 跑一遍确认 `新: 0` 再提交。
- **文件里按日期切开。** 只推没见过的那几节。Grok 改成 append 之后，旧节不会再推一次。
- **日期节超过 4：只在 stdout 打一行，不落日志，也不删。** 删最旧一节是 Grok 的事。
- **产物文件名固定**（`report.md` / `report.dry.md` / `pending.json`）。
- **日志脚本已经写入。** 不要再追加一节 `### narrative-brief`。

## Config

读：
- GitHub 上的 `memory/topics/narratives.md`（raw URL，以它为准）
- 抓失败时才读仓库里的同路径文件
- `memory/narrative-brief-seen.json`
- 近 3 天 `memory/logs/` 里 `推送: yes` 的 sha

写（脚本自己写，模型不用管）：
- `output/narrative-brief/report.md` —— 非 dry-run 且有新内容才写。**dry-run 不覆盖它**
- `output/narrative-brief/report.dry.md` —— dry-run
- `output/narrative-brief/pending.json` —— notify 没发出去时留下，`--commit-sent` 才入库
- `memory/narrative-brief-seen.json` —— 发出去之后才写。dry-run 不写
- `memory/logs/${today}.md` 的 `### narrative-brief`

## Steps

### 1. 跑（一次 bash，就这一条）

```bash
python3 skills/narrative-brief/check.py "${var}"
```

脚本自己抓文件、去重、决定发或不发。stdout 就是这一轮的全部结果。

### 2. notify 没发出去时才补这两条

只有 stdout 出现 `notify: **未发**` 或 `notify: 失败` 才做。顺序不能反：

```bash
./notify -f output/narrative-brief/report.md
python3 skills/narrative-brief/check.py --commit-sent
```

没有这两行就停。补发成功之前不要自己把哈希写进 seen。

### 3. 输出

最终输出照抄 stdout。不要另写一篇分析。

跑完在日志之外再给两行：

- **下一步** — 没有。不要改 `check.py`。
- **你要处理的** — 只有 `结果: FETCH_FAIL` 才需要人看。其他写「这轮不用你处理」。

## Network note

脚本用 `curl` 打公开 raw 地址：

`https://raw.githubusercontent.com/icepy/aeon-token/main/memory/topics/narratives.md`

页面地址（写进通知，供核对）：

`https://github.com/icepy/aeon-token/blob/main/memory/topics/narratives.md`

先看 stdout 的 `narratives http=`。`reason=ok` 就用这份。非 2xx、超时、空正文、HTML，脚本会改读仓库里的同路径文件并打 `fallback=local`。两边都没有才是 `FETCH_FAIL`。模型不要自己再 WebFetch 一遍。

不需要密钥。不要用 `./secretcurl`。

## 结果

| stdout | 含义 | notify |
|---|---|---|
| `结果: NEW` | 有没推过的节 | 已发 |
| `结果: UNCHANGED` | 哈希都见过，或标签全在 TTL 内 | 不发 |
| `结果: EMPTY` | 没有正文 | 不发 |
| `结果: DRY` | dry-run | 不发 |
| `结果: FETCH_FAIL` | 远程和本地都没有 | 不发 |
| `commit-sent: N` | 补记 pending 入库（日志写 `结果: COMMIT_SENT`） | 不重发 |

跨轮次标签去重生效时，日志里 `跨轮次去重: N` 会大于 0，这是正常的，不是故障。

**未实现（已定，别去找）**：stdout 应有一行「距上次推送: N 天」，超过 5 天打 ⚠️。`seen` 里已经存着 `notified_at`，但 `check.py` 目前只写不读。补上之前，Grok 静默停摆会和「今天没新内容」长得一模一样。
