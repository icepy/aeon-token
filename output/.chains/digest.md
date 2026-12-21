ℹ️ RSS Digest · 2026-12-21

*rss - 2026-12-21*

_TL;DR: 桥被盗的路径已经标准化到「持有铸造签名密钥 → 无限铸币 → 当场砸盘」，本轮一天内两家桥用同一手法被掏空。_

1. *doge.gay 桥被铸出两个 septillion 假 DOGE，攻击者套现约 490 万美元*
   12-20 美东 09:49 起，攻击者先在 BNB Chain 铸 1 亿枚 DOGE 并原路退回作测试，09:50:59 在以太坊、六秒后在 BNB Chain 各铸约 1 septillion（1 后 24 个零）。约 09:53 经 UniswapX 卖 1,000 亿枚得 1,353.18 ETH（约 210 万美元），38 秒后在 BNB Chain 再卖 1 万亿枚得 1,846.66 BNB（约 83.5 万美元），合计约 290 万美元，另赎回 4,000 万枚真 DOGE 约 200 万美元。合约只对桥批准过的 minter 签名放行，这些铸造都带了有效签名 -- 攻击者要么持有桥的签名密钥，要么用了别的方法。被盗 ETH/BNB 截至 13:45 未移动。
   Why it matters: 11 月 Fusionist、12-18 Gala 之后同一手法的第三次；doge.gay 团队至今未发声。
   https://www.theblock.co/news/defi/2026-12-20-attacker-mints-two-septillion-fake-doge-on-doge-gay-bridge-walks-off-with-5-million-456245

2. *Ondo 代币 24h 跌 13.94%，特拉华法院判已故创始人之母合法任 CEO*
   12-18 特拉华衡平法院裁定 Kathleen Allman 取得 CEO 职位并组建董事会的程序合法，同时宣告 Ian De Bode 已被免除 Ondo 所有职务、早期投资人 David Chen 亦非董事。创始人 Nathan Allman 今年 5 月去世，年 32 岁，未留签署遗嘱。ONDO 现报约 0.1919 美元。De Bode 依 9 月现状令仍任代理 CEO，双方信义义务之争 1 月底开庭。
   Why it matters: 法院只解决「谁合法」，没解决「谁在管」-- 两套治理主张并行到 1 月庭审，期间重大决策都可能被事后质疑。
   https://www.theblock.co/news/ecosystems/2026-12-20-late-ondo-founders-mother-wins-delaware-ruling-in-fight-for-control-of-tokenization-firm-wsj-456249

3. *比特币抗量子之争分裂成两个提案：Hashstone 保留裸 secp256k1，Waystone 共同作者警告系统性风险*
   James O'Beirne 12-19 提出 Hashstone，允许用户只用现有 secp256k1 签名，同时在 bc1z 地址挂一条抗量子备用路径；他称 Waystone「约束过度」。Waystone 共同作者 Pieter Wuille 反驳：即便大量币迁到新地址，仍有大量用户用更便宜的旧签名，叠加地址复用暴露公钥，「对个人可以接受，但大规模发生就构成系统性风险」。Matt Corallo 指公钥在现实中藏不住（硬件钱包、多签共签方都会外传）。两案均可选、不强制迁币，都未定激活日期。
   Why it matters: 分歧从「什么时候升」变成「能否让用户自己选不升」-- 这决定未来暴露公钥的地址规模。
   https://www.theblock.co/news/ecosystems/2026-12-20-bitcoin-developers-clash-over-hashstone-quantum-upgrade-as-waystone-co-author-warns-of-systemic-risk-456236

4. *HyperCore 测试网启用 SLH-DSA-SHA2-128s 抗量子签名*
   Hyperliquid 联合创始人兼 CEO Jeff Yan 在 Discord 表示，HyperCore 已在测试网启用该方案收集反馈，后续升级将覆盖 HyperEVM、代理账户（Agents）及其他签名方。他提醒钱包开发者尽早参与：迁移后钱包必须以人类可读格式展示待签名数据。
   Why it matters: 抗量子线上少见的「测试网可实测」档；算法换了，用户看得懂看不懂就成了新攻击面。
   https://www.techflowpost.com/newsletter/150622/hypercore-testnet-enables-post-quantum-digital-signature-slh-dsa

5. *美参议院确认 SEC 与 CFTC 各两名委员，50-47 按党派线通过*
   SEC 为 Kristin Johnson、Steven Levine，CFTC 为 Nathan Anonick、Matthew Rowland；Johnson 与 Rowland 是其中的两位民主党人。表决在休会前数小时、以 103 项提名的打包形式通过，四人尚需宣誓。两机构正在制定加密、代币化、永续合约与预测市场规则。
   Why it matters: 各补一名民主党委员，2027 年那批规则至少会有正式的反对意见入卷 -- 对后续诉讼与游说都是新变量。
   https://www.coindesk.com/policy/2026/12/20/u-s-senate-confirms-sec-cftc-nominees-who-will-have-say-over-crypto-rules

*Also worth a glance:* DexFi 在 Base、Arbitrum、Robinhood Chain 三链遭攻击，金库 beacon 被换成攻击者代码，用户 Uniswap V3 与 Aerodrome LP 仓位被提至同一钱包（Blockaid 首报；tokenpost 同日以「Dex Finance」为名称该三链事件，口径逾 120 万美元，两稿疑为同一事件的命名差异，未能直读原文核对）· Galaxy 的 Alex Thorn 更新 Coldcard：截至 12-19 区块 980,858，9,218 个地址共失 1,836.79 枚 BTC，其中 1,082.57 枚集中 4 个地址、自 7-30 起未动（59%）· 美参议院 56-42 未推进 1.15 万亿国防授权法案，附带的 CBDC 禁令延期（2030-12-31 → 2031-06-12）未生效，现行禁令不变