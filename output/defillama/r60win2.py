import json, datetime

BASE = "/home/runner/work/aeon-token/aeon-token"
p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
fmt = lambda t: datetime.datetime.fromtimestamp(t, tz).strftime("%m-%dT%H:%M:%SZ")

PREV = datetime.datetime(2026, 12, 24, 0, 5, 0, tzinfo=tz).timestamp()  # R59 实际取数时刻
NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()

new_ids = ["9739", "9740", "9741", "9742", "9743", "9744", "9745", "9746", "9747", "9748", "9749", "9750"]
print("新增 12 条 listedAt vs R59 锚点：")
pre_anchor = []
for pid in new_ids:
    la = d[pid].get("listedAt")
    flag = "<= 锚点(晚挂载)" if la <= PREV else ""
    if la <= PREV:
        pre_anchor.append(pid)
    print("  %s %-22s %s  %s" % (pid, d[pid].get("name"), fmt(la), flag))

print("\nlistedAt 早于 R59 锚点的新增: %s  (%d 条)" % (pre_anchor, len(pre_anchor)))
print("⇒ 三窗系统性偏移应恰为 +%d" % len(pre_anchor))

for days, prevrec in ((7, 65), (30, 240), (90, 975)):
    lo_now = NOW - days * 86400
    lo_prev = PREV - days * 86400
    cur = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_now <= r["listedAt"] <= NOW]
    so = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo_now]
    si = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and PREV < r["listedAt"] <= NOW]
    formula = prevrec - len(so) + len(si)
    resid = len(cur) - formula - len(pre_anchor)
    print("%dd: %d −%d +%d = %d | 实测 %d | 差 %+d | 扣晚挂载 %d → 残差 %d %s"
          % (days, prevrec, len(so), len(si), formula, len(cur), len(cur) - formula,
             len(pre_anchor), resid, "CLOSED" if resid == 0 else "OPEN"))
