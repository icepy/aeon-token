#!/usr/bin/env python3
"""第 38 轮审计：CF 双取 + 结构读数。只读。"""
import json, urllib.request
from collections import Counter
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]


def get(url, extra=None):
    h = {"User-Agent": "defillama-radar-audit/dl-v1"}
    if extra:
        h.update(extra)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
        hdr = dict(r.headers)
    return json.loads(body.decode()), hdr


a, ha = get(API)
print("A cf=%s age=%s etag=%s lm=%s" % (ha.get("cf-cache-status"), ha.get("Age"),
                                        ha.get("ETag"), ha.get("Last-Modified")))
b, hb = get(API + "?_cb=20261203a", {"Cache-Control": "no-cache"})
print("B cf=%s age=%s etag=%s lm=%s" % (hb.get("cf-cache-status"), hb.get("Age"),
                                        hb.get("ETag"), hb.get("Last-Modified")))

ia = {str(p.get("id")): p for p in a if isinstance(p, dict) and p.get("id") is not None}
ib = {str(p.get("id")): p for p in b if isinstance(p, dict) and p.get("id") is not None}
print("lenA=%d lenB=%d onlyA=%s onlyB=%s" % (len(ia), len(ib),
                                             sorted(set(ia) - set(ib))[:10],
                                             sorted(set(ib) - set(ia))[:10]))
diffs = Counter()
for k in set(ia) & set(ib):
    for f in ["tvl", "chains", "category", "parentProtocol", "listedAt", "name", "url"]:
        if ia[k].get(f) != ib[k].get(f):
            diffs[f] += 1
print("字段差异:", dict(diffs) or "0 条")

P = ib if len(ib) >= len(ia) else ia
json.dump(P, open("/tmp/p38.json", "w"), ensure_ascii=False)
print("权威 payload → /tmp/p38.json (%d)" % len(P))
