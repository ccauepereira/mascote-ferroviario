"""Mede a V3 contra a V2 e escreve reports/sculpt_v03_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v03/validate.py

Usa as funções de medida e as faixas de validate_blockout_v02.py, lidas do código
sem executá-lo, para que a régua seja a mesma e o relatório da V2 não seja tocado.
Sai com erro se houver pendência.
"""
import ast
import hashlib
import json
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent)]
import head as G
from protected_blend import CONSTRAINTS, git_blob

RULER = ROOT/'scripts/validate_blockout_v02.py'
WANTED = {'HEAD', 'RANGE', 'topology', 'load', 'size', 'gap', 'measure'}
V3 = Path(os.environ.get('V03_IN', ROOT/'blender/blockout/mascote_sculpt_v03.blend')).resolve()
REPORT = Path(os.environ.get('V03_REPORT', ROOT/'reports/sculpt_v03_validation.md'))


def ruler():
    """Importações, constantes e funções de medida da V2, sem o trecho que grava relatório."""
    keep = []
    for node in ast.parse(RULER.read_text(encoding='utf-8')).body:
        names = {getattr(node, 'name', None)}
        if isinstance(node, ast.Assign):
            for t in node.targets:
                names |= {e.id for e in ast.walk(t) if isinstance(e, ast.Name)}
        if isinstance(node, (ast.Import, ast.ImportFrom)) or names & WANTED:
            keep.append(node)
    space = {'__file__': str(RULER)}
    exec(compile(ast.Module(keep, []), str(RULER), 'exec'), space)
    return space


R = ruler()
HEAD, SHIRT = R['HEAD'], R['SHIRT']


def digest(value):
    return hashlib.sha256(repr(value).encode()).hexdigest()


def matrix(m):
    return [tuple(row) for row in m]


def props(item):
    """Valores simples das propriedades de um modificador, luz ou câmera."""
    out = []
    for p in item.bl_rna.properties:
        if p.identifier in ('rna_type', 'execution_time', 'is_active'):
            continue
        v = getattr(item, p.identifier)
        if isinstance(v, (str, int, float, bool)):
            out.append((p.identifier, v))
        elif p.type == 'POINTER' and hasattr(v, 'name'):
            out.append((p.identifier, v.name))
        elif getattr(p, 'is_array', False):
            out.append((p.identifier, tuple(v)))
    return out


def fingerprint():
    """Assinatura de cada objeto do arquivo aberto: transformação, dados e modificadores."""
    prints = {}
    for o in bpy.data.objects:
        item = [o.type, matrix(o.matrix_world), o.parent and o.parent.name, o.hide_render,
                [props(m) for m in o.modifiers]]
        if o.type == 'MESH':
            me = o.data
            item += [[tuple(v.co) for v in me.vertices], [tuple(p.vertices) for p in me.polygons],
                     [(p.material_index, p.use_smooth) for p in me.polygons],
                     [m and m.name for m in me.materials]]
        elif o.type in ('CAMERA', 'LIGHT'):
            item.append(props(o.data))
        prints[o.name] = digest(item)
    return prints


def region(p):
    """Região do atlas para um vértice editável da cabeça."""
    if p.z > 191 or (p.y < -12 and abs(p.x) < 5 and p.z > 172):
        return 'HEAD-FIN'
    if p.y > 14 and p.z < 183:
        return 'HEAD-SNOUT'
    if p.z < 182 and p.y < 5:
        return 'NECK'
    return 'HEAD-CRANIUM'


def outline(tree, y, up):
    """Z do contorno sagital em x = 0: de cima para baixo ou da ponta para cima."""
    hit = tree.ray_cast(Vector((0.01, y, 210 if up else 160)), Vector((0, 0, -1 if up else 1)))[0]
    return hit.z if hit else None


def fin(rec):
    """Área lateral, base e espessura da lâmina acima do crânio (Z > 193)."""
    tree, step, cells, rows = rec[HEAD][2], .5, 0, {}
    for j in range(int(45/step)):
        for k in range(int(8/step)):
            y, z = -32+j*step, 193+k*step
            a = tree.ray_cast(Vector((60, y, z)), Vector((-1, 0, 0)))[0]
            if a:
                cells += 1
                rows.setdefault(z, []).append((y, 2*a.x))
    first = [y for y, _ in rows[193]]
    # No miolo da lâmina, longe do ataque e da fuga, que são arredondados.
    core = [t for z, row in rows.items() if z <= 198 for _, t in sorted(row)[len(row)//3:2*len(row)//3]]
    tip = min((v for v in rec[HEAD][0] if v.z > 193), key=lambda v: v.y)
    return cells*step*step, max(first)-min(first), min(core), tip


def groove(rec, x_dir, line, z=170):
    """Profundidade do sulco: distância até a corda entre as duas bordas da prega."""
    a, b = next((a, b) for a, b in zip(line, line[1:]) if b[1] <= z <= a[1])
    c = a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1])
    tree = rec[HEAD][2]

    def side(y):
        return abs(tree.ray_cast(Vector((x_dir*60, y, z)), Vector((-x_dir, 0, 0)))[0].x)
    return max((side(c-2.2)+side(c+2.2))/2-side(c+d/10) for d in range(-8, 9))


