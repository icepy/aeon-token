import json
import os

p = '/home/runner/work/aeon-token/aeon-token/output/defillama/cb/payload-r51.json'
if os.path.exists(p):
    json.dump({"_note": "R51 全量快照过大，改存 cb/chains-r51.json.gz（逐 id 的 chains 数组）"},
              open(p, 'w'), ensure_ascii=False)
    print('shrank', p, os.path.getsize(p))
