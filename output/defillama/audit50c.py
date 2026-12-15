#!/usr/bin/env python3
"""第 50 轮 c：链命中剩余归因 + 空链∩listedAt缺失 + 缓存双取。只读。"""
import json, urllib.request, hashlib
from datetime import datetime, timezone

CH = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
      "Binance", "BSC", "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
PREV = {"Ethereum": 1922, "Base": 961, "Solana": 499, "Arbitrum": 1067, "Ink": 35,
        "Binance": 1178, "BSC": 0, "Optimism": 401, "OP Mainnet": 0,
        "Hyperliquid L1": 231, "Robinhood Chain": 351}
NEW = ["9641", "9642", "9643", "9644", "9645", "9646", "9647"]


def get(cb):
    req = urllib.request.Request("https://api.llama.fi/protocols?_cb=" + cb,
                                 headers={"User-Agent": "dl-audit50c", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read()
        return json.loads(raw), {k.lower(): v for k, v in r.headers.items()}, raw


P, hdrs, raw = get("50c")
print("=== 缓存头 ===")
for k in ("cf-cache-status", "age", "etag", "last-modified", "content-length", "date"):
    print("  %-16s %s" % (k, hdrs.get(k)))

by = {str(p.get("id")): p for p in P}
hits = {c: sum(1 for p in P if c in (p.get("chains") or [])) for c in CH}
contrib = {c: 0 for c in CH}
for i in NEW:
    p = by.get(i)
    if not p:
        continue
    for c in CH:
        if c in (p.get("chains") or []):
            contrib[c] += 1

print("\n=== 链命中归因（剩余 = 实变 − 新增贡献）===")
for c in CH:
    d = hits[c] - PREV[c]
    print("  %-16s %4d → %4d  Δ%+3d · 新增贡献 %+d · 剩余 %+d%s"
          % (c, PREV[c], hits[c], d, contrib[c], d - contrib[c],
             "" if d - contrib[c] == 0 else "  ★"))

print("\n=== 空链 / 缺失 交叉 ===")
ec = [p for p in P if not (p.get("chains") or [])]
print("  空链 %d · 其中 listedAt 缺失 %d · 其中 tvl=null %d"
      % (len(ec), sum(1 for p in ec if not p.get("listedAt")),
         sum(1 for p in ec if p.get("tvl") is None)))
print("  空链新增的 3 条:", [i for i in NEW if not (by[i].get("chains") or [])])

print("\n=== 全部 7 条的 url/domain 填充 ===")
print("  url 空:", sum(1 for i in NEW if not by[i].get("url")), "/7")
print("  domain 非空:", sum(1 for i in NEW if by[i].get("domain")), "/7")

print("\n=== 第二份快照（随机 _cb）比对 ===")
P2, h2, raw2 = get("50c-%d" % int(datetime.now().timestamp()))
for k in ("cf-cache-status", "age", "etag", "last-modified"):
    print("  %-16s %s" % (k, h2.get(k)))
ids1 = {str(p.get("id")) for p in P if p.get("id")}
ids2 = {str(p.get("id")) for p in P2 if p.get("id")}
print("  两份条数 %d / %d · only_a=%s only_b=%s"
      % (len(P), len(P2), sorted(ids1 - ids2)[:10], sorted(ids2 - ids1)[:10]))
b2 = {str(p.get("id")): p for p in P2}
diff = [(i, k) for i in ids1 & ids2 for k in ("tvl", "chains", "parentProtocol", "category", "url", "listedAt")
        if (by[i] or {}).get(k) != (b2[i] or {}).get(k)]
print("  字段差异 %d 条" % len(diff), diff[:10])
t1 = sum((p.get("tvl") or 0) for p in P)
t2 = sum((p.get("tvl") or 0) for p in P2)
print("  全量 TVL  两份 $%,.2f / $%,.2f".replace(",", ",") % (t1, t2) if False else
      "  全量 TVL %.2f / %.2f  差 %.6f" % (t1, t2, abs(t1 - t2)))