def nostril(rec, x_dir):
    """Maior recuo da narina, medido na normal média, em relação ao lóbulo ao redor."""
    tree, best = rec[HEAD][2], 0
    for i in range(20, 85):
        for k in range(1680, 1760, 2):
            x, z = i/10, k/10
            ys = [tree.ray_cast(Vector((x_dir*(x+dx), 60, z)), Vector((0, -1, 0)))[0] for dx in (-1.8, 0, 1.8)]
            if all(ys) and min(p.y for p in ys) > 24:
                best = max(best, (ys[0].y+ys[2].y)/2-ys[1].y)
    return best


bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


guard = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))['protected_files']
rec2, ctrl2 = R['load'](ROOT/'blender/blockout/mascote_blockout_v02.blend')
fp2 = fingerprint()
rec3, ctrl3 = R['load'](V3)
fp3 = fingerprint()
m2, m3 = R['measure'](rec2), R['measure'](rec3)

out = ['# Validação da V3 (G2-01)', '',
       f'Medições em mm, com `{V3.name}` salvo e reaberto em Blender {bpy.app.version_string}. A V2 foi medida na '
       'mesma execução, com as funções e faixas de `scripts/validate_blockout_v02.py`. O relatório da V2 não foi '
       'alterado. **Aprovação dimensional não significa aprovação visual.**', '',
       '## Dimensões', '', '| Grandeza | V2 | V3 | Diferença | Faixa | Resultado |',
       '| --- | ---: | ---: | ---: | --- | --- |']
for k in m3:
    r = R['RANGE'].get(k)
    ok = r is None or r[0] <= m3[k] <= r[1]
    if not ok:
        bad.append(f'{k}: {m3[k]:.2f}')
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    out.append(f'| {k} | {m2[k]:.2f} | {m3[k]:.2f} | {m3[k]-m2[k]:+.2f} | {band} | '
               f'{"—" if r is None else "Dentro" if ok else "**Revisar**"} |')

# ------------------------------------------------------------ o resto não mudou
changed = sorted(n for n in set(fp2) | set(fp3) if fp2.get(n) != fp3.get(n))
if changed != [HEAD]:
    bad.append(f'objetos alterados: {changed}')
out += ['', '## Prova de que o resto não mudou', '',
        f'- Objetos no arquivo: {len(fp2)} na V2, {len(fp3)} na V3, câmeras e luzes incluídas. '
        'Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.',
        f'- Objetos com diferença: {", ".join(changed)}.',
        f'- Objetos idênticos: {len(set(fp2) & set(fp3))-len(changed)}, entre eles os olhos, a camisa e a cauda.']
for item in guard:
    ok = git_blob(ROOT/item['path']) == item['git_blob']
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(ok, item["path"]+" mudou")}.')

old, new = ctrl2[HEAD][0], ctrl3[HEAD][0]
exact = {tuple(v) for v in new}
tree2 = BVHTree.FromPolygons(*ctrl2[HEAD])
tree3 = BVHTree.FromPolygons(*ctrl3[HEAD])
zones = {'HEAD-EYE (pálpebras e órbitas)': lambda p: min(f(abs(p.x), p.y, p.z) for f in G.ZONES['HEAD-EYE']) <= 0,
         'HEAD-BROW': lambda p: min(f(abs(p.x), p.y, p.z) for f in G.ZONES['HEAD-BROW']) <= 0,
         'HEAD-JAW e HEAD-MOUTH': lambda p: G.mouth(abs(p.x), p.y, p.z) <= 0 or
         min(f(abs(p.x), p.y, p.z) for f in G.ZONES['HEAD-JAW']) <= 0,
         'Pescoço junto à gola': lambda p: p.z <= G.COLLAR}
