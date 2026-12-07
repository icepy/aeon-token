# Strategy

## North-star

把「同一个方向词在 论文 → 代码 → 代币 三条通道上依次点亮」变成每天可读的**次序**信号;
并且每天早上有一份 60 秒能读完的供给侧简报。

三条通道测同一条方向的不同成熟度:论文约 4 个月,代码约 1–2 个月,代币通道未建。
**单条通道命中不算信号,按序命中才是。**

## Priorities

1. 次序 > 单点。同一批词、三条通道,先点亮哪条才是信息。
2. 只出数据,判断留在仓库外(Venice)。
3. 简报固定早间槽;触发式推送优先于简报,但两者都不加频。
4. 每条结论必须能追到来源(论文 id / 仓库 / 协议 id / 链接)。

## Audience

只有我自己。

## Hard constraints

- 网络调用一律走 `./secretcurl`,密钥不上命令行。
- 触发式推送优先;简报走固定早间槽(08:10 北京时间前后),**不额外加频 —— 天天响 = 没响**。
- 每份报告必须带原始来源(合约地址 / 数据源 / 论文 id / 仓库)。
- 不修改框架层(`scripts/` `bin/` `.github/` `apps/`);新东西只加在 `skills/` 下。
- 仓库公开;不提交仓位数据和钱包地址。

## 当前构成

**发现层(三通道,平行探针)**
- `arxiv-radar` 07:30 BJT · 论文侧
- `defillama-radar` 08:00 BJT · 部署并拿到 TVL 侧
- `github-radar` 22:30 BJT · 代码侧(当前关闭,加密侧连续多轮零真代码仓)

**简报层**
- `defi-overview` 07:00 BJT · 宏观 regime / TVL / F&G / movers
- `digest` 08:10 BJT · 供给侧新闻,只读 `memory/feeds.yml`
- `narrative-brief` 18:00 BJT · 叙事,周一/四由 Grok 更新

**兜底**
- `heartbeat` 08:30 BJT

## 已停(2026-12-07)

`price-alert` · `onchain-monitor` · `unlock-monitor` · `token-movers`。
价位监控与链上 watch 全部停用并清理。

## 配置在哪

- 方向标签表:`memory/directions.md`(只许从表里挑,不自造)
- 已定决策:`memory/decisions.md`(防回滚,给 agent 读)
- 简报源:`memory/feeds.yml`
- DeFi 关注清单:`memory/defillama-names.txt`
- 教训索引:`memory/MEMORY.md` → 全文在 `memory/topics/lessons.md`

## Optimize for / avoid

- **Optimize for:** 次序、提前量、可追源、可执行的提醒。
- **Avoid:** 长文、复述新闻、没有数字的结论、把单通道命中当信号。

## 输出语言

**一律简体中文。** 所有 notify、报告、日志正文都用中文写。
代币名、合约地址、协议名、代码、命令保留原文,不翻译。

## 叙事风向

每周一/四由 Grok 更新,见 memory/topics/narratives.md。做判断时参考,别复述。
该文件超过 4 节说明 Grok 漏删,顺手清理最旧的一节。
