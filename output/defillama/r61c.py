import json, collections, datetime

tz = datetime.timezone.utc
cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
NOW = datetime.datetime(2026, 12, 26, 0, 1, 59, tzinfo=tz).timestamp()

print("全量", len(cur))
empty = [r for r in d.values() if not (r.get("chains") or [])]
tvlnull = [r for r in d.values() if r.get("tvl") is None]
print("空链", len(empty), "· tvl=null", len(tvlnull),
      "· 空链⊂tvl=null", sum(1 for r in empty if r.get("tvl") is None), "/", len(empty),
      "· 非空侧 tvl=null", sum(1 for r in d.values() if (r.get("chains") or []) and r.get("tvl") is None))
lamiss = [r for r in d.values() if not isinstance(r.get("listedAt"), (int, float))]
print("listedAt 缺失", len(lamiss), "· 空链∩缺失",
      sum(1 for r in empty if not isinstance(r.get("listedAt"), (int, float))))
fut = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and r["listedAt"] > NOW]
print("未来 listedAt", len(fut))
nonnum = [k for k in d if not k.isdigit()]
print("非数字 id", len(nonnum), nonnum[:5])
print("max id", max(int(k) for k in d if k.isdigit()))

hits = {c: 0 for c in CHAINS}
for r in d.values():
    for c in (r.get("chains") or []):
        if c in hits:
            hits[c] += 1
print("链命中:", " · ".join("%s=%d" % (c, hits[c]) for c in CHAINS),
      "· 总槽", sum(hits.values()))

by_sec = collections.Counter(r.get("listedAt") for r in d.values() if isinstance(r.get("listedAt"), (int, float)))
cl = {k: v for k, v in by_sec.items() if v >= 3}
print("同秒≥3 簇", len(cl), "最大", max(cl.values()) if cl else 0)

url_empty = sum(1 for r in d.values() if not (r.get("url") or "").strip())
print("url 空/空白(strip)", url_empty, "=%.1f%%" % (100 * url_empty / len(d)))
print("全量 TVL $%.2fB" % (sum(r.get("tvl") or 0 for r in d.values()) / 1e9))

seen = json.load(open("memory/defillama-seen.json"))
print("\nseen 条数", len(seen), "· 全量", len(d), "· 差", len(seen) - len(d))
extra = sorted(set(seen) - set(d), key=lambda x: int(x) if x.isdigit() else 0)
print("seen 中不在全量里的 id:", extra)
states = collections.Counter(v.get("notified") if isinstance(v, dict) else str(v) for v in seen.values())
print("notified 分布:", dict(states))
pend = [k for k, v in seen.items() if isinstance(v, dict) and v.get("notified") is None]
print("notified is None (可报集合):", pend)
