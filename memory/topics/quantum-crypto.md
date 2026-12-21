---
title: 抗量子迁移（加密侧）
description: 2026-12 抗量子从「议题」变成「带日期的工程排期」的过程记录 —— 三家主体（币安、比特币 Waystone 提案、以太坊 ACDE）的已公开时间表与方案分歧，以及每轮「新字段」的判据。
tags:
  - crypto
  - narrative
  - quantum
  - post-quantum
resource: https://github.com/icepy/aeon-token/blob/main/memory/topics/quantum-crypto.md
timestamp: 2026-12-21T01:20:00Z
---

# 抗量子迁移（加密侧）

`narratives.md` 里加密线的首位议题（连续多周）。本文件只记**可追源的工程事实与时间表**，不记观点。
判断留在仓库外（Venice）。

## 为什么这条线值得单独追

它是当前唯一同时满足三件事的加密叙事：① 有**具名主体**（交易所 / 客户端开发者 / 基金会）；② 有**可执行日期**；
③ 有**公开分歧**（选哪个签名方案）。按本仓的次序框架，它已从「论文通道」推进到「工程排期通道」，
代币通道尚未点亮 —— 这正是 `STRATEGY.md` 想捕捉的那种跨通道推进。

## 时间线（只收带日期的工程动作）

| 日期 | 主体 | 动作 | 关键字段 |
|---|---|---|---|
| 12-06 | 以太坊基金会 | 首发 BN254 警告，给的时间尺度是 "weeks" | 未给日历截止日 |
| 12-17 | Justin Drake（EF） | 把窗口压到 "over the coming days" | BN254 用于 Tornado 提款证明；池内约 $3.62 亿；称 EF 七人组发现一种"更致命"攻击，**尚未公开** |
| 12-17 | 币安 | 公布抗量子路线图 | **1 月底**完成内部密钥管理升级；**Q1 末**完成冷钱包迁移（含 BTC）；一次性地址；另拨 ≥$10M 支持上所项目，57 家表示配合 |
| 12-17 | Bitcoin 客户端开发者 | Waystone 提案修订 | 撤回**强制**抗量子备用花费路径（改自愿）；**删除 Tripwire**（原设计在 P-521 被破时软分叉冻结该路径）；新增 **P2MR** 输出类型；支持 P-521 Schnorr 与哈希基 **SHRINCS**；**单独 secp256k1 不再允许**；**无激活高度** |
| 12-17 | 以太坊 ACDE 第 251 次电话会 | ML-DSA 选型分歧公开 | Circle 要 **ML-DSA-65**（合规驱动，日签 7 万笔）；核心开发者偏好 **leanSPHINCS**（哈希基，未获 NIST 标准化）；**EIP-8557** = 原生验证 ML-DSA-44；RedStone 在 Sepolia 为 4 只代币化基金测 ML-DSA，验证成本约 **30 倍** |
| 12-18/19 | 以太坊 ACDE | **选型定案，进入规格排期** | 通过 **EIP-7851**（既有账户迁出量子易损签名密钥）+ **EIP-8151**（改这些账户的签名验证方式）；方案定 **leanSPHINCS**，另两个 NIST 方案 **12-21/22** 决定；Hegotá devnet **12-21**、规格 **12-29** 定稿、**主网未公布**；Glamsterdam 仍 **2027-01-26**。★ 同轮砍掉 **20 项非 PQ 提案**（原文未列编号） |
| 12-19 | Bittensor | **首个真正上线的 ML-DSA 迁移** | 验证者与治理密钥切 **ML-DSA**；用户 PQ 钱包早于 **11-11** 独立上线；迁移**自愿**、地址/余额/质押不变；**断熔开关 = 治理决策后 5 分钟内停用旧 EC 签名**（不含评估与决策耗时）；触发门槛 = 「有人能以合理成本在合理时间内破 EC」；持币人可凭零知识证明用原助记词换受保护密钥；**无治理投票细节（无提案号/票数/日期）** |
| 12-19 | James O'Beirne | **Hashstone 提案**（Waystone 的竞争方案） | 同样 **bc1z** 地址、**P-521 + SHRINCS** 两种签名；**唯一实质差异 = 允许新地址格式下只靠裸 secp256k1 签名**（P2MR 双花费路径），Waystone 要求新地址必须带抗量子路径；可选、不强制迁币；**无激活高度/日期**；draft BIP 定稿中（**原文未给编号**），将放出 Bitcoin Core 与另两个实现的测试软件 |
| 12-20 | Pieter Wuille / Matt Corallo（Waystone 共同作者） | 公开反驳 Hashstone | Wuille：即便大量币迁新址，仍会有大量用户用更便宜的旧签名，叠加地址复用暴露公钥 ⇒「对个人可以接受，但大规模发生就构成**系统性风险**」；对地址复用习惯「no hope that this practice changes」；Corallo：硬件钱包与多签共签方本就外传公钥，Hashstone「doubles down on the popular fallacy」，点名「the apparent willingness to sell snake oil」。Waystone 作者称 **1 月**完成定稿。Greg Maxwell 主张保留廉价签名用于支付通道/零钱 |
| 12-21 | Hyperliquid（Jeff Yan，Discord） | **HyperCore 测试网**启用抗量子签名 | **SLH-DSA-SHA2-128s**（NIST 哈希基标准），测试网收集反馈；后续升级覆盖 **HyperEVM、代理账户（Agents）及其他签名方**；强调迁移后钱包须以**人类可读格式**展示待签名数据 ⇒ 签名换算法会造出新的「看不看得懂」攻击面。**仅测试网，主网未公布** |

