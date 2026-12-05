#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205e",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())
now = datetime.fromisoformat("2026-12-05T00:03:00+00:00").timestamp()

def band(lo, hi):
    return sorted((p.get("name"), datetime.fromtimestamp(p["listedAt"], timezone.utc).strftime("%m-%dT%H:%M"))
                  for p in P if p.get("listedAt") and lo <= p["listedAt"] < hi)

# slide-out for 7d / 30d / 90d at [now-24h, now)
for d in (7, 30, 90):
    out_lo = now - 86400 - d * 86400
    out_hi = now - d * 86400
    ins_lo, ins_hi = now - 86400, now
    o = band(out_lo, out_hi)
    i = band(ins_lo, ins_hi)
    print("win", d, "out", len(o), "in", len(i), "| in:", [n for n, _ in i])
    if d == 30:
        print("    out30:", [n for n, _ in o])
