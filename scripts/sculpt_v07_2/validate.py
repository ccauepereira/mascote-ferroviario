"""Mede a V7.2 contra a V7, as regras da cauda e o contrato; escreve reports/sculpt_v07_2_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07_2/validate.py

V072_IN troca o BLEND, V072_CONTRACT o contrato e V072_REPORT o destino (usados nas sabotagens).
Sai com erro se houver pendência. Aprovação técnica não é aprovação visual.
"""
import ast
import csv
import hashlib
import json
import math
import os
import pickle
import subprocess
import sys
import tempfile
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import interface  # noqa: E402  (aponta `interfaces` para o BLEND e a receita da V7.2)
import interfaces  # noqa: E402
import tail  # noqa: E402
import validate_interfaces  # noqa: E402
from protected_blend import CONSTRAINTS, git_blob  # noqa: E402

V7 = ROOT/'blender/blockout/mascote_sculpt_v07.blend'
V7_BLOB = '66d5f9fc7dfc32e12e79dedfdd2af93a632319df'
CANON = ROOT/interface.BLEND
V72 = Path(os.environ.get('V072_IN', CANON)).resolve()
CONTRACT = Path(os.environ.get('V072_CONTRACT', ROOT/interfaces.CONTRACT)).resolve()
REPORT = Path(os.environ.get('V072_REPORT', ROOT/'reports/sculpt_v07_2_validation.md'))
TAIL, SHORTS = 'Cauda', interfaces.SHORTS
limits_file = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))
LIMITS = {i['metric']: (i['min'], i['max']) for i in limits_file['limits']}
bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


def borrow(path, wanted, extra):
    """Definições escolhidas de outro validador, sem executá-lo."""
    keep = [n for n in ast.parse(path.read_text(encoding='utf-8')).body if getattr(n, 'name', None) in wanted]
    space = {'__file__': str(path), **extra}
    exec(compile(ast.Module(keep, []), str(path), 'exec'), space)
    return space


V = borrow(ROOT/'scripts/sculpt_v04/validate.py', {'matrix', 'props', 'fingerprint', 'islands', 'volume', 'edge_stats'},
           {'bpy': bpy, 'hashlib': hashlib, 'math': math, 'Vector': Vector})


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    graph, out = bpy.context.evaluated_depsgraph_get(), {}
    for o in bpy.data.objects:
        if o.type == 'MESH':
            mesh = o.evaluated_get(graph).to_mesh()
            out[o.name] = [o.matrix_world @ v.co for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]
    look = {o.name: ([m and m.name for m in o.data.materials], [c.name for c in o.users_collection], len(o.modifiers))
            for o in bpy.data.objects if o.type == 'MESH'}
    return out, V['fingerprint'](), look


m7, fp7, look7 = load(V7)
m72, fp72, look72 = load(V72)
BASE = next(n for n in m72 if n.startswith('Escudo'))
trees = {n: BVHTree.FromPolygons(*m72[n]) for n in m72}
flat = {n: ([tuple(v) for v in vs], fs) for n, (vs, fs) in m72.items() if n != BASE}
work = Path(tempfile.mkdtemp(prefix='v072_'))
(work/'v072.pkl').write_bytes(pickle.dumps(flat))
subprocess.run(['python3', str(HERE/'rules.py'), str(work/'v072.pkl'), str(work/'rules.json')], check=True, stdout=subprocess.DEVNULL)
R = json.loads((work/'rules.json').read_text(encoding='utf-8'))

out = ['# Validação da V7.2 (caminho da cauda, revisão 2 da G2-13)', '',
       f'Medições em mm, com `{V72.name}` salvo e reaberto em Blender {bpy.app.version_string}; a V7 foi medida na mesma execução. '
       '**Aprovação técnica não significa aprovação visual.**', '']

# ------------------------------------------------------------ só a cauda mudou
changed = sorted(n for n in fp7 if fp72.get(n) != fp7[n])
extra = sorted(set(fp72)-set(fp7))
out += ['## Só a cauda mudou', '',
        'Cada objeto é comparado por SHA-256 de transformação, coordenadas de todos os vértices, faces, materiais, modificadores e, '
        'em câmeras e luzes, propriedades.', '',
        f'- Objetos comparados: {len(fp7)}; idênticos à V7: {len(fp7)-len(changed)}; alterados: {", ".join(changed) or "nenhum"}.',
        f'- Só a cauda difere, sem objeto novo nem ausente: {check(changed == [TAIL] and not extra, f"mudaram {changed}, novos {extra}")}.',
        f'- Material e coleção da cauda iguais aos da V7: {check(look72[TAIL] == look7[TAIL], "material ou coleção da cauda mudou")}.',
        f'- `{V7.relative_to(ROOT)}` igual ao entregue (hash do git): {check(git_blob(V7) == V7_BLOB, "a V7 mudou")}.']
