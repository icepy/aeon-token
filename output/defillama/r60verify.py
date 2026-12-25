import json, datetime

p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
new_ids = ["9739", "9740", "9741", "9742", "9743", "9744", "9745",
           "9746", "9747", "9748", "9749", "9750"]

print("=== 12 条新增各自贡献的白名单链槽 ===")
tot = 0
for pid in new_ids:
    hit = [c for c in (d[pid].get("chains") or []) if c in CHAINS]
    if hit:
        print("  %s %-24s %s" % (pid, d[pid]["name"], hit))
        tot += len(hit)
print("合计", tot)

print("\n=== 90d 滑出边界（09-25T00:00-00:10Z）===")
lo = NOW - 90 * 86400
edge = [(pid, r) for pid, r in d.items()
        if isinstance(r.get("listedAt"), (int, float)) and abs(r["listedAt"] - lo) < 900]
for pid, r in sorted(edge, key=lambda z: z[1]["listedAt"]):
    print("  %s %-22s %s  距低界 %+.0fs  %s" % (
        pid, (r.get("name") or "")[:22],
        datetime.datetime.fromtimestamp(r["listedAt"], tz).strftime("%m-%dT%H:%M:%SZ"),
        r["listedAt"] - lo, "在窗内" if r["listedAt"] >= lo else "窗外"))

for anchor_min in (0, 1, 2, 5):
    PREV = datetime.datetime(2026, 12, 24, 0, anchor_min, tzinfo=tz).timestamp()
    lo_prev = PREV - 90 * 86400
    so = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo]
    print("锚点 00:%02dZ → 90d 滑出 %d 条" % (anchor_min, len(so)))
