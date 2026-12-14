#!/usr/bin/env python3
"""第 49 轮 g：用闭区间口径复算第 47→48 轮，确认口径稳定。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49g",
                             headers={"User-Agent": "dl-audit49g", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

def ts(s):
    return datetime.fromisoformat(s).timestamp()

def win(ref, d):
    lo = ref - d * 86400
    return sum(1 for p in P if isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] <= ref)

# 第 47 轮锚点 12-12T00:06Z，第 48 轮锚点 12-13T00:06:21Z
A = ts("2026-12-12T00:06:00+00:00")
B = ts("2026-12-13T00:06:21+00:00")
print("R47 记录 47/223/981 → 闭区间按 A 复算:", [win(A, d) for d in (7, 30, 90)])
print("R48 记录 50/210/992 → 闭区间按 B 复算:", [win(B, d) for d in (7, 30, 90)])
