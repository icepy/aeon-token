import json

p = json.load(open("/tmp/p-regular.json"))
d = {str(r.get("id")): r for r in p if isinstance(r, dict)}
for i in ("5101", "9745", "9747"):
    r = d[i]
    print(i, r.get("name"))
    print("   chains    =", r.get("chains"))
    print("   chainTvls =", r.get("chainTvls"))
    print("   tvl       =", r.get("tvl"))
    print("   listedAt  =", r.get("listedAt"))
    print("   desc      =", " ".join((r.get("description") or "").split())[:200])
    print()
