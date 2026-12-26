import json, collections

cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x

# Elysium Kinetiq 盲区量化
elk = [(k, r.get("name"), r.get("category"), r.get("tvl")) for k, r in d.items()
       if "Elysium Kinetiq" in (r.get("chains") or [])]
print("Elysium Kinetiq 挂载协议数:", len(elk), "· 合计 TVL $%.2f" % sum(x[3] or 0 for x in elk))
for row in sorted(elk, key=lambda x: -(x[3] or 0))[:12]:
    print("   ", row[0], row[1], "|", row[2], "| $%.0f" % (row[3] or 0))

print("\n== 3 条新增描述 ==")
for pid in ("9751", "9752", "9753"):
    r = d[pid]
    print(" ", pid, r.get("name"), "|", " ".join((r.get("description") or "").split())[:200])

print("\n== 9740 名称是否被改写 ==")
print("  9740 name =", repr(d["9740"].get("name")), "| slug =", d["9740"].get("slug"))

# 对照 R60 快照无法查 name，用 R60 日志记录值：当时记为 "yutori"
print("\n== Elysium Kinetiq 是否在白名单 ==")
print("  CHAINS 含 Elysium Kinetiq ?", "Elysium Kinetiq" in
      ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
       "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"])
