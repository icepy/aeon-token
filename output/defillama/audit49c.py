#!/usr/bin/env python3
"""第 49 轮 c：模型自写 seen 残留清理核对、缓存复取、9650 号段核查。只读 + 返回证据。"""
import json, subprocess, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"

def fetch(url, hdr):
    req = urllib.request.Request(url, headers=hdr)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8")), dict(r.headers)

a, ha = fetch(API, {"User-Agent": "dl-audit49c-hit"})
b, hb = fetch(API + "?_cb=1765759663",
              {"User-Agent": "dl-audit49c-miss", "Cache-Control": "no-cache"})
sa = {str(p.get("id")) for p in a if isinstance(p, dict) and p.get("id")}
sb = {str(p.get("id")) for p in b if isinstance(p, dict) and p.get("id")}
print("=== 缓存复取 ===")
print("A cf=%s age=%s lm=%s etag=%s n=%d" % (ha.get("cf-cache-status"), ha.get("age"),
      ha.get("last-modified"), ha.get("etag"), len(sa)))
print("B cf=%s age=%s lm=%s etag=%s n=%d" % (hb.get("cf-cache-status"), hb.get("age"),
      hb.get("last-modified"), hb.get("etag"), len(sb)))
print("only_A=%s only_B=%s" % (sorted(sa - sb), sorted(sb - sa)))

bya = {str(p.get("id")): p for p in a if isinstance(p, dict) and p.get("id")}
byb = {str(p.get("id")): p for p in b if isinstance(p, dict) and p.get("id")}
diff = [k for k in (sa & sb) if json.dumps(bya[k], sort_keys=True) != json.dumps(byb[k], sort_keys=True)]
print("字段差异条数=%d" % len(diff))
tvla = sum((p.get("tvl") or 0) for p in a)
tvlv = sum((p.get("tvl") or 0) for p in b)
print("全量 TVL A=%.2f B=%.2f" % (tvla, tvlv))

print("\n=== seen 残留键（非数字） ===")
s = json.load(open("memory/defillama-seen.json", encoding="utf-8"))
nonnum = [k for k in s if not k.isdigit()]
print("非数字键 %d: %s" % (len(nonnum), nonnum))
for k in nonnum:
    print("  %r -> %s" % (k, s[k]))

print("\n=== 9640 号段邻居 ===")
for i in range(9636, 9642):
    p = bya.get(str(i))
    if p:
        la = p.get("listedAt")
        print("  %d %-28s chains=%s tvl=%s parent=%s %s"
              % (i, p.get("name"), p.get("chains"), p.get("tvl"), p.get("parentProtocol"),
                 datetime.fromtimestamp(la, tz=timezone.utc).isoformat() if la else "-"))
    else:
        print("  %d —— 缺席" % i)
