#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone, timedelta

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205c",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())

# slide-out day counts needed to close three windows
# 7d: ref 12-03T00:03 -> 12-04T00:03, slide out [11-26T00:03,11-27T00:03], slide in [12-03T00:03,12-04T00:03]
def band(lo_iso, hi_iso):
    lo = datetime.fromisoformat(lo_iso).timestamp()
    hi = datetime.fromisoformat(hi_iso).timestamp()
    rows = [(p.get("name"), p.get("listedAt")) for p in P if p.get("listedAt") and lo <= p["listedAt"] < hi]
    return rows

for lo, hi, tag in (("2026-11-26T00:03:00+00:00", "2026-11-27T00:03:00+00:00", "7d out"),
                    ("2026-12-03T00:03:00+00:00", "2026-12-04T00:03:00+00:00", "in (all)"),
                    ("2026-11-03T00:03:00+00:00", "2026-11-04T00:03:00+00:00", "30d out"),
                    ("2026-09-04T00:03:00+00:00", "2026-09-05T00:03:00+00:00", "90d out")):
    r = band(lo, hi)
    print(tag, len(r), [n for n, _ in r][:12])

# which chains did the new entries add
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "Optimism",
          "Hyperliquid L1", "Robinhood Chain"]
new = ["9572", "9573", "9574", "9575", "9576", "9577", "9578", "9579", "9580"]
m = {str(p.get("id")): p for p in P if isinstance(p, dict)}
for k in new:
    print(k, m[k].get("name"), m[k].get("chains"))
