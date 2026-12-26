import json, datetime, gzip

tz = datetime.timezone.utc
def f(t):
    return datetime.datetime.fromtimestamp(t, tz).strftime("%Y-%m-%dT%H:%M:%SZ")

cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x
print("cb payload 条数", len(cur), "去重 id", len(d))

prev = json.load(gzip.open("output/defillama/cb/chains-r60.json.gz"))
print("r60 快照 id 数", len(prev))
k0 = list(prev.keys())[0]
print("r60 值类型样例:", k0, type(prev[k0]), prev[k0])

only_cur = sorted(set(d) - set(prev), key=lambda x: int(x) if x.isdigit() else 0)
only_prev = sorted(set(prev) - set(d), key=lambda x: int(x) if x.isdigit() else 0)
print("only_cur:", only_cur)
print("only_prev:", only_prev)

# 老条目改 chains
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
changed = []
for pid, rec in prev.items():
    if pid not in d:
        continue
    old = rec if isinstance(rec, list) else (rec.get("chains") if isinstance(rec, dict) else None)
    new = d[pid].get("chains") or []
    if old is not None and sorted(old) != sorted(new):
        changed.append((pid, d[pid].get("name"), old, new))
print("老条目 chains 集合变化:", len(changed))
for pid, name, old, new in changed[:20]:
    print("   ", pid, name, "|", old, "->", new)

# 链槽
def slots(ch):
    return len([c for c in (ch or []) if c in CHAINS])
tot_now = sum(slots(r.get("chains")) for r in d.values())
tot_prev = sum(slots((rec if isinstance(rec, list) else (rec.get("chains") if isinstance(rec, dict) else []))) for rec in prev.values())
print("链槽 prev=%d now=%d Δ=%+d" % (tot_prev, tot_now, tot_now - tot_prev))

for pid in ("9751", "9752", "9753"):
    r = d[pid]
    print(pid, r.get("name"), "listedAt=", f(r["listedAt"]), "chains=", r.get("chains"),
          "parent=", r.get("parentProtocol"), "cat=", r.get("category"))
