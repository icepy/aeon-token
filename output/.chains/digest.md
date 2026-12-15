ℹ️ RSS 供给侧简报 2026-12-15

*RSS 供给侧简报 · 2026-12-15*

_TL;DR: 量子迁移从口号变成可核查的工程动作 -- 一天之内三家机构给出具体的算法、日期和链上交易；同期加密巨头在监管与事故上失血。_

1. *Circle 把抗量子期限定死在 2027-03-31，并点名 USDC/EURC/Arc/CCTP 全线*
   Circle 给出硬日期：高价值管理、铸造、托管密钥须在此前可抗量子，且要求能关掉椭圆曲线与 RSA。Arc 已支持 SLH-DSA-SHA2-128s 预编译，计划加 ML-DSA-65，并在本周开放 PQ Key Registry（任一账户可签名登记后量子所有权，作为经典签名失效后的兜底）。
   Why it matters: 稳定币发行方第一次把「量子安全」写成带日期的产品承诺 -- 下游钱包与托管方要么跟上，要么在 2027 年 4 月后成为合规与安全的短板。
   https://www.theblock.co/news/business/2026-12-15-circle-march-2027-deadline-quantum-safe-455418

2. *Vitalik 提议以太坊安全强度从 128 位升到 160 位*
   在 Ethereum Magicians 发帖「Why 160 bits should be Ethereum's long-term security level」并同步 X：128 位不够抗 AI 驱动的密码分析，160 位代价是体积与算力增加约 25-50%、哈希宽度 32→40 字节；256 位以上属 overkill，因为要改地址格式而以太坊没有可行机制。leanSPHINCS 与 leanXMSS 已承诺更强参数，LeanVM 本月跟进。
   Why it matters: 这是以太坊长期参数的口径之争 -- 一旦定在 160 位，所有 CL/EL/DL 层组件下次大改都要按这个水位对齐。
   https://www.theblock.co/news/web3/2026-12-15-vitalik-buterin-proposes-160-bit-security-ethereum-455403

3. *法国央行与 Euroclear 上线商业票据代币化，瞄准 3,000 亿欧元存量市场*
   面向欧洲可转让商业票据（NEU CP）的运营基础设施，覆盖代币化证券从发行到偿还的全生命周期，并接入 Eurosystem 的 Pontes 结算平台（可用批发央行数字货币结算）。首批 8 家发行人本周开始发行，已点名 Crédit Agricole 与 Bpifrance；法国央行目标 2028 年前把该市场整体搬上这套设施。
   Why it matters: 这是欧元区最大短期债务市场（约 3,000 亿欧元 / 3,220 亿美元）第一次有央行背书的全生命周期代币化通道，直接对标上周 Euroclear 与 Clearstream 的 2028 欧洲代币化资产网络。
   https://cointelegraph.com/news/euroclear-french-central-bank-tokenized-debt

4. *24 州起诉 CFTC，直指预测市场「公共利益」规则越权*
   12-14 在俄亥俄南区联邦法院提起 Ohio et al. v. CFTC and Michael S. Selig，24 州横跨两党。争点：12-04 新规宣称只有 CFTC 有权判定事件合约是否违背公共利益，各州认为这等于允许体育博彩借道受监管交易所绕开州赌博法。同日马萨诸塞州最高法院裁定州方有权禁止 Kalshi 体育合约。
   Why it matters: 预测市场的联邦-州管辖权之争进入正面诉讼阶段，Kalshi 已据此请求最高法院暂不受理；结果决定这类产品能否在美国大规模铺开。
   https://www.coindesk.com/policy/2026/12/14/twenty-four-u-s-states-sue-cftc-over-prediction-markets-public-interest-rule

5. *Velocity 关停：Drift 2.95 亿美元被盗案的赔偿方案实质落空*
   4-01 被盗 2.95 亿美元（归因朝鲜）、9 月以 Velocity 重启并绑定收入赔偿；因成交量太低（近七日永续成交仅 16.6 万美元），Tether 等伙伴的 1.475 亿美元附条件资金一分未投。赔偿池仅 311 万美元，自 10-01 开放赎回以来只兑付 6,300 美元，受害者当前约可回收 1.04%。12-16 转只减仓、12-31 App 下线、2027-01-07 退还余额。
   Why it matters: 「用新交易所收入赔偿旧受害者」的模式第一次以完整失败收场 -- 同类重启式赔偿方案的假设被证伪。
   https://cointelegraph.com/news/drifts-recovery-plan-falls-apart-successor-exchange-velocity-shuts-down

*Also worth a glance:* Swissquote 与 Taurus 在 Circle Arc 上用 ERC-4337 账户验签 SLH-DSA，完成一笔不改共识规则的银行级抗量子 USDC 转账（Taurus 已部署 40+ 家受监管机构）· Trezor 发货合作方 Skladon 泄露扩至 114,133 名客户（含 2026-11-08 至 12-04 的 10,169 单），数据保留期由 90 天砍到 24 小时 · CertiK：2026 年加密盗窃 96 亿美元、同比 +149%，其中 10 月下旬币安 64 亿占三分之二，剔除重大交易所事件后仍 +33.9% 至 32.3 亿 · Etherscan 承认服务器遭利用两个微软 Web 服务器漏洞（CVE-2026-142748 远程代码执行、CVE-2026-145705 泄露加密密钥）入侵，是否波及用户数据未披露