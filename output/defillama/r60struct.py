import json, collections, datetime

p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]

print("全量", len(p))
empty_chain = [r for r in d.values() if not (r.get("chains") or [])]
tvl_null = [r for r in d.values() if r.get("tvl") is None]
print("空链", len(empty_chain), "· tvl=null", len(tvl_null),
      "· 空链⊂tvl=null", sum(1 for r in empty_chain if r.get("tvl") is None), "/", len(empty_chain),
      "· 非空侧 tvl=null", sum(1 for r in d.values() if (r.get("chains") or []) and r.get("tvl") is None))
la_missing = [r for r in d.values() if not isinstance(r.get("listedAt"), (int, float))]
print("listedAt 缺失", len(la_missing), "· 空链∩缺失",
      sum(1 for r in empty_chain if not isinstance(r.get("listedAt"), (int, float))))
fut = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and r["listedAt"] > NOW]
print("未来 listedAt", len(fut))
nonnum = [k for k in d if not k.isdigit()]
print("非数字 id", len(nonnum), nonnum[:5])
print("max id", max(int(k) for k in d if k.isdigit()))
tot_slots = sum(len([c for c in (r.get("chains") or []) if c in CHAINS]) for r in d.values())
print("链标签总槽", tot_slots)

# 同秒簇
by_sec = collections.Counter(r.get("listedAt") for r in d.values() if isinstance(r.get("listedAt"), (int, float)))
clusters = {k: v for k, v in by_sec.items() if v >= 3}
print("同秒≥3 簇", len(clusters), "最大", max(clusters.values()) if clusters else 0)

# url
url_empty = sum(1 for r in d.values() if not (r.get("url") or "").strip())
url_blank = sum(1 for r in d.values() if r.get("url") and not (r.get("url") or "").strip())
print("url 空/空白", url_empty, "=%.1f%%" % (100 * url_empty / len(d)))
print("全量 TVL $%.2fB" % (sum(r.get("tvl") or 0 for r in d.values()) / 1e9))

seeen = json.load(open("/home/runner/work/aeon-token/aeon-token/memory/defillama-seen.json"))
print("\nseen 条数", len(seeen), "· 全量", len(d), "· 差", len(seeen) - len(d))
extra = sorted(set(seeen) - set(d), key=lambda x: int(x) if x.isdigit() else 0)
print("seen 中不在全量里的 id:", extra)
print("seen 中 notified is None:", sum(1 for v in seeen.values() if isinstance(v, dict) and v.get("notified") is None))
states = collections.Counter(v.get("notified") if isinstance(v, dict) else str(v) for v in seeen.values())
print("notified 分布:", dict(list(states.items())[:8]))
