#!/usr/bin/env python3
"""第 49 轮 d：按两个参考时刻重算三窗，逐条列出滑入/滑出。只读。"""
import json, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
req = urllib.request.Request(API, headers={"User-Agent": "dl-audit49d"})
with urllib.request.urlopen(req, timeout=60) as r:
    pay = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in pay if isinstance(p, dict) and p.get("id")}

def iso(t):
    return datetime.fromtimestamp(t, tz=timezone.utc).isoformat()

def count(lo, hi):
    return sum(1 for p in by.values()
               if isinstance(p.get("listedAt"), (int, float)) and lo < p["listedAt"] <= hi)

def members(lo, hi):
    return sorted([(p["listedAt"], str(p.get("id")), p.get("name")) for p in by.values()
                   if isinstance(p.get("listedAt"), (int, float)) and lo < p["listedAt"] <= hi])

now = datetime.now(timezone.utc).timestamp()
ref_now = now - 86400
ref_prev = ref_now - 86400

print("ref_now  = %s" % iso(ref_now))
print("ref_prev = %s (假定上轮 ref 恰早 24h)" % iso(ref_prev))
print("本轮 9640 listedAt = %s" % iso(by["9640"]["listedAt"]))

for label, days, prevrec in (("7d", 7, 50), ("30d", 30, 210), ("90d", 90, 992)):
    c_now = count(ref_now - days * 86400, ref_now)
    c_prev = count(ref_prev - days * 86400, ref_prev)
    print("\n--- %s --- 记录值(上轮) %d · 按上轮ref重算 %d · 按本轮ref %d · 净差 %+d"
          % (label, prevrec, c_prev, c_now, c_now - prevrec))
    slid_in = [(t, i, n) for t, i, n in members(ref_prev - days * 86400, ref_prev)
               if t > ref_prev - days * 86400]
    # 滑入 = (ref_prev, ref_now] 内登记的
    ins = members(ref_prev, ref_now)
    outs = members(ref_prev - days * 86400, ref_now - days * 86400)
    print("  滑入 (ref_prev, ref_now] %d 条:" % len(ins))
    for t, i, n in ins:
        print("     %s %-6s %-26s" % (iso(t), i, n))
    print("  滑出 (prev_lo, now_lo] %d 条:" % len(outs))
    for t, i, n in outs:
        print("     %s %-6s %-26s" % (iso(t), i, n))
    print("  校验: %d − %d + %d = %d %s"
          % (prevrec, len(outs), len(ins), prevrec - len(outs) + len(ins),
             "✓" if prevrec - len(outs) + len(ins) == c_now else "✗"))
