import json
from datetime import datetime, timezone

P = json.load(open('/tmp/dl-p1.json'))
byid = {str(p.get('id')): p for p in P}
NEW = ['9648','9649','9650','9651','9652','9653','9654','9655','9656','9657','9658','9659','9660','9661','9662','9663','9664','9665','9666','9667','9668']
R = {}
R['SUPRO'] = byid['9663']
R['Plether'] = byid['9650']
R['XClear'] = byid['9656']
R['Spin'] = byid['9652']
R['Mint'] = byid['9649']
R['BELL'] = byid['9662']
for k, p in R.items():
    print(k, '|', p['name'], '|', '/'.join(p['chains']), '| $%.2f' % (p['tvl'] or 0), '|', p['category'], '|',
          datetime.fromtimestamp(p['listedAt'], timezone.utc).strftime('%m-%d %H:%MZ'), '|', p.get('domain'), '|',
          'parent=', p.get('parentProtocol'), '| in_names=', None)
print()
# tvl sum of reportable
print('reportable tvl total $%.2f' % sum((R[k]['tvl'] or 0) for k in R))
# listedAt spread of 21
las = sorted(byid[i]['listedAt'] for i in NEW if byid[i].get('listedAt'))
print('new listedAt span', datetime.fromtimestamp(las[0], timezone.utc).isoformat(), '->', datetime.fromtimestamp(las[-1], timezone.utc).isoformat(), 'hours', round((las[-1]-las[0])/3600, 2))
# max gap
gaps = [(las[i+1]-las[i]) for i in range(len(las)-1)]
print('min gap sec', min(gaps), 'max gap hours', round(max(gaps)/3600, 2))
# same-second groups
from collections import Counter
c = Counter(byid[i]['listedAt'] for i in NEW if byid[i].get('listedAt'))
print('same-second dup in new:', {datetime.fromtimestamp(t,timezone.utc).isoformat(): n for t, n in c.items() if n > 1})
