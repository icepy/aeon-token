#!/usr/bin/env python3
"""第 50 轮 i：url 空率分龄复算（与 R49 逐格对）。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols", headers={"User-Agent": "dl-audit50i"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))

now = datetime.now(timezone.utc).timestamp()
BK = [(0, 1), (1, 2), (2, 4), (4, 7), (7, 10), (10, 15), (15, 21), (21, 30),
      (30, 60), (60, 120), (120, 365)]
print("=== url 空率分龄（本轮）===")
for lo, hi in BK:
    g = [p for p in P if isinstance(p.get("listedAt"), (int, float))
         and lo * 86400 <= now - p["listedAt"] < hi * 86400]
    e = sum(1 for p in g if not p.get("url"))
    print("  %3d–%3dd  %4d/%4d = %5.1f%%" % (lo, hi, e, len(g), 100.0 * e / len(g) if g else 0))
old = [p for p in P if isinstance(p.get("listedAt"), (int, float)) and now - p["listedAt"] >= 365 * 86400]
eo = sum(1 for p in old if not p.get("url"))
print("  365d+     %4d/%4d = %5.1f%%   (R49 记 2936/5637 = 52.1%%)"
      % (eo, len(old), 100.0 * eo / len(old) if old else 0))

print("\n=== url 空 / domain 非空 / 两者皆空 ===")
u = sum(1 for p in P if not p.get("url"))
d = sum(1 for p in P if p.get("domain"))
b = sum(1 for p in P if not p.get("url") and not p.get("domain"))
print("  url 空 %d (R49 4056) · domain 非空 %d (R49 466) · 两者皆空 %d (R49 3639)" % (u, d, b))