for item in limits_file['protected_files']:
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(git_blob(ROOT/item["path"]) == item["git_blob"], item["path"]+" mudou")}.')
root_side = lambda v: (v.y-tail.ROOT_AT[0])*tail.ROOT_UP[0]+(v.z-tail.ROOT_AT[1])*tail.ROOT_UP[1]
above = [[v for v in m[TAIL][0] if root_side(v) >= .5] for m in (m7, m72)]
tree7 = BVHTree.FromPolygons(*m7[TAIL])
drift = max(max(trees[TAIL].find_nearest(v)[3] for v in above[0]), max(tree7.find_nearest(v)[3] for v in above[1]))
out.append(f'- Raiz aprovada: acima do plano de `tail_root` a superfície difere no máximo {drift:.3f} mm da V7: '
           f'{check(drift < .05, f"a raiz mudou {drift:.3f} mm")}.')

# ------------------------------------------------------------ regras da cauda
verts, faces = m72[TAIL]
holes, multi, degenerate, islands, genus = V['edge_stats'](verts, faces)
volume = V['volume'](verts, faces)
sound = not (holes or multi or degenerate or genus) and islands == 1 and volume > 0
legs = [f'{n} {s}' for n in ('Perna', 'Meião', 'Chuteira') for s in 'DE']


def gap(a, b):
    if trees[a].overlap(trees[b]):
        return 0.0
    return min(trees[y].find_nearest(v)[3] for x, y in ((a, b), (b, a)) for v in m72[x][0][::2])


leg_gap, base_gap = min(gap(TAIL, n) for n in legs), gap(TAIL, BASE)
tip_z, arc_z = R['tip_z'], min(v.z for v in verts)
rows = [
    ('Vista de frente: pixels da cauda entre as coxas e as pernas, abaixo do short', '0', f'{R["front_between_legs"]}', R['front_between_legs'] == 0),
    ('Vista de frente: ponta por fora da perna esquerda, sem encostar (folga no plano)', '> 0', f'{R["tip_front_gap"]:.1f} mm, X {R["tip_x"]:.1f}',
     R['tip_front_gap'] > 1 and R['tip_x'] < -35),
    ('Ponta entre o topo do meião e a bainha do short', f'{R["sock_top_z"]:.1f}–{R["hem_z"]:.1f}', f'Z {tip_z:.1f}',
     R['sock_top_z'] < tip_z <= R['hem_z']),
    ('Cauda, Z da ponta (modeling_constraints)', '66–73', f'{tip_z:.2f}', LIMITS['Cauda, Z da ponta'][0] <= tip_z <= LIMITS['Cauda, Z da ponta'][1]),
    ('Cauda, Z do arco inferior (modeling_constraints)', '28–39', f'{arc_z:.2f}',
     LIMITS['Cauda, Z do arco inferior'][0] <= arc_z <= LIMITS['Cauda, Z do arco inferior'][1]),
    ('Vista de costas: centrada (desvio ≤ 1 mm) da raiz até o desvio', 'da raiz', f'Z {R["back_centred_from"]} a {R["back_turn_z"]}',
     R['back_centred_from'] >= 103 and R['back_turn_z'] <= 92),
    ('Vista de costas: depois do desvio, sempre do lado esquerdo', '< 0', f'centro máximo {R["back_right_of_centre"]:.1f} mm', R['back_right_of_centre'] < 0),
    ('Folga cauda–membro inferior (modeling_constraints)', '≥ 5', f'{leg_gap:.2f} mm', leg_gap >= LIMITS['Folga cauda–membro inferior'][0]),
    ('Folga cauda–base (a mesma da V7; a ponta não toca a base)', '≥ 20', f'{base_gap:.2f} mm', base_gap >= 20),
    ('Cauda separada do short abaixo de Z 80', '> 1', f'{R["gap_shorts_below_80"]:.2f} mm', R['gap_shorts_below_80'] > 1),
    ('Raiz encaixada no short (sobreposta até o G3)', 'sim', 'sim' if trees[TAIL].overlap(trees[SHORTS]) else 'não', bool(trees[TAIL].overlap(trees[SHORTS]))),
    ('Sem interseção com braços e base', 'nenhuma', 'nenhuma' if not any(trees[TAIL].overlap(trees[n]) for n in ('Braço D', 'Braço E', BASE)) else 'há',
     not any(trees[TAIL].overlap(trees[n]) for n in ('Braço D', 'Braço E', BASE))),
    ('Malha da cauda: um sólido fechado, sem túneis, normais para fora', '1', f'{islands} sólido, {holes} bordas, {genus:g} túneis, {volume:.0f} mm³', sound)]
