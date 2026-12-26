import json, gzip, datetime

tz = datetime.timezone.utc
def f(t):
    return datetime.datetime.fromtimestamp(t, tz).strftime("%Y-%m-%dT%H:%M:%SZ") if isinstance(t, (int, float)) else "-"

cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x

print("== 本轮 3 条新增的 url/domain ==")
for pid in ("9751", "9752", "9753"):
    r = d[pid]
    print(" ", pid, r.get("name"), "| url=", repr(r.get("url")), "| domain=", repr(r.get("domain")),
          "| tvl=", r.get("tvl"), "| chains=", r.get("chains"), "| parent=", r.get("parentProtocol"),
          "| listedAt=", f(r.get("listedAt")))

print("\n== R60 已报的 9740 yutori 现在的 parent ==")
for pid in ("9740", "9741", "9742"):
    r = d.get(pid)
    if r:
        print(" ", pid, r.get("name"), "| parent=", r.get("parentProtocol"), "| chains=", r.get("chains"),
              "| listedAt=", f(r.get("listedAt")))

print("\n== 9750 Motif（R60 空链，本轮补 Ink）==")
r = d["9750"]
print(" ", r.get("name"), "| chains=", r.get("chains"), "| url=", repr(r.get("url")),
      "| cat=", r.get("category"), "| listedAt=", f(r.get("listedAt")))

print("\n== yutori 家族按 parent 聚合 ==")
for pid, r in sorted(d.items(), key=lambda kv: int(kv[0]) if kv[0].isdigit() else 0):
    if "yutori" in (r.get("name") or "").lower() or (r.get("parentProtocol") or "") == "parent#yutori":
        print(" ", pid, r.get("name"), "| parent=", r.get("parentProtocol"), "| cat=", r.get("category"),
              "| chains=", r.get("chains"), "| tvl=", r.get("tvl"), "| listedAt=", f(r.get("listedAt")))

print("\n== kalos 家族 ==")
for pid, r in sorted(d.items(), key=lambda kv: int(kv[0]) if kv[0].isdigit() else 0):
    if "kalos" in (r.get("name") or "").lower() or (r.get("parentProtocol") or "") == "parent#kalos":
        print(" ", pid, r.get("name"), "| parent=", r.get("parentProtocol"), "| cat=", r.get("category"),
              "| chains=", r.get("chains"), "| tvl=", r.get("tvl"), "| listedAt=", f(r.get("listedAt")))

print("\n== treid ==")
for pid, r in d.items():
    if "treid" in (r.get("name") or "").lower():
        print(" ", pid, r.get("name"), "| parent=", r.get("parentProtocol"), "| cat=", r.get("category"),
              "| chains=", r.get("chains"), "| tvl=", r.get("tvl"), "| listedAt=", f(r.get("listedAt")))

# 落 cb 快照
snap = {k: (v.get("chains") or []) for k, v in d.items()}
with gzip.open("output/defillama/cb/chains-r61.json.gz", "wt", encoding="utf-8") as fh:
    json.dump(snap, fh, ensure_ascii=False)
print("\n快照已落: cb/chains-r61.json.gz ·", len(snap), "条")
