#!/usr/bin/env python3
import json, urllib.request, time, sys
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
NOW = int(datetime.now(timezone.utc).timestamp())

def get(url, nocache=False):
    h = {"User-Agent": "defillama-radar/audit40"}
    if nocache:
        h["Cache-Control"] = "no-cache"
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.loads(r.read().decode()), dict(r.headers)

# cached response
p1, h1 = get(API)
time.sleep(1)
# bypass
p2, h2 = get(API + "?_cb=20261205a", nocache=True)

ids1 = {str(x.get("id")) for x in p1 if isinstance(x, dict)}
ids2 = {str(x.get("id")) for x in p2 if isinstance(x, dict)}
print("CF HIT headers:", {k: h1.get(k) for k in ("etag", "last-modified", "age", "cf-cache-status", "cache-control")})
print("CF MISS headers:", {k: h2.get(k) for k in ("etag", "last-modified", "age", "cf-cache-status", "cache-control")})
print("ids equal:", ids1 == ids2, "only_hit:", sorted(ids1 - ids2)[:5], "only_miss:", sorted(ids2 - ids1)[:5])

# field-level diff
flds = ("name", "chains", "tvl", "category", "listedAt", "parentProtocol", "url")
m1 = {str(x.get("id")): x for x in p1 if isinstance(x, dict)}
m2 = {str(x.get("id")): x for x in p2 if isinstance(x, dict)}
diff = 0
for k in ids1 & ids2:
    for f in flds:
        if m1[k].get(f) != m2[k].get(f):
            diff += 1
            break
print("field-diff entries:", diff)

P = p2

# structural
empty = sum(1 for p in P if not (p.get("chains") or []))
tvn = sum(1 for p in P if p.get("tvl") is None)
lam = sum(1 for p in P if not p.get("listedAt"))
both = sum(1 for p in P if not (p.get("chains") or []) and not p.get("listedAt"))
print("total:", len(P), "empty_chains:", empty, "tvl_null:", tvn, "listedAt_missing:", lam, "empty&noListedAt:", both)

numids = [int(p["id"]) for p in P if str(p.get("id") or "").isdigit()]
nonnum = [str(p.get("id")) for p in P if p.get("id") is not None and not str(p.get("id")).isdigit()]
print("max_id:", max(numids), "numeric:", len(numids), "nonnumeric:", nonnum)
hi = sorted(x for x in numids if x >= 9000)
gaps = [x for x in range(hi[0], max(numids)) if x not in set(numids)]
print(">=9000 gaps:", gaps)

# same-second clusters >=3
from collections import Counter
c = Counter(p.get("listedAt") for p in P if p.get("listedAt"))
cl = {k: v for k, v in c.items() if v >= 3}
print("clusters>=3:", len(cl))
fut = [p.get("name") for p in P if p.get("listedAt") and p["listedAt"] > NOW]
print("future listedAt:", len(fut))

# windows
def win(days, ref):
    lo = ref - days * 86400
    return sum(1 for p in P if p.get("listedAt") and lo <= p["listedAt"] <= ref)

for ref, label in ((NOW, "now"), (NOW - 86400, "now-24h")):
    print("window", label, "7d:", win(7, ref), "30d:", win(30, ref), "90d:", win(90, ref))

# chain hits
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
hits = {c: 0 for c in CHAINS}
for p in P:
    for ch in (p.get("chains") or []):
        if ch in hits:
            hits[ch] += 1
print("chain_hits:", hits)

# new entries (seen first == today)
seen = json.load(open("memory/defillama-seen.json"))
newk = [k for k, v in seen.items() if v.get("first") == datetime.now(timezone.utc).strftime("%Y-%m-%d")]
EXCL = {"CEX", "Chain", "Interface"}
print("\n=== NEW", len(newk), "===")
for k in sorted(newk, key=lambda x: int(x) if x.isdigit() else 0):
    p = m2.get(k) or m1.get(k)
    if p is None:
        print(k, "NOT IN PAYLOAD", seen[k])
        continue
    hit = [c for c in (p.get("chains") or []) if c in CHAINS]
    why = []
    if p.get("parentProtocol"): why.append("parent")
    if p.get("category") in EXCL: why.append("category")
    if not hit:
        why.append("empty" if not (p.get("chains") or []) else "nonwl-chain")
    lt = p.get("listedAt")
    lts = datetime.fromtimestamp(lt, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if lt else None
    print(json.dumps({"id": k, "name": p.get("name"), "chains": p.get("chains"), "hit": hit,
                      "tvl": p.get("tvl"), "category": p.get("category"), "listedAt": lts,
                      "parent": p.get("parentProtocol"), "why": why,
                      "notified": seen[k].get("notified"),
                      "url": p.get("url"), "misrep": p.get("misrepresentedTokens"),
                      "desc": " ".join((p.get("description") or "").split())[:160]},
                     ensure_ascii=False))

# only_seen / only_raw vs seen
seen_ids = set(seen)
print("\nonly_raw:", sorted(ids2 - seen_ids))
print("only_seen:", sorted(seen_ids - ids2))
