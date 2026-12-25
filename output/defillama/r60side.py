import json, datetime

p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
f = lambda t: datetime.datetime.fromtimestamp(t, tz).strftime("%m-%dT%H:%M:%SZ") if isinstance(t, (int, float)) else "-"

reportable = ["9742", "9741", "9740"]
blocked = ["9739", "9743", "9744", "9745", "9746", "9747", "9748", "9749", "9750"]

rt = sum((d[i].get("tvl") or 0) for i in reportable)
bt = sum((d[i].get("tvl") or 0) for i in blocked)
print("可报侧 TVL $%.0f · 被挡侧 TVL $%.0f · 差 %.1f 倍" % (rt, bt, bt / rt if rt else 0))
print("被挡 9 条里 tvl=null 的:", sum(1 for i in blocked if d[i].get("tvl") is None))
print()
print("被挡明细：")
for i in blocked:
    r = d[i]
    print("  %s %-24s tvl=%-14s cat=%-22s chains=%s" % (
        i, r.get("name"), r.get("tvl"), r.get("category"), r.get("chains")))
print()
print("可报明细：")
for i in reportable:
    r = d[i]
    print("  %s %-14s tvl=%-12s cat=%-16s chains=%s listedAt=%s" % (
        i, r.get("name"), round(r.get("tvl") or 0), r.get("category"), r.get("chains"), f(r.get("listedAt"))))

# 同族：9733 toroSOL / 9746 Toro Launchpad
print("\n同族检查 toro: 9746 parent=%s" % d["9746"].get("parentProtocol"))
print("9740 yutori 描述全文:", d["9740"].get("description"))
print("\n9742 Numo 描述全文:", d["9742"].get("description"))
print("\n9741 reBase 描述全文:", d["9741"].get("description"))
