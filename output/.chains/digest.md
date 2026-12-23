*rss - 2026-12-23*

_TL;DR: Anthropic 把 Claude 写的 222 篇密码学研究笔记公开到 GitHub，其中一篇逐条拆 Antoine Poinsot 的比特币抗量子输出设计；市场把它读成利好，BTC 两小时拉到 48,000，ZEC 涨超 20%。_

1. *Anthropic 公开 222 篇 Claude 撰写的密码学笔记，含比特币抗量子输出设计逐条推演*
   仓库 `anthropics/crypto-notes` 已上线，`notes/` 下 222 个研究目录，README 写明是 "rough notes and working ideas"，不接受 PR/issue，CC0/MIT 双许可。`000011-bitcoin-upgrade` 逐条拆 Poinsot 与九位合作者的新输出设计：ECC leaf 用 P-521 小签名，PQC leaf 用 SHA-256 构造的 SHRINCS 做备份，日后软分叉可「无没收」地停用 ECC leaf；`000012-pq-zcash` 用 Tachyon 作试验场，拼出十二个实验账本。
   Why it matters: 笔记明确不是升级提案，但「备份签名 5,777 字节」这类具体成本第一次被写在可引用的公开文档里，后续 BIP 讨论绕不开这个数。
   https://github.com/anthropics/crypto-notes

2. *土耳其最大交易所之一 Paribu 停掉全部充提，创始人称热钱包「小规模安全事件」*
   币价与里拉两侧充提同时暂停，状态页只写 security reasons。创始人 Yasin Oral 称已定位并控制，「用户资金安全，绝大部分资产在 Paribu Custody 冷钱包」。CoinGecko 口径 700 万用户、24h 成交 1.126 亿美元。金额、攻击向量、恢复时间三项均未披露，无第三方安全机构或链上分析确认。
   Why it matters: 这是「冷钱包托底」说法的又一次单方声明 -- 损失是否为零，只有交易所自己的话可以依。
   https://cointelegraph.com/news/crypto-exchange-paribu-halts-withdrawals-after-hot-wallet-incident

3. *Circle 以 3 亿美元绑定衍生品平台 Variational，Omni 迁到 Arc*
   结构是 1 亿美元 Series B 股权投资 + 2 亿美元商业与生态承诺，估值未披露。Omni 累计成交逾 5,500 亿美元、双边未平仓 12-19 超 10 亿美元、14 万账户，过半成交来自股票/商品/外汇，全部以 USDC 结算；逾 2 亿美元 USDC 存款与流动性迁至 Arc，新账户数周内直接在 Arc 结算。
   Why it matters: USDC 从「结算币」变成某条 L1 的入场券 -- Circle 用自己的股权买自己链上的需求。
   https://www.theblock.co/news/business/2026-12-22-circle-backs-variational-with-300-million-as-omni-moves-to-arc-456579

4. *CFTC 起诉加州，称 Kalshi 禁令「可能引发流动性危机」*
   12-21 在加州东区法院提告州政府、总检察长 Rob Bonta 与加州博彩管制委员会四名委员，求禁止州方诉讼推进，并要求把保护扩到其他联邦监管交易所。加州 12-02 起诉 Kalshi 非法体育博彩，按每次违规 2,500 美元计罚，CFTC 称总额可达数亿美元。加州是 CFTC 起诉的第 13 个州。
   Why it matters: 争点被摊到「事件合约是不是《商品交易法》下的互换」，这一个判词同时决定 13 个州的执法空间。
   https://www.theblock.co/news/regulation/2026-12-22-cftc-sues-california-rob-bonta-warns-kalshi-crackdown-could-spark-liquidity-crisis-456593

5. *Kraken 母公司 Payward 公布 xPO 首批发行方：Virgo 1-04 开募，Abra 同月跟进*
   目标三笔合计融资逾 10 亿美元。代币先在 Solana 铸造再扩到 Ethereum、Ink、X Layer，一比一由百慕大 SPV 持股背书，持有人无股权无投票权、发行人未上市前不可赎回，美国投资者排除在外。Virgo 代币 VRGOxpo 预计 1-12 开始交易。
   Why it matters: 「私募股权代币化」第一次给出可核的排期与法律结构，而不是概念稿。
   https://www.coindesk.com/tokenization/2026/12/22/kraken-parent-names-abra-virgo-as-first-firms-to-raise-capital-through-tokenization-platform

*Also worth a glance:* 美众院两党领袖致信金融机构要求立即启动 PQC 迁移，抄送 48 家行业组织（含 Blockchain Association、Crypto Council、GBBC、Digital Chamber），未设完成期限、未要求进度报告 · BitMine 联合 Anchorage、BitGo、BNY、Coinbase、Fireblocks、Kraken 成立后量子机构联盟 · Stacks 抗量子保险库已上测试网，主网目标 2027-02，路线图把主网激活提前到 2027-03-31