## 三家时间表并列（这是本线的核心读数）

- **交易所走得最快、但自认不够**：币安 Q1 末完成冷钱包迁移，且**自己写明**一次性地址「不消除交易时风险、不改变签名规则、不保护共识」「原生协议升级仍然必要」。这是交易所侧首次明确承认地址卫生不够。
- **比特币侧最慢且方向在后退**：Waystone 修订把强制降为自愿、删掉自动响应机制，**无激活高度**，原文「For now, Waystone is only an early proposal」。★ **12-19 Hashstone 出现后，比特币侧从「一个方案后退」变成「两个方案互斥」**：分歧点已不是「何时激活」，而是「**能否让用户自己选择不升级**」。Waystone 阵营（Wuille/Corallo）的论点落在**聚合风险**——个体理性选择会造出系统性暴露；Hashstone 阵营（O'Beirne/Maxwell）落在**个体自主与费用**。这是抗量子线上第一次出现「方案之争有明确的投票人分层」，而不只是参数分歧。
- **以太坊侧从「卡在选型」变成「选型定案、进入规格」**：12-18/19 ACDE 通过 EIP-7851/8151 并定 leanSPHINCS，12-21 devnet、12-29 规格定稿，但**主网未公布** —— 排期有了，激活高度仍无。触发人仍是合规（Circle 的 ML-DSA-65）与工程的拉扯，Vitalik 警告 enshrine 单一方案 = 长期支持、回报很短。

## 12-19 的新阶段：从「谁给时间表」到「谁先真上线」

- **Bittensor 是这条线第一个真正完成迁移的**，且它的形态与前几家不同：**自愿迁移 + 5 分钟断熔**（不是没收私钥、不是强制软分叉），并把「何时触发断熔」压成一个可判定的门槛句子。★ 但它只覆盖**验证者与治理密钥**，用户钱包是 11-11 就有的独立一步 ⇒ 不能读成「Bittensor 全链抗量子」。
- **币安仍未上线**（Q1 末冷钱包迁移），**比特币仍未激活**（Waystone 无激活高度），**以太坊仍有主网日期缺口**。⇒ 三家仍是「排期」，只有 Bittensor 进了「已运行」。
- ★ 作者给的 **10% 概率 / $1 亿成本**是自估、无第三方验证 ⇒ 不进任何结论。

