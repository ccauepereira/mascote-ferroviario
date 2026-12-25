"""Injeta defeitos em cópias temporárias da V7.2 e confere se o validador acusa cada um.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07_2/sabotage.py -- <pasta temporária> [caso ...]

Grava <pasta>/<caso>.blend (ou .json, no caso do contrato), roda validate.py em cada cópia, duas por vez,
e imprime a tabela. Os BLEND e o contrato canônicos só são lidos.
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from protected_blend import git_blob  # noqa: E402

V72, CONTRACT = ROOT/'blender/blockout/mascote_sculpt_v07_2.blend', ROOT/'engineering/interfaces/body_interfaces_v1_0_0.json'
args = sys.argv[sys.argv.index('--')+1:]
out, only = Path(args[0]).resolve(), args[1:]
if ROOT in out.parents:
    raise SystemExit('Use uma pasta fora do repositório.')
out.mkdir(parents=True, exist_ok=True)
before = git_blob(V72), git_blob(CONTRACT)


def move(name, change):
    for v in bpy.data.objects[name].data.vertices:
        v.co = change(*v.co)


def inward():
    move('Cauda', lambda x, y, z: (x+14*min(1, max(0, (85-z)/15)), y, z))


def lifted():
    move('Cauda', lambda x, y, z: (x, y, z+4*min(1, max(0, (85-z)/15))))


def root():
    move('Cauda', lambda x, y, z: (x+.5*(z > 93), y, z))


def leg():
    bpy.data.objects['Perna E'].data.vertices[0].co.x += .01


# caso: (o que muda, função, trecho que a pendência certa contém)
CASES = {'cauda_entre_as_pernas': ('cauda deslocada 14 mm para o meio, abaixo de Z 85', inward, 'pixels da cauda'),
         'ponta_acima_da_bainha': ('parte baixa da cauda 4 mm mais alta', lifted, 'bainha do short'),
         'raiz_mexida': ('raiz 0,5 mm para o lado', root, 'a raiz mudou'),
         'perna_modificada': ('um vértice da perna esquerda 0,01 mm fora do lugar', leg, 'mudaram')}
CASES = {k: v for k, v in CASES.items() if not only or k in only}
jobs = {}
for case, (_, change, _) in CASES.items():
    bpy.ops.wm.open_mainfile(filepath=str(V72))
    change()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{case}.blend'), copy=True)
    jobs[case] = {'V072_IN': str(out/f'{case}.blend')}
for case, text, part, edit in (
        ('contrato_segmento', 'tail_segment 1 mm mais alto só no contrato', 'contrato difere',
         lambda d, i: i['tail_segment']['position_mm'].__setitem__(2, i['tail_segment']['position_mm'][2]+1)),
        ('contrato_reaberto', 'contrato aprovado devolvido a pending_approval', 'continuar congelado',
         lambda d, i: [x.__setitem__(k, 'pending_approval') for x, k in [(d, 'status'), *((v, 'approval_status') for v in i.values())]])):
    if only and case not in only:
        continue
    doc = json.loads(CONTRACT.read_text(encoding='utf-8'))
    edit(doc, {i['interface_id']: i for i in doc['interfaces']})
    (out/f'{case}.json').write_text(json.dumps(doc, ensure_ascii=False), encoding='utf-8')
    CASES[case] = (text, None, part)
    jobs[case] = {'V072_CONTRACT': str(out/f'{case}.json')}


def run(case):
    env = {**os.environ, **jobs[case], 'V072_REPORT': str(out/f'{case}.md')}
    done = subprocess.run([bpy.app.binary_path, '-b', '--factory-startup', '--python-exit-code', '1', '-P', str(HERE/'validate.py')],
                          env=env, capture_output=True, text=True)
    found = [line[len('PENDÊNCIA: '):] for line in done.stdout.splitlines() if line.startswith('PENDÊNCIA: ')]
    return case, done.returncode, found


with ThreadPoolExecutor(2) as pool:
    results = list(pool.map(run, CASES))
caught = 0
print('\n| Caso | Defeito injetado | Pendência esperada apareceu |\n| --- | --- | --- |')
for case, code, found in results:
    text, _, part = CASES[case]
    ok = code != 0 and any(part in f for f in found)
    caught += ok
    print(f'| {case} | {text} | {"sim" if ok else "NÃO"} |')
    for f in found:
        print(f'    {case}: {f[:150]}')
print(f'\n{caught} de {len(CASES)} detectados; canônicos intactos: {before == (git_blob(V72), git_blob(CONTRACT))}')
sys.exit(caught != len(CASES) or before != (git_blob(V72), git_blob(CONTRACT)))
