#!/usr/bin/env python3
"""第 49 轮核查：新增 id 逐条、链增量归属、三窗配平、结构读数。只读。"""
import json, subprocess, urllib.request, urllib.error, sys
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
EXCL_CATEGORY = {"CEX", "Chain", "Interface"}

req = urllib.request.Request(API, headers={"User-Agent": "dl-audit49"})
with urllib.request.urlopen(req, timeout=60) as r:
    pay = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in pay if isinstance(p, dict) and p.get("id")}

prev = json.loads(subprocess.run(
    ["git", "show", "HEAD:memory/defillama-seen.json"],
    capture_output=True, text=True, check=True).stdout)

cur_ids = set(by)
prev_ids = set(prev)
new = sorted(cur_ids - prev_ids, key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0))
gone = sorted(prev_ids - cur_ids)
print("=== 集合差 ===")
print("payload %d · HEAD seen %d · 新增 %d · 消失 %d · max_id=%s"
      % (len(pay), len(prev), len(new), len(gone), max(cur_ids, key=lambda x: int(x) if x.isdigit() else -1)))

print("\n=== 消失 id ===")
for i in gone:
    o = prev[i]
    print("  %s · %s · first=%s · notified=%s" % (i, o.get("name"), o.get("first"), o.get("notified")))

print("\n=== 新增 id 逐条 ===")
for i in new:
    p = by[i]
    ch = p.get("chains") or []
    hit = [c for c in ch if c in CHAINS]
    why = []
    if p.get("parentProtocol"):
        why.append("parent=%s" % p["parentProtocol"])
    if p.get("category") in EXCL_CATEGORY:
        why.append("cat=%s" % p["category"])
    if not hit:
        why.append("chains=%s" % ch)
    la = p.get("listedAt")
    print("  id=%s %-26s cat=%-18s chains=%s tvl=%s parent=%s listedAt=%s"
          % (i, p.get("name"), p.get("category"), ch, p.get("tvl"),
             p.get("parentProtocol"),
             datetime.fromtimestamp(la, tz=timezone.utc).isoformat() if la else "-"))
    print("     判定: %s" % (" / ".join(why) if why else "可报"))

print("\n=== 链命中（本轮 vs 日志记的上轮值）===")
PREV_HITS = {"Ethereum": 1922, "Base": 959, "Solana": 497, "Arbitrum": 1064,
             "Ink": 35, "Binance": 1177, "BSC": 0, "Optimism": 401,
             "OP Mainnet": 0, "Hyperliquid L1": 230, "Robinhood Chain": 352}
cur_hits = {c: 0 for c in CHAINS}
for p in by.values():
    for ch in (p.get("chains") or []):
        if ch in cur_hits:
            cur_hits[ch] += 1
contrib = {c: 0 for c in CHAINS}
for i in new:
    for ch in (by[i].get("chains") or []):
        if ch in contrib:
            contrib[ch] += 1
tot_d = tot_c = 0
for c in CHAINS:
    if c in ("BSC", "OP Mainnet"):
        continue
    d = cur_hits[c] - PREV_HITS[c]
    tot_d += d
    tot_c += contrib[c]
    print("  %-16s %5d → %5d  Δ%+d  新增贡献 %+d  余 %+d"
          % (c, PREV_HITS[c], cur_hits[c], d, contrib[c], d - contrib[c]))
print("  合计 Δ%+d · 新增贡献 %+d · 剩余（老条目改动）%+d" % (tot_d, tot_c, tot_d - tot_c))

print("\n=== 结构读数 ===")
la_missing = sum(1 for p in by.values() if not p.get("listedAt"))
empty_ch = sum(1 for p in by.values() if not (p.get("chains") or []))
tvl_null = sum(1 for p in by.values() if p.get("tvl") is None)
both = sum(1 for p in by.values() if not (p.get("chains") or []) and p.get("tvl") is None)
now = datetime.now(timezone.utc).timestamp()
future = sum(1 for p in by.values() if isinstance(p.get("listedAt"), (int, float)) and p["listedAt"] > now)
url_empty = sum(1 for p in by.values() if not p.get("url"))
dom_only = sum(1 for p in by.values() if not p.get("url") and p.get("domain"))
numids = sum(1 for i in cur_ids if i.isdigit())
nonnum = len(cur_ids) - numids
chain_tags = sum(len(p.get("chains") or []) for p in by.values())
single = sum(1 for p in by.values() if len(p.get("chains") or []) == 1)
print("  空链 %d · tvl=null %d · 空链⊂tvl=null %s · listedAt 缺失 %d · 交集 %d"
      % (empty_ch, tvl_null, "成立" if both == empty_ch else "破(%d)" % both,
         la_missing, sum(1 for p in by.values() if not (p.get("chains") or []) and not p.get("listedAt"))))
print("  未来 listedAt %d · url 空 %d (%.1f%%) · url空且有domain %d · 数字id %d · 非数字id %d"
      % (future, url_empty, 100.0 * url_empty / len(by), dom_only, numids, nonnum))
print("  链标签合计 %d · 单链协议 %d" % (chain_tags, single))

print("\n=== last-modified / cache ===")
r2 = urllib.request.Request(API, headers={"User-Agent": "dl-audit49"})
with urllib.request.urlopen(r2, timeout=60) as resp:
    print("  cf-cache-status=%s age=%s last-modified=%s etag=%s"
          % (resp.headers.get("cf-cache-status"), resp.headers.get("age"),
             resp.headers.get("last-modified"), resp.headers.get("etag")))