out += ['', '## Regras da cauda', '', f'Cauda com {len(verts)} vértices. Vistas ortográficas a 4 px/mm (`scripts/sculpt_v07_2/rules.py`).', '',
        '| Regra | Exigido | V7.2 | Resultado |', '| --- | --- | --- | --- |']
for name, need, got, ok in rows:
    out.append(f'| {name} | {need} | {got} | {check(ok, f"{name}: {got}")} |')

# ------------------------------------------------------------ contorno (registro, não reprovação)
out += ['', '## Contorno contra as referências', '',
        'Registro do desvio da cauda nas quatro vistas (`scripts/sculpt_v07_2/compare.py`, '
        '`engineering/measurements/v07_2_tail_comparison.csv`). UD-021 escolhe um caminho que concilia duas referências que discordam, '
        'então este quadro informa e não reprova.', '',
        '| Medida | Vista | Referência | Valor da referência | V7 | V7.2 |', '| --- | --- | --- | ---: | ---: | ---: |']
NAMES = {'front': 'frente', 'back': 'costas', 'side_left': 'perfil esquerdo', 'side_right': 'perfil direito'}
with open(ROOT/'engineering/measurements/v07_2_tail_comparison.csv', newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        out.append(f'| {r["metric"]} | {NAMES[r["view"]]} | {r["ref_id"]} | {r["reference_mm"] or "—"} | {r["v7_mm"] or "—"} | {r["v7_2_mm"] or "—"} |')

# ------------------------------------------------------------ contrato
out += ['', '## Contrato de interfaces', '']
doc = json.loads(CONTRACT.read_text(encoding='utf-8'))
if V72 == CANON:
    found = validate_interfaces.check(ROOT, CONTRACT)
    bad += [f'contrato {c}: {t}' for c, t in found]
    out.append(f'- Estrutura e semântica (`scripts/sculpt_v07/validate_interfaces.py`): {"válidas" if not found else "**inválidas**"}.')
now = {i['interface_id']: i for i in interfaces.measure(flat)}
now['tail_segment'] = interface.measure(flat)
far = []
for i in doc['interfaces']:
    j = now[i['interface_id']]
    move = math.dist(i['position_mm'], j['position_mm'])
    turn = math.degrees(math.acos(max(-1, min(1, sum(a*b for a, b in zip(i['normal_vector'], j['normal_vector']))))))
    size = max(abs(i['nominal_dimensions_mm'][k]-j['nominal_dimensions_mm'][k]) for k in ('width_u', 'width_v'))
    if move > .1 or turn > .5 or size > .1:
        far.append(f'{i["interface_id"]} (posição {move:.2f} mm, normal {turn:.1f}°, seção {size:.2f} mm)')
later = [i['interface_id'] for i in doc['interfaces'] if 'source_geometry_file' in i]
out += [f'- Todas as {len(doc["interfaces"])} interfaces refeitas na malha da V7.2 (0,1 mm e 0,5°): {len(doc["interfaces"])-len(far)} iguais: '
        f'{check(not far, "contrato difere da malha: "+"; ".join(far))}.',
        f'- Interfaces com origem na V7.2: {", ".join(later)}: {check(later == ["tail_segment"], f"origens de revisão: {later}")}.',
        f'- Situação: `{doc["status"]}`: {check(doc["status"] == "pending_approval", "o contrato só congela depois da aprovação do usuário")}.']

out += ['', '## Pendências', '', *([f'- {b}' for b in bad] or ['Nenhuma pendência técnica.']), '',
        'Fabricação, espessuras finais, divisão, conectores e folgas não foram aprovados nem avaliados aqui.', '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
for b in bad:
    print('PENDÊNCIA:', b)
print('PENDÊNCIAS:', len(bad))
sys.exit(bool(bad))
