#!/usr/bin/env python3
import json, urllib.request
from datetime import datetime, timezone
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=20261205b",
                             headers={"User-Agent": "dl-audit", "Cache-Control": "no-cache"})
P = json.loads(urllib.request.urlopen(req, timeout=45).read())
NOW = int(datetime.now(timezone.utc).timestamp())
print("NOW", datetime.fromtimestamp(NOW, timezone.utc).isoformat())
for off in (0, 3600, 86400, 86400 + 3600, 2 * 86400):
    ref = NOW - off
    out = []
    for d in (7, 30, 90):
        lo = ref - d * 86400
        out.append(sum(1 for p in P if p.get("listedAt") and lo <= p["listedAt"] <= ref))
    print("%s (now-%dh)" % (datetime.fromtimestamp(ref, timezone.utc).strftime("%m-%dT%H:%M"), off // 3600), out)

c = Counter()
for p in P:
    t = p.get("listedAt")
    if t and NOW - 14 * 86400 <= t <= NOW:
        c[datetime.fromtimestamp(t, timezone.utc).strftime("%m-%d")] += 1
print("daily last14:", sorted(c.items()))
