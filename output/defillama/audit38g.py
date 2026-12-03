#!/usr/bin/env python3
import json
from datetime import datetime, timezone
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
items = list(P.values())
now = int(datetime.now(timezone.utc).timestamp())
cnt = {}
for p in items:
    la = p.get("listedAt")
    if not la:
        continue
    k = int((now - int(la)) // 86400)
    if 0 <= k <= 95:
        cnt[k] = cnt.get(k, 0) + 1
print("day buckets 5-9:", {k: cnt.get(k, 0) for k in range(5, 10)})
print("7d 内部合计 (0..6):", sum(cnt.get(k, 0) for k in range(7)))
print("全部 0..6 = %d, +d7=%d" % (sum(cnt.get(k, 0) for k in range(7)), cnt.get(7, 0)))

# 用「上轮参考时刻 = 24h 前」精确算滑出
ref = now - 86400
def n_in(lo, hi, r):
    return len([p for p in items if p.get("listedAt") and lo <= (r - int(p["listedAt"])) < hi])
print("prev(now-24h) 7d=%d 30d=%d 90d=%d" % (n_in(0, 7*86400, ref), n_in(0, 30*86400, ref), n_in(0, 90*86400, ref)))
print("now           7d=%d 30d=%d 90d=%d" % (n_in(0, 7*86400, now), n_in(0, 30*86400, now), n_in(0, 90*86400, now)))
