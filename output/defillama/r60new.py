import json, collections

BASE = "/home/runner/work/aeon-token/aeon-token"
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]
EXCL = {"CEX", "Chain", "Interface"}

p = json.load(open("/tmp/p-regular.json"))
seen = json.load(open(BASE + "/memory/defillama-seen.json"))

new_ids = ["9739", "9740", "9741", "9742", "9743", "9744", "9745", "9746", "9747", "9748", "9749", "9750"]
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}

print("=== 12 条新增逐条 ===")
for pid in new_ids:
    x = d.get(pid)
    if not x:
        print(pid, "MISSING in payload")
        continue
    ch = x.get("chains") or []
    hit = [c for c in ch if c in CHAINS]
    reason = []
    if x.get("parentProtocol"):
        reason.append("parent=" + str(x.get("parentProtocol")))
    if x.get("category") in EXCL:
        reason.append("category=" + str(x.get("category")))
    if not hit:
        reason.append("no-whitelist-chain")
    rec = seen.get(pid, {})
    print("%s | %-34s | cat=%-22s | chains=%s | tvl=%s | notified=%s | %s" % (
        pid, (x.get("name") or "")[:34], str(x.get("category"))[:22],
        (hit if hit else ch)[:4], x.get("tvl"),
        rec.get("notified"), "REPORTABLE" if not reason else ",".join(reason)))
    print("     desc:", " ".join((x.get("description") or "").split())[:150])
    print("     listedAt:", x.get("listedAt"), "url:", repr(x.get("url")))
