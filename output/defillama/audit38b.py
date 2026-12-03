#!/usr/bin/env python3
import json
from collections import Counter
from datetime import datetime, timezone

CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]
EXCL = {"CEX", "Chain", "Interface"}
P = json.load(open("/tmp/p38.json", encoding="utf-8"))
items = list(P.values())
N = len(items)
now = int(datetime.now(timezone.utc).timestamp())

empty = [p for p in items if not (p.get("chains") or [])]
tvl_null = [p for p in items if p.get("tvl") is None]
la_miss = [p for p in items if p.get("listedAt") is None]
both = [p for p in empty if p.get("listedAt") is None]
print("全量 %d · 空链 %d · tvl=null %d · listedAt缺失 %d · 空链∩缺失 %d (%.1f%%)"
      % (N, len(empty), len(tvl_null), len(la_miss), len(both), 100.0 * len(both) / len(empty)))
print("空链里 tvl 非空条数 =", len([p for p in empty if p.get("tvl") is not None]))

nums = sorted(int(k) for k in P if k.isdigit())
nonnum = sorted(k for k in P if not k.isdigit())
print("max_id=%d · 数字id=%d · 非数字=%s" % (nums[-1], len(nums), nonnum))
ss = set(nums)
gaps = [n for n in range(9000, nums[-1] + 1) if n not in ss]
print("≥9000 缺口 %d: %s" % (len(gaps), gaps))

sec = Counter(p.get("listedAt") for p in items if p.get("listedAt"))
cl = {k: v for k, v in sec.items() if v >= 3}
print("同秒≥3簇=%d · 未来listedAt=%d" % (len(cl), len([p for p in items if (p.get("listedAt") or 0) > now])))

def w(lo, hi):
    return len([p for p in items if p.get("listedAt") and lo <= (now - int(p["listedAt"])) < hi])
print("窗口 7d=%d 30d=%d 90d=%d" % (w(0, 7 * 86400), w(0, 30 * 86400), w(0, 90 * 86400)))
buckets = [0] * 12
for p in items:
    la = p.get("listedAt")
    if la:
        d = (now - int(la)) // 86400
        if 0 <= d < 12:
            buckets[int(d)] += 1
print("日桶", buckets)

print("链命中: " + " · ".join("%s=%d" % (c, len([p for p in items if c in (p.get("chains") or [])])) for c in CHAINS))
