ℹ️ RSS Digest 2026-12-08

*RSS Digest - 2026-12-08*

_TL;DR: 抗量子从表态进到写代码--9 家机构出钱出人,开发者给出具体输出类型方案,1 月底交 BIP 草案。_

1. *比特币抗量子升级进入设计阶段:SHRINCS 双叶结构,P-521 作选项*
   Pieter Wuille 在 Delving Bitcoin 提出新输出类型方案:ECC 叶与 PQC 叶分开,PQC 叶可选纯 SHRINCS 签名或 SHRINCS+ECC 组合签名,ECC 被攻破时可禁用该叶;Michael Ford 等人另提以 SHRINCS 为基、带 P-521 选项的设计,并计划写 BIP 草案与代码。九名开发者 12-03 联合声明将后量子列为首要任务,承诺 1 月底前出草案(签名方案、Script 集成、至少一种新输出类型)。
   Why it matters: 论文→代码通道首次落到具体字段;1 月底 BIP 草案是目前唯一的硬节点。
   https://www.techflowpost.com/newsletter/148766/pieter-wuille-proposes-bitcoin-quantum-resistant-script-leaf-type

2. *九家机构成立 Bitcoin Security Consortium,出钱出人但不背书具体提案*
   Anchorage、ARK、BlackRock、Block、Blockstream、Coinbase、Fidelity Digital Assets、Galaxy、Strategy 联署:X 上发表声明称将出资、审查并测试开发者提案,提前准备自家系统与供应商兼容;措辞明确"只支持达成共识的改动",Saylor 亦称不背书任何特定分叉或冻结方案。Coinbase 另向 Localhost Research 捐 100 万美元。
   Why it matters: 资金与工程到位,但激活仍卡在共识--机构买不到速度,只能买准备度。
   https://decrypt.co/384739/blackrock-coinbase-galaxy-bitcoin-quantum-defense-plan

3. *ICE 12-21 起接受 USDC 作加密期货抵押,按 2% 折扣计值*
   NYSE 母公司 ICE 旗下 ICE Futures US 于 12-06 向 CFTC 提交自证修订,修改保证金规则允许会员接受 Circle 的 USDC,首期限定"数字资产期货",经 ICE Clear US 清算。USDC 按 2% 折扣计值(100 美元只算 98),须由受监管托管方隔离持有,并在 2027-01-18 GENIUS Act 生效后合规。
   Why it matters: 隔夜乃至周末可近实时追保,稳定币第一次进入主流清算所的抵押品序列。
   https://cointelegraph.com/news/nyse-parent-ice-usdc-as-collateral-crypto-futures

4. *Ionic Digital 卖出 2,991 枚 BTC,扣费净得 1.75 亿美元,均价 58,446 美元*
   纳斯达克上市矿企披露自三季度末累计卖出 2,991 BTC,净得 1.75 亿美元,资金用于现有场址的数据中心开发,预计 2027 年逐步加速;截至 12-07 持有约 5.61 亿美元现金、现金等价物及短期投资。
   Why it matters: 成交均价 58,446 高于现价约 23%--卖压在更高价位完成,不是现价恐慌盘。
   https://www.techflowpost.com/newsletter/148773/ionic-digital-sells-2991-bitcoin-for-175m

*Also worth a glance:* Espresso 称抗量子支付成本降至约 1 美元(4 月估 75-200 美元,不需软分叉) · CoinShares 实物 ETP 钱包转出 15,552 BTC(约 7.375 亿美元) · 美参院 51-43 确认 SEC/CFTC 四名委员,两党各一,CFTC 结束独任