import gzip, json, os

BASE = "/home/runner/work/aeon-token/aeon-token/output/defillama"
snap = {}
p = json.load(open("/tmp/p-regular.json"))
for x in p:
    if not isinstance(x, dict):
        continue
    pid = str(x.get("id") or "")
    if not pid:
        continue
    snap[pid] = x.get("chains") or []

out = os.path.join(BASE, "cb/chains-r60.json.gz")
with gzip.open(out, "wt", encoding="utf-8") as f:
    json.dump(snap, f)
print("wrote", out, "ids", len(snap), "bytes", os.path.getsize(out))
