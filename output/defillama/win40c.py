#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205d",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())

def w(ref_iso):
    ref = datetime.fromisoformat(ref_iso).timestamp()
    return [sum(1 for p in P if p.get("listedAt") and ref - d * 86400 <= p["listedAt"] <= ref)
            for d in (7, 30, 90)]

for iso in ("2026-12-04T00:05:00+00:00", "2026-12-04T00:03:00+00:00",
            "2026-12-05T00:03:00+00:00", "2026-12-03T00:03:00+00:00"):
    print(iso, w(iso))

# how many entries have listedAt inside 12-03..12-04 band (round-39 additions window)
lo = datetime.fromisoformat("2026-12-03T16:00:00+00:00").timestamp()
hi = datetime.fromisoformat("2026-12-04T00:10:00+00:00").timestamp()
print("12-03 late band:", [(p.get("name"), datetime.fromtimestamp(p["listedAt"], timezone.utc).strftime("%H:%M"))
      for p in P if p.get("listedAt") and lo <= p["listedAt"] <= hi])
