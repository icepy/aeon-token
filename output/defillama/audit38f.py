#!/usr/bin/env python3
import json
from datetime import datetime, timezone
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
items = list(P.values())
now = int(datetime.now(timezone.utc).timestamp())
print("now =", datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
def w(ref, lo, hi):
    return len([p for p in items if p.get("listedAt") and lo <= (ref - int(p["listedAt"])) < hi])
for back in (0, 12, 24, 30):
    ref = now - back * 3600
    print("若参考时刻 = now-%2dh: 7d=%d 30d=%d 90d=%d"
          % (back, w(ref, 0, 7 * 86400), w(ref, 0, 30 * 86400), w(ref, 0, 90 * 86400)))
