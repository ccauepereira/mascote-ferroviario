"""Injeta defeitos em cópias temporárias da V7 e confere se o validador acusa cada um.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07/sabotage.py -- <pasta temporária>

Grava <pasta>/<caso>.blend (ou .json, no caso do contrato), roda validate.py em cada cópia, três por vez,
e imprime a tabela. O BLEND e o contrato canônicos só são lidos.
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
sys.path[:0] = [str(HERE), str(HERE.parent)]
from protected_blend import git_blob  # noqa: E402

V7, CONTRACT = ROOT/'blender/blockout/mascote_sculpt_v07.blend', ROOT/'engineering/interfaces/body_interfaces_v1_0_0.json'
out = Path(sys.argv[sys.argv.index('--')+1]).resolve()
if ROOT in out.parents:
    raise SystemExit('Use uma pasta fora do repositório.')
out.mkdir(parents=True, exist_ok=True)
before = git_blob(V7), git_blob(CONTRACT)


def move(names, change):
    for n in names:
        for v in bpy.data.objects[n].data.vertices:
            v.co = change(*v.co)


def shoulders():
    move(['Camisa • caixa torácica'], lambda x, y, z: (x*(1-.10*min(1, max(0, (z-118)/10))), y, z))


def cleats():
    for n, s in (('Chuteira D', 1), ('Chuteira E', -1)):
        move([n], lambda x, y, z: (s*29.6+(x-s*29.6)*1.2, 3.6+(y-3.6)*1.25, z))


def tail():
    move(['Cauda'], lambda x, y, z: (x+17*min(1, max(0, (95-z)/20)), y+16*min(1, max(0, (95-z)/20)), z))


def ankle():
    move(['Meião D', 'Meião E'], lambda x, y, z: (x, y+1.2, z))


def height():
    move(['Cabeça • focinho e mandíbula'], lambda x, y, z: (x, y, z+3*max(0, (z-185)/15)))


def head():
    bpy.data.objects['Olho D'].data.vertices[0].co.x += .01


# caso: (o que muda, função, trecho que a pendência certa contém)
CASES = {'ombros_reduzidos': ('ombros e mangas 10% mais estreitos', shoulders, ('marco', 'contorno')),
         'chuteiras_ampliadas': ('chuteiras 25% mais compridas e 20% mais largas', cleats, ('marco', 'contorno')),
         'cauda_na_perna': ('cauda desviada para dentro da perna direita', tail, ('interseção proibida', 'Folga cauda')),
         'interface_deslocada': ('meiões 1,2 mm à frente, com o contrato antigo', ankle, ('contrato difere',)),
         'altura_alterada': ('nadadeira 3 mm mais alta', height, ('Altura total',)),
         'cabeca_modificada': ('um vértice do olho direito 0,01 mm fora do lugar', head, ('objeto protegido mudou',))}
jobs = {}
for case, (text, change, _) in CASES.items():
    bpy.ops.wm.open_mainfile(filepath=str(V7))
    change()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'{case}.blend'), copy=True)
    jobs[case] = {'V07_IN': str(out/f'{case}.blend')}
for case, text, name, field, key, step in (
        ('contrato_dimensao', 'largura do braço direito 1 mm maior só no contrato', 'right_arm', 'nominal_dimensions_mm', 'width_u', 1),
        ('contrato_posicao', 'cós do short 1 mm mais alto só no contrato', 'shorts_waist', 'position_mm', 2, 1)):
    doc = json.loads(CONTRACT.read_text(encoding='utf-8'))
    next(i for i in doc['interfaces'] if i['interface_id'] == name)[field][key] += step
    (out/f'{case}.json').write_text(json.dumps(doc, ensure_ascii=False), encoding='utf-8')
    CASES[case] = (text, None, ('contrato',))
    jobs[case] = {'V07_CONTRACT': str(out/f'{case}.json')}


def run(case):
    env = {**os.environ, **jobs[case], 'V07_REPORT': str(out/f'{case}.md')}
    p = subprocess.run([bpy.app.binary_path, '-b', '--factory-startup', '--python-exit-code', '1', '-P', str(HERE/'validate.py')],
                       env=env, capture_output=True, text=True)
    return case, p.returncode, [line[11:] for line in p.stdout.splitlines() if line.startswith('PENDÊNCIA: ')]


missed = 0
print('\n| Sabotagem | Detectada | Pendências acusadas |\n| --- | --- | --- |')
with ThreadPoolExecutor(3) as pool:
    for case, code, found in pool.map(run, jobs):
        text, _, expected = CASES[case]
        ok = bool(code) and any(e in f for e in expected for f in found)
        missed += not ok
        first = sorted(found, key=lambda f: not any(e in f for e in expected))
        print(f'| {text} | {"Sim" if ok else "**Não**"} | {len(found)}: {"; ".join(first[:2]) or "nenhuma"} |')
if (git_blob(V7), git_blob(CONTRACT)) != before:
    raise SystemExit('ERRO: a sabotagem alterou um arquivo canônico')
print(f'\nNão detectadas: {missed}')
sys.exit(bool(missed))
