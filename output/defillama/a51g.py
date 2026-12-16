import json
from datetime import datetime, timezone

P = json.load(open('/tmp/dl-p1.json'))
def ts(s): return datetime.fromisoformat(s).timestamp()
A = ts('2026-12-15T00:01:00+00:00')
# which entries fall in the last ~3h before A (candidates for the +3 offset)
band = [p for p in P if p.get('listedAt') and A - 3 * 3600 <= p['listedAt'] <= A]
for p in sorted(band, key=lambda x: x['listedAt']):
    print(p['id'], p['name'], datetime.fromtimestamp(p['listedAt'], timezone.utc).strftime('%m-%dT%H:%M:%SZ'), p.get('chains'))
print('count in last 3h before A:', len(band))
# counts at several candidate refs
for ref_s in ('2026-12-14T23:02:00+00:00', '2026-12-14T22:00:00+00:00', '2026-12-15T00:01:00+00:00'):
    r = ts(ref_s)
    print(ref_s, [sum(1 for p in P if p.get('listedAt') and r - d * 86400 <= p['listedAt'] <= r) for d in (7, 30, 90)])
