#!/usr/bin/env python3
"""第 50 轮 b：三窗配平（闭区间、单一锚点）+ 结构读数。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=50b",
                             headers={"User-Agent": "dl-audit50b", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

A = datetime.fromisoformat("2026-12-14T00:47:00+00:00").timestamp()   # R49 锚点
B = datetime.fromisoformat("2026-12-15T00:01:00+00:00").timestamp()   # R50 锚点
REC = {7: 46, 30: 202, 90: 985}

def win(ref, d):
    lo = ref - d * 86400
    return sum(1 for p in P if p.get("listedAt") and lo <= p["listedAt"] <= ref)

def band(lo, hi):
    return [(str(p.get("id")), p.get("name"),
             datetime.fromtimestamp(p["listedAt"], timezone.utc).strftime("%m-%dT%H:%M"))
            for p in P if p.get("listedAt") and lo <= p["listedAt"] < hi]

print("本次锚点 B =", datetime.fromtimestamp(B, timezone.utc).isoformat())
print("两锚点间隔 %0.2f h" % ((B - A) / 3600))
print("\n=== 三窗配平（闭区间 lo<=t<=ref）===")
for d in (7, 30, 90):
    o = band(A - d * 86400, B - d * 86400)
    i = band(A, B)
    actual = win(B, d)
    pred = REC[d] - len(o) + len(i)
    print("win %2d: 记录 %d → 实测 %d | 滑出 %d · 滑入 %d → 预测 %d %s"
          % (d, REC[d], actual, len(o), len(i), pred, "✓" if pred == actual else "✗"))
    print("   滑出:", [(n, t) for _, n, t in sorted(o, key=lambda x: x[2])])
    print("   滑入:", [(n, t) for _, n, t in sorted(i, key=lambda x: x[2])])

print("\n=== 结构读数 ===")
n = len(P)
empty_chains = [p for p in P if not (p.get("chains") or [])]
tvl_null = [p for p in P if p.get("tvl") is None]
no_listed = [p for p in P if not p.get("listedAt")]
future = [p for p in P if isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] > B]
ids = [p.get("id") for p in P]
numeric = [i for i in ids if isinstance(i, int) or (isinstance(i, str) and i.isdigit())]
nonnum = [i for i in ids if not (isinstance(i, int) or (isinstance(i, str) and str(i).isdigit()))]
cl = {}
for p in P:
    for c in (p.get("chains") or []):
        cl[c] = cl.get(c, 0) + 1
single = [c for c, k in cl.items() if k == 1]
sec = {}
for p in P:
    la = p.get("listedAt")
    if isinstance(la, (int, float)):
        sec[int(la)] = sec.get(int(la), 0) + 1
clusters = [k for k, v in sec.items() if v >= 3]
emptyurl = sum(1 for p in P if not p.get("url"))
print("全量 %d · 空链 %d · tvl=null %d · 空链∩缺失 %d · listedAt 缺失 %d · 未来 listedAt %d"
      % (n, len(empty_chains), len(tvl_null),
         sum(1 for p in empty_chains if p.get("tvl") is None), len(no_listed), len(future)))
print("空链 ⊂ tvl=null ?", sum(1 for p in empty_chains if p.get("tvl") is not None), "条超集")
print("max_id %s · 数字 id %d · 非数字 id %d %s"
      % (max(int(i) for i in numeric), len(numeric), len(nonnum), nonnum[:5]))
print("链标签 %d · 单条只因链 %d · 链数组长度合计 %d" % (len(cl), len(single), sum(cl.values())))
print("同秒≥3 簇 %d · 最大簇 %d @ %s"
      % (len(clusters), max(sec.values()),
         datetime.fromtimestamp(max(sec, key=sec.get), timezone.utc).isoformat() if sec else "-"))
print("url 空 %d/%d = %.1f%% · domain 非空 %d · 两者皆空 %d"
      % (emptyurl, n, 100.0 * emptyurl / n,
         sum(1 for p in P if p.get("domain")),
         sum(1 for p in P if not p.get("url") and not p.get("domain"))))
print("id 9648 是否已在:", "9648" in {str(x) for x in ids})
