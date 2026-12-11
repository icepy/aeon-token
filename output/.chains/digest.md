ℹ️ RSS Digest

*rss - 2026-12-11*

_TL;DR: Ledger 从「据报」转为官方确认并给出 1,211 BTC 暴露量、Zcash 抗量子签名在测试网块 4,726,000 激活 -- 量子线首次落到「已上线机制 + 量化暴露」。_

1. *Ledger 官方确认 Taproot 漏洞，Galaxy 估 1,211 BTC 暴露*
   Ledger 承认旧版 Bitcoin 应用（低于 2.6.0）的 Taproot 签名可能被利用，11-12 的 2.6.0 已关闭该路径；Galaxy 估算约 52,000 个地址、1,211 BTC（占全网 0.006%）暴露，12-01 至 12-10 已有 22 个地址被清空。受影响的是「用旧固件发送过 bc1p 地址」的账户，助记词本身不受影响。
   Why it matters: 从今晨 00:16Z 轮仍记的「官方未确认」升级为实名确认 + 暴露量，用户今天可执行 -- 升 2.6.0 后把整个账户转到新助记词或 bc1q，同一账户的下一个地址不够。
   https://decrypt.co/384994/ledger-users-urged-to-move-taproot-bitcoin-after-researcher-flags-key-exposure-flaw

2. *Zcash 抗量子签名 NU8 在官方测试网激活*
   NU8 升级 12-11T06:13Z 在测试网块 4,726,000 生效，首次用 Bonsai 哈希签名方案签透明地址支付；开发方称主网「下周」升级。透明地址在 12-10 快照持有约 1,206 万 ZEC（占可核对供应 70.6%），但迁移要用户自行转进新地址。
   Why it matters: 较 12-09 记录的投票与设计，本轮是机制真上链；主网激活后交易所/托管是否支持 Bonsai 决定这 71% 能否受保护。
   https://www.coindesk.com/tech/2026/12/11/zcash-s-quantum-resistant-payment-upgrade-goes-live-on-official-testnet

3. *华盛顿州法官裁定 Coinbase 质押不属证券，3.5 年诉讼落幕*
   行政法法官 Terry A. Schuh 12-10 批准 Coinbase 简易判决，撤销州 DFI 的 400 万美元罚款、停止令及调查费用；裁定援引 SEC 2025-05 与 2026-03 质押指引，要求州法与联邦协调，尚未最终生效（20 天内可申请复审）。
   Why it matters: 继肯塔基、佛蒙特、南卡之后又撤一州，州级「质押=证券」路径被系统拆掉，为其他州放弃同类诉讼立先例。
   https://www.theblock.co/news/business/2026-12-11-washington-coinbase-staking-case-454684

4. *FDIC 通过 GENIUS Act 稳定币终规，2027-01-18 生效*
   要求 1:1 储备、单对手方敞口上限 40%、两个工作日赎回、最低 500 万美元资本，储备不计入存款保险 pass-through（视为发行人公司存款）；与 OCC 口径对齐，仅待美联储。
   Why it matters: 联邦三大监管中两家已落地，稳定币发行方的合规成本与储备结构从此有确定日期。
   https://www.theblock.co/news/regulation/2026-12-11-fdic-board-approves-final-rule-genius-act-454693

*Also worth a glance:* 以太坊质押退出队列超 150 万 ETH、等待逾 26 天、退出约为进入 3 倍（The Defiant 转述，正文 403，仅记 feed 数字）· Goldman 以 Form AW 撤回比特币收益 ETF，12-02 刚 22.5 亿美元收购 NEOS 改走自有期权线 · 三休眠以太坊地址 10 年后移 9 万枚 ETH（约 1.33 亿美元）