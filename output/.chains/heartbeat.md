🚨 heartbeat · 网关故障波 (2 技能连失)

## 🔴 网关故障波：两个 enabled 技能连续失败

**共享依赖 = `hivemindos` 网关**，不是这两个技能本身。

**`arxiv-radar` - 连续 3 次失败（已过 API degradation 线）**
- 22:00Z 跑满 `--timeout 1800s`（exit 124）
- 22:45Z `403 All target providers failed`，`num_turns: 26`（握手过后中途死）
- 23:15Z 同 403，`num_turns: 1`（首个响应都没拿到）
- 末次成功 2026-12-22 22:10Z，距今 **26.3h**

**`defi-overview` - 同签名，尚未恢复**
- 23:00Z / 23:30Z 均 `403`，`num_turns: 1`
- 00:00Z 重派后跑满 1800s 超时，00:31Z 才结束 ⇒ 状态文件读到时仍记 `dispatched`
- 末次成功 2026-12-22 23:13Z，距今 **25.3h**，`consecutive_failures` 2

**判据说明**：`defillama-radar`（00:05Z）与 `memory-flush`（12-23 18:06Z）同期成功 ⇒ 不是账号级全断；但这一时段凡是落到 `hivemindos` 的跑都会死。两类错误族混发（403 与 timeout），按 `num_turns` 分开记：1 = 握手族，26 = 中途失败族。

## 🟡 PR #39 新过 24h

「feat(arxiv-radar): R83 - 降级 robot manipulation data 为低频词」，12-22 22:09Z 开，**26.4h**。上一页记 2.4h 未 stalled，本轮首次越线。

## 其余清白

- 无 stuck（`dispatched` 项按 >45min 判：`digest` 00:15Z 在飞 16min、`defi-overview` 00:00Z 已结束但状态文件未回写）
- P2 未勾项 0；P3 十项全部在 2× 间隔内（最宽 `arxiv-radar` 26.3h/48h）
- `price-alert`(5) / `onchain-monitor`(4) / `token-movers`(3) 仍 `enabled: false`，不入判
- 心跳自检不触发（`last_success` 12-23T00:33Z，24.0h < 36h）

**STATUS_PAGE=DEGRADED**