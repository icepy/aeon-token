ℹ️ RSS Digest 2026-12-17 · 更正版

*rss - 2026-12-17（更正版）*

_更正:上条中 Coinbase iShares 代币与 ZKsync ZIP-21 两条与 12-16 13:01Z 那轮重复(窗口误设 26h 越过上轮切点),以下只含其后新稿。_

_TL;DR: SEC 把「无人能改收益的链上借贷池」划出证券法,同一天 Initia 的 MoveVM 第三次被打穿、损失 $350 万 -- 监管在给无须信任的合约开口子,而「已审计、创世以来未改动」的代码今年已丢 $680 万。_

1. *SEC 公司财务部:符合条件的链上借贷池不构成证券发行*
   12-16 员工声明《Statement on Onchain Lending Pools》:无需许可、以智能合约借贷非证券类加密资产的池子,不涉及证券要约,无需注册。覆盖两类:部署后无人可改的合约,以及有权限控制但无人能实质影响出借人收益的。改利率参数、增删可借/抵押资产、改 LTV、改留存利息比例、转资产去别的池子,均属「实质影响」,有则不覆盖。声明明言委员会未予批准、无法律效力。
   Why it matters: 这是给 vault 类产品划的第一条边界,600+ 借贷协议 / 近 $370 亿 TVL 的合规成本取决于池子代码可不可改。
   https://www.sec.gov/newsroom/speeches-statements/corpfin-statement-onchain-lending-pools-121626

2. *Initia 第三次被攻破,MoveVM 漏洞让攻击者冒充任意地址*
   12-16 约 $350 万 USDC(后换 DAI),攻击者冒充治理地址解除一条 USDC 出账路由限额,链在 12:56:45 UTC 停块、多个 rollup 暂停。团队称涉事代码「已审计、创世以来未改动」。前两次:10-23 造币约 $270 万、11-10 伪造跨链交易掏空托管约 $61.5 万,合计约 $680 万。Upbit、Bithumb 已冻结 INIT 提现。
   Why it matters: 三次都在自家 VM 而非第三方合约,「审计过」在这条链上不构成保证。
   https://www.theblock.co/news/ecosystems/2026-12-16-initia-hit-with-3-5-million-exploit-third-attack-less-two-months-455821

3. *稳定币总量跌至 $2,780 亿,2025 年 9 月以来最低*
   12-06 读数 $2,780 亿,较 5 月高点低约 10%。下滑是多月的、非事件驱动:早于量子恐慌,10 月 Binance 事件后加速。10-01 起稳定币供应与全市场市值相关性升到 0.96(全年 0.47),指向资金流出而非板块轮动。滚动 7 日变化 12-10 转正,到 12-11 一周增约 $10 亿。
   Why it matters: 稳定币是场内存量现金,与市值 0.96 同向塌缩说明这是抽血不是换仓。
   https://www.theblock.co/newsletters/data-and-insights/2026-12-16-stablecoin-supply-lowest-level-since-2025-455785

4. *Robinhood 申请 OCC 全国信托银行牌照,专做加密托管*
   本月递交,实体名 Robinhood National Trust Bank,拟提供受托加密资产托管及客户指令型交易;现有银行产品继续走合作银行。OCC 自 2025 年收 56 份 de novo 申请、批 28、拒 2;Kraken 母公司 Payward 12-05 刚获有条件批准,OKX 与 MoonPay 近周亦在申请。
   Why it matters: 托管从州牌照迁往联邦信托牌照,拿到即跨州统一标准,而非逐州申请。
   https://www.theblock.co/news/regulation/2026-12-16-robinhood-seeks-occ-national-trust-bank-charter-provide-crypto-custody-455856

5. *CFTC 圆桌:24/7 交易只对部分商品成立,CME 原油合约 7 月已被停牌*
   12-15 圆桌共识:全球需求、现金结算、有对应现货的可支持全天候;牲畜与农产品排除;原油与天然气分歧未解。API 的 Niemeyer-Tieskoette 警告只延期时段不延商业交易,会造出投机性周末市场并反噬实货定价。CME 的 24/7 原油合约(10 桶、非 1,000 桶)7 月被 CFTC 停牌、10 月撤回申请;11 月另递清算修订,为接受代币化抵押品铺路。Hyperliquid 布伦特+WTI 永续截至 12-15 的 30 日成交 $41.5 亿,周末日均约为工作日四分之一。
   Why it matters: 传统交易所被自己的监管卡住期间,离岸永续已在承接周末定价,代币化抵押品是 CME 想拿回的下一环。
   https://cointelegraph.com/news/commodity-markets-split-24-trading-crypto-platforms-gain-ground

*Also worth a glance:* CryptoQuant:公钥已暴露的 BTC 供应 12-03 峰值 727 万枚降至 12-13 的 635 万枚,减 91.9 万,主因 Binance(34.05 万+16.59 万)与 Upbit(20 万)转入未花过的冷钱包;Moreno 强调这是「上限而非当前敞口」 [The Block](https://www.theblock.co/news/macro/2026-12-16-bitcoin-supply-exposed-to-quantum-risk-drops-cryptoquant-455839) · 荷兰参议院 12-15 通过税改:直接持有的加密 2029 年起按未实现收益征税(ETF 仍按实现),35.5%/38.5% 两档 [Cointelegraph](https://cointelegraph.com/news/dutch-senate-passes-tax-reform-keeps-crypto-subject-unrealized-gains-tax) · 乌克兰首拍没收加密资产:830 万 USDT 经 WhiteBIT 换 720 万欧元入 ARMA 账户 [CoinDesk](https://www.coindesk.com/business/2026/12/16/ukraine-raises-usd7-7-million-for-war-effort-with-first-ever-sale-of-seized-crypto)