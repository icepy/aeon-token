ℹ️ rss digest · 2026-12-21

*rss - 2026-12-21*

_TL;DR：抗量子线今天同时出「防守」与「放行」两步 -- 以太坊要暂停关联罚没，以免量子攻击一次误罚 13 万验证者；Aptos 的 SLH-DSA 主网提案以 3.099 亿 APT、零反对通过门槛。_

1. *以太坊拟暂停「关联罚没」，防一次量子攻击误罚 13 万验证者*
EIP-8560 上周发布，开发者周五同意：节点将忽略冲突投票证据、拒绝含此类处罚的新区块。原因是 BLS 把数千个签名聚合成一个，单个聚合签名最多代表 131,072 个验证者（约占全网 61.7 万的五分之一），私钥一旦被恢复即可代全员伪造冲突投票。出块双签仍受罚。
Why it matters: 随 1 月 26 日 Glamsterdam 升级生效，正式确认定在周二；替代罚则与时间表均未定，空窗期多长未知。
https://www.coindesk.com/tech/2026/12/21/ethereum-plans-to-suspend-security-penalty-over-quantum-attack-concerns

2. *Aptos AIP-137 过门槛：主网抗量子签名待执行*
治理页显示约 3.099 亿 APT 赞成、零反对，提案拟在主网启用 SLH-DSA 账户签名。
Why it matters: 接上 12-19 Canton（生产可用）与 12-20 Solana Agave（测试网实测），抗量子四档里 Aptos 落在「治理已过、待执行」。
https://www.techflowpost.com/newsletter/150683/aptos-approves-quantum-resistant-signature-proposal-awaiting-execution

3. *香港证监会：VA 经纪提币不达标须有序停止服务*
12 月 21 日通函（26EC88）要求持牌 VASP、其关联实体与综合账户 VA 经纪，必须证明整个提币流程受控，否则不得提供提币。SFC 列七类缺陷：权限过大、系统漏洞、凭证存储不安全、提币限制不足、侦测延迟、第三方监督薄弱、日志缺失。四项核心标准含最小权限与权限分离、独立交易核实、实时监控并自动暂停、第三方外包不免责。
Why it matters: 过去 12 个月多家 VA 经纪因权限过大被提走客户资产；新申请者须在展业前落实，SFC 明言可限制或暂停相关业务。
https://cointelegraph.com/news/hong-kong-crypto-brokers-halt-withdrawals-safeguards

4. *Venus 提议停 Arbitrum / zkSync Era / Base 三链借贷*
提案暂停三条链上的新存款与新借款，并要求用户提前提取资金、偿还贷款。
Why it matters: 存量头寸被推着走 -- 三链上的 Venus 用户须在提案落地前自行清仓，否则被动等清算。
https://www.techflowpost.com/newsletter/150677/venus-proposes-winding-down-lending-on-three-chains-57e58776db

5. *Glassnode：量子暴露供给 30 天减 156 万枚 BTC*
口径是「公钥已在链上可见」的地址持币，从约 717 万降至 561 万枚（占已挖出 27.9%），为该指标最大 30 日降幅。主因是币安在 12-06 / 11 / 12 把约 50.64 万枚转入新冷钱包、Upbit 于 12-10 迁移。
Why it matters: 降的是暴露面、不是风险本身 -- 币一动，新地址公钥又暴露；签名升级仍在开发中。
https://www.coindesk.com/markets/2026/12/21/bitcoin-s-quantum-exposed-supply-falls-by-1-56-million-btc-in-a-month

*Also worth a glance:* CryptoQuant：单位算力收入较 1-19 峰值低约 47%、矿工日收入 4,100 万→2,000 万美元，但流向交易所的 BTC 日中位数 135 枚（12 个月中位数 531，减 75%）-- 挤压未转成抛售 · Arbitrum 安全委员会把币安案冻结的 7,456 万枚 ARB（约 790 万美元）转入币安 · Kakao Pay 与 Coinbase 探索韩元稳定币（仅「探索」、无签约；韩国 Digital Asset Basic Act 草案要求发钞主体为持牌银行占多数的财团）· Armstrong：多数代币是噪音与投机、该阶段已结束，点名 BTC / 数字美元 / 7×24 代币化股票 / 即时 DeFi 借贷 / AI 管钱五项