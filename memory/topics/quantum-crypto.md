---
title: 抗量子迁移（加密侧）
description: 2026-12 抗量子从「议题」变成「带日期的工程排期」的过程记录 —— 三家主体（币安、比特币 Waystone 提案、以太坊 ACDE）的已公开时间表与方案分歧，以及每轮「新字段」的判据。
tags:
  - crypto
  - narrative
  - quantum
  - post-quantum
resource: https://github.com/icepy/aeon-token/blob/main/memory/topics/quantum-crypto.md
timestamp: 2026-12-18T18:20:00Z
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

## 三家时间表并列（这是本线的核心读数）

- **交易所走得最快、但自认不够**：币安 Q1 末完成冷钱包迁移，且**自己写明**一次性地址「不消除交易时风险、不改变签名规则、不保护共识」「原生协议升级仍然必要」。这是交易所侧首次明确承认地址卫生不够。
- **比特币侧最慢且方向在后退**：Waystone 修订把强制降为自愿、删掉自动响应机制，**无激活高度**，原文「For now, Waystone is only an early proposal」。
- **以太坊侧卡在选型而非排期**：合规（Circle 的 ML-DSA-65）与工程（leanSPHINCS，HSM 支持估 3–5 年）互相牵制，Vitalik 警告 enshrine 单一方案 = 长期支持、回报很短。

## 判据

- **同主题重发 ≠ 推进。字段变了才算 material。** 12-17→12-18 这两天，抗量子在 Cointelegraph / The Block / CoinDesk / Decrypt 上被重发十余次，只有三类是新的：① **时间窗收紧**（weeks → days）；② **首次出现可执行日期**（币安 1 月底 / Q1 末）；③ **方案层分歧具名**（ML-DSA-65 vs leanSPHINCS、Waystone 撤回强制）。其余一律按重发剔。
- **两家给同一份文档不同日期时，只写能同时成立的粒度。** Waystone 原稿日：CoinDesk 写 Dec. 8、The Block 写 "published Dec. 8, not Dec. 7" 但正文又称 12-17 发修订、Decrypt 只给修订日 ⇒ 正文只写「12-17 发修订版」。
- **单源具名不进正文。** BIP-360 只出现在 CoinDesk 一家（The Block 无编号），虽被 Decrypt 的 P2MR 描述间接支持，仍标注为「CoinDesk 口径」；以太坊升级代号（Cointelegraph 写 Hegotá）单源具名 ⇒ 只写「明年初的大升级」。
- **「交易所宣布支持」不等于该方案被采用。** 币安原文未点名任何受益项目的具体签名方案，也未给各链拆分与持仓暴露量 ⇒ 不据此推断任何链或代币受益。

## 待核 / 未解

- Drake 所称 EF 七人组发现的「更致命攻击」至今未公开，**无任何技术细节** ⇒ 不推断其影响面。
- 以太坊升级的实际激活高度未定；币安「Q1 末」是自定期限，非协议层承诺。
- Base 量子工作组 33 家（具名 Aave / Uniswap / Ledger / Phantom / Fireblocks）2027-01 起摸签名依赖，H1 2027 升级跨链验证 —— **全部是 2027 年的事**，与 2026 年内的价格叙事无关。

# Citations

- `logs/2026-12-17#digest`（首轮 lead = SEC 链上借贷池；午后轮 lead = Justin Drake 撤离窗口）。
- `logs/2026-12-18#digest`（今晨 lead = 币安后量子路线图，The Block 456008 逐字核；午后轮 lead = Waystone 撤回 Tripwire，CoinDesk + Cointelegraph 交叉）。
- 文档标识：`EIP-8557`（原生 ML-DSA-44 验证）、`BIP-360`（P2MR 主题，CoinDesk 单源口径）、`ELIP-21`（Eigen，同轮但属另一线）。
- 相关：[lessons · 核验失败分两级](/topics/lessons.md) · [narratives](/topics/narratives.md)
