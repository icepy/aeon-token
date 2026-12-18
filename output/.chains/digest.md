ℹ️ digest · 2026-12-18

*rss - 2026-12-18*

_TL;DR: 抗量子从「时间表竞赛」进入「选哪个密码学方案」的分歧期 -- 比特币开发者撤回强制机制，以太坊这边 Circle 与核心开发者在 NIST 与非 NIST 之间公开对立。_

1. *比特币开发者撤回 Waystone 的「Tripwire」强制关停机制*
   Pieter Wuille 12-17 在 Delving Bitcoin 发布修订版，去掉一旦 P-521 被破就自动冻结该路径的紧急开关，改为自愿迁移；新增 P2MR 输出类型（draft BIP-360，尚未激活），支持 P-521 Schnorr + 哈希基 SHRINCS 及两者组合，单独用 secp256k1 不再允许。
   Why it matters: 强制条款一撤，抗量子迁移就只剩「劝用户换地址」，没有共识层兜底；无激活高度、无日期。
   https://www.coindesk.com/tech/2026/12/18/bitcoin-developers-pitch-waystone-to-guard-against-quantum-computers

2. *Circle 要求以太坊采用 NIST 标准 ML-DSA-65，与核心开发者的 leanSPHINCS 正面冲突*
   在 ACDE 第 251 次会议上，Circle 首席软件工程师 Mira Belenkiy 称每天签署 7 万笔，gas 与性能成本使非 NIST 方案不可行；RedStone 已在 Sepolia 为 4 只代币化基金（含 BUIDL）测试 ML-DSA，验证成本约 30 倍。EIP-8557 提案为 ML-DSA-44 原生验证。
   Why it matters: 监管合规正在成为选型的第一约束；若监管方只认 NIST，以太坊的技术偏好将让位。
   https://cointelegraph.com/news/crypto-firms-make-case-for-flexibility-in-ethereums-quantum-upgrade

3. *Aave 提议从国库出至多 39,639 ETH（约 $5,300 万）填补 Kelp 坏账*
   TokenLogic 以 Direct-to-AIP 提交，与 DeFi United 其他参与方共同结清以太坊核心 52,964 WETH 缺口；Arbitrum 另 29,835 WETH（约 $4,000 万）不在本次范围，等纽约法院解冻约 30,766 ETH 后再处理。
   Why it matters: 这是 4-18 Kelp 桥被盗（约 $2.93 亿）八个月后，损失首次由协议国库而非储户承担；仍待投票，未通过。
   https://cointelegraph.com/news/aave-weighs-treasury-contribution-clear-kelp-exploit-debt

4. *FBI 披露 TraderTraitor 用虚构公司 CITA Lab 招聘钓加密企业*
   至少自 2026 年 7 月下旬起，朝鲜关联团伙在 LinkedIn、Job3.co、X 与脉脉发布 devops 岗位，诱使应聘者运行伪装成技术测试的恶意代码；四个域名 citalab.com/.net 及 git 子域于 10 月下线。Chainalysis 计年内逾 40 起、近 $80 亿被盗。
   Why it matters: 攻击入口从协议漏洞前移到人事流程，工程团队招人即暴露面。
   https://www.theblock.co/news/regulation/2026-12-18-fbi-tradertraitor-fake-company-north-korean-thefts-456080

5. *日本执政联盟拟取消信托型稳定币的受益人逐笔申报*
   LDP 与维新会定稿 FY2027 税改大纲，取消信托受益权转让时的受益人个别报告义务；适用 2027-01-01 起发生的事项，但仍须 2027 年通常国会立法通过。受影响包括 SBI 的 JPYSC、三大行在研产品、JBF 的 EJPY。
   Why it matters: 现行规则下受托人无从知晓钱包间转账，链上可转让性被卡在税务申报上；放开后日元稳定币才谈得上自由流通。
   https://www.theblock.co/news/regulation/2026-12-18-japan-tax-reporting-trust-type-stablecoins-456092

*Also worth a glance:* 越南财政部新规 12-18 生效，服务商须实时披露交易数据、每日向国家证券委员会报送、记录留存 10 年 · Curve TwocryptoMath v2.1.0 整数溢出（banteg 11-05 报告，涉 7 链 75 池、当时约 $67 万，12-17 发 v3.1.0 修复，无链上利用证据） · 四组休眠地址 12-17/18 合计移动 2,037.79 BTC（约 $9,180 万），最早一组自 2011-05 未动