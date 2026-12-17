ℹ️ RSS Digest 2026-12-17 午后轮

*rss - 2026-12-17（午后轮）*

_TL;DR:Justin Drake 把 Tornado Cash 的撤离窗口从「几周」压成「几天」,同时承认 EF 七人组找到了一种更致命的椭圆曲线攻击尚未公开 -- 判定「多久算安全」的参数正在被现场改写。_

1. *Drake 敦促 Tornado Cash 用户「未来几天内」退出*
   12-16 的线上活动上,Drake 称 BN254(用于验证提款证明)「很可能出现一次非常糟糕的攻击」,池内仍有约 $3.62 亿,攻击成本「显著低于数亿美元」即经济上成立。他提到 IoTeX 联创 Raullen Chai 的方法降低了攻破 BN254 所需计算量(仅在较小曲线验证)。这比 EF 12-06 首次警告给的「数周」又收紧一档。
   Why it matters: 恐慌窗口在缩短,但真正的变量是那句未公开的「更致命」--持有者为它重新定价的时点早于论文发表。
   https://cointelegraph.com/news/justin-drake-urges-tornado-cash-users-to-exit-over-the-coming-days

2. *内布拉斯加起诉 Crypto.com 与 Underdog,被告同日反诉「CFTC 独占管辖」*
   12-17 州检察长 Mike Hilgers 宣布起诉 OG.com(Crypto.com 运营)与 Underdog,指控其以「事件合约」之名做无牌体育博彩,申禁制令要求全面停售(连带选举、娱乐类)。Kalshi 上周已被诉。同周一 OG.com 与 Underdog 分别在联邦法院起诉,主张自己是 CFTC 监管的 DCM、州执法「meritless」。Kalshi 本周二向密歇根付 $15 万了结一项蔑视动议。
   Why it matters: 每多一个州,CFTC「独占管辖」的抗辩就多一份判例风险;Kalshi 已在犹他、内华达、华盛顿、路易斯安那停运。
   https://www.theblock.co/news/regulation/2026-12-17-nebraska-sues-crypto-com-underdog-prediction-markets-455872

3. *欧盟第 22 轮对俄制裁首次启用「加密反规避机制」*
   12-17 通过:对吉尔吉斯斯坦全部加密平台设交易禁令(2027-01-07 生效),系该机制首次动用;点名 KuCoin(经其特克斯和凯科斯实体 Peken Global)、Cryptomus、Heleket、Asterium、TokenSpot,禁令周五生效。另禁 7 家俄矿企(Bitcluster、Promminer、GIS Mining 等)、新增 6 家银行资产冻结与 63 家金融机构交易禁令。对俄经济制裁延至 2029 年底。
   Why it matters: 制裁首次按「司法辖区」而非实体名单下刀,吉国整套平台一刀切,规避路径的下一步会外溢到邻国。
   https://cointelegraph.com/news/eu-22-russia-sanctions-package-crypto-firms

4. *比特币未平仓量仍钉在 80 万枚 BTC 的纪录附近*
   Coinglass 口径 80 万枚(约 $360 亿),接近 BTC 市值的 4%;同期 BTC 本季跌 45% 至 $45,000,为 2024 年以来最低。10x Research 的 Thielen:「杠杆需要动量维持」,否则资金费成持续持有成本;Primal Fund 的 Ardern 认为这不是全市场去杠杆,而是「风险被转移与再中介」,期权下行 skew 变陡显示机构在主动对冲而非单边做空。
   Why it matters: 高位 OI + 下跌,参照 2022 年更像熊市中前段而非底部;方向两边都可能被放大。
   https://www.coindesk.com/markets/2026/12/17/nobody-is-leaving-bitcoin-futures-even-at-bear-market-depths-here-s-why-that-matters

5. *Yakovenko:Solana 抗量子最终性「Q1 交付很容易」*
   他回复 Haseeb Qureshi 的抗量子日历帖,称 Q1 2027 可达成 PQC finality,并把范围收窄为「共识安全」--已最终确定的区块在 ECC 被破后仍不可回滚。明确不改用户签名、不保活性:「活性更难,快路径的实时活性是最终 Boss」。基金会目标:2027 Q1 末用恢复密钥护资产,2027 年底全网络密码学升级。
   Why it matters: 这是「只保历史不保未来」的最小口径 -- 抗量子叙事落地时,活性都被切掉了。
   https://www.theblock.co/news/defi/2026-12-17-solana-anatoly-yakovenko-q1-post-quantum-finality-pretty-easy-455887

*Also worth a glance:* 香港证监会 1-11 月发出 183 项虚拟资产警告,认可代币化产品增至 18 只(翻倍),前 10 月代币化类别股份 AUM 增 24% 至 1,030 亿港元 [深潮](https://www.techflowpost.com/newsletter/150182/hong-kong-sfc-issues-183-virtual-asset-warnings-tokenized-products-to-18) · Conflux 复盘 12-13 确认停滞约 30 小时:Octopus PoW 用 64 位 nonce、旧规则允许 128 位,同一份工作量证明可被多区块复用 [深潮](https://www.techflowpost.com/newsletter/150150/conflux-block-anomaly-investigation-mainnet-stalled-30-hours) · Ammalgam 因 wPLP siUSD/USDC 池清算漏洞暂停,损失约 $1.3 万 [深潮](https://www.techflowpost.com/newsletter/150186/defi-ammalgam-pauses-wplp-liquidation-vulnerability-investigation) · Dymension 恢复进入治理:Prop 46 投票中(补偿 + 流动性池退出),v4.0.4 滚动升级 [深潮](https://www.techflowpost.com/newsletter/150176/dymension-security-recovery-compensation-liquidity-pool-vote-validator-upgrade)