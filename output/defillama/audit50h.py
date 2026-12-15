#!/usr/bin/env python3
"""第 50 轮 h：链标签全景 + 老条目链槽净变分解（−8 白名单 / +10 非白名单）。只读。"""
import json, urllib.request
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols", headers={"User-Agent": "dl-audit50h"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))

c = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        c[ch] += 1

print("=== chain 标签总数 %d · 槽位总数 %d ===" % (len(c), sum(c.values())))
print("前 30 名:")
for ch, k in c.most_common(30):
    print("  %-28s %d" % (ch, k))

print("\n=== 成员 1–3 的链名（改名嫌疑区）===")
for ch, k in sorted(c.items(), key=lambda x: x[1]):
    if k <= 3:
        print("  %-34s %d" % (ch, k))
