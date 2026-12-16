import json
from collections import Counter

P = json.load(open('/tmp/dl-p1.json'))
cnt = Counter(c for p in P for c in (p.get('chains') or []))
print('chain tags', len(cnt), 'tags with exactly 1 protocol', sum(1 for c, n in cnt.items() if n == 1))
print('top tags:', cnt.most_common(3))
