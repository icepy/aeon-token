import json, gzip, datetime

tz = datetime.timezone.utc
cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]

prev = json.load(gzip.open("output/defillama/cb/chains-r60.json.gz"))

def hits(rows):
    h = {c: 0 for c in CHAINS}
    for r in rows:
        for c in (r or []):
            if c in h:
                h[c] += 1
    return h

h_prev = hits(prev.values())
h_now = hits(r.get("chains") for r in d.values())
print("链命中逐链差:")
for c in CHAINS:
    if h_now[c] != h_prev[c]:
        print("   %-16s %d -> %d  Δ%+d" % (c, h_prev[c], h_now[c], h_now[c] - h_prev[c]))
print("   总槽 %d -> %d Δ%+d" % (sum(h_prev.values()), sum(h_now.values()),
                                sum(h_now.values()) - sum(h_prev.values())))

print("\n9750 Motif 的 tvl =", repr(d["9750"].get("tvl")),
      "| misrepresentedTokens =", d["9750"].get("misrepresentedTokens"))

# 反事实：滑入若按 listedAt 窗口截
prev_anchor = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
NOW = datetime.datetime(2026, 12, 26, 0, 1, 59, tzinfo=tz).timestamp()
new_ids = ("9751", "9752", "9753")
si_strict = [i for i in new_ids
             if isinstance(d[i].get("listedAt"), (int, float)) and prev_anchor < d[i]["listedAt"] <= NOW]
print("\n反事实·滑入按 listedAt 截:", si_strict, "= %d 条（应为 3）" % len(si_strict))
recs = {7: 71, 30: 243, 90: 967}
for days in (7, 30, 90):
    lo_now, lo_prev = NOW - days * 86400, prev_anchor - days * 86400
    cc = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_now <= r["listedAt"] <= NOW]
    so = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo_now]
    print("  %2dd 反事实公式 %d · 实测 %d · 差 %+d"
          % (days, recs[days] - len(so) + len(si_strict), len(cc),
             len(cc) - (recs[days] - len(so) + len(si_strict))))

# 空链/tvl=null 逐 id 配平
empty_now = {k for k, r in d.items() if not (r.get("chains") or [])}
print("\n空链集合本轮大小", len(empty_now))
print("9750 在空链集合内?", "9750" in empty_now)
