#!/usr/bin/env python3
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone

CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]
EXCL = {"CEX", "Chain", "Interface"}
TODAY = "2026-12-03"
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
seen = json.load(open("memory/defillama-seen.json", encoding="utf-8"))

newids = [k for k, v in seen.items() if isinstance(v, dict) and v.get("first") == TODAY]
print("本轮入库 %d 条: %s" % (len(newids), sorted(newids, key=lambda x: int(x) if x.isdigit() else 0)))

rows = []
for k in newids:
    p = P.get(k)
    if not p:
        print("  !! %s 不在 payload" % k)
        continue
    pa, cat = p.get("parentProtocol"), p.get("category")
    hit = [c for c in (p.get("chains") or []) if c in CHAINS]
    st = "parent" if pa else ("category" if cat in EXCL else ("chain" if not hit else "OK"))
    la = p.get("listedAt")
    ts = datetime.fromtimestamp(la, timezone.utc).strftime("%m-%dT%H:%M:%SZ") if la else "-"
    rows.append((int(k) if k.isdigit() else 0, k, p.get("name"), ts, la,
                 "/".join(hit) or "[]", p.get("tvl"), cat, pa or "-", st,
                 p.get("slug"), p.get("description", "")[:100],
                 p.get("misrepresentedTokens")))
rows.sort()
print("\nid | name | listedAt | chains | tvl | cat | parent | bucket")
for r in rows:
    print("%s | %s | %s | %s | %s | %s | %s | %s"
          % (r[1], r[2], r[3], r[5], ("%.2f" % r[6]) if r[6] is not None else "None",
             r[7], r[8], r[9]))

print("\n桶计数:", dict(Counter(r[9] for r in rows)))
print("可报集 TVL 合计 = %.2f" % sum(r[6] or 0 for r in rows if r[9] == "OK"))
print("被挡集 TVL 合计 = %.2f" % sum(r[6] or 0 for r in rows if r[9] != "OK"))

print("\n同秒分组（≥2）:")
g = defaultdict(list)
for r in rows:
    g[r[4]].append(r[2])
for la, v in sorted(g.items(), key=lambda x: x[0] or 0):
    if len(v) >= 2:
        print("  %s n=%d %s" % (la, len(v), v))

print("\n可报明细:")
for r in rows:
    if r[9] == "OK":
        print("  %s %s | slug=%s | misrep=%s | %s" % (r[1], r[2], r[10], r[12], r[11]))
