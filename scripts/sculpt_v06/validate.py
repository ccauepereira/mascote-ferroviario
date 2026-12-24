"""Mede a V6 contra a V5 e contra a referência; escreve reports/sculpt_v06_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v06/validate.py

Só a cabeça e o pescoço podem mudar. As medidas saem das malhas salvas; o tamanho de cada
relevo vem de ablate.py, que compara a malha com o campo sem aquela camada. V06_IN e
V06_REPORT trocam o arquivo e o destino. Sai com erro se houver pendência.
"""
import ast
import csv
import json
import math
import os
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
sys.path[:0] = [str(HERE), str(HERE.parent)]
import measure as M
from catalog import Catalog
from protected_blend import CONSTRAINTS, git_blob

V5 = ROOT/'blender/blockout/mascote_sculpt_v05.blend'
V6 = Path(os.environ.get('V06_IN', ROOT/'blender/blockout/mascote_sculpt_v06.blend')).resolve()
REPORT = Path(os.environ.get('V06_REPORT', ROOT/'reports/sculpt_v06_validation.md'))
GUMS = {'superior': 'Gengiva superior', 'inferior': 'Gengiva inferior'}
TEETH = {'superior': ('Dentes superiores', 14), 'inferior': ('Dentes inferiores', 12)}
TONGUE, EYES = 'Língua', ('Olho D', 'Olho E')
MOUTH = [*GUMS.values(), *(n for n, _ in TEETH.values()), TONGUE]
WHITE = 'Argila · barriga branca'
CAT = Catalog()
PRINT = CAT.doc['print_limits']
MIN_ROOT = .8
DEPTH = 'Cabeça, profundidade do focinho à nuca sem a nadadeira'
TILT, (PY, PZ) = math.radians(CAT.p('P29')['angle_deg']*CAT.t('P29')), CAT.p('P29')['pivot']


def borrow(path, wanted, extra=None):
    """Importações e definições escolhidas de outro validador, sem executá-lo."""
    keep = []
    for node in ast.parse(path.read_text(encoding='utf-8')).body:
        names = {getattr(node, 'name', None)}
        if isinstance(node, ast.Assign):
            for t in node.targets:
                names |= {e.id for e in ast.walk(t) if isinstance(e, ast.Name)}
        if isinstance(node, (ast.Import, ast.ImportFrom)) and path.name == 'validate_blockout_v02.py':
            keep.append(node)
        elif names & wanted:
            keep.append(node)
    space = {'__file__': str(path), **(extra or {})}
    exec(compile(ast.Module(keep, []), str(path), 'exec'), space)
    return space


R = borrow(ROOT/'scripts/validate_blockout_v02.py', {'HEAD', 'topology', 'load', 'size', 'gap', 'measure'})
V = borrow(ROOT/'scripts/sculpt_v04/validate.py',
           {'matrix', 'props', 'fingerprint', 'inside', 'islands', 'volume', 'edge_stats', 'caliper',
            'section_width', 'first_hit'},
           {'bpy': bpy, 'hashlib': __import__('hashlib'), 'math': math, 'Vector': Vector})
HEAD, SHIRT = R['HEAD'], R['SHIRT']
CHANGEABLE = [HEAD, *EYES, *MOUTH]
limits_file = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))
LIMITS = {i['metric']: (i['min'], i['max']) for i in limits_file['limits']}
bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


def level(x, y, z):
    """Pose final → eixos da cabeça antes da inclinação."""
    y, z, c, s = y-PY, z-PZ, math.cos(TILT), math.sin(TILT)
    return x, PY+y*c-z*s, PZ+z*c+y*s


def tilted(x, y, z, a=TILT):
    y, z, c, s = y-PY, z-PZ, math.cos(a), math.sin(a)
    return x, PY+y*c+z*s, PZ+z*c-y*s


rec5, ctrl5 = R['load'](V5)
fp5 = V['fingerprint']()
rec6, ctrl6 = R['load'](V6)
fp6 = V['fingerprint']()
meta = {w: json.loads(bpy.data.objects[n]['dentes']) for w, (n, _) in TEETH.items()}
rings = {n: json.loads(bpy.data.objects[n]['iris']) for n in EYES}
mesh = bpy.data.objects[HEAD].data
slots = [m.name for m in mesh.materials]
area = [0.0]*len(mesh.vertices)
for p in mesh.polygons:
    for i in p.vertices:
        area[i] += p.area/len(p.vertices)
