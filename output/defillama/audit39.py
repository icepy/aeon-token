import json, urllib.request, urllib.error, time, collections, datetime

URL = "https://api.llama.fi/protocols"


def get(url, extra=None):
    h = {"User-Agent": "aeon-defillama-radar/1.0"}
    if extra:
        h.update(extra)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=120) as r:
        body = r.read()
        return json.loads(body), dict(r.headers)


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def norm(p):
    """only collect fields we care about for field-diff"""
    return {
        "name": p.get("name"),
        "chains": sorted(p.get("chains") or []),
        "tvl": p.get("tvl"),
        "category": p.get("category"),
        "listedAt": p.get("listedAt"),
        "parentProtocol": p.get("parentProtocol"),
        "url": p.get("url"),
    }


now = time.time()
a, ha = get(URL)
ts = int(now)
b, hb = get(URL + "?_cb=20261204a", {"Cache-Control": "no-cache"})

print("=== CF 双取 ===")
for tag, h in (("常规", ha), ("memo", hb)):
    print("%s: cf-cache-status=%s · age=%s · etag=%s · last-modified=%s · cache-control=%s"
          % (tag, h.get("cf-cache-status"), h.get("age"), h.get("etag"),
             h.get("last-modified"), h.get("cache-control")))

ia = {str(p.get("id")) for p in a if isinstance(p, dict) and p.get("id") is not None}
ib = {str(p.get("id")) for p in b if isinstance(p, dict) and p.get("id") is not None}
print("n_a=%d n_b=%d only_a=%s only_b=%s" % (len(ia), len(ib),
      sorted(ia - ib)[:10], sorted(ib - ia)[:10]))

da = {str(p.get("id")): norm(p) for p in a if isinstance(p, dict)}
db = {str(p.get("id")): norm(p) for p in b if isinstance(p, dict)}
diffs = [k for k in da if k in db and da[k] != db[k]]
print("逐条字段差异: %d" % len(diffs))
for k in diffs[:12]:
    print("  %s %s" % (k, {f: (da[k][f], db[k][f]) for f in da[k] if da[k][f] != db[k][f]}))

# use the freshest (b) for structure
pay = b
print("\n=== 结构读数 (memo 源站份) ===")
total = len(pay)
empty = [p for p in pay if isinstance(p, dict) and not (p.get("chains") or [])]
tvl_none = [p for p in pay if isinstance(p, dict) and p.get("tvl") is None]
tvl_none_notempty = [p for p in empty if p.get("tvl") is None]
print("全量 %d · chains=[] %d (%.1f%%) · tvl=null %d · 空链∩tvl=null %d · 空链中 tvl 非空 %d"
      % (total, len(empty), 100.0 * len(empty) / total, len(tvl_none),
         len(tvl_none_notempty), len(empty) - len(tvl_none_notempty)))

listed_missing = [p for p in pay if isinstance(p, dict) and not p.get("listedAt")]
print("listedAt 缺失 %d · 空链∩listedAt 缺失 %d" % (len(listed_missing),
      len([p for p in empty if not p.get("listedAt")])))

# same-second clusters
cnt = collections.Counter(p.get("listedAt") for p in pay
                          if isinstance(p, dict) and p.get("listedAt"))
clusters = {k: v for k, v in cnt.items() if v >= 3}
print("同秒>=3 簇 %d" % len(clusters))
for k, v in sorted(clusters.items())[-5:]:
    print("   %s n=%d" % (iso(k), v))

# id hygiene
nonnum = [str(p.get("id")) for p in pay
          if isinstance(p, dict) and p.get("id") is not None
          and not str(p.get("id")).isdigit()]
print("非数字 id: %s" % nonnum)
nums = sorted(int(p["id"]) for p in pay if isinstance(p, dict)
              and str(p.get("id", "")).isdigit())
print("max_id=%d · 数字 id 数 %d" % (nums[-1], len(nums)))
gaps = [x for x in range(nums[0], nums[-1]) if x not in set(nums)]
print(">=9000 缺口: %s" % [g for g in gaps if g >= 9000])
fut = [p["id"] for p in pay if isinstance(p, dict) and isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] > now]
print("未来 listedAt: %d %s" % (len(fut), fut[:5]))

# rolling windows at now-24h
ref = now - 86400
for label, wdays in (("7d", 7), ("30d", 30), ("90d", 90)):
    cut = ref - wdays * 86400
    n = len([p for p in pay if isinstance(p, dict)
             and isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] >= cut])
    print("%s @now-24h = %d" % (label, n))
print("(对照 @now: " + " · ".join("%s=%d" % (l, len([p for p in pay if isinstance(p, dict) and isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] >= now - w * 86400]))
                                for l, w in (("7d", 7), ("30d", 30), ("90d", 90))) + ")")

# 12 hourly buckets of last 12 days (days at now-24h)
print("\n=== 12 日桶 (以 now-24h 为基准, 由旧到新) ===")
buckets = []
for i in range(12, 0, -1):
    hi = int(ref) - (i - 1) * 86400
    lo = hi - 86400
    buckets.append(len([p for p in pay if isinstance(p, dict)
                        and isinstance(p.get("listedAt"), (int, float)) and lo <= p["listedAt"] < hi]))
print("直方图 %s" % buckets)

# seen diff
seen = json.load(open("memory/defillama-seen.json"))
only_seen = sorted(set(seen) - ia)
only_raw = sorted(ia - set(seen))
print("\n=== 两向差集 ===")
print("only_seen=%s" % only_seen)
print("only_raw=%s" % only_raw)
print("seen 条数 %d" % len(seen))

# chain hits compare done separately
json.dump({"a": da, "b": db}, open("/tmp/dl39.json", "w"))
