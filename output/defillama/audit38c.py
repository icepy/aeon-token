#!/usr/bin/env python3
import json
from collections import defaultdict
from datetime import datetime, timezone

CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]
EXCL = {"CEX", "Chain", "Interface"}
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
seen = json.load(open("memory/defillama-seen.json", encoding="utf-8"))

new = {k: v for k, v in P.items() if k not in seen}
only_seen = sorted(k for k in seen if k not in P)
print("seen=%d 新=%d only_seen=%s" % (len(seen), len(new), only_seen))
print("seen 里 notified 为 None 的条目:",
      sorted([k for k, v in seen.items() if isinstance(v, dict) and v.get("notified") is None]))
print("已报日期分布:", dict(sorted(__import__("collections").Counter(
    str(v.get("notified")) for v in seen.values() if isinstance(v, dict)).items(),
    key=lambda x: -x[1])[:8]))

rows = []
for k, p in new.items():
    pa, cat = p.get("parentProtocol"), p.get("category")
    hit = [c for c in (p.get("chains") or []) if c in CHAINS]
    st = "parent" if pa else ("category" if cat in EXCL else ("chain" if not hit else "OK"))
    la = p.get("listedAt")
    ts = datetime.fromtimestamp(la, timezone.utc).strftime("%m-%dT%H:%M:%SZ") if la else "-"
    rows.append((int(k) if k.isdigit() else 0, k, p.get("name"), ts, la, "/".join(hit) or "[]",
                 p.get("tvl"), cat, pa, st))
rows.sort()
print("\nid | name | listedAt | chains | tvl | cat | parent | bucket")
for _, k, n, ts, la, ch, tvl, cat, pa, st in rows:
    print("%s | %s | %s | %s | %s | %s | %s | %s"
          % (k, n, ts, ch, ("%.2f" % tvl) if tvl is not None else "None", cat, pa or "-", st))

print("\n桶计数:", dict(__import__("collections").Counter(r[9] for r in rows)))
print("\n同秒分组（新增内部）:")
g = defaultdict(list)
for r in rows:
    g[r[4]].append(r[1] + ":" + (r[2] or ""))
for la, v in sorted(g.items()):
    if len(v) >= 2:
        print("  %s n=%d %s" % (la, len(v), v))
print("\n可报集 TVL 合计 = %.2f" % sum(r[6] for r in rows if r[9] == "OK" and r[6]))
print("被挡集 TVL 合计 = %.2f" % sum(r[6] or 0 for r in rows if r[9] != "OK"))
