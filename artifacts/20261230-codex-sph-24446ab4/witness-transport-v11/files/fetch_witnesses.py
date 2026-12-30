"""Run next to witness-index.json. Only verified objects from the pinned public UD data commit are installed."""
import hashlib,json,re,urllib.request
from pathlib import Path
base=Path(__file__).resolve().parent
remote='https://raw.githubusercontent.com/ud-tetra/UD/0fd3e4b99f6945c77e7dc88de9d454a14d2c23b6/captures/2026-12-30T162758Z-codex-251850e4-f928-4003-9b46-84bb17a12906/'
idx=json.loads((base/'witness-index.json').read_text())
sums={n:h for h,n in [s.split(None,1) for s in (base/'SHA256SUMS').read_text().splitlines()]}
if len(idx)!=36:raise SystemExit('Unexpected witness count')
for r in idx:
    n=r['path']
    if not re.fullmatch(r'witnesses/block_[0-9]{3}\.npz',n) or r['url']!=remote+n or r['sha256']!=sums[n]:
        raise SystemExit('Unexpected witness record')
    dst=base/n
    dst.parent.mkdir(exist_ok=True)
    if dst.is_file():
        data=dst.read_bytes()
    else:
        with urllib.request.urlopen(remote+n,timeout=120) as f:
            data=f.read(r['size_bytes']+1)
    if len(data)!=r['size_bytes'] or hashlib.sha256(data).hexdigest()!=sums[n]:raise SystemExit('Invalid bytes: '+n)
    if not dst.exists():
        with dst.open('xb') as fd:fd.write(data)
    print('verified',n)

