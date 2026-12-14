#!/usr/bin/env python3
"""第 49 轮 k：对齐历史结构指标定义（链标签=distinct 链名、单条只因链），并核 url 回填。只读。"""
import json, urllib.request
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49k",
                             headers={"User-Agent": "dl-audit49k", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]

names = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        names[ch] += 1
print("distinct 链名 =", len(names), " (R48 记 528)")

# 「单条只因链」候选定义
only_one = [p for p in P if len(p.get("chains") or []) == 1]
print("chains 长度恰 1 =", len(only_one), " (R48 记 145)")
wl_only_one = [p for p in only_one if p["chains"][0] in CHAINS]
print("恰1 且该链在白名单 =", len(wl_only_one))
nonwl_only_one = [p for p in only_one if p["chains"][0] not in CHAINS]
print("恰1 且该链不在白名单 =", len(nonwl_only_one))

# 链标签总数（另一义）
print("链数组长度合计 =", sum(len(p.get("chains") or []) for p in P))

print("\n同秒 >=3 簇:")
ts = Counter(p["listedAt"] for p in P if isinstance(p.get("listedAt"), (int, float)))
clusters = {t: c for t, c in ts.items() if c >= 3}
print("  簇数 =", len(clusters), " 最大 =", max(clusters.values()) if clusters else 0)

print("\n=== url/domain 现状 vs R48 记录 ===")
print("url 空 %d (R48 4101) · domain 非空 %d (R48 456) · 两者皆空 %d (R48 3645)"
      % (sum(1 for p in P if not p.get("url")), sum(1 for p in P if p.get("domain")),
         sum(1 for p in P if not p.get("url") and not p.get("domain"))))
print("url 空且 domain 非空 %d (R48 456 中 url空 456) " % sum(1 for p in P if not p.get("url") and p.get("domain")))
print("全量 %d (R48 9241)" % len(P))
