#!/usr/bin/env python3
# 第 44 轮结构读数（只读）
import json, urllib.request
from datetime import datetime, timezone
from collections import Counter

API = "https://api.llama.fi/protocols"
UA = {"User-Agent": "defillama-radar/audit44b", "Cache-Control": "no-cache"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as f:
        return json.loads(f.read().decode())

p = get(API + "?_cb=20261209c")
print("n", len(p))
now = datetime.now(timezone.utc)
print("now", now.isoformat())
max_id = 0; nonnum = []
ids = []
for x in p:
    i = str(x.get("id"))
    try:
        v = int(i); ids.append(v)
        max_id = max(max_id, v)
    except Exception:
        nonnum.append((i, x.get("name")))

def win(days, ref):
    lo = ref.timestamp() - days*86400
    return [x for x in p if isinstance(x.get("listedAt"), (int, float)) and lo <= x["listedAt"] <= ref.timestamp()]

# base 口径 = now - 24h（与上轮参考时刻对齐）
ref = datetime(2026, 12, 8, 3, 0, tzinfo=timezone.utc)  # 用 listedAt 分布中位附近？先打印
for name, r in [("now", now), ("now-24h", datetime.fromtimestamp(now.timestamp()-86400, timezone.utc))]:
    print(name, r.isoformat(), "7d", len(win(7, r)), "30d", len(win(30, r)), "90d", len(win(90, r)))

# 12 日桶直方图（旧→新），base = now-24h
base = datetime.fromtimestamp(now.timestamp()-86400, timezone.utc)
buckets = Counter()
for x in p:
    la = x.get("listedAt")
    if not isinstance(la, (int, float)):
        continue
    if la > base.timestamp():
        continue
    dt = datetime.fromtimestamp(la, timezone.utc)
    delta = (base.date() - dt.date()).days
    if 1 <= delta <= 12:
        buckets[delta] += 1
hist = [buckets.get(d, 0) for d in range(12, 0, -1)]
print("hist(base=now-24h, 旧→新)", hist, "sum", sum(hist))

# 结构
emptychain = [x for x in p if not (x.get("chains") or [])]
print("空链", len(emptychain), "其中 tvl 非空", sum(1 for x in emptychain if x.get("tvl") is not None))
nulltvl = sum(1 for x in p if x.get("tvl") is None)
print("tvl=null", nulltvl)
miss_listed = sum(1 for x in p if x.get("listedAt") is None)
print("listedAt 缺失", miss_listed, "空链∩缺失", sum(1 for x in emptychain if x.get("listedAt") is None))
print("listedAt 类型", Counter(type(x.get("listedAt")).__name__ for x in p))
print("未来 listedAt", sum(1 for x in p if isinstance(x.get("listedAt"), (int, float)) and x["listedAt"] > now.timestamp()))
print("max_id", max_id, "数字 id", len(ids), "非数字 id", nonnum)
missing = sorted(set(range(9000, max_id+1)) - set(ids))
print("≥9000 缺口", len(missing), missing[:20])

# 同秒簇 ≥3
c = Counter(x["listedAt"] for x in p if isinstance(x.get("listedAt"), (int, float)))
clusters = {k: v for k, v in c.items() if v >= 3}
print("同秒≥3 簇", len(clusters), "最大", max(clusters.values()) if clusters else 0)

# 9517 是否回来了
d = {str(x.get("id")): x for x in p}
print("9517 in payload:", "9517" in d, d.get("9517", {}).get("name"), d.get("9517", {}).get("listedAt"))
seen = json.load(open("memory/defillama-seen.json"))
print("9517 in seen:", "9517" in seen, seen.get("9517"))

# 新增 10 条 listedAt 间隔
newids = sorted([k for k, v in seen.items() if v.get("first") == "2026-12-09"], key=lambda k: (d.get(k, {}).get("listedAt") or 0))
prev = None
for k in newids:
    la = d.get(k, {}).get("listedAt")
    gap = "" if prev is None else "gap=%ds" % (la - prev) if isinstance(la,(int,float)) and isinstance(prev,(int,float)) else ""
    print(" ", k, d.get(k,{}).get("name"), datetime.fromtimestamp(la, timezone.utc).strftime("%m-%dT%H:%M:%SZ") if isinstance(la,(int,float)) else la, gap)
    prev = la

# 链命中 vs 上轮记录
print("链命中", {c: sum(1 for x in p if c in (x.get("chains") or [])) for c in
    ["Ethereum","Base","Solana","Arbitrum","Ink","Binance","BSC","Optimism","OP Mainnet","Hyperliquid L1","Robinhood Chain"]})
