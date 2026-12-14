#!/usr/bin/env python3
"""第 49 轮 m：url 回填分龄 + Robinhood 链名变体。只读。"""
import json, urllib.request
from datetime import datetime, timezone
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49m",
                             headers={"User-Agent": "dl-audit49m", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

now = datetime.now(timezone.utc).timestamp()
bk = [(0, 1), (1, 2), (2, 4), (4, 7), (7, 10), (10, 15), (15, 21), (21, 30),
      (30, 60), (60, 120), (120, 365)]
print("=== url 空（按登记龄）===")
for lo, hi in bk:
    grp = [p for p in P if isinstance(p.get("listedAt"), (int, float))
           and lo * 86400 <= now - p["listedAt"] < hi * 86400]
    e = sum(1 for p in grp if not p.get("url"))
    print("  %3d–%3dd  %4d/%4d = %5.1f%%" % (lo, hi, e, len(grp), 100.0 * e / len(grp) if grp else 0))
old = [p for p in P if isinstance(p.get("listedAt"), (int, float)) and now - p["listedAt"] >= 365 * 86400]
print("  365d+     %4d/%4d = %5.1f%%  (R48 记 2936/5637 = 52.1%%)"
      % (sum(1 for p in old if not p.get("url")), len(old),
         100.0 * sum(1 for p in old if not p.get("url")) / len(old)))

print("\n=== 近 3 天新增的 url 填充率 ===")
for lo, hi in ((0, 1), (1, 2), (2, 3)):
    grp = [p for p in P if isinstance(p.get("listedAt"), (int, float))
           and lo * 86400 <= now - p["listedAt"] < hi * 86400]
    filled = sum(1 for p in grp if p.get("url"))
    print("  %d–%dd: 共 %d, 有 url %d, 有 domain %d"
          % (lo, hi, len(grp), filled, sum(1 for p in grp if p.get("domain"))))
    for p in grp[:8]:
        print("     %-30s url=%s domain=%s" % (p.get("name"), (p.get("url") or "—")[:40], (p.get("domain") or "—")[:34]))

print("\n=== 含 robinhood 的链名 ===")
c = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        if "robinhood" in ch.lower():
            c[ch] += 1
print(" ", dict(c))
print("  Robinhood Chain 成员数 =", c.get("Robinhood Chain", 0))
