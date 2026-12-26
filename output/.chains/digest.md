ℹ️ rss digest - 2026-12-26

*rss - 2026-12-26*

_TL;DR: Butter Router 的白帽把退款窗口压到明天截止，而同日 Ripple 把抗量子投票提前到 2027 年 3 月 -- 一条是今天就到期的钱，一条是明年才投的票。_

1. *Butter Router 白帽称已救出逾 60 万美元，受影响用户须在 12 月 27 日前申领*
   署名 wh1tehat.eth 的地址在链上留言称，若用户资产是被其 MEV 机器人经 Butter Router 转走（而非原始攻击者或跟风地址所为），可在 **2026-12-27** 前通过以太坊主网向其发链上私信并附交易哈希申领退款；该地址称当时救出逾 60 万美元，但因服务器内存溢出未能全部返还，并称对至今无人申领感到困惑。
   Why it matters: 这是本轮唯一今天就得动作的条目 -- 过了 12-27 这个窗口，钱回到跟风地址或攻击者手里，链上无追溯手段。前两轮该事件只作 glance，本轮首次出现硬期限与退款通道，故升主项。
   https://www.techflowpost.com/newsletter/151225/wh1tehat-butter-router-refund-onchain-message

2. *Ripple 把 XRP 抗量子投票目标提前到 2027 年 3 月底，比原路线图早约一年*
   RippleX 工程负责人 Ayo Akinyele 称签名方案将在 2027 Q1 末前进入验证者投票、全年完成迁移；原 4 月路线图允许到 2028 年。触发点是 NSA 12 月初的迁移敦促。四条候选在 AlphaNet 实测：ML-DSA-44、UOV、Falcon-512、SHRINCS，**尚未选定**；ML-DSA-44 签名 2,420 字节，为现签名上限 72 字节的约 33 倍；改规则须超 80% 可信验证者连续两周同意。
   Why it matters: XRP Ledger 地址可原地换钥不改地址，是三家里唯一迁移不需要用户动钱包的；但签名膨胀 33 倍直接压吞吐，投票前会先公布吞吐对比数据。
   https://www.coindesk.com/tech/2026/12/24/ripple-brings-forward-xrp-s-quantum-security-upgrade-with-march-2027-vote-target

3. *Coinbase 存款处理漏洞被盗约 8,000 万美元公司资金，用户资金未受影响*
   Coinbase 安全官 Jeff Lunglhofer 称当日早晨发现「存款处理漏洞被利用」，已修补；公司口径是「少量公司现金」。Lookonchain 估算 8,600 万美元，Mlm Onchain 追踪到主要为 USDC 与少量 cbBTC，随后换成 ETH 与 DAI；约 80 个关联地址已开始分散转移。Coinbase 未披露金额，也未提赔付或执法移交。
   Why it matters: 被拿走的是自有资金而非客户资产，托管叙事未被点燃；真正要盯的是存款入账逻辑这一漏洞类型是否同样存在于其他交易所。
   https://www.coindesk.com/business/2026/12/25/coinbase-exploited-for-usd80-million

4. *Lido 运营商 Launchnodes 遭基础设施入侵，将有序退出其全部以太坊验证者*
   Lido 12-25 披露：无迹象显示验证者密钥被访问、罚没风险未上升，stETH 持有者无需操作；退出为预防措施，质押改由其他运营商承接。BlockPinned 链上分析估 **1,164 个验证者**（约 18.53 万 ETH）已于 12-23 停止出块，Lido 未确认该数字。因以太坊合并请求积压，迁移约需 20 天，期间离线验证者按日计罚（外部估约 19 ETH/日）。
   Why it matters: 决定成本的不是黑客拿走多少而是迁移要多久；同一运营商 2026-02 机房故障曾影响 5,572 个验证者并赔付过收益损失，本轮是否赔付未表态。
   https://cointelegraph.com/news/lido-operator-launchnodes-exit-ethereum-validators-security-breach

5. *日本数字厅设立 PQC 迁移工作组，两周内出密码设备检查表第 1 版*
   PQC TF 于 12-25 成立，数字大臣古川俊治要求两周内完成密码设备分类检查表初版、下月内完成系统资产盘点与分类；理由写明 AI 进展令通信与身份验证的密码安全在国际上引发担忧。
   Why it matters: 政府侧从「给建议」转向「盘点资产」，盘点表出来才有可核的迁移清单 -- 这是本轮抗量子线里唯一带交付物日期的条目。
   https://www.techflowpost.com/newsletter/151221/03522-ca272417a3

*Also worth a glance:* 日本上市公司 enish 终止 SOL 主动财库业务、取消 4 亿日元购币安排，12 月末生效 -- 深潮转述公告称理由含 NSA 抗量子敦促，但原文未取到、属单一来源，未升主项 · Cardano 就 Dijkstra 升级提宪法修正案（新增 15 项网络参数），代表投票 1-24 截止，门槛 75% 委托票权 + 7 名委员中 5 名 · Binance Wallet 设 100 万美元跨链桥保护金，回应第三方桥授权被盗事件