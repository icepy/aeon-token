import json, gzip

prev = json.load(gzip.open("output/defillama/cb/chains-r60.json.gz"))
struct60 = None
cur = json.load(open("/tmp/cb61.json"))
d = {str(x.get("id")): x for x in cur if isinstance(x, dict)}

for pid in ("<5471>", "4818", "5496"):
    print(pid, "· 在 r60 快照?", pid in prev, "· 在 r61?", pid in d)

print("\n== 空链 / tvl=null 逐 id 配平 ==")
empty61 = {k for k, r in d.items() if not (r.get("chains") or [])}
tvlnull61 = {k for k, r in d.items() if r.get("tvl") is None}
# 用 r60 chains 快照反推空链集合
empty60 = {k for k, v in prev.items() if not v}
print("空链 r60=%d → r61=%d  Δ%+d" % (len(empty60), len(empty61), len(empty61) - len(empty60)))
print("  进入空链:", sorted(empty61 - empty60, key=lambda x: int(x) if x.isdigit() else 0))
print("  离开空链:", sorted(empty60 - empty61, key=lambda x: int(x) if x.isdigit() else 0))

print("\n== 被挡侧 vs 可报侧 TVL ==")
blocked = [d[i] for i in ("9751", "9752", "9753")]
print("  被挡 3 条 TVL 合计 $%.2f" % sum((r.get("tvl") or 0) for r in blocked))
print("  可报 0 条 ⇒ 倍率未定义（分母为 0）")
