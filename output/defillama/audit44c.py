#!/usr/bin/env python3
# 三窗配平：R1=上轮参考(12-07T00:02Z) → R2=本轮 base(12-08T00:02Z)
import json, urllib.request
from datetime import datetime, timezone

API = "https://api.llama.fi/protocols"
UA = {"User-Agent": "defillama-radar/audit44c", "Cache-Control": "no-cache"}
with urllib.request.urlopen(urllib.request.Request(API + "?_cb=20261209d", headers=UA), timeout=60) as f:
    p = json.loads(f.read().decode())

R1 = datetime(2026, 12, 7, 0, 2, tzinfo=timezone.utc)
R2 = datetime(2026, 12, 8, 0, 2, 2, tzinfo=timezone.utc)
prev = {7: 60, 30: 237, 90: 997}   # 第 43 轮实测（base 口径）

la = [(x.get("listedAt"), x.get("name"), str(x.get("id"))) for x in p if isinstance(x.get("listedAt"), (int, float))]
for days in (7, 30, 90):
    lo1 = R1.timestamp() - days*86400
    lo2 = R2.timestamp() - days*86400
    slid_in = [t for t in la if R1.timestamp() < t[0] <= R2.timestamp()]
    slid_out = [t for t in la if lo1 < t[0] <= lo2]
    got = len([t for t in la if lo2 <= t[0] <= R2.timestamp()])
    print("%dd: 上轮 %d − 滑出 %d + 滑入 %d = 预期 %d · 实测 %d %s"
          % (days, prev[days], len(slid_out), len(slid_in), prev[days]-len(slid_out)+len(slid_in), got,
             "✓" if prev[days]-len(slid_out)+len(slid_in) == got else "✗ 残差 %d" % (got-(prev[days]-len(slid_out)+len(slid_in)))))
    if days == 90:
        print("   90d 滑出:", [(datetime.fromtimestamp(t[0], timezone.utc).strftime("%m-%dT%H:%M"), t[1]) for t in slid_out])
    if days == 7:
        print("   7d 滑入:", [(datetime.fromtimestamp(t[0], timezone.utc).strftime("%m-%dT%H:%M"), t[1]) for t in slid_in])
        print("   7d 滑出:", [(datetime.fromtimestamp(t[0], timezone.utc).strftime("%m-%dT%H:%M"), t[1]) for t in slid_out])

# 边界敏感度
for sec in (0, 2, 60):
    R1b = datetime(2026, 12, 7, 0, 2, sec, tzinfo=timezone.utc)
    out = [len([t for t in la if R1b.timestamp()-d*86400 < t[0] <= R2.timestamp()-d*86400]) for d in (7,30,90)]
    print("边界 sec=%d 滑出 %s" % (sec, out))
