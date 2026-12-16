ℹ️ RSS Digest 2026-12-16

*rss - 2026-12-16*

_TL;DR: 代币化从「另发一只基金」变成「同一只基金多一种份额」--SEC 给了 WisdomTree 第一份不行动函；同日 Zcash 把抗量子签名定在明早激活。_

1. *SEC 不行动函：代币份额即基金份额本身，1:1 可换*
   WisdomTree 500 Digital ETF 可同时发行传统份额与链上份额，二者同 NAV、同投票权、同分红，持有人可 1:1 互换，无需另设一只代币化基金。SEC 投资管理部员工 12-15 出具；该函仅适用其事实，但被称可为其他资管提供蓝本。代币份额可在 SEC 五年「创新豁免」下的代币化证券场所交易，价格靠套利贴近 NAV。
   Why it matters: 打通的是申赎与结算的中间层，不是多发一个产品--参照系是美国 ETF 行业 $16 万亿。
   https://www.coindesk.com/tokenization/2026/12/15/wisdomtree-gets-sec-relief-that-could-open-usd16-trillion-etf-market-for-tokenization

2. *英格兰银行敲定英镑稳定币终规：单一产品上限 £400 亿*
   对应 $513 亿，按每个系统性英镑稳定币的存量计，而非全市场合计；上限为临时性。储备须 ≥30% 存于英格兰银行且**无息**，其余 ≤70% 投六个月以内英债；新进入者可从 95% 英债起步逐步降至 70%。禁止向持有者付息（可按支付或流动性活动给奖励）。须在收到有效请求后 24 小时内平价赎回，运营中断期间亦然。
   Why it matters: 切掉的是发行方靠储备吃息的主商业模式，$513 亿的上限决定这条线在英国的规模天花板。
   https://www.theblock.co/news/regulation/2026-12-15-bank-england-keeps-40-billion-cap-final-uk-stablecoin-framework-455499

3. *Zcash 明早激活抗量子签名，区块 3,685,000*
   Zebra 8.0.0 已发布，NU8 预计 2026-12-17 03:22 UTC（北京 11:22）在高度 3,685,000 激活，引入 Bonsai 签名（由 SPHINCS+ 派生、纯哈希、单签名 7,812 字节），透明 ZEC 可存抗量子地址。Sapling 池停止新存款、仍可提取。单键 PQ 交易最低转发费由 20,000 降至 4,000 zatoshi。2027-01-12 前有强制后续升级。
   Why it matters: 这是第一条按区块高度真正激活 PQ 签名的主网，此前 Circle、Vitalik 都只是期限与参数表态；且新地址是透明的--抗量子不等于隐私。
   https://decrypt.co/385211/zcash-quantum-resistant-upgrade-mainnet

4. *Ledger 随机数缺陷复盘：八个应用、全系设备，须换助记词*
   根因是 OS 函数 `cx_bn_rng()` 低六位恒为 `000001`--取 40 随机字节却按 64 字节缓冲归约，余 24 字节全零。Schnorr 随机 nonce 模式直接取用该输出，同一地址签名足够多即可恢复私钥。受影响应用：Bitcoin Taproot、Kaspa、Qtum、Acre、Babylon Vault、Core、Hashi、Solar；所有 Ledger 设备含 Nano S。12-11 OS 更新已修，Bitcoin app v2.6.0 已改用 BIP-340 合成 nonce。Galaxy 估潜在敞口约 1,211 BTC / 约 52,000 个 Taproot 地址，22 个地址已被清空。助记词与硬件 RNG 未受影响。
   Why it matters: 泄露的是地址级密钥而非设备级--刷新固件不会让已经暴露的 nonce 变安全，用过旧版 app 的 bc1p 地址必须换新助记词或转 bc1q。
   https://decrypt.co/385155/ledger-traces-bitcoin-taproot-key-flaw-to-randomness-bug-affecting-eight-apps

5. *Aave 风控方提议停止四个长尾资产新增借入*
   LlamaRisk 以 Direct-to-AIP 提交：暂停以太坊核心市场 LINK、BNB Chain WBNB、Gnosis GNO 的新增借入，并限制 Avalanche WAVAX 借入；四项仍可作抵押、清算条款不变。E-Mode 之外这四项未偿债 $405 万、年收入约 $1.02 万。另一条建议把以太坊核心 USDC 借入上限由 $29 亿降至 $27.5 亿。待链上投票。
   Why it matters: 长尾抵押品开始按「收入对尾部风险」而不是 TVL 定价，$405 万敞口对 $1 万年费意味着这类市场随时可能整批关停。
   https://cointelegraph.com/news/aave-proposal-scale-back-token-borrowing-risks-revenue

*Also worth a glance:* Chainlink DataLink 把 NYSE 实时报价与成交送到 70+ 条链，底层标的口径逾 $30 万亿 · Google Cloud 的 Blockchain Node Engine 与 Blockchain RPC 于 12-15 关闭，节点与端点当日删除、官方指向 Quicknode · Coinbase 在 CFTC 监管平台上线 57 个美股与 ETF 永续，合约面值为标的价 1%、24/5 交易 · Strategy 的 IR 负责人承认「市场狂热时确实超额发行了 STRC」，累计发行约 $105 亿，已回购 3,810 万股耗资 $37.1 亿（12-14 回购线的 material 更新）