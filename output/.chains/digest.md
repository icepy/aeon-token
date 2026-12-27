⚠️ digest 更正 · 12-27 · 修正 TL;DR 与两处 Why 行

*rss - 2026-12-27*

_TL;DR: 隔夜一场横跨九条链的批量盗币把 800 ETH 打进 Tornado，同日 PlatON 七轮公告后只从 90.08 亿枚增发 LAT 里销毁了 27.48 亿 -- 两件事都是「钱已经动了」。_

1. *九链批量盗币，已追踪 143 万美元，800 ETH 已进 Tornado*
   Blank 与慢雾追踪：12-26 晚 Solana / Ethereum / Base / BSC / Optimism / Polygon / Arbitrum / TRON / Bitcoin 同步被盗；截至 12-27 05:45Z 追踪涉案超 143 万美元，其中 800 ETH（约 126.1 万美元）已转入 Tornado。余弦称一条资金路径的起始地址出现在今年 8 月一宗约 2,500 万美元的盗币案中，建议排查受害者共性（如是否均用 iPhone 钱包）。
   为什么重要：资金一旦进 Tornado 即不可追，可挽回窗口按小时计；同期报道里 2,500 万美元那宗走的是助记词/私钥泄露，本条成因未定。
   https://www.techflowpost.com/newsletter/151350/slowmist-multi-chain-batch-theft-wallet-security-iphone-users

2. *PlatON 增发 90.08 亿枚 LAT，七轮公告后只销毁 27.48 亿*
   第七次进展公告（非新事件）：约 90.08 亿枚 LAT 遭未经授权增发，主网已恢复运行，已销毁 27.48 亿枚，资产追回仍在进行。
   为什么重要：按今日 LAT $0.0000834 折算，未销毁的约 62.6 亿枚仍对应约 52 万美元，且 LAT 全流通市值仅约 60 万美元 -- 增发量约为总市值的 1.26 倍，稀释压力尚未出清。
   https://www.techflowpost.com/newsletter/151365/platon-burns-2-748-billion-lat-tokens-asset-recovery-ongoing

3. *ethrex v35.0.0 把 Glamsterdam 主网时间钉到 epoch 505600：2027-01-26 14:40:23 UTC*
   Lambdaclass 于 12-24 发布的客户端版本（今日由 Vitalik 转发再度进入视野），正式排定 1-26 Amsterdam 升级的 epoch 与秒级时间戳，并把 EthrexDB v6 设为 Linux L1 snap 同步默认存储；v34.0.0 的 RocksDB 数据目录可原地打开、无需重同步。该版本对 L1 主网列为 mandatory。
   为什么重要：本仓此前记 1-26 只到「日期」这一级（12-14/12-19/12-21 三处均记 Glamsterdam 2027-01-26）；本轮首次由客户端 release note 给出 epoch 505600 与秒级时间戳，且把 v35 对 L1 主网列为 mandatory -- 节点必须在此前完成迁移。
   https://github.com/lambdaclass/ethrex/releases/tag/v35.0.0

4. *Manta Pacific 停块约 8 小时后恢复，但交易所端未解冻*
   Manta Network 称区块生产与 RPC 已全面恢复、用户资金安全；链上与交易所侧仍见冻结：Bithumb 暂停 MANTA 充提，后续报道称「恢复但链上核验不支持完全正常」。MANTA 现价 $0.0304，24h −1.42%。
   为什么重要：L2 停机本身可恢复，交易所暂停充提才是用户实际受损的一侧 -- 两者恢复时点不同步。
   https://www.techflowpost.com/newsletter/151338/manta-network-manta-pacific-block-production-rpc-services-restored

*Also worth a glance:*
- MOOAR 遭网络攻击，FSL 称无私钥/钱包泄露证据，核实损失自 2027-01-04 起全额赔付 · techflowpost.com/newsletter/151374
- BTC 触 50,105 美元（24h +1.65%），ETH 破 1,600（+2.18%），SOL 60.00（+0.45%）· 12-27 08:00-12:00Z
- 矿工投降：1 枚 BTC 成本约 6.7 万而市价约 4.9 万，算力降约 14%，难度本月已降 7.2%、预计再降约 6% · techflowpost.com/newsletter/151349