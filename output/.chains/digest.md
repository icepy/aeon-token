*rss - 2026-12-20*

_TL;DR: 抗量子从「排期」跨到「主网生产可用」（Canton 投票 13-0 落地），同一天一份审计后的借贷协议又被掏了 121 万美元。_

1. *Canton Network 主网启用 ML-DSA-65 抗量子签名，距加速决定仅 11 天*
   Canton Foundation 12-08 宣布加速，12-19 就上线：超级验证者以 13-0 通过，此前该算法只在实验模式。**签名已受保护、私钥不能原地轮换** -- 持有者必须把资产转入兼容钱包，或接入新的 ML-DSA-65 验证者集；既有钱包的换钥能力要等到 2027 Q1。
   Why it matters: 这是第一条 PQ 签名真正跑在生产主网的链，但「上线」不等于「你已被保护」-- 不迁移的账户仍是 EC 签名；完整 PQ 套件（含 ML-DSA-87、SLH-DSA）目标 2027-07，私密交易的 PQ 加密要等 2027 上半年。
   https://www.theblock.co/news/ecosystems/2026-12-19-canton-network-activates-post-quantum-signatures-11-days-after-fast-tracking-rollout-456221

2. *TON 借贷协议 EVAA 被套 121 万美元：100 枚 tsTON 被记成 220 万枚*
   12-19 04:07-05:30 UTC，攻击者用多子账户循环约 390 轮，把池子账面的 tsTON 存款反复抹掉却不实际提走，触发 tsTON 利率异常飙升，其 100 枚 tsTON（约 $90）被估值成约 220 万枚，72 秒内借出 796,299 USDT + 494,071 GRAM 等，主池 06:51 UTC 暂停。
   Why it matters: 管理员密钥与预言机均正常、智能合约按设计运行 -- 漏洞在存款记账，且**此前两次审计（Quantstamp、Trail of Bits）均未发现**；12-07 刚做过升级，是否在审计范围内尚未说明。同一天 Panoptic 另丢 351,024 USDC，两起合计逾 150 万美元。
   https://www.theblock.co/news/defi/2026-12-19-audited-defi-protocols-panoptic-and-evaa-lose-over-1-5-million-in-separate-exploits-456225

3. *Tether：超额储备逾 60 亿美元，必要时可动用近 200 亿独立组合*
   9-30 鉴证为资产 1,915 亿对负债 1,835 亿（超额近 80 亿），现金类占比从 2023 年底 85% 降至 73%，非现金持有从 150 亿增至近 520 亿。USDT 市值跌破 1,720 亿（2025-09 以来最低，5 月峰值 1,900 亿），10 月以来赎回约 120 亿。
   Why it matters: 按 CoinDesk 测算，仅 9-30 以来 BTC 跌约 45%、黄金跌逾 12%，在持仓不变前提下就抹掉逾 60 亿超额储备 -- 即当前 60 亿缓冲约等于把浮亏全吃掉后的余量。M0 的 Luca Prosperi 主张母公司注资 100 亿；下一个硬数据点是 1 月底的年终鉴证。
   https://www.coindesk.com/business/2026/12/19/tether-says-it-can-put-more-money-behind-usdt-after-risky-bitcoin-gold-bets-revive-scrutiny

4. *Lightning Labs 敦促 LND 节点升至 v0.22.0-beta，称 0.21 / 0.20 不再收安全补丁*
   v0.22.0-beta 已于 12-18 发布（GitHub 17:55Z），带可选的 BOLT 12 可复用支付要约。Lightning Labs 称它成为唯一受支持的版本线，更早版本不再获得任何更新、含安全修复；媒体转述提到多个漏洞，但均未给出 CVE 编号。
   Why it matters: 跑 0.20/0.21 的节点从此暴露在新披露漏洞下且无补丁 -- 这是运维层面的硬截止，不是功能升级建议。注意「停止支持」是官方敦促口径，不在 v0.22 release notes 正文里。
   https://github.com/lightningnetwork/lnd/releases/tag/v0.22.0-beta

*Also worth a glance:* Arbitrum 提出 Frame Transactions 配合 Hegotá -- 账户自定交易验证规则、**保留原地址与余额**即可换 PQ 密钥，钱包改一次可同时用于以太坊与 Arbitrum，改动 Arbitrum One 仍需 DAO 批准（2027 上半年）· Gala 桥（已报）新增口径：实际净得约 450 万美元 / 3,000 ETH，Solana 铸造 1,843.8 亿枚、以太坊 35 亿枚，1:50 pm ET 停桥后 9 分钟被同一 owner key 重启并放行 31 笔提款 ⇒ 团队与攻击者或同持该密钥 · Lavarage 复盘：攻击者攻破存放价格签名密钥的服务器，伪造价格抬高抵押品估值，借走约 3,352 SOL + 72,403 USDC（约 26 万美元），链上逻辑本身无漏洞