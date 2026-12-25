ℹ️ digest (rss) · 2026-12-25

*rss - 2026-12-25*

_TL;DR: 21Shares 与 ProShares 定下 1 月 4/5 日关停 8 只美加密 ETF 的具体日期；同期 Onyx 查出漏洞源自继承的 Hedera 版税机制，60 亿枚 XCN 有 99.85% 被拦在桥上。_

1. *8 只美加密 ETF 定于 1 月 4/5 日停牌，清算日 1 月 8 日*
   21Shares 关停 6 只（TXXH/TXXS/TXXD/TXBC/TTOP/TCAN），1 月 4 日收盘停止交易，其中 TXBC 与 TTOP 在 NYSE Arca、其余四只在纳斯达克；ProShares 两只 BTC/ETH 期货权重 ETF 1 月 5 日停牌。最后交易日之后仍持有的份额按清算日 NAV 自动现金赎回，无需操作。彭博 Athanasios Psarofagis 口径：美国自 2021 年底累计发行近 200 只加密 ETF，在运行约 170 只、AUM 约 750 亿美元、年管理费约 3.47 亿美元，其中约三分之二管理费不到 30 万美元（单只 ETF 运营盈亏平衡线），合计资产占比不足 2%。TXXD 规模仅剩 125 万美元、TCAN 681 万美元。
   Why it matters: 1 月 4 日前不卖就只能等 1 月 8 日按 NAV 强制赎回，杠杆份额的震荡损耗不可收回。
   https://www.techflowpost.com/newsletter/151119/21shares-closure-liquidation-six-us-etfs

2. *Onyx 拦住 99.85% 的 XCN 外流，确认损失仅 2.92 万美元*
   12-24 12:06Z 起攻击者利用 Onyx 验证者软件中一个此前未知的漏洞，未授权转移 11 个智能合约（含质押合约与 wXCN）资产，涉及逾 60 亿枚 XCN。桥支付 13:13Z 暂停、13:34Z 关闭全部提交路径后未再出现未授权转移：64.7 亿枚仍在桥托管、1.607 亿枚在攻击者地址被控，仅 997.5 万枚 XCN 加 4,987.50 USDC 抵以太坊。初步归因：继承自 Hedera Token Service 的 NFT 版税机制。Upbit 已暂停以太坊侧 XCN 充提，桥在修复与独立审查完成前不恢复。
   Why it matters: 把「疑似 1,700 万美元」压到「确认 2.92 万美元」，根因是抄来的代码，同源分叉的链都该自查。
   https://www.techflowpost.com/newsletter/151136/onyx-security-incident-update-xcn-exploit-contained

3. *DTCC 可代币化证券从 34 只扩到逾 100 只*
   代币化服务 2026-10-28 正式上线，源于一年前 SEC 向子公司 DTC 发出的不行动函。合格 DTC 参与机构提交转换指令，即可把传统账户中的证券权益铸成 DTC 注册钱包里的代币，支持 7×24 钱包间转移；目前只接 Canton Network 与 Hyperledger Besu 两条链。
   Why it matters: 托管层自己做代币化且只认两条许可链，公链在这条通道上的位置比 ETF 更窄。
   https://www.techflowpost.com/newsletter/151133/dtcc-tokenization-service-securities-over-100

4. *DeDust 恢复路由，3,099 个 r1 旧池仍被排除*
   r1 合约的 3,099 个旧版池资金仍在池内、暂不参与路由；r2 的 7,376 个池合约层未受影响、已从界面下线、预计 48 小时内恢复；r3 正常。恢复旧池须与 TON Core 合作并经验证者投票，预计 2027-01 全面恢复。
   Why it matters: 池没被盗但被隔离，做市方要按合约版本而非 TVL 判断自己是否在风险池里。
   https://www.techflowpost.com/newsletter/151148/dedust-restores-routing-service-3099-cpmm-v2-pools-still-paused

*Also worth a glance:* Injective 提交 IIP-729 拟建首个公开后量子测试网 Frontier（八家外媒交叉，具体算法与生效范围未核到，故未进主项）· Butter Network Router V3 损失升至约 320 万美元（前值 280 万 / 179 钱包，另有 Tron 侧 37.2 万），属 12-24 已报事件的数字更新