import gzip, json

BASE = "/home/runner/work/aeon-token/aeon-token/output/defillama"


def load(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


r59 = load(BASE + "/cb/chains-r59.json.gz")
r60 = load(BASE + "/cb/chains-r60.json.gz")

# 全链（不只白名单）逐 id 比较，看老条目有没有动 chains
changed = []
for pid in set(r59) & set(r60):
    a = list(r59[pid] or [])
    b = list(r60[pid] or [])
    if set(a) != set(b):
        changed.append((pid, sorted(set(a) - set(b)), sorted(set(b) - set(a))))

print("老条目 chains 集合变化:", len(changed))
for c in changed:
    print("   ", c)

# 空链数逐快照
e59 = sum(1 for v in r59.values() if not v)
e60 = sum(1 for v in r60.values() if not v)
print("\n空链 r59", e59, "→ r60", e60, "delta", e60 - e59)
