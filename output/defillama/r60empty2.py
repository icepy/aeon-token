import gzip, json

BASE = "/home/runner/work/aeon-token/aeon-token/output/defillama"


def load(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


r59 = load(BASE + "/cb/chains-r59.json.gz")
r60 = load(BASE + "/cb/chains-r60.json.gz")

common = set(r59) & set(r60)
new = set(r60) - set(r59)

empty59 = {p for p in common if not r59[p]}
empty60 = {p for p in common if not r60[p]}

became_empty = empty60 - empty59
became_nonempty = empty59 - empty60
print("老条目 common", len(common), "· r59 空链", len(empty59), "· r60 空链(同集合)", len(empty60))
print("转成空链:", sorted(became_empty, key=int))
print("转成非空:", sorted(became_nonempty, key=int))

new_empty = [p for p in new if not r60[p]]
print("新增里空链:", sorted(new_empty, key=int), len(new_empty))

print("\n配平: r59 空链 %d + 新增空链 %d + 转空 %d − 转非空 %d = %d ；实测 r60 空链(全) %d"
      % (len(empty59), len(new_empty), len(became_empty), len(became_nonempty),
         len(empty59) + len(new_empty) + len(became_empty) - len(became_nonempty),
         sum(1 for v in r60.values() if not v)))

# 5101 详情
print("\n5101 r59 chains:", r59.get("5101"), " r60 chains:", r60.get("5101"))
