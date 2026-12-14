#!/usr/bin/env python3
"""第 49 轮 n：Robinhood Chain −1 归属；Solana +2 / Binance +1 归属。只读。"""
import json, urllib.request

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49n",
                             headers={"User-Agent": "dl-audit49n", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in P if isinstance(p, dict) and p.get("id")}

# 9640 无链，新增贡献 0。找出「地址在 robinhood 但 chains 已不含 Robinhood Chain」的条目
print("=== address 前缀 robinhood 但 chains 不含 Robinhood Chain ===")
n = 0
for p in P:
    a = str(p.get("address") or "")
    chs = p.get("chains") or []
    if a.lower().startswith("robinhood") and "Robinhood Chain" not in chs:
        n += 1
        print("  id=%-6s %-30s chains=%s tvl=%s" % (p.get("id"), p.get("name"), chs, p.get("tvl")))
print("  合计", n)

print("\n=== 最新登记且 chains 含 Robinhood Chain 的前 3 条（应为 9635 goton 起）===")
rh = [p for p in P if "Robinhood Chain" in (p.get("chains") or [])]
rh.sort(key=lambda p: p.get("listedAt") or 0, reverse=True)
for p in rh[:3]:
    print("  %-6s %-30s %s" % (p.get("id"), p.get("name"), p.get("listedAt")))

print("\n=== chainTvls 含 Robinhood 键的条目数 ===")
k = sum(1 for p in P if any("robinhood" in str(x).lower() for x in (p.get("chainTvls") or {})))
print("  ", k)

print("\n=== 链活跃度：Solana/Binance/Robinhood 各自 tvl 非空条数 ===")
for c in ("Solana", "Binance", "Robinhood Chain"):
    m = [p for p in P if c in (p.get("chains") or [])]
    print("  %-16s 成员 %d · tvl 非空 %d · tvl 求和 %.0f"
          % (c, len(m), sum(1 for p in m if p.get("tvl")), sum((p.get("tvl") or 0) for p in m)))
