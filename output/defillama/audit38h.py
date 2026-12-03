#!/usr/bin/env python3
import json
from collections import Counter
from datetime import datetime, timezone
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
EXCL = {"CEX", "Chain", "Interface"}
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
seen = json.load(open("memory/defillama-seen.json", encoding="utf-8"))
newids = [k for k, v in seen.items() if isinstance(v, dict) and v.get("first") == "2026-12-03"]

print("id | name | RAW chains | tvl | cat | parent | bucket")
empt = mism = 0
for k in sorted(newids, key=lambda x: int(x) if x.isdigit() else 0):
    p = P[k]
    raw = p.get("chains") or []
    hit = [c for c in raw if c in CHAINS]
    pa, cat = p.get("parentProtocol"), p.get("category")
    st = "parent" if pa else ("category" if cat in EXCL else ("chain" if not hit else "OK"))
    if not raw:
        empt += 1
    if st == "chain" and raw:
        mism += 1
        print("  ⚠️ 链桶但 raw 非空: %s %s → %s" % (k, p.get("name"), raw))
    print("%s | %s | %s | %s | %s | %s | %s" % (k, p.get("name"), raw or "[]",
          p.get("tvl"), cat, pa or "-", st))
print("\n新增空链 %d · 链桶中真非白名单链 %d · 链桶中真空链 %d"
      % (empt, mism, 3 - mism))
print("桶计数:", dict(Counter(
    ("parent" if P[k].get("parentProtocol") else
     "category" if P[k].get("category") in EXCL else
     "chain" if not [c for c in (P[k].get("chains") or []) if c in CHAINS] else "OK")
    for k in newids)))
