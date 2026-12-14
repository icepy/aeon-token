#!/usr/bin/env python3
"""第 49 轮 i：url/domain 结构读数、9640 字段、parent 解析。只读。"""
import json, urllib.request

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49i",
                             headers={"User-Agent": "dl-audit49i", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in P if isinstance(p, dict) and p.get("id")}

print("=== 字段存在性 ===")
print("含 'domain' 键的条目数:", sum(1 for p in P if "domain" in p))
print("domain 非空:", sum(1 for p in P if p.get("domain")))
print("url 非空:", sum(1 for p in P if p.get("url")))
print("url 空:", sum(1 for p in P if not p.get("url")))
print("url空 & domain非空:", sum(1 for p in P if not p.get("url") and p.get("domain")))
print("url空 & domain空:", sum(1 for p in P if not p.get("url") and not p.get("domain")))

print("\n=== 9640 全字段 ===")
p = by["9640"]
for k in ("id", "name", "slug", "category", "chains", "tvl", "parentProtocol",
          "listedAt", "url", "domain", "twitter", "github", "audits",
          "misrepresentedTokens", "wrongLiquidity"):
    v = p.get(k, "<缺>")
    if k == "description":
        v = (v or "")[:160]
    print("  %-24s %s" % (k, v))
print("  description:", " ".join((p.get("description") or "").split())[:260])

print("\n=== parent#backpack 解析 ===")
cands = [(str(q.get("id")), q.get("name"), q.get("slug")) for q in P
         if "backpack" in str(q.get("slug") or "").lower()
         or "backpack" in str(q.get("name") or "").lower()]
for c in cands:
    print("  ", c)
print("\n=== 9641 是否缺席 / max id ===")
print("9641 in payload:", "9641" in by)
print("max id:", max(by, key=lambda x: int(x)))
