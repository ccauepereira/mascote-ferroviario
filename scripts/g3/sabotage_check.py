"""Confere as cópias estragadas por sabotage.py: cada uma tem de ser recusada pelo motivo certo, e a original aceita. Python puro."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT, CACHE = HERE.parents[1], Path(os.environ['G3_CACHE'])
text = (HERE/'sabotage.py').read_text(encoding='utf-8')
CASES = eval(re.search(r'CASES = (\{.*?\n?\s*\'montagem\'.*?\)\})', text, re.S).group(1))


def start(case, names, check, pieces):
    out = CACHE/'sabotagem'/('laudo_'+case)
    env = {'G3_SO': ','.join(names), 'G3_PECAS': str(pieces), 'G3_CHECKS': str(out), 'G3_CACHE': str(CACHE), 'PATH': os.environ['PATH']}
    cmd = ['systemd-run', '--user', '--quiet', '--collect', '--wait', '--pipe', '-p', 'MemoryMax=1200M', '-p', 'MemorySwapMax=0', f'--working-directory={ROOT}',
           *[f'--setenv={k}={v}' for k, v in env.items()], 'blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P', str(HERE/'checks.py'), '--', *check.split()]
    return subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL), out/(check.replace(' ', '_')+'.json')


rows, bad = [], 0
for case, (names, check, needle) in CASES.items():
    runs = [start(case, names, check, CACHE/'sabotagem'/case), start(case+'_certa', names, check, CACHE/'pecas')]
    found = []
    for process, path in runs:
        code = process.wait()
        found.append(json.loads(path.read_text(encoding='utf-8'))['falhas'] if code == 0 else None)
    ok = found[0] is not None and any(needle in f for f in found[0]) and found[1] == []
    bad += not ok
    rows.append({'caso': case, 'recusada': ok, 'motivo': found[0], 'original': found[1]})
    print('recusada' if ok else 'NÃO RECUSADA', case, found, flush=True)
(CACHE/'checks/sabotagem.json').write_text(json.dumps({'falhas': [r['caso'] for r in rows if not r['recusada']], 'casos': rows}, ensure_ascii=False, indent=1), encoding='utf-8')
sys.exit(bool(bad))
