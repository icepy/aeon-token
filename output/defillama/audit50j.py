#!/usr/bin/env python3
"""第 50 轮 j：白名单链槽位净迁移归因尝试。
贡献 +11 / 净变 +3 ⇒ 老条目丢 8 个白名单槽、同时非白名单槽净 +10。
测试假设：某些条目 chains 被改写成非白名单链，但 chainTvls 仍留白名单键。只读。
"""
import json, urllib.request

CH = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance",
      "Optimism", "Hyperliquid L1", "Robinhood Chain"]
NEW = {"9641", "9642", "9643", "9644", "9645", "9646", "9647"}

req = urllib.request.Request("https://api.llama.fi/protocols", headers={"User-Agent": "dl-audit50j"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))

print("=== 每条链：chainTvls 有非零量但 chains 缺该槽 ===")
for c in CH:
    rows = []
    for p in P:
        chs = p.get("chains") or []
        if c in chs:
            continue
        tv = p.get("chainTvls") or {}
        v = tv.get(c)
        if isinstance(v, (int, float)) and v != 0:
            rows.append((str(p.get("id")), p.get("name"), v, chs[:3]))
    print("  %-16s %3d 条" % (c, len(rows)))
    for i, n, v, chs in rows[:4]:
        print("      %-6s %-24s tvl[%s]=%.2f chains=%s" % (i, n, c, v, chs))

print("\n=== 7 条新增之外，chains 含 ≥3 条白名单链的条目数（改写敏感群体）===")
cot = [p for p in P if len([c for c in (p.get("chains") or []) if c in CH]) >= 3
       and str(p.get("id")) not in NEW]
print("  共", len(cot))
for p in sorted(cot, key=lambda x: -(x.get("listedAt") or 0))[:8]:
    print("  %-6s %-26s %s" % (p.get("id"), p.get("name"), p.get("chains")))

print("\n=== 非白名单链槽位：新增贡献 2（Elysium Kinetiq / Starknet），实变需 +12 ===")
from collections import Counter
c = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        c[ch] += 1
print("  Elysium Kinetiq", c.get("Elysium Kinetiq"), "· Starknet", c.get("Starknet"))
print("  链标签总数", len(c), "· 槽位总数", sum(c.values()))
print("\n  === 只有 1 条的链名（新增/改名敏感）===")
print(" ", sorted([k for k, v in c.items() if v == 1])[:40])
