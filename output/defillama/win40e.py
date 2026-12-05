#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205f",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())

ref = datetime.fromisoformat("2026-12-04T00:03:00+00:00").timestamp()
lo = ref - 7 * 86400
rows = [(p.get("id"), p.get("name"), p.get("listedAt")) for p in P
        if p.get("listedAt") and lo <= p["listedAt"] <= ref]
print("7d@12-04T00:03 count:", len(rows))

# midnight-precision backfill detection
mid = [(p.get("id"), p.get("name")) for p in P
       if p.get("listedAt") and p["listedAt"] % 86400 == 0]
print("listedAt exactly midnight:", len(mid), mid[:10])

# seconds==0 within recent 10d (suspicious coarseness)
sec0 = [(p.get("id"), p.get("name"), datetime.fromtimestamp(p["listedAt"], timezone.utc).isoformat())
        for p in P if p.get("listedAt") and p["listedAt"] > ref - 10 * 86400 and p["listedAt"] % 86400 == 0]
print("midnight in last 10d:", sec0)