out += ['', 'Dentro da malha da cabeça, as zonas protegidas são comparadas vértice a vértice. "Superfície" é a maior '
        'distância da malha V3 à superfície V2 dentro da zona.', '',
        '| Zona protegida | Vértices V2 | Na mesma posição na V3 | Superfície (mm) |', '| --- | ---: | ---: | ---: |']
for name, inside in zones.items():
    here = [v for v in old if inside(v)]
    same = sum(tuple(v) in exact for v in here)
    far = max(tree2.find_nearest(v)[3] for v in new if inside(v))
    if same != len(here) or far > .05:
        bad.append(f'{name}: {len(here)-same} vértices fora do lugar, {far:.3f} mm')
    out.append(f'| {name} | {len(here)} | {same} | {far:.4f} |')
moved = {}
for v in new:
    d = tree2.find_nearest(v)[3]
    if d > .05:
        n, far = moved.get(region(v), (0, 0))
        moved[region(v)] = (n+1, max(far, d))
out += ['', '## Vértices alterados', '',
        'Vértices da V3 a mais de 0,05 mm da superfície V2. A divisão por região é por posição, porque o atlas não '
        'traz máscaras.', '', '| Região | Vértices | Maior deslocamento (mm) |', '| --- | ---: | ---: |']
out += [f'| {k} | {n} | {far:.2f} |' for k, (n, far) in sorted(moved.items())]
out += [f'| Total | {sum(n for n, _ in moved.values())} de {len(new)} | |']

# ------------------------------------------------------------ achados
t2, t3 = rec2[HEAD][2], rec3[HEAD][2]
out += ['', '## Medidas dos achados', '', '| Achado | Medida (mm) | V2 | V3 |', '| --- | --- | ---: | ---: |']


def row(tag, text, a, b, unit='.1f'):
    out.append(f'| {tag} | {text} | {"—" if a is None else format(a, unit)} | {"—" if b is None else format(b, unit)} |')


for y in (24, 28, 32, 35):
    row('F-003', f'Dorso do focinho, Z em Y {y}', outline(t2, y, True), outline(t3, y, True))
for y in (28, 32, 35):
    row('F-003', f'Rebordo inferior do focinho, Z em Y {y}', outline(t2, y, False), outline(t3, y, False))
f2, f3 = fin(rec2), fin(rec3)
row('F-004', 'Área lateral da nadadeira acima de Z 193 (mm²)', f2[0], f3[0], '.0f')
row('F-004', 'Comprimento da lâmina em Z 193', f2[1], f3[1])
row('F-004', 'Menor espessura no miolo da lâmina', f2[2], f3[2])
row('F-004', 'Ponta varrida, Y', f2[3].y, f3[3].y)
for s, d in (('D', 1), ('E', -1)):
    row('F-006', f'Recuo máximo da narina {s}', nostril(rec2, d), nostril(rec3, d), '.2f')
for i, line in enumerate(G.GILL_LINES, 1):
    depth = [groove(rec3, d, line) for d in (1, -1)]
    if min(depth) < .5:
        bad.append(f'dobra {i} rasa: {min(depth):.2f}')
    row('F-009', f'Dobra {i}, profundidade em Z 170 (menor dos lados)',
        min(groove(rec2, d, line) for d in (1, -1)), min(depth), '.2f')

# ------------------------------------------------------------ malha
topo = R['topology'](*ctrl3[HEAD])
if any(topo[:3]) or topo[3] != 1 or topo[4] != 0:
    bad.append(f'topologia: {topo}')
mirror = max(tree3.find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in new)
if mirror > .05:
    bad.append(f'simetria: {mirror:.3f}')
out += ['', '## Malha da cabeça', '',
        f'- {len(new)} vértices e {len(ctrl3[HEAD][1])} faces (V2: {len(old)} e {len(ctrl2[HEAD][1])}).',
        f'- Bordas abertas {topo[0]}, arestas com mais de 2 faces {topo[1]}, faces degeneradas {topo[2]}, '
        f'ilhas {topo[3]}, túneis ou pinças {topo[4]:g}.',
        f'- Desvio máximo ao espelho: {mirror:.4f} mm.',
        '- As demais malhas são idênticas às da V2, cuja topologia está em '
        '[blockout_v02_validation.md](blockout_v02_validation.md).', '',
        '## Alcance', '',
        'Não foram verificados espessura para impressão, união das malhas, centro de massa, conectores ou ensaio '
        'físico. Nenhum STL ou 3MF foi gerado.', '',
        f'**Pendências numéricas: {len(bad)}**' + (' — '+'; '.join(bad) if bad else ''), '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
if bad:
    raise SystemExit('PENDÊNCIAS: '+'; '.join(bad))
