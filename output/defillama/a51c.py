import json
from datetime import datetime, timezone

P = json.load(open('/tmp/dl-p1.json'))
byid = {str(p.get('id')): p for p in P}
NEW = ['9648','9649','9650','9651','9652','9653','9654','9655','9656','9657','9658','9659','9660','9661','9662','9663','9664','9665','9666','9667','9668']

ec_new = [i for i in NEW if not (byid[i].get('chains') or [])]
null_new = [i for i in NEW if byid[i].get('tvl') is None]
print('new with chains=[]:', len(ec_new), ec_new)
print('new with tvl=None:', len(null_new), null_new)
print('new with tvl=0:', [i for i in NEW if byid[i].get('tvl') == 0])
print('R50 empty_chain 1738 -> now 1744 = +6 ; new empties', len(ec_new))
print('R50 tvl_null 2611 -> now 2616 = +5 ; new nulls', len(null_new))
print('R50 empty&la 976 -> now 974 = -2')
# which of the new empties have listedAt
print('empty new with listedAt:', [i for i in ec_new if byid[i].get('listedAt')])
# chain slot contribution from new entries to whitelist
WL = ['Ethereum','Base','Solana','Arbitrum','Ink','Binance','BSC','Optimism','OP Mainnet','Hyperliquid L1','Robinhood Chain']
from collections import Counter
c = Counter()
for i in NEW:
    for ch in (byid[i].get('chains') or []):
        if ch in WL:
            c[ch] += 1
print('new whitelist slot contribution:', dict(c), 'total', sum(c.values()))
# reportable 6
REP = ['9663','9650','9656','9652','9649','9662']
for i in REP:
    p = byid[i]
    print(i, p['name'], '| chains', p['chains'], '| tvl', p['tvl'], '| cat', p['category'], '| listedAt',
          datetime.fromtimestamp(p['listedAt'], timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
          '| domain', p.get('domain'))
