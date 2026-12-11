ℹ️ RSS Digest 2026-12-11

*rss - 2026-12-11*

_TL;DR: 量子迁移从「表态」进入「排期」--Coinbase 定 1 月 19 日、Bybit 定 2027 Q3、以太坊砍非关键 EIP 换 PQAI 共识，同时 Ledger 旧固件 Taproot 漏洞据报已有真实盗币。_

1. *Ledger 旧固件 Taproot 漏洞据报已致真实盗币,官方未确认*
   安全研究员 Robert Clarke(Satflow 联合创始人)称,低于 OS 2.6.0 的设备在特定条件下会暴露 Taproot(`bc1p`)地址私钥,受影响者「过去几天」地址被清空,同助记词其他地址未动。已上报 Ledger 安全团队,官方尚未公开确认。
   Why it matters: 若属实,是「非量子」的即时盗币风险--持旧固件 + Taproot 的用户今天就可能中招;先升固件再把 Taproot 余额转到设备新生成的地址/新助记词。
   https://cointelegraph.com/news/outdated-ledger-users-warned-of-possible-bitcoin-taproot-security-flaw

2. *Coinbase 承诺 1 月 19 日前让全部托管比特币「抗量子」*
   做法是把客户资金从公钥已暴露的钱包迁到一次性地址(公钥藏在哈希后直到花费),并对热钱包轮换密钥;12-04 已启动,12-14 覆盖 BCH/LTC/DOGE/DASH/ZEC,1 月 6 日扩至非质押 ETH 等,2 月 28 日覆盖 85% 资产。这是迁移缓解,不改比特币自身密码学。
   Why it matters: 大交易所把「抗量子」变成带日期的运维动作,BTC 冷储的地址结构正在被动重排;用户无需操作,但链上会看到大额内部转账。
   https://decrypt.co/384980/coinbase-stored-bitcoin-quantum-resistant-january

3. *以太坊为赶后量子共识,同意从 H* 分叉砍掉非关键 EIP*
   Vitalik 称核心开发者已在 ACD 上同意移除 H* 中的非关键 EIP,为快速升级到 PQAI 抗量子共识铺路,并花大量时间讨论该升级首个重大规范提案。同期 Ethlabs 的 Julian Ma 目标:2027 年底前让用户经常用钱包用上抗量子账户。
   Why it matters: 升级排序第一次让位给安全--被推迟的普通 EIP 因此顺延,以太坊路线图的可预测性下降;「2027 年底」是继 Solana 2027-03-31 后的第二个硬时间点。
   https://www.theblock.co/news/ecosystems/2026-12-10-ethereum-shelves-non-critical-upgrades-race-quantum-safe-consensus-buterin-says-454252

4. *Dolomite 的 USD1 池可提现流动性不足 1 美分,7,530 万美元存款被锁*
   World Liberty 相关借款在 WLFI 11 月底暴跌后引发挤兑:其 USD1 欠款 11-29 峰值 3,120 万,已还约 88%,周四仍欠 377 万;但每次还款「几秒内」被贷方抽走,流动性未恢复。另一笔 AI Financial 的 2,560 万贷款抵押率 1.6x,低于 1.67x 门槛。Dolomite 称无坏账。
   Why it matters: 是「治理币暴跌 → 借贷池挤兑」的活样本;OCC 将审查 USD1 11 月底短暂脱锚,关联方(World Liberty CTO 与 Dolomite 共同创始人)让风险更集中。
   https://cointelegraph.com/news/dolomite-no-bad-debt-usd1-withdrawal-crunch

*Also worth a glance:* Q4 比特币多头强平 99.7 亿美元,为 2020 年来第二高(仅次于 2025 Q4 的 126.6 亿) · 纳斯达克代币化股票场所 Latitude ATS 定 2027 Q2,BNY 与 Kraken 母公司 Payward 作初始结算对手,Canton 网络上完成 PoC · 美国 11 月 CPI 同比 3.7%、核心 2.9%,均符合预期,但核心仍远高于 2% 目标 · SEC 拟议修投资顾问记录规则,允许用区块链数据满足部分记录要求(新闻稿未点名区块链,条款待全文)