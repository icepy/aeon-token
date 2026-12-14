#!/usr/bin/env python3
"""第 49 轮 j：扫锚点，找出复现 R47/R48 记录值的参考时刻。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49j",
                             headers={"User-Agent": "dl-audit49j", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

def ts(s):
    return datetime.fromisoformat(s).timestamp()

def win(ref, d):
    lo = ref - d * 86400
    return sum(1 for p in P if isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] <= ref)

R47 = (47, 223, 981)
R48 = (50, 210, 992)
print("找复现 R47 记录的锚点（12-12 前后各 8h，步长 30min）：")
best = []
for m in range(-16, 17):
    ref = ts("2026-12-12T00:00:00+00:00") + m * 1800
    got = tuple(win(ref, d) for d in (7, 30, 90))
    if got == R47:
        best.append((m, ref, got))
for m, ref, got in best:
    print("  ✔ %s %s" % (datetime.fromtimestamp(ref, timezone.utc).isoformat(), got))
if not best:
    print("  无精确命中；打印最接近的 6 个：")
    rows = []
    for m in range(-16, 17):
        ref = ts("2026-12-12T00:00:00+00:00") + m * 1800
        got = tuple(win(ref, d) for d in (7, 30, 90))
        dist = sum(abs(a - b) for a, b in zip(got, R47))
        rows.append((dist, ref, got))
    rows.sort()
    for dist, ref, got in rows[:6]:
        print("   %s %s 距离=%d" % (datetime.fromtimestamp(ref, timezone.utc).isoformat(), got, dist))

print("\n找复现 R48 记录的锚点（12-13 前后各 12h，步长 30min）：")
best = []
for m in range(-24, 25):
    ref = ts("2026-12-13T00:00:00+00:00") + m * 1800
    got = tuple(win(ref, d) for d in (7, 30, 90))
    if got == R48:
        best.append((ref, got))
for ref, got in best:
    print("  ✔ %s %s" % (datetime.fromtimestamp(ref, timezone.utc).isoformat(), got))
if not best:
    print("  无精确命中；打印最接近的 4 个：")
    rows = []
    for m in range(-24, 25):
        ref = ts("2026-12-13T00:00:00+00:00") + m * 1800
        got = tuple(win(ref, d) for d in (7, 30, 90))
        rows.append((sum(abs(a - b) for a, b in zip(got, R48)), ref, got))
    rows.sort()
    for dist, ref, got in rows[:4]:
        print("   %s %s 距离=%d" % (datetime.fromtimestamp(ref, timezone.utc).isoformat(), got, dist))
