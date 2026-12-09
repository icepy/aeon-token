#!/usr/bin/env python3
# 第 44 轮审计（只读；不改 memory/）
import json, urllib.request, time, calendar
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
UA = {"User-Agent": "defillama-radar/audit44", "Cache-Control": "no-cache"}

def get(url, ua):
    r = urllib.request.Request(url, headers=ua)
    t0 = time.time()
    with urllib.request.urlopen(r, timeout=60) as f:
        hdr = dict(f.headers)
        body = f.read()
    return json.loads(body.decode()), hdr, time.time() - t0

def show(tag, hdr):
    print(tag, "cf-cache-status=%s" % hdr.get("cf-cache-status"),
          "age=%s" % hdr.get("age"),
          "etag=%s" % (hdr.get("etag") or "")[:24],
          "last-modified=%s" % hdr.get("last-modified"))

p1, h1, d1 = get(API, UA)
show("P1", h1)
p2, h2, d2 = get(API + "?_cb=20261209a", UA)
show("P2", h2)
p3, h3, d3 = get(API + "?_cb=20261209b", UA)
show("P3", h3)

s1 = {str(p.get("id")) for p in p1 if isinstance(p, dict) and p.get("id") is not None}
s2 = {str(p.get("id")) for p in p2 if isinstance(p, dict) and p.get("id") is not None}
s3 = {str(p.get("id")) for p in p3 if isinstance(p, dict) and p.get("id") is not None}
print("len", len(p1), len(p2), len(p3), "ids", len(s1), len(s2), len(s3))
print("p1-p2", sorted(s1 - s2)[:10], "p2-p1", sorted(s2 - s1)[:10])
print("p1-p3", sorted(s1 - s3)[:10], "p3-p1", sorted(s3 - s1)[:10])

# 字段级比较 p1 vs p3
m3 = {str(p.get("id")): p for p in p3 if isinstance(p, dict)}
diffc = 0
for p in p1:
    pid = str(p.get("id"))
    q = m3.get(pid)
    if q is None:
        continue
    if p.get("chains") != q.get("chains") or p.get("tvl") != q.get("tvl") or p.get("parentProtocol") != q.get("parentProtocol"):
        diffc += 1
print("fielddiff p1 vs p3:", diffc)

seen = json.load(open("memory/defillama-seen.json"))
print("seen", len(seen))
only_seen = sorted(set(seen) - s1)
only_raw = sorted(s1 - set(seen))
print("only_seen", only_seen)
print("only_raw", only_raw)

# 可报 5 条详情
out = json.load(open("output/defillama/out.json"))
print("out", len(out))
full = {str(p.get("id")): p for p in p1 if isinstance(p, dict)}
for c in out:
    pid = str(c["id"])
    p = full.get(pid, {})
    la = p.get("listedAt")
    lst = datetime.fromtimestamp(la, timezone.utc).isoformat() if isinstance(la, (int, float)) else la
    print("---", pid, p.get("name"), "|slug", p.get("slug"))
    print("  chains", p.get("chains"), "tvl", p.get("tvl"), "cat", p.get("category"))
    print("  listedAt", la, lst, "parent", p.get("parentProtocol"), "url", p.get("url"))
    print("  misrep", p.get("misrepresentedTokens"), "wrongLiq", p.get("wrongLiquidity"))
    print("  desc", " ".join((p.get("description") or "").split())[:200])
    print("  chainTvls", {k: round(v, 2) for k, v in (p.get("chainTvls") or {}).items() if not k.endswith("-borrowed")})
    print("  gecko", p.get("gecko_id"), "audits", p.get("audits"), "mcap", p.get("mcap"))
    print("  in_seen_rec", seen.get(pid))

# 新增 10 条全集（含被过滤）
newids = [k for k, v in seen.items() if v.get("first") == "2026-12-09"]
print("\nfirst=2026-12-09:", len(newids))
for pid in newids:
    p = full.get(pid, {})
    la = p.get("listedAt")
    print(" ", pid, p.get("name"), "| chains", p.get("chains"), "| cat", p.get("category"),
          "| parent", p.get("parentProtocol"), "| tvl", p.get("tvl"), "| listedAt", la,
          "| notified", seen[pid].get("notified"), "| url", p.get("url"))