white = [tuple(p.vertices) for p in mesh.polygons if slots[p.material_index] == WHITE]
white_area = [sum(p.area for p in mesh.polygons if slots[p.material_index] == WHITE and side*p.center.x > 0) for side in (1, -1)]

work = Path(tempfile.mkdtemp(prefix='v06_'))
(work/'verts.json').write_text(json.dumps([[list(v), a] for v, a in zip(ctrl6[HEAD][0], area)]))
runner = subprocess.Popen(['python3', str(HERE/'ablate.py'), str(work/'verts.json'), str(work/'relevos.json'), '5'])

# ------------------------------------------------------------ dimensões
def measures(rec):
    m = R['measure'](rec)
    del m['Cabeça, profundidade acima de Z 163']
    skull = [v for v in rec[HEAD][0] if abs(v.x) > 5.5 or v.z < 170]
    m[DEPTH] = max(v.y for v in rec[HEAD][0])-min(v.y for v in skull)
    return m


m5, m6 = measures(rec5), measures(rec6)
out = ['# Validação da V6 (expressão e detalhes do rosto e do pescoço)', '',
       f'Fase do catálogo: **{os.environ.get("V06_PHASE", "C")}**'
       + (' (parcial: os detalhes das fases seguintes ainda não existem).' if os.environ.get('V06_PHASE', 'C') != 'C' else ' (completa).'), '',
       f'Medições em mm, com `{V6.name}` salvo e reaberto em Blender {bpy.app.version_string}. A V5 foi medida na '
       'mesma execução. Faixas de `engineering/specifications/modeling_constraints.json`. '
       '**Aprovação dimensional não significa aprovação visual.**', '',
       '## Dimensões', '', '| Grandeza | V5 | V6 | Diferença | Faixa | Resultado |', '| --- | ---: | ---: | ---: | --- | --- |']
for k in m6:
    r = LIMITS.get(k)
    ok = r is None or r[0] <= m6[k] <= r[1]
    if not ok:
        bad.append(f'{k}: {m6[k]:.2f}')
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    out.append(f'| {k} | {m5[k]:.2f} | {m6[k]:.2f} | {m6[k]-m5[k]:+.2f} | {band} | '
               f'{"—" if r is None else "Dentro" if ok else "**Revisar**"} |')
missing = [k for k in LIMITS if k not in m6]
if missing:
    bad.append(f'limites sem medida: {missing}')

# ------------------------------------------------------------ inclinação e nadadeira
old_tree = BVHTree.FromPolygons(*ctrl5[HEAD])
dome = [v for v in ctrl6[HEAD][0] if 5.5 < abs(v.x) < 11 and v.y < 6 and v.z > 186][::7]


def mismatch(degrees):
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return sum(old_tree.find_nearest(Vector((v.x, PY+(v.y-PY)*c-(v.z-PZ)*s, PZ+(v.z-PZ)*c+(v.y-PY)*s)))[3] for v in dome)


angle = min((a/4 for a in range(16, 49)), key=mismatch)
free_top = max(tilted(*v)[2] for v in ctrl5[HEAD][0])
root5 = max(v.z for v in ctrl5[HEAD][0] if 5 < abs(v.x) < 5.5 and v.y > -14)
fin5, fin6 = 200-root5, max(level(*v)[2] for v in ctrl6[HEAD][0])-root5
out += ['', '## Inclinação e nadadeira', '',
        f'- Ângulo medido na calota (melhor encaixe da V5 girada): {angle:.2f}°; pedido {math.degrees(TILT):g}°: '
        f'{check(abs(angle-math.degrees(TILT)) <= .75, f"inclinação {angle}")}.',
        f'- Sem ajuste, a ponta da nadadeira da V5 subiria a Z {free_top:.2f}. A nadadeira foi reduzida de {fin5:.1f} para '
        f'{fin6:.1f} mm de altura acima do crânio ({fin5-fin6:.1f} mm a menos), e o topo ficou em Z {m6["Altura total"]:.2f}. '
        'O tamanho da cabeça não mudou.']

# ------------------------------------------------------------ o corpo não mudou
changed = sorted(n for n in set(fp5) | set(fp6) if fp5.get(n) != fp6.get(n))
if changed != sorted(CHANGEABLE):
    bad.append(f'objetos alterados: {changed}')
