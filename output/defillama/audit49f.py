#!/usr/bin/env python3
"""第 49 轮 f：闭区间 lo<=t<=ref 口径，按上轮真实锚点 12-13T00:06Z / 本轮 12-14T00:47Z 重算。"""
import json, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols?_cb=49f"
req = urllib.request.Request(API, headers={"User-Agent": "dl-audit49f", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

def ts(s):
    return datetime.fromisoformat(s).timestamp()

def win(ref, d):
    lo = ref - d * 86400
    return sum(1 for p in P if isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] <= ref)

def band(lo, hi):
    return [(p.get("listedAt"), str(p.get("id")), p.get("name")) for p in P
            if isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] < hi]

A = ts("2026-12-13T00:06:21+00:00")   # 上轮 last_success
B = ts("2026-12-14T00:47:00+00:00")   # 本轮
print("A(上轮)=%s  B(本轮)=%s  间隔 %.2fh" % (
    datetime.fromtimestamp(A, timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
    datetime.fromtimestamp(B, timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), (B - A) / 3600))

PREV = {7: 50, 30: 210, 90: 992}
print("\n%-4s %5s %5s %5s  %s" % ("win", "A重算", "B实测", "记录", "滑出/滑入/校验"))
for d in (7, 30, 90):
    o = band(A - d * 86400, B - d * 86400)
    i = band(A, B)
    exp = win(A, d) - len(o) + len(i)
    ok = "✓" if exp == win(B, d) else "✗"
    print("%-4dd %5d %5d %5d  out=%2d in=%2d → %d %s%s" % (
        d, win(A, d), win(B, d), PREV[d], len(o), len(i), exp, ok,
        "" if PREV[d] == win(B, d) else "  ⚠记录与B实测不符"))
    if d == 7:
        print("     滑出:", [(n, datetime.fromtimestamp(t, timezone.utc).strftime("%m-%d")) for t, _, n in o])
    if d == 30:
        print("     滑出 %d 条, 折日:" % len(o), sorted({datetime.fromtimestamp(t, timezone.utc).strftime("%m-%d") for t, _, n in o}))
    if d == 90:
        print("     滑出 %d 条, 折日:" % len(o), sorted({datetime.fromtimestamp(t, timezone.utc).strftime("%m-%d") for t, _, n in o}))
print("\n滑入(ref A→B, 闭开):", [(n, datetime.fromtimestamp(t, timezone.utc).strftime("%m-%dT%H:%MZ")) for t, _, n in band(A, B)])
