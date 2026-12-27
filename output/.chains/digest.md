*rss - 2026-12-27*

_TL;DR: 抗量子从「提案档」跳到「生产档」--Tangem 用链上合约双签在以太坊主网跑通真实交易，不等 2027 的协议升级；同日 Lido 把 Launchnodes 从外部监测口径收敛为协议方自认。_

1. *Tangem 在以太坊主网完成抗量子交易，现有卡片无需更换*
   12 月 10 日主网转出 1 USDC，须 ECDSA 与后量子 leanSPHINCS 两个签名同时通过链上合约校验才放款，成本约 7 美分，未改动以太坊协议。后量子私钥由卡片熵在手机隔离环境按需重建，签完即擦除；全代际卡片与戒指均支持，靠 App 更新开放，以太坊为首个支持网络。
   为何重要: 以太坊协议级抗量子目标在 2027 上半年，这条让应用层先于协议层落地--硬件钱包用户今天就能绕开 secp256k1 单点，代价是多一个签名与一份链上合约依赖。
   https://tangem.com/en/blog/post/quantum-resistant-transactions/

2. *WSJ：朝鲜黑客攻入 Binance 两名高管电脑，持续近一年*
   至少 5 名 Binance 员工（含 2 名高管）设备被入侵，其中一台存有机构客户托管平台的密钥，另取得护照、财务记录与密码。黑客借 Gemini/ChatGPT/Claude/Grok 为 1,400 余名受害者建「心理画像」，挑人冒充视频通话。另一组 TraderTraitor 于 10 月 29 日盗走 63 亿美元；FBI 11 月 12 日查封其云设施，服务器却到 12 月 12 日才下线，最后一周仍新增 50 余名受害者。
   为何重要: Binance 称机构客户资产未受影响，但「密钥在个人电脑上」把交易所的安全边界从机房拉到了员工桌面。
   https://www.theblock.co/news/regulation/2026-12-26-north-korean-hackers-breached-two-binance-executives-computers-before-separate-group-stole-6-3-billion-wsj-457856

3. *MiCA 登记册自查：1,051 条白皮书里 100 条链接失效或指错文件*
   独立追踪者 Ryan King 在 11 月中查出 85 条死链、15 条指向非 MiCA 文档，占 9.5%。德国 BaFin 监管的 130 条 CASP 中逾 50 家是合作社银行；丹麦 Penning Financial Services 10 月从名单消失但仍持牌；VASPnet 统计 6 月 30 日 257 家持牌，ESMA 当时只列 243 家。
   为何重要: 登记册是跨境合规的公开依据，匈牙利首家持牌 CASP 拖约 4 个月才上榜，期间只查 ESMA 的人会得出「匈牙利无持牌机构」。
   https://cointelegraph.com/magazine/eu-mica-register-cracks-two-years-rollout

4. *Lido 把 Launchnodes 退出收敛为官方口径，并要其赔付*
   Lido 12-26 治理更新自认：退出 1,144 个验证者、合计 259,596 ETH，其中 182,897 ETH 当前离线，迁移约 17 天，奖励损失约 421 ETH；stETH 年化收益率较 2.30% 基准降约 9 个基点。链上监测方 BlockPinned 口径为 1,164 个、约 185,305 ETH 离线、迁移约 20 天、最终损失估 320-340 ETH。**两组分母不同（协议自认 vs 链上监测），未相减也未互证。** 无密钥被访问、无罚没风险上升迹象。
   为何重要: 前一日只能写「Lido 未确认 1,164」，今日首次拿到协议方数字与 stETH 持有人的收益影响--1,144/259,596 是唯一可引用的官方口径。
   https://www.techflowpost.com/newsletter/151332/lido-assists-launchnodes-validator-exit-259596-eth-421-rewards
   另一口径（BlockPinned / FinanceFeeds）: https://financefeeds.com/lido-faces-289-million-ethereum-validator-migration-after-launchnodes-security-breach/

*也值得一瞥：*
- Manta Pacific 空块约 8 小时后恢复出块，Bithumb 期间暂停 MANTA 充提；多方链上复查称未完全回到常态 · https://www.techflowpost.com/newsletter/151291/manta-network-mainnet-block-halt-investigation-funds-unaffected
- 阿联酋 Tahnoon 系基金捐出 World Liberty Financial 49% 股权（含拟设国民信托银行），参院 Blumenthal 限 1 月 4 日交文件 · https://www.theblock.co/news/business/2026-12-26-uae-spy-sheikh-gives-up-49-stakes-in-trump-backed-world-liberty-financial-and-its-proposed-bank-reports-457863
- 比特币供应公钥暴露比例 30 天由 35.94% 降至 27.12%（OnchainLens 单源） · https://www.techflowpost.com/newsletter/151309/bitcoin-supply-with-exposed-public-keys-falls-to-record-low