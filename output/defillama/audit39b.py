import json, datetime, collections

pay = json.load(open("/tmp/dl39.json"))["b"]
now = datetime.datetime(2026, 12, 4, 0, 1, 27, tzinfo=datetime.timezone.utc).timestamp()
ref = now - 86400

rows = [(k, v) for k, v in pay.items() if isinstance(v.get("listedAt"), (int, float))]

print("=== 窗口（上界封闭，结束于参考时刻）===")
for label, w in (("7d", 7), ("30d", 30), ("90d", 90)):
    for name, r in (("now", now), ("now-24h", ref)):
        lo = r - w * 86400
        n = len([1 for k, v in rows if lo <= v["listedAt"] < r])
        print("%s @%s = %d" % (label, name, n))
    print()

print("=== 12 日桶（以 now-24h 为基准，旧→新）===")
b = []
for i in range(12, 0, -1):
    hi = int(ref) - (i - 1) * 86400
    lo = hi - 86400
    b.append(len([1 for k, v in rows if lo <= v["listedAt"] < hi]))
print(b, "sum=", sum(b))
print("最后 7 桶=", sum(b[5:]), " 最后 30 桶(需前推)= ", sum(b))

print("\n=== 链命中（本份 payload）===")
CH = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance",
      "BSC", "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
h = collections.Counter()
for k, v in pay.items():
    for c in (v.get("chains") or []):
        h[c] += 1
print(" · ".join("%s=%d" % (c, h[c]) for c in CH))

print("\n=== 三条新增全字段 ===")
for k in ("9569", "9570", "9571"):
    v = pay[k]
    print(k, json.dumps(v, ensure_ascii=False))
