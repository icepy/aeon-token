#!/usr/bin/env python3
"""第 49 轮 l：确定「单条只因链」的历史定义。只读。"""
import json, urllib.request
from collections import Counter

req = urllib.request.Request("https://api.llama.fi/protocols?_cb=49l",
                             headers={"User-Agent": "dl-audit49l", "Cache-Control": "no-cache"})
with urllib.request.urlopen(req, timeout=60) as r:
    P = json.loads(r.read().decode("utf-8"))

CHAINS = ["Ethereum", "Base", "Solana", "Arbitrum", "Ink", "Binance", "BSC",
          "Optimism", "OP Mainnet", "Hyperliquid L1", "Robinhood Chain"]
c = Counter()
for p in P:
    for ch in (p.get("chains") or []):
        c[ch] += 1
print("distinct 链名 =", len(c))
print("只被 1 个协议使用的链名 =", sum(1 for v in c.values() if v == 1), "  (R48 记「单条只因链 145」)")
print("只被 2 个 =", sum(1 for v in c.values() if v == 2))

# 另一候选：白名单外链名个数
nonwl = {k: v for k, v in c.items() if k not in CHAINS}
print("非白名单链名 =", len(nonwl))
print("非白名单且只 1 协议 =", sum(1 for v in nonwl.values() if v == 1))
