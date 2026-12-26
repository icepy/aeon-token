import json, gzip

cur = json.load(open("/tmp/cb61.json"))
snap = {}
for x in cur:
    if isinstance(x, dict):
        pid = str(x.get("id") or "")
        if not pid:
            continue
        snap[pid] = {
            "chains": x.get("chains") or [],
            "tvl": x.get("tvl"),
            "listedAt": x.get("listedAt"),
            "parent": x.get("parentProtocol"),
            "cat": x.get("category"),
        }
with gzip.open("output/defillama/cb/struct-r61.json.gz", "wt", encoding="utf-8") as fh:
    json.dump(snap, fh, ensure_ascii=False)
print("落盘 cb/struct-r61.json.gz ·", len(snap), "条（含 chains/tvl/listedAt/parent/cat）")

tvlnull = [k for k, v in snap.items() if v["tvl"] is None]
empty = [k for k, v in snap.items() if not v["chains"]]
print("空链", len(empty), "· tvl=null", len(tvlnull), "· 交集", len(set(empty) & set(tvlnull)))
print("9750 tvl =", snap["9750"]["tvl"], "| chains =", snap["9750"]["chains"])
tot = sum((v["tvl"] or 0) for v in snap.values())
print("全量 TVL $%.2fB" % (tot / 1e9))
