import json
s = json.load(open("memory/defillama-seen.json"))
P = json.load(open("/tmp/p38.json"))
P = {str(k): v for k, v in P.items()}
n = [k for k, v in s.items() if isinstance(v, dict) and v.get("first") == "2026-12-03"]
CH = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
      "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
EX = {"CEX", "Chain", "Interface"}
ok = filt = 0.0
okn = []
for k in n:
    p = P[k]
    if p.get("parentProtocol") or p.get("category") in EX or not [c for c in (p.get("chains") or []) if c in CH]:
        filt += p.get("tvl") or 0
    else:
        ok += p.get("tvl") or 0
        okn.append((k, p.get("name"), p.get("tvl")))
print("可报合计 %.2f  被挡合计 %.2f" % (ok, filt))
for r in sorted(okn, key=lambda x: -(x[2] or 0)):
    print("  %s %s %.2f" % r)
print("Frontier 占比 %.1f%%" % (1545685.2304655768 / ok * 100))
print("Untarred tvl =", P["9557"]["tvl"])
print("PUNZI 链数 =", len(P["9567"]["chains"]))
