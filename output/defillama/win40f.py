#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205g",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())

def ts(s):
    return datetime.fromisoformat(s).timestamp()

def win(ref, d):
    lo = ref - d * 86400
    return sum(1 for p in P if p.get("listedAt") and lo <= p["listedAt"] <= ref)

def band(lo, hi):
    return [(p.get("name"), datetime.fromtimestamp(p["listedAt"], timezone.utc).strftime("%m-%dT%H:%M"))
            for p in P if p.get("listedAt") and lo <= p["listedAt"] < hi]

# round 39 ran 2026-12-04T00:05Z -> now-24h ref = 12-03T00:05
A = ts("2026-12-03T00:05:00+00:00")
# today's run 2026-12-05T00:03Z -> now-24h ref = 12-04T00:03
B = ts("2026-12-04T00:03:00+00:00")

for label, ref in (("R39 now-24h (12-03T00:05)", A), ("R40 now-24h (12-04T00:03)", B)):
    print(label, [win(ref, d) for d in (7, 30, 90)])

print("\nslide between A and B (%0.1f h):" % ((B - A) / 3600))
for d in (7, 30, 90):
    o = band(A - d * 86400, B - d * 86400)
    i = band(A, B)
    print("win %2d: out=%2d in=%2d  -> expect %d" %
          (d, len(o), len(i), win(A, d) - len(o) + len(i)), "| actual", win(B, d))
    if d == 30:
        print("   out30:", [n for n, _ in o])
    print("   in:", [n for n, _ in i])
