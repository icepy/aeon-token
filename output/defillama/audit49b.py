#!/usr/bin/env python3
"""第 49 轮：三窗配平 + 链增量逐条归属 + 缓存复取。只读。"""
import json, subprocess, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance",
          "Optimism", "Hyperliquid L1", "Robinhood Chain"]

req = urllib.request.Request(API, headers={"User-Agent": "dl-audit49b"})
with urllib.request.urlopen(req, timeout=60) as r:
    pay = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in pay if isinstance(p, dict) and p.get("id")}

prev = json.loads(subprocess.run(["git", "show", "HEAD:memory/defillama-seen.json"],
                                 capture_output=True, text=True, check=True).stdout)
new_ids = sorted(set(by) - set(prev), key=lambda x: int(x) if x.isdigit() else 0)

# ── 三窗配平 ──────────────────────────────────────────────
PREV_W = {"7d": 50, "30d": 210, "90d": 992}     # 12-13 第 48 轮记录值（now−24h 口径）
now = datetime.now(timezone.utc).timestamp()
ref = now - 86400
print("=== 三窗配平（ref = now−24h）===")
print("ref=%s · now=%s" % (datetime.fromtimestamp(ref, tz=timezone.utc).isoformat(),
                           datetime.fromtimestamp(now, tz=timezone.utc).isoformat()))
for label, days in (("7d", 7), ("30d", 30), ("90d", 90)):
    lo = ref - days * 86400
    cnt = sum(1 for p in by.values()
              if isinstance(p.get("listedAt"), (int, float)) and lo < p["listedAt"] <= ref)
    diff = cnt - PREV_W[label]
    print("  %-4s 本轮 %4d · 上轮记录 %4d · 差 %+d" % (label, cnt, PREV_W[label], diff))

# 滑出条数：按 7d 窗低界日期统计
lo7 = ref - 7 * 86400
print("\n滑出候选（listedAt 落在 7d 低界当日）:")
d7 = datetime.fromtimestamp(lo7, tz=timezone.utc).date()
out7 = [(str(p.get("id")), p.get("name"), p.get("listedAt")) for p in by.values()
        if isinstance(p.get("listedAt"), (int, float))
        and datetime.fromtimestamp(p["listedAt"], tz=timezone.utc).date() == d7]
for i, n, t in sorted(out7, key=lambda x: x[2]):
    print("  %s %-26s %s" % (i, n, datetime.fromtimestamp(t, tz=timezone.utc).isoformat()))
print("  7d 低界日 %s 共 %d 条" % (d7, len(out7)))

print("\n本轮新增 listedAt:")
for i in new_ids:
    p = by[i]
    la = p.get("listedAt")
    print("  %s %-28s %s" % (i, p.get("name"),
                             datetime.fromtimestamp(la, tz=timezone.utc).isoformat() if la else "-"))

# ── 链增量逐条归属 ────────────────────────────────────────
print("\n=== 链增量归属（对比 HEAD seen 记录时的 payload 不可得，故用已知上轮值）===")
PREV_HITS = {"Ethereum": 1922, "Base": 959, "Solana": 497, "Arbitrum": 1064,
             "Ink": 35, "Binance": 1177, "Optimism": 401,
             "Hyperliquid L1": 230, "Robinhood Chain": 352}
cur = {c: 0 for c in CHAINS}
for p in by.values():
    for ch in (p.get("chains") or []):
        if ch in cur:
            cur[ch] += 1
for c in CHAINS:
    d = cur[c] - PREV_HITS[c]
    if d:
        print("  %s Δ%+d" % (c, d))

print("\n=== 9635 goton 当前状态（上轮唯一可报）===")
g = by.get("9635")
if g:
    print("  name=%s chains=%s tvl=%s parent=%s" % (g.get("name"), g.get("chains"), g.get("tvl"), g.get("parentProtocol")))
else:
    print("  不在 payload")

print("\n=== Robinhood Chain 成员里最近登记的 12 条 ===")
rh = [p for p in by.values() if "Robinhood Chain" in (p.get("chains") or [])]
rh.sort(key=lambda p: p.get("listedAt") or 0, reverse=True)
for p in rh[:12]:
    la = p.get("listedAt")
    print("  id=%-6s %-28s %s" % (p.get("id"), p.get("name"),
                                  datetime.fromtimestamp(la, tz=timezone.utc).isoformat() if la else "-"))
