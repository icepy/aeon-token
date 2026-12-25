import json, datetime

p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
LATE = 2  # 9739/9740 listedAt 早于上轮锚点却未出现在上轮 payload

print("探上轮锚点：给定时点 T，三窗按「上轮记录 − 滑出 + 滑入 + 晚挂载」是否闭合")
print("T(UTC)     7d           30d          90d       结论")
for hh, mm in [(0, 0), (0, 1), (0, 2), (0, 5), (0, 6), (0, 30), (12, 0), (23, 0)]:
    PREV = datetime.datetime(2026, 12, 24, hh, mm, tzinfo=tz).timestamp()
    row = []
    ok = True
    for days, prevrec in ((7, 65), (30, 240), (90, 975)):
        lo_now = NOW - days * 86400
        lo_prev = PREV - days * 86400
        cur = sum(1 for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_now <= r["listedAt"] <= NOW)
        so = sum(1 for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo_now)
        si = sum(1 for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and PREV < r["listedAt"] <= NOW)
        resid = cur - (prevrec - so + si) - LATE
        row.append("%d(%+d)" % (cur, resid))
        if resid != 0:
            ok = False
    print("%02d:%02dZ   %-12s %-12s %-12s %s" % (hh, mm, row[0], row[1], row[2], "ALL CLOSED" if ok else ""))

# 边界敏感条目：90d 低界附近 30 分钟内
print("\n90d 低界附近（09-25T00:00–00:10Z）条目：")
lo_now = NOW - 90 * 86400
for pid, r in sorted(d.items(), key=lambda kv: kv[1].get("listedAt") or 0):
    la = r.get("listedAt")
    if isinstance(la, (int, float)) and lo_now - 600 <= la <= lo_now + 600:
        print("  %s %-26s %s  距低界 %+.0fs" % (
            pid, (r.get("name") or "")[:26],
            datetime.datetime.fromtimestamp(la, tz).strftime("%m-%dT%H:%M:%SZ"), la - lo_now))
