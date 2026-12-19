ℹ️ rss digest

*rss - 2026-12-19*

_TL;DR: 抗量子从「时间表」下沉到「谁先上线」-- 今天 Bittensor 已上 ML-DSA 主网、以太坊把整个 Hegotá 砍成单一 PQ 升级，交易所侧则把 TradFi 永续推到 100 倍杠杆。_

1. *Bittensor 验证者与治理密钥已切 ML-DSA，留 5 分钟「断熔开关」*
   采用 NIST 标准的 ML-DSA 签名，先覆盖验证者与治理密钥而非用户钱包；TAO 持有者、交易所、托管方地址/余额/质押不变，迁移自愿。若触发，治理可在决策后 5 分钟内停用旧椭圆曲线签名的转账，持币人可用零知识证明凭原助记词迁移。
   Why it matters: 这是主流网络里第一个把 PQ 签名放到共识层且真上线的，以太坊的账户层 PQ 迁移还停在 devnet。
   https://www.theblock.co/news/ecosystems/2026-12-18-bittensor-moves-validators-to-post-quantum-signatures-can-activate-emergency-switch-in-under-five-minutes-456121

2. *以太坊砍掉 20 项 Hegotá 提案，升级被缩成纯抗量子迁移*
   12-17 ACDE 通过 EIP-7851（既有账户迁出易受量子攻击的签名密钥）与 EIP-8151（改变这些账户的签名验证方式），并确定 leanSPHINCS 为哈希基方案；另两个 NIST 方案待 12-21/22 决定。Hegotá devnet 12-21 启动，规格 12-29 定稿，主网时间未定；Glamsterdam 仍钉 2027-01-26。
   Why it matters: 用功能广度换密码学就绪，等于把整个升级周期押在 PQ 上 -- Hegotá 的主网窗口被挤到 Glamsterdam 之后。
   https://www.theblock.co/news/ecosystems/2026-12-18-ethereum-developers-dump-20-hegota-proposals-prioritize-post-quantum-security-456159

3. *SEC 不行动函：Bullish/Equiniti 可把传统股票 1:1 转成链上股份*
   12-18 由公司财务部出具，允许发行人在券商簿记与链上形式间双向转换合规股票，前提是持有人权利不变（投票、分红、公司行动全保留、不增发）。产品名 Digital Share Bridge，目标 2027 年初上线。Equiniti 服务约 3,000 家发行人、逾 2,000 万股东；Bullish 对 Equiniti 的 42 亿美元收购预计 1-06 交割。
   Why it matters: 与 12-16 WisdomTree 那条合起来，SEC 一周给了两份同型函 -- 「代币即股份本身」这条口径正在被反复确认，而非一次性特例。
   https://www.coindesk.com/tokenization/2026/12/18/bullish-equiniti-get-sec-no-action-relief-to-bridge-traditional-and-digital-shares

4. *SEC 撤销 Reg NMS 规则 611 与 610(e)，2005 年至今的撮合约束退场*
   12-18 通过，规则 611 禁止劣于其他交易所报价成交、610(e) 限制锁定/交叉报价，同时删改 Rule 600 相关定义与 NBBO 口径。生效日为《联邦公报》刊登后 180 天。主席 Atkins 称其「抑制投资者选择、鼓励寻租」。官方预计散户成交质量基本不变，机构大单受益。
   Why it matters: 全文未提代币化证券或链上交易场所 -- 对链上撮合无直接豁免，别把它读成链上交易所的松绑。
   https://www.sec.gov/newsroom/press-releases/2026-136-sec-rescinds-regulation-nms-rules-611-610e

5. *币安上 4 张 USDC 结算 TradFi 永续，黄金白银最高 100 倍*
   标的为黄金、白银、SanDisk（SNDK）与三倍做多半导体 ETF（SOXL），12-21 上线，7×24 交易；杠杆上限分别 100/100/75/50 倍。CEO Richard Teng 称 TradFi 已占币安永续成交量的 35%，按其 11 月约 2.25 万亿美元的量推算为 7000-8000 亿美元/月。
   Why it matters: SOXL 自带 3 倍日重置叠加 50 倍，名义敞口可达 150 倍；股票类永续第一次进了单一股票与杠杆 ETF。
   https://www.theblock.co/news/markets/2026-12-18-binance-adding-usdc-settled-perpetuals-chip-stocks-precious-metals-456186

*Also worth a glance:* Coinbase 因 KYC 供应商 AU10TIX 11-25 遭入侵于 12-18 终止合作，受影响客户数未披露，资金与证件号未涉 · 法国 2027 预算经 49.3 条通过，稳定币兑换税与自托管申报（10 万欧门槛）双双被删，仅留拒交信息每次 1 万欧元罚款 · 德州 PUCT 把大型负载输电费从「夏季 4 个峰值」改为「全年 12 个月峰值」，新增 ≥75MW 接入须按合同峰值 85% 付 15 年