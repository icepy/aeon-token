#!/usr/bin/env python3
"""第 49 轮 h：单锚点、两种边界口径一次性定死本轮读数。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49h",
                             headers={"User-Agent": "dl-audit49h", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

def ts(s):
    return datetime.fromisoformat(s).timestamp()

B = ts("2026-12-14T00:47:00+00:00")
print("B epoch = %.0f  lang = %s" % (B, datetime.fromtimestamp(B, timezone.utc).isoformat()))

for d in (7, 30, 90):
    lo = B - d * 86400
    closed = sum(1 for p in P if isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] <= B)
    opened = sum(1 for p in P if isinstance(p.get("listedAt"), (int, float)) and lo < p["listedAt"] <= B)
    at_lo = [(str(p.get("id")), p.get("name")) for p in P
             if isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] == lo]
    print("%-4dd 闭=%-4d 开=%-4d 低界上恰有 %d 条 %s  低界=%s"
          % (d, closed, opened, len(at_lo), at_lo[:5],
             datetime.fromtimestamp(lo, timezone.utc).strftime("%m-%dT%H:%M:%SZ")))
