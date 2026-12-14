#!/usr/bin/env python3
"""第 49 轮 e：确定上轮记录值的参考时刻（now 口径 vs now−24h 口径）。只读，输出短。"""
import json, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
req = urllib.request.Request(API, headers={"User-Agent": "dl-audit49e"})
with urllib.request.urlopen(req, timeout=60) as r:
    pay = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in pay if isinstance(p, dict) and p.get("id")}
ts = [(p["listedAt"], str(p.get("id")), p.get("name")) for p in by.values()
      if isinstance(p.get("listedAt"), (int, float))]
ts.sort()

def count(hi, days):
    lo = hi - days * 86400
    return sum(1 for t, _, _ in ts if lo < t <= hi)

def between(lo, hi):
    return [(t, i, n) for t, i, n in ts if lo < t <= hi]

def iso(s):
    return datetime.fromtimestamp(s, tz=timezone.utc).strftime("%m-%dT%H:%M:%SZ")

# 上轮 last_success 12-13T00:06:21Z（heartbeat 记录）
for label, hi in (("上轮 now   12-13T00:06Z", 1796861181.0),
                  ("上轮 now−24h 12-12T00:06Z", 1796861181.0 - 86400),
                  ("本轮 now−24h 12-13T00:48Z", 1796861181.0 + 2519),
                  ("本轮 now   12-14T00:48Z", 1796861181.0 + 2519 + 86400)):
    print("%-26s 7d=%d 30d=%d 90d=%d" % (label, count(hi, 7), count(hi, 30), count(hi, 90)))

print("\n上轮 now 与 本轮 now−24h 之间的 42 分钟边界带是否有条目:")
probe = 1796861181.0 + 2519
for days in (7, 30, 90):
    band = between(probe - days * 86400, 1796861181.0 - days * 86400)
    print("  %dd 低界带 (-%s) 条数=%d %s" % (days, "42min", len(band),
          [(iso(t), i, n) for t, i, n in band]))