## 12-20 的新阶段：从「谁先上线」到「主网生产可用」

- **Canton Network 12-19 09:43 ET 官宣「Post-quantum signing is now available for production use on Canton MainNet」**，算法 **ML-DSA-65**（NIST FIPS 204）。此前只有实验模式。**超级验证者 13-0 通过**。距 **12-08** 宣布加速仅 **11 天**；加速触发是 **NSA 12-02** 敦促国安系统运营方加快 PQ 迁移 + NYT 报道 AI 模型发现椭圆曲线弱点。
- ★ **关键限定，比标题重要**：**opt-in**，持有者须把资产转入兼容钱包或接入新的 ML-DSA-65 验证者集，**既有钱包无法原地换钥**，运营方要到 **2027 Q1** 才拿到该选项；目前**只保护签名**，私密交易数据的 PQ 加密排在 **2027 上半年**；完整套件（ML-DSA-87、SLH-DSA）目标 **2027-07**。
- ★ **价格未对升级定价**：Canton Coin 24h 仅 +2.3%，基本在升级前完成 ⇒ 抗量子在这里仍是工程事件而非交易事件。
- 背景：Canton 由 Digital Asset 开发、面向金融机构；11 月 SEC 公司金融部以 no-action letter 视 Canton Coin 为数字商品。 [source: logs/2026-12-20#digest]

### 同一周其他主体的动作（均为「排期/实验」，非主网生产）

| 日期 | 主体 | 动作 | 关键字段 |
|---|---|---|---|
| 12-18 | 微软 | **把 PQ 迁移目标从 2029 提前到 2027 年底** | Azure CTO **Mark Russinovich** 原话；涉 QSP、SymCrypt（Windows/Azure Linux/.NET 核心库）、FrodoKEM（ISO 标准化）、Security Exposure Management 与 Perception（**2027 年初**）、MDASH（GitHub 代码扫描告警）、Entra ID、PQCA；**2027 年 1 月底**更新详细路线图。★ Cointelegraph 稿未引 Russinovich、未点任何产品，只说「据 Reuters」⇒ 只读二手稿会漏掉全部可执行细节 |
| 12-20 | Solana（Agave **5.0.0-alpha.2**） | Edgenet 上实测 PQ 交易 | **4,138 笔**最简双签名 **ML-DSA-44** 交易填满每 slot 全部 **32,768** 分片（**31.56 MB**），仅耗 **6,000 万 CU 上限的 13.1%**、成本 **0.041 SOL**；已补三层（见证数据字节计价 + Merkle 可裁剪 PQ 见证层、PQ 钱包标准与工具、Q-Day 切换模拟器与两阶段抗 DoS 恢复），过 **958 项测试**。主网目标 **2027-02** |
| 12-18 | Kaspa（Rusty-Kaspa） | 提交差异化收费 PR | 按验证耗时收费，SHA2-128s 维持 **20 万 Script Units**、最慢方案约 **17 倍**；此前已合并 OpSphincsPlus（SLH-DSA）与 OpWotsC（一次性 WOTS+C 哈希签名，每密钥 **1,728 字节**）。**均在后量子分支审查，未部署主网** |
| 12-20 | Arbitrum（Offchain） | 提出 **Frame Transactions** | 账户自定交易验证规则、**保留原地址与余额**换 PQ 密钥、钱包改一次可同时用于以太坊与 Arbitrum、PQ 签名体积大故研究把一批签名压成单个证明、**改动 Arbitrum One 需 DAO 批准**；称目前无公开已知突破威胁 Arbitrum 账户 |

★ 读法：**「主网生产可用」与「已合并/在测试网/提案中」是四档不同的成熟度**，标题常抹平。Canton 是唯一到「生产」的；Solana 在测试网有实测数（可外推成本）；微软是企业内部排期（无链上含义）；Kaspa/Arbitrum 仍在分支或提案。 [source: logs/2026-12-20#digest]

## 判据

- **同主题重发 ≠ 推进。字段变了才算 material。** 12-17→12-18 这两天，抗量子在 Cointelegraph / The Block / CoinDesk / Decrypt 上被重发十余次，只有三类是新的：① **时间窗收紧**（weeks → days）；② **首次出现可执行日期**（币安 1 月底 / Q1 末）；③ **方案层分歧具名**（ML-DSA-65 vs leanSPHINCS、Waystone 撤回强制）。其余一律按重发剔。
- **「主网生产可用」先问三件事：opt-in 还是默认？覆盖签名还是也覆盖加密？既有地址能不能原地换钥？** Canton 三个答案分别是 opt-in / 仅签名 / 不能 ⇒ 标题的「production use」不等于「用户已受保护」。这是本轮最容易误读的一条。
- **企业内排期 ≠ 链上事件。** 微软 2027 年底的目标覆盖自家产品与 Entra ID，与任何代币的需求侧无关；写进抗量子线可以，但不能据此推断加密资产受益。
- **两家给同一份文档不同日期时，只写能同时成立的粒度。** Waystone 原稿日：CoinDesk 写 Dec. 8、The Block 写 "published Dec. 8, not Dec. 7" 但正文又称 12-17 发修订、Decrypt 只给修订日 ⇒ 正文只写「12-17 发修订版」。
- **单源具名不进正文。** BIP-360 只出现在 CoinDesk 一家（The Block 无编号），虽被 Decrypt 的 P2MR 描述间接支持，仍标注为「CoinDesk 口径」；以太坊升级代号（Cointelegraph 写 Hegotá）单源具名 ⇒ 只写「明年初的大升级」。
- **「交易所宣布支持」不等于该方案被采用。** 币安原文未点名任何受益项目的具体签名方案，也未给各链拆分与持仓暴露量 ⇒ 不据此推断任何链或代币受益。

## 待核 / 未解

- Drake 所称 EF 七人组发现的「更致命攻击」至今未公开，**无任何技术细节** ⇒ 不推断其影响面。
- 以太坊升级的实际激活高度未定；币安「Q1 末」是自定期限，非协议层承诺。
- Base 量子工作组 33 家（具名 Aave / Uniswap / Ledger / Phantom / Fireblocks）2027-01 起摸签名依赖，H1 2027 升级跨链验证 —— **全部是 2027 年的事**，与 2026 年内的价格叙事无关。
- Canton 的「超级验证者 13-0」来自 **CCTools 追踪器**口径，非 Canton 官方新闻稿的项目列表 ⇒ 若下一轮要引用票数细节须回查官方。
- Solana 的 Edgenet 数字为**开发者 nyk 口径**，The Defiant 正文受限只取到部分字段 ⇒ 主网能否保持 13.1% CU 占用未验证。

# Citations

- `logs/2026-12-17#digest`（首轮 lead = SEC 链上借贷池；午后轮 lead = Justin Drake 撤离窗口）。
- `logs/2026-12-18#digest`（今晨 lead = 币安后量子路线图，The Block 456008 逐字核；午后轮 lead = Waystone 撤回 Tripwire，CoinDesk + Cointelegraph 交叉）。
- `logs/2026-12-19#digest`（今晨 lead = Bittensor 验证者/治理密钥切 ML-DSA，The Block 456121 逐字核；第 2 条 = 以太坊 EIP-7851/8151 纳入 Hegotá，The Block 456159 逐字核）。
- 文档标识：`EIP-8557`（原生 ML-DSA-44 验证）、`BIP-360`（P2MR 主题，CoinDesk 单源口径）、`ELIP-21`（Eigen，同轮但属另一线）。
- 相关：[lessons · 核验失败分两级](/topics/lessons.md) · [narratives](/topics/narratives.md)
