import json

P = json.load(open('/tmp/dl-p1.json'))
ids = sorted(int(p['id']) for p in P if str(p.get('id', '')).isdigit())
s = set(ids)
missing = [n for n in range(9600, ids[-1] + 1) if n not in s]
print('max', ids[-1], 'missing in 9600..max:', missing)
