import json
from datetime import datetime, timezone
from collections import Counter

P = json.load(open('/tmp/dl-p1.json'))
E = json.load(open('/home/runner/work/aeon-token/aeon-token/output/defillama/cb/r50.json'))
now = datetime.now(timezone.utc).timestamp()

empty_chain = sum(1 for p in P if not (p.get('chains') or []))
tvl_null = sum(1 for p in P if p.get('tvl') is None)
both = sum(1 for p in P if not (p.get('chains') or []) and p.get('tvl') is None)
la_missing = sum(1 for p in P if not p.get('listedAt'))
ec_la = sum(1 for p in P if not (p.get('chains') or []) and not p.get('listedAt'))
future = sum(1 for p in P if p.get('listedAt') and p['listedAt'] > now)
ids = [str(p.get('id')) for p in P]
num = [i for i in ids if i.isdigit()]
nonnum = [i for i in ids if not i.isdigit()]
single = sum(1 for p in P if len(p.get('chains') or []) == 1)
chainset = {c for p in P for c in (p.get('chains') or [])}
cnt = Counter(p['listedAt'] for p in P if p.get('listedAt'))
multi = [t for t, n in cnt.items() if n >= 3]
mx = max(cnt.items(), key=lambda kv: kv[1])
print('payload', len(P), 'empty_chain', empty_chain, 'tvl_null', tvl_null, 'empty&null', both)
print('listedAt_missing', la_missing, 'empty&la_missing', ec_la, 'future', future)
print('max_id', max(int(i) for i in num), 'numeric', len(num), 'nonnumeric', nonnum)
print('chain_tags', len(chainset), 'single_chain', single)
print('same-second>=3', len(multi), 'max', mx[1], datetime.fromtimestamp(mx[0], timezone.utc).isoformat())
print('chain_array_total', sum(len(p.get('chains') or []) for p in P))

u = [p for p in P if not p.get('url')]
d = [p for p in P if p.get('domain')]
neither = [p for p in P if not p.get('url') and not p.get('domain')]
print('url_empty', len(u), '%.1f%%' % (100 * len(u) / len(P)), 'domain_nonempty', len(d), 'both_empty', len(neither))

def age(p):
    la = p.get('listedAt')
    return None if not la else (now - la) / 86400.0

for lo, hi in [(0, 1), (1, 2), (2, 7), (7, 30), (30, 60), (60, 120), (120, 365), (365, 10 ** 9)]:
    g = [p for p in P if age(p) is not None and lo <= age(p) < hi]
    e = [p for p in g if not p.get('url')]
    print('  age %s-%s: %d/%d = %.1f%%' % (lo, hi, len(e), len(g), 100 * len(e) / len(g) if g else 0))

# per-month url-empty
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
for m in sorted(bym)[-6:]:
    a, b = bym[m]
    print('  month', m, '%d/%d = %.1f%%' % (a, b, 100 * a / b))

# structural delta attribution: which ids changed chains vs R50 snapshot
if isinstance(E, list):
    prev = {str(p.get('id')): p for p in E if isinstance(p, dict)}
    cur = {str(p.get('id')): p for p in P if isinstance(p, dict)}
    print('\nsnapshot both', len(prev), len(cur))
    NAME = {c for c, _ in [('Ethereum', 0), ('Base', 0), ('Solana', 0), ('Arbitrum', 0), ('Ink', 0), ('Binance', 0), ('BSC', 0), ('Optimism', 0), ('OP Mainnet', 0), ('Hyperliquid L1', 0), ('Robinhood Chain', 0)]}
    for pid in sorted(set(prev) & set(cur), key=lambda x: (len(x), x)):
        a, b = prev[pid], cur[pid]
        sa = [c for c in (a.get('chains') or []) if c in NAME]
        sb = [c for c in (b.get('chains') or []) if c in NAME]
        if sa != sb:
            print('  WHITELIST-CHAIN CHANGE', pid, b.get('name'), a.get('chains'), '->', b.get('chains'))
    gained = 0
    lost = 0
    for pid in set(prev) & set(cur):
        na = sum(1 for c in (prev[pid].get('chains') or []) if c in NAME)
        nb = sum(1 for c in (cur[pid].get('chains') or []) if c in NAME)
        if nb > na:
            gained += nb - na
        elif nb < na:
            lost += na - nb
    print('  whitelist slot gained(backfill)', gained, 'lost', lost)
else:
    print('no r50 snapshot:', type(E))
