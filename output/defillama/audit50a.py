#!/usr/bin/env python3
"""第 50 轮 a：新增 7 条逐条属性 + seen 记录。只读。"""
import json, urllib.request

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=50a",
                             headers={"User-Agent": "dl-audit50a", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

seen = json.load(open("memory/defillama-seen.json", encoding="utf-8"))
by = {str(p.get("id")): p for p in P if isinstance(p, dict) and p.get("id")}

new = ["9641", "9642", "9643", "9644", "9645", "9646", "9647"]
print("=== 新 id 逐条 ===")
for i in new:
    p = by.get(i)
    s = seen.get(i)
    if not p:
        print(i, "不在 payload · seen=", s)
        continue
    print("\n--- %s %s" % (i, p.get("name")))
    print("  seen:", s)
    print("  chains:", p.get("chains"))
    print("  category:", p.get("category"), "| parent:", p.get("parentProtocol"))
    print("  tvl:", p.get("tvl"), "| listedAt:", p.get("listedAt"))
    print("  url:", repr(p.get("url")), "| domain:", repr(p.get("domain")))
    print("  slug:", p.get("slug"), "| address:", p.get("address"))
    print("  desc:", " ".join((p.get("description") or "").split())[:160])
    print("  twitter:", p.get("twitter"), "| audits:", p.get("audits"), "| tags:", p.get("tags"))
    print("  chainTvls:", list((p.get("chainTvls") or {}).keys()))

print("\n=== seen 中 notified is None 计数 ===")
print(sum(1 for v in seen.values() if isinstance(v, dict) and v.get("notified") is None))
print("seen 总数", len(seen), "· payload", len(P))
print("seen 不在 payload:", [k for k in seen if k not in by][:20])
print("payload 不在 seen:", [k for k in by if k not in seen][:20])
