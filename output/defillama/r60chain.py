import gzip, json, collections

BASE = "/home/runner/work/aeon-token/aeon-token/output/defillama"
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink",
          "Binance", "BSC", "Optimism", "OP Mainnet",
          "Hyperliquid L1", "Robinhood Chain"]
TWINS = {"BSC": "Binance", "Binance": "BSC", "OP Mainnet": "Optimism", "Optimism": "OP Mainnet"}


def load(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


r59 = load(BASE + "/cb/chains-r59.json.gz")
r60 = load(BASE + "/cb/chains-r60.json.gz")

print("ids r59", len(r59), "r60", len(r60))
new_ids = sorted(set(r60) - set(r59), key=int)
gone_ids = sorted(set(r59) - set(r60), key=int)
print("new ids", new_ids)
print("gone ids", gone_ids)

# per-chain slot counts
c59 = collections.Counter()
c60 = collections.Counter()
for v in r59.values():
    for ch in (v or []):
        if ch in CHAINS:
            c59[ch] += 1
for v in r60.values():
    for ch in (v or []):
        if ch in CHAINS:
            c60[ch] += 1

tot59 = sum(c59.values())
tot60 = sum(c60.values())
print("\nchain  r59    r60    delta")
for ch in CHAINS:
    print("%-15s %5d %6d %+6d" % (ch, c59[ch], c60[ch], c60[ch] - c59[ch]))
print("%-15s %5d %6d %+6d" % ("TOTAL", tot59, tot60, tot60 - tot59))

# decompose delta per chain
print("\n--- 拆解 ---")
added_by_new = collections.Counter()
for pid in new_ids:
    for ch in (r60[pid] or []):
        if ch in CHAINS:
            added_by_new[ch] += 1
backfill = collections.Counter()
removed = collections.Counter()
for pid in set(r59) & set(r60):
    a = set(r59[pid] or [])
    b = set(r60[pid] or [])
    for ch in (b - a):
        if ch in CHAINS:
            backfill[ch] += 1
    for ch in (a - b):
        if ch in CHAINS:
            removed[ch] += 1

print("新增条目贡献:", dict(added_by_new), "合计", sum(added_by_new.values()))
print("老条目 backfill:", dict(backfill), "合计", sum(backfill.values()) if backfill else 0)
print("消失槽:", dict(removed), "合计", sum(removed.values()) if removed else 0)
resid = tot60 - tot59 - sum(added_by_new.values()) - sum(backfill.values()) + sum(removed.values())
print("残差 =", resid)

# which old ids backfilled
print("\nbackfill 明细:")
for pid in sorted(set(r59) & set(r60), key=int):
    a = set(r59[pid] or [])
    b = set(r60[pid] or [])
    add = [ch for ch in (b - a) if ch in CHAINS]
    rem = [ch for ch in (a - b) if ch in CHAINS]
    if add or rem:
        print("  %s +%s -%s" % (pid, add, rem))
