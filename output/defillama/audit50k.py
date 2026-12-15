#!/usr/bin/env python3
"""第 50 轮 k：空链 +4 的第 4 条归属（3 条新增之外）。只读。"""
import json, urllib.request
from datetime import datetime, timezone

req = urllib.request.Request("https://api.llama.fi/protocols", headers={"User-Agent": "dl-audit50k"})
with urllib.request.urlopen(req, timeout=90) as r:
    P = json.loads(r.read().decode("utf-8"))

e = [p for p in P if not (p.get("chains") or [])]
print("空链总数", len(e))
print("其中 listedAt 缺失", sum(1 for p in e if not p.get("listedAt")))
print("其中 tvl 非 None", sum(1 for p in e if p.get("tvl") is not None))
print("\n空链且有 listedAt 的，按登记时间倒序前 12 条（新增 3 条之外谁是新进来的）:")
g = [p for p in e if p.get("listedAt")]
g.sort(key=lambda p: -p["listedAt"])
for p in g[:12]:
    print("  %-6s %-28s %s %s parent=%s tvl=%s"
          % (p.get("id"), p.get("name"),
             datetime.fromtimestamp(p["listedAt"], timezone.utc).strftime("%m-%dT%H:%M"),
             p.get("category"), p.get("parentProtocol"), p.get("tvl")))

print("\n空链且 listedAt >= 12-01 的条数:", sum(1 for p in g if p["listedAt"] >= 1764547200))
