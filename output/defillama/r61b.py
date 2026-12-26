import json, datetime

tz = datetime.timezone.utc
def f(t):
    return datetime.datetime.fromtimestamp(t, tz).strftime("%m-%dT%H:%M:%SZ")

cur = json.load(open("/tmp/cb61.json"))
d = {}
for x in cur:
    if isinstance(x, dict):
        d[str(x.get("id"))] = x

# 前锚点 = R60 记录锚点 12-25T00:01:30Z；本轮锚点 = 本次抓取 12-26T00:01:59Z
prev_anchor = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=tz).timestamp()
recs = {7: 71, 30: 243, 90: 967}

new_ids = {"9751", "9752", "9753"}

for now_label, NOW in (
        ("抓取时刻 12-26T00:02Z", datetime.datetime(2026, 12, 26, 0, 1, 59, tzinfo=tz).timestamp()),
        ("源站 last-modified 12-25T23:38:16Z",
         datetime.datetime(2026, 12, 25, 23, 38, 16, tzinfo=tz).timestamp())):
    print("== 锚点:", now_label, "相隔 %.2fh" % ((NOW - prev_anchor) / 3600))
    for days in (7, 30, 90):
        lo_now = NOW - days * 86400
        lo_prev = prev_anchor - days * 86400
        cur_cnt = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_now <= r["listedAt"] <= NOW]
        slide_out = [r for r in d.values() if isinstance(r.get("listedAt"), (int, float)) and lo_prev <= r["listedAt"] < lo_now]
        # 滑入 = 本轮新增 id 集合（纪律：不能用 listedAt 与上轮锚点比大小去截）
        slide_in = [d[i] for i in new_ids]
        formula = recs[days] - len(slide_out) + len(slide_in)
        print("  %2dd: 上轮记录 %3d · 滑出 %2d · 滑入 %d → 公式 %3d · 实测 %3d · 差 %+d"
              % (days, recs[days], len(slide_out), len(slide_in), formula, len(cur_cnt),
                 len(cur_cnt) - formula))
        print("       滑出日: %s" % sorted({f(r["listedAt"])[:5] for r in slide_out}))
    print()

# 晚挂载：本轮新增里 listedAt < 上轮锚点 的条数
late = [(i, d[i].get("name"), f(d[i]["listedAt"])) for i in new_ids
        if isinstance(d[i].get("listedAt"), (int, float)) and d[i]["listedAt"] < prev_anchor]
print("晚挂载（listedAt < 上锚点 12-25T00:01:30Z）:", len(late))
for row in late:
    print("   ", row)
