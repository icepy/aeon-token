#!/usr/bin/env python3
"""第 50 轮 e：新增 parent 族的兄弟条目；Elysium 链名；url/domain 次序。只读。"""
import json, urllib.request

req = urllib.request.Request("https://api.llama.fi/protocols", headers={"User-Agent": "dl-audit50e"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))

PAR = {"parent#kalos", "parent#qubyt", "parent#doggy-diamondz"}
print("=== 新增 parent 的全部子条目 ===")
for par in sorted(PAR):
    kids = [p for p in P if p.get("parentProtocol") == par]
    kids.sort(key=lambda p: p.get("id") or 0)
    print("\n%s  共 %d 条" % (par, len(kids)))
    for p in kids:
        print("  %-6s %-26s chains=%-58s tvl=%s"
              % (p.get("id"), p.get("name"), str(p.get("chains")), p.get("tvl")))

print("\n=== Elysium 相关链名 ===")
from collections import Counter
c = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        if "elysium" in ch.lower() or "kinetiq" in ch.lower():
            c[ch] += 1
print(" ", dict(c))

print("\n=== 含 elysium 地址但 chains 不含 Elysium 的条目 ===")
e = [p for p in P if str(p.get("address") or "").lower().startswith("elysium:")]
print("  elysium 地址条目 %d · 其中 chains 空 %d"
      % (len(e), sum(1 for p in e if not p.get("chains"))))
for p in e[:8]:
    print("   ", p.get("id"), p.get("name"), p.get("chains"))

print("\n=== 近 3 日登记条目的 url/domain 组合 ===")
import datetime as dt
now = dt.datetime.now(dt.timezone.utc).timestamp()
for lo, hi in ((0, 1), (1, 2), (2, 3)):
    g = [p for p in P if isinstance(p.get("listedAt"), (int, float))
         and lo * 86400 <= now - p["listedAt"] < hi * 86400]
    both = sum(1 for p in g if p.get("url") and p.get("domain"))
    onlyu = sum(1 for p in g if p.get("url") and not p.get("domain"))
    onlyd = sum(1 for p in g if p.get("domain") and not p.get("url"))
    none = sum(1 for p in g if not p.get("url") and not p.get("domain"))
    print("  %d–%dd 共%2d · 两者都有 %d · 只 url %d · 只 domain %d · 都无 %d"
          % (lo, hi, len(g), both, onlyu, onlyd, none))
