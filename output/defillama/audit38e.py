#!/usr/bin/env python3
import json
from datetime import datetime, timezone
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
items = list(P.values())
now = int(datetime.now(timezone.utc).timestamp())
d = {}
for p in items:
    la = p.get("listedAt")
    if not la:
        continue
    k = (now - int(la)) // 86400
    if 25 <= k <= 35 or 85 <= k <= 95:
        d[int(k)] = d.get(int(k), 0) + 1
print("day29-31:", {k: d.get(k, 0) for k in range(28, 32)})
print("day89-91:", {k: d.get(k, 0) for k in range(88, 92)})
def w(lo, hi):
    return len([p for p in items if p.get("listedAt") and lo <= (now - int(p["listedAt"])) < hi])
print("7d=%d 30d=%d 90d=%d" % (w(0, 7*86400), w(0, 30*86400), w(0, 90*86400)))
print("7d 配平: 40 + 21 - %d = %d" % (d.get(7, 0), 40 + 21 - d.get(7, 0)))
print("30d 配平: 242 + 21 - %d = %d" % (d.get(30, 0), 242 + 21 - d.get(30, 0)))
print("90d 配平: 983 + 21 - %d = %d" % (d.get(90, 0), 983 + 21 - d.get(90, 0)))
