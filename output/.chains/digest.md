ℹ️ RSS 简报 · 2026-12-23

*rss - 2026-12-23*

_TL;DR: 抗量子从「表态」走到「动参数」--以太坊核心开发者选定 PQ Orbit，把终局权收进 6,144 个大验证者；同日 X Layer 主网开始验证 ML-DSA-65 与 SLH-DSA 签名。_

1. *以太坊选定 PQ Orbit：终局权集中到最多 6,144 个大验证者*
   12-22 核心开发者会议通过 EIP-8558，把出块终局权从约 61.3 万验证者收拢到按质押量从大到小填充的 6,144 人「核心圈」，另 2,048 席每轮随机抽签、有报酬但不计终局。配套把单验证者上限从 2,048 ETH 提到 8,192 ETH--不提上限，6,144 席合计仅约 1,260 万 ETH，不到质押总量 4,460 万的 1/3。
   Why it matters: 持 5% 全网 ETH 的 Bitmine 可把 520 万枚质押 ETH 折成约 640 个满额验证者，即核心圈约十分之一席位；32 ETH 的独立质押者只在被抽进外圈时投票。
   https://www.coindesk.com/tech/2026/12/23/ethereum-s-plan-to-survive-quantum-computers-favors-its-biggest-eth-stakers

2. *Claude 复核的缺口清单落地：最坏块验证 3 秒变 33 秒，单块容量 4,700 笔降至约 300 笔*
   昨夜那批笔记的具体审读结果今天才有独立成稿。四条硬伤：钱包可只满足规则而不给真备份（走捷径成本约正解的六分之一）· 某类实现签名能过验证却泄露私钥，且常规「签名再验签」测试抓不到 · 备份签名超出比特币单笔数据上限，放宽后单核实测最坏块由约 3 秒升至 33 秒 · 容量由约 4,700 笔降至约 300 笔。底层密码学判为「数学上可靠」。
   Why it matters: 前三条是工程与激励问题而非密码学问题--「能过验证」与「真被保护」在这一版设计里不等价。
   https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers

3. *X Layer 主网上线后量子签名验证，原生支持 ML-DSA-65 与 SLH-DSA*
   OKX 的 L2 在主网开启 NIST 两种标准算法的签名验证（12-12 测试网先行），区块浏览器同步上线后量子验证标签，用户可公开核验主网交易。本次上线无需用户对现有钱包或资产做任何操作，OKX Wallet 抗量子功能「近期推出」。
   Why it matters: 这条线第一次落到「可被浏览者独立核验」的层面--验证标签比公告更硬，但仍未说明是验证侧还是签名侧完整支持。
   https://www.techflowpost.com/newsletter/150967/x-layer-mainnet-post-quantum-signature-verification-okx-wallet-support

4. *Paribu 定损 1,360 万美元，39 笔交易跨 12 分钟，平台全额承担*
   CEO Yasin Oral 披露热钱包被盗约 1,360 万美元，12 分钟内 39 笔，托管安全系统随后拦截；其中约 990 万美元仍在 17 个以太坊钱包未动。里拉与加密充值在约 5 小时后恢复，提现按 BTC/APT/SUI 分批恢复。攻击向量未披露，无 PeckShield/Cyvers 等第三方核数。
   Why it matters: 1,360 万与「小比例客户资金」全部出自平台自述，目前无可独立验证的账目。
   https://cointelegraph.com/news/paribu-13-6-million-hot-wallet-theft-withdrawals

*Also worth a glance:*
- 中国 NDRC 拟把矿机「进口、转让、销售、使用、存储、维修、改装」一并纳入挖矿定义，并把矿池运营与运行挖矿软件列为挖矿活动，公众意见征集至 2027-01-21；无生效日、无罚则 https://cointelegraph.com/news/china-hardware-sales-crypto-mining-ban
- 法国国库、法央行、AMF 联合工作组提 17 条建议，目标 2030 年把巴黎做成代币化股票枢纽；属建议非政府立场，引高采纳情形 2035 年代币化股票存量美国 21.9 万亿 / 欧洲 2.3 万亿美元 https://cointelegraph.com/news/paris-tokenized-stock-hub-2030-working-group
- 以太坊基金会发布 EthBench：17 个模型 × 195 个自定义协议规范任务，覆盖 Geth/Reth/Nethermind/Prysm/Lighthouse，51,612 项隐藏检查不公开 https://www.techflowpost.com/newsletter/150979/ethereum-foundation-releases-ethbench-ai-benchmark