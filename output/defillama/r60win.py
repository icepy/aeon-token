import json, os, datetime

BASE = "/home/runner/work/aeon-token/aeon-token"
p = json.load(open("/tmp/p-regular.json"))

# reference times
REF_NOW = os.path.getmtime("/tmp/p-regular.json")   # 取数时刻
REF_NOW = datetime.datetime.fromtimestamp(REF_NOW, datetime.timezone.utc)
REF_PREV = datetime.datetime(2026, 12, 24, 0, 1, 0, tzinfo=datetime.timezone.utc)
REF_NOW = datetime.datetime(2026, 12, 25, 0, 1, 30, tzinfo=datetime.timezone.utc)
print("ref_now", REF_NOW.isoformat(), "ref_prev", REF_PREV.isoformat())

recs = []
for x in p:
    if not isinstance(x, dict):
        continue
    pid = str(x.get("id") or "")
    la = x.get("listedAt")
    if isinstance(la, (int, float)):
        recs.append((pid, float(la), x.get("name")))
    else:
        recs.append((pid, None, x.get("name")))

print("total", len(recs), "listedAt 缺失", sum(1 for r in recs if r[1] is None))


def count(ref, days):
    lo = ref.timestamp() - days * 86400
    return [r for r in recs if r[1] is not None and lo <= r[1] <= ref.timestamp()]


for days, prevrec in ((7, 65), (30, 240), (90, 975)):
    cur = count(REF_NOW, days)
    prev_ref_count = count(REF_PREV, days)
    lo_now = REF_NOW.timestamp() - days * 86400
    lo_prev = REF_PREV.timestamp() - days * 86400
    slide_out = [r for r in recs if r[1] is not None and lo_prev <= r[1] < lo_now]
    slide_in = [r for r in recs if r[1] is not None and REF_PREV.timestamp() < r[1] <= REF_NOW.timestamp()]
    chk = prevrec - len(slide_out) + len(slide_in)
    print("\n%dd: 上轮记录 %d → 本轮实测 %d | 滑出 %d %s | 滑入 %d %s | 配平 %d %s" % (
        days, prevrec, len(cur), len(slide_out),
        sorted(((r[2] or r[0], datetime.datetime.fromtimestamp(r[1], datetime.timezone.utc).strftime('%m-%dT%H:%M:%SZ')) for r in slide_out), key=lambda z: z[1]),
        len(slide_in),
        sorted(((r[2] or r[0], datetime.datetime.fromtimestamp(r[1], datetime.timezone.utc).strftime('%m-%dT%H:%M:%SZ')) for r in slide_in), key=lambda z: z[1]),
        chk, "CLOSED" if chk == len(cur) else "OPEN"))
    # also count at prev ref with current payload
    print("   同 payload 在 ref_prev 计数 %d（与上轮记录差 %+d）" % (len(prev_ref_count), len(prev_ref_count) - prevrec))
