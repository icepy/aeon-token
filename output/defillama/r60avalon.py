import json

p = json.load(open("/tmp/p-regular.json"))
d = {str(r.get("id")): r for r in p if isinstance(r, dict)}
for i in ("5101", "9745", "9747"):
    r = d[i]
    print(i, r.get("name"), "| parent=", r.get("parentProtocol"),
          "| chains=", r.get("chains"), "| tvl=", r.get("tvl"),
          "| listedAt=", r.get("listedAt"))
print()
for i, r in d.items():
    blob = (str(r.get("parentProtocol")) + (r.get("name") or "")).lower()
    if "avalon" in blob:
        print(i, r.get("name"), "| parent=", r.get("parentProtocol"),
              "| chains=", r.get("chains"), "| tvl=", r.get("tvl"))
