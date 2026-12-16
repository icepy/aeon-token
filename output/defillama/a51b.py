import json
from datetime import datetime, timezone

P = json.load(open('/tmp/dl-p1.json'))
now = datetime.now(timezone.utc).timestamp()

for lo, hi in [(0, 1), (1, 2), (2, 7), (7, 30), (30, 60), (60, 120), (120, 365), (365, 10 ** 9)]:
    g = [p for p in P if p.get('listedAt') and lo <= (now - p['listedAt']) / 86400.0 < hi]
    e = [p for p in g if not p.get('url')]
    e2 = [p for p in g if not p.get('url') and not p.get('domain')]
    print('age %-4s-%-10s n=%-5d url_empty=%-4d %.1f%%  both_empty=%-4d %.1f%%'
          % (lo, hi, len(g), len(e), 100 * len(e) / len(g) if g else 0,
             len(e2), 100 * len(e2) / len(g) if g else 0))

bym = {}
for p in P:
    la = p.get('listedAt')
    if not la:
        continue
    m = datetime.fromtimestamp(la, timezone.utc).strftime('%Y-%m')
    bym.setdefault(m, [0, 0])
    bym[m][1] += 1
    if not p.get('url'):
        bym[m][0] += 1
for m in sorted(bym)[-5:]:
    a, b = bym[m]
    print('month', m, '%d/%d = %.1f%%' % (a, b, 100 * a / b))

# the 18 new vs url/domain
NEW = ['9648','9649','9650','9651','9652','9653','9654','9655','9656','9657','9658','9659','9660','9661','9662','9663','9664','9665','9666','9667','9668']
byid = {str(p.get('id')): p for p in P}
print('\nnewly listed (21) url/domain:')
urln = domn = 0
for i in NEW:
    p = byid.get(i)
    if not p:
        continue
    if p.get('url'):
        urln += 1
    if p.get('domain'):
        domn += 1
print('  url nonempty %d/21 · domain nonempty %d/21' % (urln, domn))
