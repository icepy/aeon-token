#!/usr/bin/env python3
"""第 50 轮 d：11 条白名单链新增贡献 vs 实变全为 0 的归因；Robinhood +3 归属。只读。"""
import json, urllib.request

CH = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance",
      "Optimism", "Hyperliquid L1", "Robinhood Chain"]
NEW = ["9641", "9642", "9643", "9644", "9645", "9646", "9647"]
req = urllib.request.Request("https://api.llama.fi/protocols",
                             headers={"User-Agent": "dl-audit50d"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))
by = {str(p.get("id")): p for p in P}

print("=== 7 条新增各自的 chains ===")
for i in NEW:
    p = by[i]
    print("  %s %-24s chains=%s parent=%s" % (i, p.get("name"), p.get("chains"), p.get("parentProtocol")))

print("\n=== chainTvls 中含白名单链但 chains 不含（7 条内）===")
for i in NEW:
    p = by[i]
    tvk = [k.replace("-staking", "").replace("-vesting", "") for k in (p.get("chainTvls") or {})]
    tvk = sorted({k for k in tvk if k in CH})
    extra = [k for k in tvk if k not in (p.get("chains") or [])]
    if extra:
        print("  %s %-24s chainTvls有=%s 但 chains缺=%s" % (i, p.get("name"), tvk, extra))

print("\n=== 链命中总量与「chains 含该链」一致性 ===")
for c in CH:
    a = sum(1 for p in P if c in (p.get("chains") or []))
    b = sum(1 for p in P if any(k == c or k == c + "-staking" or k == c + "-vesting"
                                for k in (p.get("chainTvls") or {})))
    print("  %-16s chains成员 %4d · chainTvls含键 %4d" % (c, a, b))

print("\n=== Robinhood Chain 354 条中最近登记的 8 条 ===")
rh = [p for p in P if "Robinhood Chain" in (p.get("chains") or [])]
rh.sort(key=lambda p: p.get("listedAt") or 0, reverse=True)
for p in rh[:8]:
    print("  %-6s %-28s %s tvl=%s parent=%s"
          % (p.get("id"), p.get("name"), p.get("listedAt"), p.get("tvl"), p.get("parentProtocol")))

print("\n=== 空 chains 但 chainTvls 有非零量（全量）===")
e = [p for p in P if not p.get("chains")
     and any((v or 0) != 0 for k, v in (p.get("chainTvls") or {}).items()
             if not k.endswith(("-staking", "-vesting", "-borrowed", "-pool2", "-locked")))]
print("  条数", len(e))
for p in sorted(e, key=lambda x: -(x.get("listedAt") or 0))[:6]:
    print("  ", p.get("id"), p.get("name"), p.get("category"), p.get("tvl"),
          [k for k in (p.get("chainTvls") or {})][:5])
