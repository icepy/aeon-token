ℹ️ RSS Digest 12-13

*rss - 2026-12-13*

_TL;DR: 量子/密码学一天内压过价格--MiniMax 称内部模型秒级攻破多个 NIST 候选方案，200+ 密码学家因 Anthropic 收紧研究权限联署；同时 Abstract 链 52 小时内关闭、仍有 $874 万资产未迁出。_

1. *Abstract 关闭倒计时不足 52 小时，链上仍有约 $874 万资产待迁出*
   Yuga Labs 区块链副总裁 Quit 警告，Abstract 将于 12-15 00:00 UTC 关闭，链上尚余 4,132 枚 ETH、$177 万 USDC/USDT、$74.9 万 PENGU 等；约 4,132 枚 ETH 存放于 ZKsync 共享的 L1NativeTokenVault，Abstract 自身多签无法直接转移。
   Why it matters: 与 Blast 关闭时有 Merkle 领取合约兜底不同，Abstract 无资产救援机制且无法启用 Priority Mode--错过时限的资金大概率取不回。
   https://www.techflowpost.com/newsletter/149558/yuga-labs-executive-warns-abstract-closing-in-52-hours-8-74m-assets-migration

2. *MiniMax 称内部模型把多个「无已知实用攻击」的密码学方案打到秒级*
   据 MiniMax 官方公众号，其团队用最新内部模型做自动化密码分析，首次实际攻破 Waterfall-256、Blender-256 及后量子候选 LOCKER、ROLLO-I，对 ASIACRYPT 2025 的 SBC-VOLE 做到 0.06 秒私钥恢复、把 NSA 16 轮 ARADI 的密钥恢复推进到第 8 轮；TII McEliece 挑战赛恢复 94 个实例私钥，较 CRYPTO 2026 纪录及 Anthropic 此前方案快 6,180-43,400 倍。
   Why it matters: 若成立，这是「AI 自动化密码分析」首次给出竞赛级战果，直接抬高整个后量子迁移的时间成本。
   https://www.techflowpost.com/newsletter/149555/minimax-research-internal-model-breaks-crypto-schemes-intl-challenge-record

3. *200+ 密码学家联署反对 Anthropic 限制密码学研究*
   据 Business Insider，联署者批评 Anthropic 周三更新的用户政策禁止模型回答密码学数学问题（OpenAI 亦有类似限制），指如今只有 AI 实验室有能力做这类研究；Berkeley 副教授 Henry Corrigan-Gibbs 称「恰恰最需要新密码学的时候，工具被收走」。签署者含纽约银行首席密码学家、微软云安全工程负责人。
   Why it matters: 与第 2 条同源--攻破方案的能力被少数实验室独占，学界要的是「对合格研究者恢复访问」而非放开公众。
   https://www.techflowpost.com/newsletter/149560/200-experts-oppose-ai-cryptography-research-restrictions

4. *Hylo 向攻击者开 10% 白帽赏金：48 小时内归还九成即不追责*
   Cointelegraph 报道，攻击者利用 hyloSOL 实时价与存储价之间约 13% 的价差，12 秒内 11 笔闪电贷烧掉 Earn Pool 约 986 万枚 hyUSD；协议称攻击者净得约 $519 万、协议留 $268 万手续费。攻击者已将 1,428 枚 ETH 换成 USDS 存入 Sky。
   Why it matters: 攻击本体 12-12 已报，本条是**处置阶段首个动作**--48 小时期限决定这笔钱能否追回。
   https://cointelegraph.com/news/hylo-offers-10-bounty-to-recover-funds-after-986m-solana-exploit

5. *Conflux 主网异常出块，部分交易所暂停 CFX 充提*
   团队公告称主网 12-13 北京时间约 6:30 起出块异常，未发现大规模异常代币发行或恶意攻击，正紧急排查并计划尽快发布硬分叉；交易所恢复时间未定。
   Why it matters: 硬分叉修复意味着未升级节点存在共识分裂风险，充提恢复前不宜在此链上做跨链结算。
   https://www.techflowpost.com/newsletter/149580/conflux-mainnet-abnormal-block-production-no-attack

*Also worth a glance:* Ledger 承认部分用户因近期安全事件实际损失资产并开放申诉，Kaspa 称其 Ledger 应用签名漏洞已修复、多次从同一地址转出的用户应迁移新账户，Ordinals 持有者抢在攻击前转走至少 25 枚 BTC 等值资产 · A7 被 FT 曝用 USDT 帮俄企规避制裁，169 个钱包累计收 108 亿美元、其中 104 亿在 2025 年六个月内流入，Tether 已冻结其中 6 个 · Unlock Labs 逐步停运，2027-01-15 关闭托管后台与银行卡支付，链上合约与已发 Key 仍有效。