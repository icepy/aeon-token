ℹ️ RSS Digest 2026-12-16

*rss - 2026-12-16*

_TL;DR: 代币化在 24 小时内走了两步--SEC 给 WisdomTree 开「同一只基金多一种份额」，Coinbase 转头把 11 只 BlackRock iShares ETF 搬上 Base；同时 USDT 首次持久超过 ETH 成为第二大加密资产。_

1. *dYdX 投票关闭 27 个代币市场，投票 12-18 16:52 UTC 截止*
   涉 APT、ARB、ATOM、BCH、BONK、CRV、DOT、DYDX、ETC、FIL、HBAR、ICP、IMX、INJ、JUP、LDO、PEPE、POL、PUMP、PYTH、RENDER、SEI、SUI、TAO、TIA、WLD、XLM 全为 -USD 永续。提案方给出的口径：这 27 个市场占活跃市场数 57%，但四周成交量只占 0.14%（131 万美元 / 9.07 亿美元）。关闭后转 STATUS_FINAL_SETTLEMENT 并停价格喂价。
   Why it matters: 57% 的市场数换 0.14% 的量--这是「长尾永续没有需求」的第一次量化，其它 perp DEX 的长尾清单大概率被同一把尺子量。
   https://dydx.forum/t/drc-wind-down-27-dead-and-low-activity-markets/5411

2. *Coinbase 把 11 只 BlackRock iShares ETF 代币化，只对非美国人开放*
   覆盖 IBIT、IVV、SOXX、IAU 等 11 只，在 Base 上 24 小时可交易，接入 Aerodrome、0x、LiFi、KyberSwap。每个代币是 Coinbase 自行发行的产品、由 ETF 份额在受监管托管下背书，而不是 ETF 份额本身。Base 代币化股票累计成交自 8 月以来已超 110 亿美元、覆盖 200 多只股票。
   Why it matters: 与昨日 WisdomTree 那条是两个不同机制--那条是「代币即基金份额」，这条是「代币是券商的镜像凭证」；后者绕开 1940 法案更简单，但拿到的是交易敞口不是股东权利。
   https://www.theblock.co/news/markets/2026-12-16-coinbase-tokenized-blackrock-ishares-etfs-base-455714

3. *USDT 市值超过 ETH，首次不是日内闪现*
   USDT 约 1720 亿美元升至第二，ETH 约 1670 亿美元退第三，差距约 50 亿、约为 ETH 市值的 3%；BTC 约 8900 亿仍第一、占全市场约 54%。此前 6 月的两次翻转均未满一天，这次是 12 月初 ETH 跌破 1300 美元后的持续状态。
   Why it matters: 稳定币超越原生资产是资金结构的读数--链上闲置美元存量已大于以太坊本身，ETH 的价格弹性被这条天花板压住。
   https://www.coindesk.com/daybook-us/2026/12/16/ether-s-slump-leaves-tether-s-usdt-as-crypto-s-second-largest-token

4. *ZKsync 通过 ZIP-21：协议升级不再需要代币持有人事前批准*
   支持票 8.5378 亿 ZK、99.99% 通过。改为「乐观治理」--升级默认通过，社区有 5 天否决窗，否决门槛 6.3 亿 ZK（占总供应 3%），推翻否决需 12.6 亿 ZK 赞成；基金会多签亦可独立阻止升级。承接 11 月撤除 ZKsync Guardians 的改组。
   Why it matters: 否决门槛从「赞成需 6.3 亿」变成「反对需 6.3 亿」，同一数字下通过难度反转--这是治理参数被悄悄反向复用的典型形态，其它 L2 跟进时值得盯同一处。
   https://cointelegraph.com/news/zksync-protocol-upgrades-pass-without-tokenholder-approval

5. *Curve 区块预言机接入 Chainlink，与 LayerZero 组成三选二*
   Chainlink（CRE/CCIP）与 LayerZero 各自独立验证同一个以太坊区块哈希，两者一致即自动接受；Curve 紧急 DAO 只在两者分歧或一方失联时作为最终裁决，且不能单独确认区块。动机是 4 月 KelpDAO rsETH 跨链被盗约 2.92 亿美元--那次是 LayerZero 桥上单一验证者被攻破。Curve TVL 约 9 亿美元，前一周 DEX 成交约 6.38 亿。
   Why it matters: 单验证者桥是今年最大损失的共同项，Curve 把「分歧处理」显式写进合约而非留给治理--这是可复制的修复模板。
   https://www.theblock.co/news/defi/2026-12-16-curve-finance-chainlink-layerzero-455755

*Also worth a glance:* Roman Storm 无罪动议定 2027-01-08 14:30 ET 口头裁决，三项指控全涉，重审排 2027-04-26 · Strategy BTC 保本线降至 $16,152（5 月以来 −36%），上周仅买 500 BTC／2380 万，同期 3.072 亿回购 STRC、卖 MSTR 募 3.649 亿（承接今晨 STRC 超额发行那条，属 material 更新）· Mozi 永续聚合器 12-31 停运，官方称 PerpDEX 向少数大平台集中 · Drift 追回进展：CCTP 3,364,010.85 USDC、Wormhole 59.369 WBTC 等已冻结或受阻，但未追回