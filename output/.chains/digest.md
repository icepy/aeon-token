ℹ️ RSS Digest 2026-12-20

*rss - 2026-12-20*

_TL;DR: 抗量子在这个周末同时出现在微软排期、Solana 测试网和以太坊钱包三处，但唯一能让你今天亏钱的是 Metis 那条还停着的桥。_

1. *Metis 桥仍停摆：12,025 枚 METIS 储备缺口未填*
   12-15 发生 6 笔未授权增发，共铸 25,975 枚 METIS。12-20 网络升级后清掉 8 个地址中的 13,920.86 枚（53.59%），仍余约 12,054.14 枚；按所有 METIS 均可赎回测算，官方桥储备缺口 12,025.04 枚。m.USDC、m.USDT、WETH 等 6 种跨链资产也曾被增发，已在 Andromeda 等额销毁。
   Why it matters: 桥在以太坊端拦下 14 条跨链消息、未有资产释放，但团队尚未给出恢复时间 -- 桥没开之前存进去的资产拿不回来。
   https://www.techflowpost.com/newsletter/150578/metis-andromeda-security-incident-unauthorized-minting-bridge-recovery

2. *微软把抗量子排期从 2029 提前到 2027 年底*
   Azure CTO 兼副 CISO Mark Russinovich 12-18 在官方博客写明，原目标是 2029 年完成关键产品与服务迁移，现提前至 2027 年底。微软 2027 年初在 Security Exposure Management 与 Perception 推出 PQC 就绪计划，1 月底更新详细路线图。技术底座含 SymCrypt、FrodoKEM、MDASH。
   Why it matters: 这是目前公开时间表里最激进的一家大厂，企业采购的加密合规窗口随之压缩两年。
   https://cointelegraph.com/news/microsoft-speeds-up-post-quantum-encryption-overhaul-reuters

3. *Solana 后量子测试网 Edgenet 公开，同时暴露块空间成本漏洞*
   开发者 nyk 实测 Agave 5.0.0-alpha.2：4,138 笔最简双签名 ML-DSA-44 交易即填满每个 slot 全部 32,768 个数据分片（31.56 MB），仅耗 6,000 万 CU 上限的 13.1%，成本 0.041 枚 SOL。Edgenet 已开放测试混合签名与 8 KB 交易，主网目标 2027 年 2 月。
   Why it matters: 抗量子签名体积换来的成本结构第一次有实测数 -- 便宜到可以让块空间被廉价占满。
   https://www.techflowpost.com/newsletter/150564/solana-post-quantum-network-block-resource-risk-0-041-sol-86-9-percent

4. *Lido 验证者提款钱包被入侵，白帽以 100% 竞价抢回 2,048 ETH*
   一名以太坊验证者运营者的提款钱包在 2,048 枚 ETH（约 320 万美元）解除质押前被攻破。攻击者机器人与白帽均通过向区块构建者付费争抢优先执行，攻击者最高愿付 99.5%，白帽最终付 100% 竞得，资金未被转走。
   Why it matters: 提款钱包在数天解绑窗口内是裸奔的；而资金属于 Lido 验证者、收益已分给 stETH 持有者，受害者索赔只能指向 DAO 金库。
   https://www.techflowpost.com/newsletter/150556/lido-validator-withdrawal-wallet-hacked-whitehat-bid-funds-intercepted-dao-compensation

5. *OpenAI 的 BSD 猜想进展被当成比特币威胁，两个域不是一回事*
   Altman 称已证明有理数域上椭圆曲线的秩等于 L 函数在 s=1 处零点阶数。但比特币用的是有限域上的 secp256k1 离散对数，二者不同域；Scaramucci 另辟谣「NSA 在 P-521 植入后门」，Adam Back 则提醒 Logjam 式预计算攻击的真实机理。
   Why it matters: 研究本身仍需数学界验证，但它已经被用来交易 -- 认错域会认错风险。
   https://www.techflowpost.com/newsletter/150572/openai-bsd-conjecture-progress-bitcoin-private-key-security

*Also worth a glance:*
- Kaspa 的 PQ 签名改为按验证耗时定价，SHA2-128s 维持 20 万 Script Units，最慢参数集约 17 倍，仍在 PQ 分支未上主网 · https://www.techflowpost.com/newsletter/150561/kaspa-post-quantum-signature-verification-time-based-fees
- Glassnode：自 11 月底以来，公钥可见地址的持币减少约 93 万枚 BTC；Bloomberg 口径全市场浮亏逾 4,000 亿美元 · https://www.techflowpost.com/newsletter/150579/bloomberg-bitcoin-investors-400b-paper-losses-long-term-holders
- Yuga Labs 的 Black Check 合约可重复计算存入价值，攻击者净赚约 0.15 ETH；合约不可变、无管理员权限，漏洞无法修 · https://www.techflowpost.com/newsletter/150562/yuga-labs-black-check-contract-vulnerability-attacker-mints-4x-blkchk