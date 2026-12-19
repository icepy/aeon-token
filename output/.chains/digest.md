*rss - 2026-12-19*

_TL;DR: 周六西方媒体休稿，在动的新闻面几乎只剩链上：两日内三起跨链桥/协议被盗，赃款全部流入 Tornado Cash。_

1. *Gala Games 以太坊桥被未授权铸造 35 亿枚 GALA，约 $580 万流出*
   12-18 晚间被监测到。PeckShield 判定**未授权铸造 35 亿枚 GALA**，攻击者卖出后换 ETH，约 **2,974 ETH（约 $460 万）** 转入 Tornado Cash。现价 $0.00100，24h **−9.2%**，市值 $5,238 万 ⇒ 35 亿枚按现价约合 $350 万，相当于流通市值 **约 6.7%** 的凭空增量。
   Why it matters: 铸造型漏洞直接改变供应量，不是价格问题而是会计问题 -- 稀释比例是可算的，不是情绪。
   https://www.techflowpost.com/newsletter/150475/gala-games-tornado-cash-4be0c856f81b9ada4e34

2. *Panoptic V2 全部市场暂停，攻击者疑将 USDC 换 ETH 进 Tornado*
   官方公告：V2 市场于 **12-18 美东 19:18** 暂停以防进一步异常，前端一并关闭；初步判断攻击者将 USDC 换成 ETH 转入 Tornado Cash，根因仍在查，追回可能性待评估。BigGo、Coin Edition、Crypto News 三家独立媒体同日跟进。
   Why it matters: 期权协议暂停即锁死全部未平仓头寸，用户无法主动平仓，敞口解封时间由协议方单方面决定。
   https://www.techflowpost.com/newsletter/150493/panoptic-v2-security-incident-usdc-eth-tornado-cash

3. *Velo 合作方 Stellar 账户被非法转出 8.292 亿枚 VELO，桥已停*
   事件发生于 **12-17**，VELO 12-19 公告：第三方跨链桥合作方的 Stellar 账户遭未授权转账，初步指向该桥的**链下交易验证设施**；已暂停与该合作方全部桥业务，正核对跨链储备与流通中的跨链代币数量以评估是否需要后续纠正。VELO 现 $0.00179，24h **+13.1%**，市值 $3,145 万。
   Why it matters: 储备与流通对不上时，跨链代币存在超额发行的可能，持有者实际索偿权待定。
   https://www.techflowpost.com/newsletter/150508/velo-cross-chain-bridge-security-incident-829-2m-tokens-stellar

4. *Tether 停止在 Tezos 与 Kava 上新增发行 USDT，赎回窗口到 2027-12-18*
   官方口径：**2026-12-18 起立即停止**两条链的新增发行，存量赎回保留 **12 个月**至 2027-12-18；用户需自行赎回或经第三方跨链换到受支持链，Tether 不提供兑换。理由是对「代币传输层」的战略评估，按社区兴趣、使用量、可持续性与运维负担排序。
   Why it matters: 两条链的 USDT 流动性被设了硬截止日，做市与借贷池的存量头寸必须在一年内迁移或退出。
   https://tether.io/news/tether-announces-strategic-transition-to-discontinue-usdt-support-on-tezos-and-kava/

5. *BOB 链定于 2027-03-20 停机，代币与 DAO 迁往以太坊*
   官方博客 12-17 两篇：BOB 转向比特币 DEX「BOB Gateway」（已跑在以太坊上），链将关停；代币与 DAO 迁至以太坊，官方称多数持有者无需操作。Gateway 累计交易量逾 $1 亿。
   Why it matters: 又一条比特币 L2 退场，比特币 DeFi 的流动性进一步向以太坊侧的封装资产集中。
   https://www.gobob.xyz/blog

*Also worth a glance:* 纳指 100 年度调整 **12-21 开盘前**生效，Anthropic 依快速纳入规则入选、CoreWeave 等 5 家被剔除（Nasdaq 官方口径） · Hyperliquid 上 Anthropic 永续（ANT）持仓上限由 $9 亿提到 **$12.5 亿**，当前约 $8.04 亿，HIP-3 第三方市场中最大 · BTC 现货 ETF 自 11-02 累计净流出约 **$76 亿**，24 个交易日中 21 日流出（分析师 Raphael Crypto 口径，非官方数据）