out += ['', '## Prova de que o corpo não mudou', '',
        f'- Objetos no arquivo: {len(fp5)} na V5, {len(fp6)} na V6, câmeras e luzes incluídas. Cada um é comparado '
        'por SHA-256 de transformação, vértices, faces, materiais e modificadores.',
        f'- Objetos com diferença, todos da cabeça: {", ".join(changed)}.',
        f'- Objetos idênticos aos da V5: {sum(fp5[n] == fp6.get(n) for n in fp5)}, entre eles a camisa com a gola.']
for item in limits_file['protected_files']:
    ok = git_blob(ROOT/item['path']) == item['git_blob']
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(ok, item["path"]+" mudou")}.')

# ------------------------------------------------------------ malhas
trees = {n: BVHTree.FromPolygons(*ctrl6[n]) for n in CHANGEABLE}
head, shirt = trees[HEAD], BVHTree.FromPolygons(rec6[SHIRT][0], rec6[SHIRT][1])
out += ['', '## Topologia', '', '| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces '
        'degeneradas | Túneis ou pinças | Volume (mm³) |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
solids = {HEAD: 1, TONGUE: 1, **{n: 1 for n in EYES}, **{n: 1 for n in GUMS.values()}, **{n: k for n, k in TEETH.values()}}
for name, count in solids.items():
    verts, faces = ctrl6[name]
    holes, multi, flat, k, genus = V['edge_stats'](verts, faces)
    volumes = [V['volume'](verts, part) for part in V['islands'](verts, faces)]
    if holes or multi or flat or genus or k != count or min(volumes) <= 0:
        bad.append(f'topologia de {name}: {(holes, multi, flat, k, genus, min(volumes))}')
    out.append(f'| {name} | {len(verts)} | {k} | {holes} | {multi} | {flat} | {genus:g} | {sum(volumes):.0f} |')

# ------------------------------------------------------------ paredes
MIN_WALL = .8
walls = {}
for v in mesh.vertices:
    at, normal, _, d = head.ray_cast(v.co-v.normal*.02, -v.normal)
    if at is None or d > 1.8 or normal.dot(v.normal) > -.7:      # só faces opostas, não quinas
        continue
    x, y, z = level(*v.co)
    where = ('piso da boca' if z < 160 and y < 16 else 'pálpebras' if z > 174 and y > 9 and abs(x) > 5
             else 'narinas e poros' if y > 26 else 'resto da cabeça')
    if where not in walls or d < walls[where][0]:
        walls[where] = d+.02, v.co.copy()
out += ['', '## Paredes finas da cabeça', '', 'Menor espessura entre faces opostas da malha, só onde fica abaixo de 1,8 mm. O mínimo aqui, '
        f'{MIN_WALL} mm, é provisório (duas linhas de um bico de 0,4 mm); o valor do projeto sai do G3.', '',
        '| Onde | Espessura (mm) | Ponto | Resultado |', '| --- | ---: | --- | --- |']
for where, (d, p) in sorted(walls.items(), key=lambda w: w[1][0]):
    out.append(f'| {where} | {d:.2f} | X {p.x:.1f}, Y {p.y:.1f}, Z {p.z:.1f} | {check(d >= MIN_WALL, f"parede, {where}: {d:.2f}")} |')
out += ['', f'O piso da boca, que segura a mandíbula, tem {"pelo menos 1,8" if "piso da boca" not in walls else format(walls["piso da boca"][0], ".2f")} mm.']

# ------------------------------------------------------------ assimetria
inside, outside = 0, 0
zones = [(CAT.p(k)['center'], 2.2*CAT.p(k)['radius']) for k in ('P6', 'P7') if CAT.t(k)]
for v in ctrl6[HEAD][0]:
    d = head.find_nearest(Vector((-v.x, v.y, v.z)))[3]
    p = level(abs(v.x), v.y, v.z)
    if any(math.dist(p, c) < r+1.5 for c, r in zones):
        inside = max(inside, d)
    else:
        outside = max(outside, d)
out += ['', '## Assimetria proposital (P6 e P7, `by_design`)', '',
        f'- Desvio ao espelho nas zonas de P6 e P7: até {inside:.2f} mm, proposital.',
        f'- Desvio no resto da cabeça: até {outside:.3f} mm. Simétrica fora das duas zonas: {check(outside < .12, f"assimetria fora de P6/P7: {outside:.3f}")}.']

# ------------------------------------------------------------ expressão
flat5 = M.Scene({n: ctrl5[n] for n in (HEAD, *EYES)})
flat6 = M.Scene({n: ctrl6[n] for n in (HEAD, *EYES)}, level)
pose5 = M.Scene({HEAD: ctrl5[HEAD], SHIRT: rec5[SHIRT][:2]})
pose6 = M.Scene({HEAD: ctrl6[HEAD], SHIRT: rec6[SHIRT][:2]})


def ring5(sign):
    """Íris da V5: rebaixo esférico de scripts/sculpt_v05/parts.py (olhar e raio lidos do arquivo)."""
    c, g = Vector((10.5, 17.0, 177.8)), Vector((-.14, 1, -.06)).normalized()
    side = g.cross(Vector((0, 0, 1))).normalized()
    top = side.cross(g)
    d, r = 3.898, 1.565
    pts = [c+g*d+(side*math.cos(math.tau*i/72)+top*math.sin(math.tau*i/72))*r for i in range(72)]
    return [(sign*p.x, p.y, p.z) for p in pts]


def tooth_gap(ctrl, old=False):
    name = TEETH['superior'][0]
    verts, faces = ctrl[name]
    parts = V['islands'](verts, faces)
    parts.sort(key=lambda part: max(verts[i].y for f in part for i in f))
    a, b = parts[-2:]
    ia, ib = {i for f in a for i in f}, {i for f in b for i in f}
    if sum(verts[i].x for i in ia) > 0:
        ia, ib = ib, ia
    z = max(min(verts[i].z for i in ia), min(verts[i].z for i in ib))+2.6      # perto da gengiva
    near = lambda ids: [verts[i].x for i in ids if verts[i].z > z]
    width = max(near(ib))-min(near(ib))
    return max(0, min(near(ib))-max(near(ia)))/width


def expression(flat, pose, ring):
    seen = [M.eye_opening(flat, n, s) for n, s in zip(EYES, (1, -1))]
    lead = [M.brow_lead(flat, n, s, e) for n, s, e in zip(EYES, (1, -1), seen)]
    corner = [M.mouth_corner(flat, s) for s in (1, -1)]
    iris = [sum(p[2] for p in ring[n])/len(ring[n]) for n in EYES]
    tip = max(flat.verts[HEAD], key=lambda v: v.y)
    wide = [abs(h.x) for (y, z), s in zip(corner, (1, -1))
            for h in [flat.hit(HEAD, (s*60, y-.3, z), Vector((-s, 0, 0)))]]
    jaw, notch = M.jaw_neck_angle(pose)
    two = lambda values: (sum(values)/2, values)
    return {
        'EXP-IRIS-COVER': two([M.iris_cover(flat, n, ring[n]) for n in EYES]),
        'EXP-BROW-LEAD': two([p for p, _ in lead]),
        'corte': two([c for _, c in lead]),
        'EXP-BROW-ANGLE': two([M.brow_angle(e) for e in seen]),
        'EXP-CORNER-EYE': two([i-c[1] for i, c in zip(iris, corner)]),
        'EXP-CORNER-SNOUT': two([tip.z-c[1] for c in corner]),
        'EXP-SNOUT-FACE': (M.slab_width(flat, 32.0, 167, 176)/M.face_width(flat), None),
        'EXP-MOUTH-OPEN': (M.mouth_opening(flat)/sum(wide), None),
        'EXP-JAW-NECK': (jaw, None),
        'EXP-NECK-SIDE': two([M.visible_neck(pose, s, SHIRT) for s in (1, -1)]),
        'olho': [(max(p[0] for p in e)-min(p[0] for p in e)+M.STEP, max(p[1] for p in e)-min(p[1] for p in e)+M.STEP) for e in seen],
        'cantos': corner, 'topo': seen, 'fundo': notch}


with open(ROOT/'engineering/measurements/expression_measures.csv', newline='', encoding='utf-8') as f:
    targets = list(csv.DictReader(f))
level_rings = {n: [level(*p) for p in rings[n]] for n in EYES}
e5 = expression(flat5, pose5, {n: ring5(s) for n, s in zip(EYES, (1, -1))})
e6 = expression(flat6, pose6, level_rings)
e5['EXP-TOOTH-GAP'], e6['EXP-TOOTH-GAP'] = (tooth_gap(ctrl5), None), (tooth_gap(ctrl6), None)


def show(value, unit):
    v, pair = value
    n = 1 if unit in ('mm', '°') else 2
    return f'{v:.{n}f}'+(f' (D {pair[0]:.{n}f} · E {pair[1]:.{n}f})' if pair and abs(pair[0]-pair[1]) > .5*10**-n else '')


out += ['', '## Medidas de expressão', '',
        'Vista frontal e perfil por raios paralelos, em escala 1:1. As do rosto são feitas nos eixos da cabeça, porque a '
        'referência está de cabeça reta; as do pescoço, na pose final. D é o lado direito anatômico (X+). Referência: '
        '`engineering/measurements/expression_measures.csv` (`reference_estimate`).', '',
        '| Medida | V5 | V6 | Referência | Desvio da V6 | Tolerância | Resultado |', '| --- | ---: | ---: | ---: | ---: | --- | --- |']
for t in targets:
    a, b, ref = e5[t['measure_id']], e6[t['measure_id']], float(t['reference_value'])
    low = float(t['minimum'] or -1e9)
    pair = b[1] or [b[0]]
    ok = abs(b[0]-ref) <= float(t['tolerance']) and min(pair) >= low
    n = 1 if t['unit'] in ('mm', '°') else 2
    out.append(f'| {t["name"]} ({t["unit"]}) | {show(a, t["unit"])} | {show(b, t["unit"])} | {ref:.{n}f} | {b[0]-ref:+.{n}f} | '
               f'±{t["tolerance"]}{"; mínimo "+t["minimum"] if t["minimum"] else ""} | '
               f'{check(ok, "expressão, "+t["name"]+f": {b[0]:.2f}")} |')
out += ['', f'- No corte pelo meio do olho visível, o supercílio fica {min(e6["corte"][1]):.1f} mm à frente do globo '
        f'(V5: {min(e5["corte"][1]):.1f}; mínimo pedido: 2): {check(min(e6["corte"][1]) >= 2, "supercílio sobre o olho")}.',
        '- Olho visível de frente, largura × altura: '
        + '; '.join(f'{n} {a[0]:.1f} × {a[1]:.1f} (V5: {b[0]:.1f} × {b[1]:.1f})' for n, a, b in zip(EYES, e6['olho'], e5['olho'])) + '.',
        f'- Ponto mais fundo da curva sob o queixo: Y {e6["fundo"][0]:.1f}, Z {e6["fundo"][1]:.1f}.']

# ------------------------------------------------------------ mandíbula, nos eixos da cabeça
own = flat6.verts[HEAD]
front = max(v.y for v in own if 148 <= v.z <= 156)
chin = min(v.z for v in own if v.y > 12)
tip = max(v.y for v in own)
chin_gap = min((shirt.find_nearest(v)[3] for v in ctrl6[HEAD][0] if v.y > 13 and v.z < 156), default=99)
clear = sum(V['inside'](shirt, v) for v in ctrl6[HEAD][0] if v.y > 13 and v.z < 156)
out += ['', '## Mandíbula, nos eixos da cabeça', '',
        f'- Frente entre Z 148 e 156: Y {front:.2f} (alvo 20–24): {check(20 <= front <= 24, f"frente da mandíbula {front:.2f}")}.',
        f'- Recuo em relação à ponta do focinho: {tip-front:.2f} (alvo 12–16): {check(12 <= tip-front <= 16, f"recuo {tip-front:.2f}")}.',
        f'- Queixo: Z {chin:.2f} antes da inclinação (alvo ≈149; aceito 148,4–150,2): {check(148.4 <= chin <= 150.2, f"queixo {chin:.2f}")}.',
        f'- Folga entre o queixo e a camisa, na pose final: {chin_gap:.2f} mm, sem vértice dentro dela: '
        f'{check(clear == 0 and chin_gap >= .5, f"queixo na camisa: {chin_gap:.2f}, {clear}")}.']

# ------------------------------------------------------------ contorno contra a V5 inclinada
FRONT = [('nadadeira', lambda x, z: z > 192.5), ('crânio', lambda x, z: z > 187.5), ('supercílios', lambda x, z: z > 180),
         ('rosto', lambda x, z: z > 166), ('mandíbula e pescoço (mudança pedida)', lambda x, z: z > 150)]
SIDE = [('nadadeira', lambda y, z: z > 191.5 or (y < -17 and z > 183)), ('testa e supercílios', lambda y, z: y > 2 and z > 179),
        ('crânio', lambda y, z: z > 186), ('focinho', lambda y, z: y > 20 and z > 163),
        ('lábio e queixo', lambda y, z: y > 14 and z <= 163), ('nuca', lambda y, z: y < -12 and z > 162),
        ('sob o queixo e pescoço (mudança pedida)', lambda y, z: z > 148)]
bent = [Vector(tilted(*v)) for v in ctrl5[HEAD][0]]
out += ['', '## Contorno: V6 contra a V5 inclinada', '', 'Maior distância entre os dois contornos em cada região.', '',
        '| Vista | Região | Maior desvio (mm) | Onde |', '| --- | --- | ---: | --- |']
for view, label, regions in (('front', 'frente', FRONT), ('side', 'perfil', SIDE)):
    result = M.deviation(M.outline(ctrl6[HEAD][0], ctrl6[HEAD][1], view), M.outline(bent, ctrl5[HEAD][1], view), regions)
    for name, _ in regions:
        if name in result:
            d, (a, z) = result[name]
            out.append(f'| {label} | {name} | {d:.2f} | {"X" if view == "front" else "Y"} {a:.1f}, Z {z:.1f} |')
            if 'pedida' not in name and name != 'nadadeira' and d > 2.5:
                bad.append(f'contorno de {label}, {name}: {d:.2f}')

# ------------------------------------------------------------ nadadeira impressa
thin, where = 99, None
rows = {}
for k in range(300):
    z = 184+k*.1
    for j in range(200):
        y = -28+j*.15
        a = head.ray_cast(Vector((30, y, z)), Vector((-1, 0, 0)))[0]
        if a is not None and abs(a.x) < 7:
            rows[j, k] = 2*abs(a.x)
solid = set(rows)
for (j, k), t in rows.items():
    y, z = -28+j*.15, 184+k*.1
    if z < 190.5:
        continue
    edge = min((math.hypot(dj*.15, dk*.1) for dj in range(-9, 10) for dk in range(-13, 14) if (j+dj, k+dk) not in solid), default=9)
    if .95 <= edge <= 1.15 and t < thin:
        thin, where = t, (y, z)
out += ['', '## Nadadeira', '', f'- Menor espessura a 1 mm da borda: {thin:.2f} mm em Y {where[0]:.1f}, Z {where[1]:.1f} '
        f'(mínimo {PRINT["fin_thickness_mm"]}): {check(thin >= PRINT["fin_thickness_mm"], f"nadadeira {thin:.2f}")}.']

# ------------------------------------------------------------ dentes
teeth = []
for which, (name, count) in TEETH.items():
    verts, faces = ctrl6[name]
    gum = trees[GUMS[which]]
    if len(meta[which]) != count:
        bad.append(f'{name}: {len(meta[which])} dentes')
    for tooth in meta[which]:
        lo, hi = tooth['primeiro'], tooth['primeiro']+tooth['vertices']
        own_faces = [f for f in faces if lo <= f[0] < hi]
        axis = (Vector(tooth['ponta'])-Vector(tooth['raiz'])).normalized()
        apex = max((verts[i] for i in range(lo, hi)), key=lambda p: p.dot(axis))
        base = verts[hi-1]
        length = (apex-base).dot(axis)
        to_gum = V['first_hit'](gum, apex-axis*.01, -axis)+.01
        to_head = V['first_hit'](head, apex-axis*.01, -axis)+.01
        teeth.append({'dente': tooth['dente'], 'arcada': which, 'ordem': int(tooth['dente'][2:]),
                      'largura': V['section_width'](verts, own_faces, apex, axis), 'exposto': min(to_gum, to_head, length),
                      'raiz': length-to_gum, 'dentro': V['inside'](gum, base), 'eixo': axis, 'base': base})
for r in teeth:
    if r['largura'] < PRINT['tooth_width_mm']:
        bad.append(f'{r["dente"]}: largura {r["largura"]:.2f}')
    if r['raiz'] < MIN_ROOT or not r['dentro']:
        bad.append(f'{r["dente"]}: raiz {r["raiz"]:.2f}, dentro={r["dentro"]}')
out += ['', '## Dentes', '', '| Arcada | Dentes | Menor largura a 1 mm da ponta (mínimo 0,9) | Menor raiz na gengiva | '
        'Parte exposta, do meio ao canto | Raízes dentro da gengiva |', '| --- | ---: | ---: | ---: | --- | ---: |']
for which in TEETH:
    group = [r for r in teeth if r['arcada'] == which]
    line = sorted((r for r in group if r['dente'][1] == 'E'), key=lambda r: r['ordem'])
    out.append(f'| {which} | {len(group)} | {min(r["largura"] for r in group):.2f} | {min(r["raiz"] for r in group):.2f} | '
               f'{", ".join(f"{r["exposto"]:.1f}" for r in line)} | {sum(r["dentro"] for r in group)} |')

# ------------------------------------------------------------ detalhes do catálogo
if runner.wait():
    raise SystemExit('ablate.py falhou')
relief = json.loads((work/'relevos.json').read_text())
drift, spot = relief.pop('MALHA')
right = {r['dente']: r for r in teeth}
direct = {}


def note(key, text, depth=None):
    direct[key] = text, depth


corner = e6['cantos']
note('P6', f'canto direito {corner[0][1]-corner[1][1]:.2f} mm mais alto', corner[0][1]-corner[1][1])
top = [{round(p[0], 1): 0 for p in s} for s in e6['topo']]
for table, s in zip(top, e6['topo']):
    for x, z, _ in s:
        table[round(x, 1)] = max(table[round(x, 1)], z)
same = [top[1][x]-top[0][x] for x in top[0] if x in top[1] and 7.5 < x < 10.5]
note('P7', f'borda do supercílio direito {sum(same)/len(same):.2f} mm mais baixa sobre o olho', sum(same)/len(same))
tongue = [z for k in range(160) for z in [153+k*.05] if (t := trees[TONGUE].ray_cast(Vector((.011, 80, z)), M.FRONT)[0]) is not None
          and all((h := trees[n].ray_cast(Vector((.011, 80, z)), M.FRONT)[0]) is None or h.y < t.y for n in (HEAD, *MOUTH[:4]))]
note('P12', f'{len(tongue)*.05:.1f} mm de língua à vista entre os dentes, de frente')
ring = [Vector(p) for p in rings['Olho E']]
centre = sum(ring, Vector())/len(ring)
axis = (ring[0]-centre).cross(ring[18]-centre).normalized()
axis = axis if axis.y > 0 else -axis
pin = [v-centre for v in ctrl6['Olho E'][0] if (v-centre).length < (ring[0]-centre).length-.15 and (v-centre).dot(axis) > -.1]
flat_pin = [p-axis*p.dot(axis) for p in pin]
size = max(((a-b).length for a in flat_pin for b in flat_pin), default=0)
floor = min((v-centre).dot(axis) for v in ctrl6['Olho E'][0] if (v-centre).length < 1.6 and (v-centre).dot(axis) > -.8)
note('P20', f'ponto de {size:.2f} mm de diâmetro', max((p.dot(axis) for p in pin), default=0)-floor)
if CAT.t('P20') and size < PRINT['pore_diameter_mm']:
    bad.append(f'P20: brilho de {size:.2f} mm')
gum_verts = ctrl6[GUMS['superior']][0]
roots = [Vector(level(*t['raiz'])) for t in sorted(meta['superior'], key=lambda t: t['raiz'][0])]
inner = [Vector(level(*v)) for v in gum_verts]
low = lambda p: min(q.z for q in inner if abs(q.x-p.x) < .3 and q.y > 20)
waves = [low(roots[i])-(low((roots[i-1]+roots[i])/2)+low((roots[i]+roots[i+1])/2))/2 for i in range(5, 9)]
note('P22', f'gengiva {min(waves):.2f} mm mais curta no meio do dente que entre os vizinhos', min(waves))
extra = right['SE1']['exposto']-right['SE2']['exposto']
lean = math.degrees(math.asin(-Vector(level(*(Vector((0, PY, PZ))+right['SE1']['eixo']))).y+PY))
note('P23', f'par central {extra:.2f} mm mais longo que o vizinho; {lean:.0f}° para dentro', extra)
note('P29', f'{angle:.2f}° medidos na calota')
parts = V['islands'](ctrl6[HEAD][0], white) if white else []
note('P1', f'{len(white)} faces; {white_area[0]:.0f} mm² à direita e {white_area[1]:.0f} à esquerda; '
     f'{sum(len(p) > 40 for p in parts)} área contínua', relief.get('P1', [0])[0])
if CAT.t('P1') and sum(len(p) > 40 for p in parts) != 1:
    bad.append(f'P1: zona branca em {[len(p) for p in parts]} pedaços')
note('R-EYE', f'íris {e6["EXP-IRIS-COVER"][0]*100:.0f}% coberta; supercílio {min(e6["corte"][1]):.1f} mm à frente do globo')
note('R-TEETH', f'14 em cima e 12 embaixo; espaço de {e6["EXP-TOOTH-GAP"][0]:.2f} da largura; '
     f'menor largura {min(r["largura"] for r in teeth):.2f} mm')
out += ['', '## Tabela dos detalhes R e P', '',
        'Relevo: o menor entre as operações do detalhe, medido na malha salva contra a mesma cabeça sem ele, já com a perda '
        'da suavização. Largura à meia altura. **Feito** = atinge 0,5 mm de relevo e 0,8 mm de largura, ou a medida própria '
        'da linha. **Parcial** = existe, mas abaixo disso.', '',
        '| ID | Detalhe | Nível | Intensidade | Relevo (mm) | Largura (mm) | Medida | Estado |',
        '| --- | --- | --- | ---: | ---: | ---: | --- | --- |']
LEVEL = {'primary': 'primário', 'secondary': 'secundário', 'tertiary': 'terciário', 'color': 'cor'}
states = {}
for key, d in CAT.items.items():
    own = [v for t, v in relief.items() if t.split('#')[0] == key]
    depth = min((v[0] for v in own), default=None)
    width = min((v[1] for v in own if v[1]), default=None)
    text, measured = direct.get(key, ('', None))
    depth = measured if depth is None else depth
    if not CAT.t(key):
        state = 'não feito'
    elif (depth is not None and depth < PRINT['relief_mm']-.005) or (width is not None and width < PRINT['width_mm']):
        state = '**parcial**'
        bad.append(f'{key}: relevo {depth:.2f}, largura {width or 0:.2f}')
    else:
        state = 'feito'
    states[key] = state
    out.append(f'| {key} | {d["name"]} | {LEVEL[d["tier"]]} | {CAT.t(key):g} | {"—" if depth is None else f"{depth:.2f}"} | '
               f'{"—" if width is None else f"{width:.2f}"} | {text or "—"} | {state} |')
out += ['', f'- Maior distância entre a malha salva e a receita do catálogo: {drift:.2f} mm, em X {spot[0]:.1f}, Y {spot[1]:.1f}, '
        f'Z {spot[2]:.1f} (até 0,3): {check(drift <= .3, f"malha fora da receita: {drift:.2f}")}.',
        '', 'Por operação (relevo × largura, mm): '
        + '; '.join(f'{t} {v[0]:.2f}'+(f' × {v[1]:.2f}' if v[1] else '') for t, v in sorted(relief.items())) + '.']

# ------------------------------------------------------------ contatos
out += ['', '## Contatos', '', '| Verificação | Resultado |', '| --- | --- |']
for a, b in (('Dentes superiores', 'Dentes inferiores'), ('Dentes superiores', 'Gengiva inferior'),
             ('Dentes inferiores', 'Gengiva superior'), ('Dentes superiores', TONGUE), ('Dentes inferiores', TONGUE),
             ('Gengiva superior', 'Gengiva inferior')):
    n = len(trees[a].overlap(trees[b]))
    out.append(f'| {a} sem cruzar {b} | {check(n == 0, f"{a} cruza {b} ({n} pares)")} |')
for name in (*GUMS.values(), TONGUE, *EYES):
    n = len(trees[name].overlap(head))
    out.append(f'| {name} apoiado na cabeça (malhas se cruzam) | {check(n > 0, name+" solto")} |')
old_shirt = BVHTree.FromPolygons(rec5[SHIRT][0], rec5[SHIRT][1])
loose = [sum(not V['inside'](t, v) for v in c[HEAD][0] if v.z < 148 and v.y < 0) for t, c in ((old_shirt, ctrl5), (shirt, ctrl6))]
out += [f'| Vértices do pescoço (Z < 148, Y < 0) para fora da camisa, V5 → V6 | {loose[0]} → {loose[1]} |']

out += ['', '## Alcance', '',
        'Não foram verificados união das malhas, centro de massa, '
        'conectores, fatiamento ou ensaio físico. Os mínimos são geométricos: a imprimibilidade depende do cupom do '
        'G3/G4. Semelhança com a referência é julgamento visual. Nenhum STL ou 3MF foi gerado.', '',
        f'**Pendências numéricas: {len(bad)}**' + (' — '+'; '.join(bad) if bad else ''), '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
if bad:
    raise SystemExit('PENDÊNCIAS: '+'; '.join(bad))
