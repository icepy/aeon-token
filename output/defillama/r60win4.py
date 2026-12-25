import json, datetime

p = json.load(open("/tmp/p-regular.json"))
d = {str(x.get("id")): x for x in p if isinstance(x, dict)}
tz = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
PREV = datetime.datetime(2026, 12, 24, 0, 1, 0, tzinfo=tz).timestamp()
f = lambda t: datetime.datetime.fromtimestamp(t, tz).strftime("%m-%dT%H:%M:%SZ")

print("锚点: 上轮 12-24T00:01Z → 本轮 12-25T00:01:30Z（相隔 %.1fh）\n" % ((NOW - PREV) / 3600))
for days, prevrec in ((7, 65), (30, 240), (90, 975)):
    lo_now, lo_prev = NOW - days * 86400, PREV - days * 86400
    cur = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_now <= r["listedAt"] <= NOW]
    so = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo_now]
    si = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and PREV < r["listedAt"] <= NOW]
    formula = prevrec - len(so) + len(si)
    print("%dd: 上轮记录 %d · 滑出 %d · 滑入 %d → 公式 %d · 实测 %d · 差 %+d" %
          (days, prevrec, len(so), len(si), formula, len(cur), len(cur) - formula))
    print("    滑出日集合: %s" %
          sorted({f(r["listedAt"])[:5] for r in so}))
    print("    滑入(全部为当轮新增): %s" %
          (sorted({("%s" % f(r["listedAt"])[:5]) for r in si})))
print("\n晚挂载 2 条（listedAt 早于上轮锚点、上轮 payload 里没有）:")
for pid in ("9739", "9740"):
    print("   %s %-12s %s" % (pid, d[pid]["name"], f(d[pid]["listedAt"])))
