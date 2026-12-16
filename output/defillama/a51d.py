import json
from datetime import datetime, timezone

P = json.load(open('/tmp/dl-p1.json'))
WL = {'Ethereum', 'Base', 'Solana', 'Arbitrum', 'Ink', 'Binance', 'BSC', 'Optimism', 'OP Mainnet', 'Hyperliquid L1', 'Robinhood Chain'}
EX = {'CEX', 'Chain', 'Interface'}

only_chain = [p for p in P
              if not p.get('parentProtocol')
              and p.get('category') not in EX
              and (p.get('chains') or [])
              and not any(c in WL for c in (p.get('chains') or []))]
print('only-chain-dropped (payload-wide):', len(only_chain))
for p in sorted(only_chain, key=lambda x: int(x['id']))[-6:]:
    print('  ', p['id'], p['name'], p.get('chains'), p.get('category'))

# also check empty-chain & no parent & cat ok
only_empty = [p for p in P if not p.get('parentProtocol') and p.get('category') not in EX and not (p.get('chains') or [])]
print('empty-chain not-parent not-excl:', len(only_empty))
