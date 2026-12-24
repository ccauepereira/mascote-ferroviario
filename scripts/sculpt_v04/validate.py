"""Mede a V4 contra a V3 e escreve reports/sculpt_v04_validation.md.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v04/validate.py

Estende o validador da V3: as regiões aprovadas na G2-01 passam a ser zonas
protegidas, as malhas novas têm de ser fechadas e os dentes são medidos na
própria malha. As zonas são definidas aqui, sem usar a máscara de edição.
Usa as funções e faixas de validate_blockout_v02.py, lidas sem executá-lo.
Sai com erro se houver pendência.
"""
import ast
import hashlib
import json
import math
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
import jaw as J
import v02_anatomy as A
from protected_blend import CONSTRAINTS, git_blob

RULER = ROOT/'scripts/validate_blockout_v02.py'
WANTED = {'HEAD', 'RANGE', 'topology', 'load', 'size', 'gap', 'measure'}
V3 = ROOT/'blender/blockout/mascote_sculpt_v03.blend'
V4 = Path(os.environ.get('V04_IN', ROOT/'blender/blockout/mascote_sculpt_v04.blend')).resolve()
REPORT = Path(os.environ.get('V04_REPORT', ROOT/'reports/sculpt_v04_validation.md'))

GUMS = {'superior': 'Gengiva superior', 'inferior': 'Gengiva inferior'}
TEETH = {'superior': ('Dentes superiores', 16), 'inferior': ('Dentes inferiores', 14)}
TONGUE = 'Língua'
NEW = [*GUMS.values(), *(n for n, _ in TEETH.values()), TONGUE]
MIN_WIDTH = .9          # largura mínima a 1 mm da ponta
MIN_ROOT = .8           # penetração mínima da raiz na gengiva
MIN_EXPOSED = 1.2       # dente fora da gengiva e da cabeça
JAW_FRONT = (20, 24)    # Y da frente da mandíbula, entre Z 148 e 156
SET_BACK = (12, 16)     # recuo em relação à ponta do focinho
CHIN = (148.5, 149.5)


def ruler():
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


def matrix(m):
    return [tuple(row) for row in m]


def props(item):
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
        prints[o.name] = hashlib.sha256(repr(item).encode()).hexdigest()
    return prints


bad = []


def check(ok, text):
    if not ok:
        bad.append(text)
    return 'Sim' if ok else '**Não**'


def inside(tree, p):
    """Paridade de cruzamentos num raio oblíquo: ímpar significa dentro."""
    d, o, n = Vector((.5773, .5774, .5775)), Vector(p), 0
    while True:
        hit = tree.ray_cast(o, d)[0]
        if hit is None:
            return n % 2 == 1
        n += 1
        o = hit+d*1e-4


def islands(verts, faces):
    parent = list(range(len(verts)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for f in faces:
        for a in f[1:]:
            parent[find(a)] = find(f[0])
    groups = {}
    for f in faces:
        groups.setdefault(find(f[0]), []).append(f)
    return list(groups.values())


def volume(verts, faces):
    return sum(verts[f[0]].dot(verts[f[i]].cross(verts[f[i+1]])) for f in faces for i in range(1, len(f)-1))/6


def edge_stats(verts, faces):
    """Bordas abertas, arestas com 3+ faces, faces degeneradas, ilhas e túneis."""
    count, flat = {}, 0
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            key = (min(a, b), max(a, b))
            count[key] = count.get(key, 0)+1
        n = sum(((verts[f[i]]-verts[f[0]]).cross(verts[f[i+1]]-verts[f[0]]) for i in range(1, len(f)-1)), Vector())
        flat += n.length < 1e-6
    k = len(islands(verts, faces))
    return (sum(c == 1 for c in count.values()), sum(c > 2 for c in count.values()), flat, k,
            (2*k-len(verts)+len(count)-len(faces))/2)


def caliper(points):
    """Menor largura do contorno convexo de pontos 2D."""
    pts = sorted(set((round(x, 6), round(y, 6)) for x, y in points))

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and ((out[-1][0]-out[-2][0])*(p[1]-out[-2][1])
                                    - (out[-1][1]-out[-2][1])*(p[0]-out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    hull = half(pts)+half(pts[::-1])
    best = 1e9
    for a, b in zip(hull, hull[1:]+hull[:1]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = math.hypot(dx, dy)
        best = min(best, max(abs(dx*(p[1]-a[1])-dy*(p[0]-a[0]))/length for p in hull))
    return best


def section_width(verts, faces, apex, axis, d=1.0):
    u = axis.orthogonal().normalized()
    v = axis.cross(u)
    cut = []
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            ha, hb = (apex-verts[a]).dot(axis)-d, (apex-verts[b]).dot(axis)-d
            if (ha < 0) != (hb < 0):
                p = verts[a].lerp(verts[b], ha/(ha-hb))-apex
                cut.append((p.dot(u), p.dot(v)))
    return caliper(cut)


def first_hit(tree, origin, direction):
    hit = tree.ray_cast(origin, direction)[0]
    return (hit-origin).length if hit else 1e9


guard = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))['protected_files']
rec3, ctrl3 = R['load'](V3)
fp3 = fingerprint()
rec4, ctrl4 = R['load'](V4)
fp4 = fingerprint()
meta = {w: json.loads(bpy.data.objects[n]['dentes']) for w, (n, _) in TEETH.items()}
m3, m4 = R['measure'](rec3), R['measure'](rec4)

out = ['# Validação da V4 (G2-03)', '',
       f'Medições em mm, com `{V4.name}` salvo e reaberto em Blender {bpy.app.version_string}. A V3 aprovada foi '
       'medida na mesma execução, com as funções e faixas de `scripts/validate_blockout_v02.py`. '
       '**Aprovação dimensional não significa aprovação visual.**', '',
       '## Dimensões', '', '| Grandeza | V3 | V4 | Diferença | Faixa | Resultado |',
       '| --- | ---: | ---: | ---: | --- | --- |']
for k in m4:
    r = R['RANGE'].get(k)
    ok = r is None or r[0] <= m4[k] <= r[1]
    if not ok:
        bad.append(f'{k}: {m4[k]:.2f}')
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    out.append(f'| {k} | {m3[k]:.2f} | {m4[k]:.2f} | {m4[k]-m3[k]:+.2f} | {band} | '
               f'{"—" if r is None else "Dentro" if ok else "**Revisar**"} |')

# ------------------------------------------------------------ mandíbula
old, new = ctrl3[HEAD][0], ctrl4[HEAD][0]


def front(verts):
    return max(v.y for v in verts if 148 <= v.z <= 156)


snout = max(v.y for v in new)
chin = min(v.z for v in new if v.y > 12)
out += ['', '## Mandíbula', '', '| Medida | V3 | V4 | Alvo | Resultado |', '| --- | ---: | ---: | --- | --- |',
        f'| Frente da mandíbula, Y máximo entre Z 148 e 156 | {front(old):.2f} | {front(new):.2f} | '
        f'{JAW_FRONT[0]}–{JAW_FRONT[1]} | {check(JAW_FRONT[0] <= front(new) <= JAW_FRONT[1], "frente da mandíbula")} |',
        f'| Recuo em relação à ponta do focinho | {max(v.y for v in old)-front(old):.2f} | {snout-front(new):.2f} | '
        f'{SET_BACK[0]}–{SET_BACK[1]} | {check(SET_BACK[0] <= snout-front(new) <= SET_BACK[1], "recuo da mandíbula")} |',
        f'| Queixo, Z mínimo | {min(v.z for v in old if v.y > 12):.2f} | {chin:.2f} | ≈149 | '
        f'{check(CHIN[0] <= chin <= CHIN[1], "queixo")} |']

# ------------------------------------------------------------ o resto não mudou
changed = sorted(n for n in set(fp3) | set(fp4) if fp3.get(n) != fp4.get(n))
if changed != sorted([HEAD, *NEW]):
    bad.append(f'objetos alterados: {changed}')
out += ['', '## Prova de que o resto não mudou', '',
        f'- Objetos no arquivo: {len(fp3)} na V3, {len(fp4)} na V4, câmeras e luzes incluídas. '
        'Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.',
        f'- Objetos com diferença: {", ".join(changed)}.',
        f'- Objetos da V3 idênticos: {sum(fp3[n] == fp4.get(n) for n in fp3)}, entre eles os olhos, a camisa e a cauda.']
for item in guard:
    ok = git_blob(ROOT/item['path']) == item['git_blob']
    out.append(f'- `{item["path"]}` igual ao aprovado (hash do git): {check(ok, item["path"]+" mudou")}.')

exact = {tuple(v) for v in new}
tree3 = BVHTree.FromPolygons(*ctrl3[HEAD])
tree4 = BVHTree.FromPolygons(*ctrl4[HEAD])


def lip(p):
    return A.LIP_UPPER(min(abs(p.x), 15.8))[0]


def folds(p):
    """Janela declarada das dobras da comissura (atrás da boca)."""
    return abs(p.x) > 9.5 and -3.7 < p.y < 4.7 and 155 < p.z < 175.7


zones = {
    'Focinho: dorso, ponta e narinas': lambda p: p.y > 14 and p.z >= lip(p)-.3,
    'Nadadeira': lambda p: p.z > 191 or (p.y < -12 and abs(p.x) < 5 and p.z > 172),
    'Crânio (Z ≥ 176)': lambda p: p.z >= 176,
    'Pescoço, nuca e pregas branquiais (Y < −3,7)': lambda p: p.y < -3.7,
    'Pescoço junto à gola (Z ≤ 155, Y < 5)': lambda p: p.z <= 155 and p.y < 5,
    'Olhos e supercílios (G2-02)': lambda p: min(f(abs(p.x), p.y, p.z) for k in ('HEAD-EYE', 'HEAD-BROW')
                                               for f in J.V3.ZONES[k]) <= 0,
    'Acima da linha do lábio superior': lambda p: p.z > lip(p) and not folds(p),
}
out += ['', 'Dentro da malha da cabeça, cada zona aprovada é comparada vértice a vértice. "Superfície" é a maior '
        'distância da malha V4 à superfície V3 dentro da zona.', '',
        '| Zona protegida | Vértices V3 | Na mesma posição na V4 | Superfície (mm) |', '| --- | ---: | ---: | ---: |']
for name, test in zones.items():
    here = [v for v in old if test(v)]
    same = sum(tuple(v) in exact for v in here)
    far = max(tree3.find_nearest(v)[3] for v in new if test(v))
    if same != len(here) or far > .05:
        bad.append(f'{name}: {len(here)-same} vértices fora do lugar, {far:.3f} mm')
    out.append(f'| {name} | {len(here)} | {same} | {far:.4f} |')

moved = {}
for v in new:
    d = tree3.find_nearest(v)[3]
    if d > .05:
        if v.z > lip(v)-.5 and v.y > 4.7:
            where = 'Contorno interno do lábio superior'
        elif folds(v):
            where = 'Dobras da comissura'
        elif v.z <= lip(v):
            where = 'Mandíbula, lábio inferior e assoalho da boca'
        else:
            where = 'Fora do previsto'
        n, far = moved.get(where, (0, 0))
        moved[where] = (n+1, max(far, d))
if 'Fora do previsto' in moved:
    bad.append(f'vértices alterados fora do previsto: {moved["Fora do previsto"]}')
out += ['', '## Vértices alterados', '', 'Vértices da V4 a mais de 0,05 mm da superfície V3, divididos por posição.', '',
        '| Região | Vértices | Maior deslocamento (mm) |', '| --- | ---: | ---: |']
out += [f'| {k} | {n} | {far:.2f} |' for k, (n, far) in sorted(moved.items())]
out += [f'| Total | {sum(n for n, _ in moved.values())} de {len(new)} | |']

# ------------------------------------------------------------ malhas
out += ['', '## Topologia', '', '| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces '
        'degeneradas | Túneis ou pinças | Volume (mm³) |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
expected = {HEAD: 1, TONGUE: 1, **{n: 1 for n in GUMS.values()}, **{n: k for n, k in TEETH.values()}}
for name, count in expected.items():
    verts, faces = ctrl4[name]
    holes, multi, flat, k, genus = edge_stats(verts, faces)
    volumes = [volume(verts, part) for part in islands(verts, faces)]
    if holes or multi or flat or genus or k != count or min(volumes) <= 0:
        bad.append(f'topologia de {name}: {(holes, multi, flat, k, genus, min(volumes))}')
    out.append(f'| {name} | {len(verts)} | {k} | {holes} | {multi} | {flat} | {genus:g} | {sum(volumes):.0f} |')
mirror = max(tree4.find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in new)
if mirror > .05:
    bad.append(f'simetria da cabeça: {mirror:.3f}')
out += ['', f'Desvio máximo da cabeça ao espelho: {mirror:.4f} mm. Cada dente é um sólido fechado próprio, que '
        'atravessa a gengiva; a união das malhas fica para o G3.']

# ------------------------------------------------------------ dentes
trees = {n: BVHTree.FromPolygons(*ctrl4[n]) for n in NEW}
rows, table = [], []
for which, (name, count) in TEETH.items():
    verts, faces = ctrl4[name]
    gum = trees[GUMS[which]]
    if len(meta[which]) != count:
        bad.append(f'{name}: {len(meta[which])} dentes')
    for tooth in meta[which]:
        lo, hi = tooth['primeiro'], tooth['primeiro']+tooth['vertices']
        own = [f for f in faces if lo <= f[0] < hi]
        axis = (Vector(tooth['ponta'])-Vector(tooth['raiz'])).normalized()
        apex = max((verts[i] for i in range(lo, hi)), key=lambda p: p.dot(axis))
        base = verts[hi-1]                                  # centro da tampa da raiz
        length = (apex-base).dot(axis)
        to_gum = first_hit(gum, apex-axis*.01, -axis)+.01
        to_head = first_hit(tree4, apex-axis*.01, -axis)+.01
        rows.append({
            'dente': tooth['dente'], 'arcada': which,
            'largura': section_width(verts, own, apex, axis),
            'exposto': min(to_gum, to_head, length),
            'raiz': length-to_gum,
            'dentro': inside(gum, base),
        })
for r in rows:
    if r['largura'] < MIN_WIDTH:
        bad.append(f'{r["dente"]}: largura {r["largura"]:.2f}')
    if r['raiz'] < MIN_ROOT or not r['dentro']:
        bad.append(f'{r["dente"]}: raiz {r["raiz"]:.2f}, dentro={r["dentro"]}')
    if r['exposto'] < MIN_EXPOSED:
        bad.append(f'{r["dente"]}: só {r["exposto"]:.2f} mm expostos')
out += ['', '## Dentes', '',
        'Largura: menor largura da seção do dente num plano a 1 mm da ponta, perpendicular ao eixo. Exposto: do ápice '
        'até a primeira superfície de gengiva ou cabeça, pelo eixo. Raiz: comprimento do eixo depois de entrar na '
        'gengiva.', '',
        '| Arcada | Dentes | Menor largura a 1 mm (mínimo 0,9) | Menor raiz na gengiva | Menor parte exposta | '
        'Maior parte exposta | Raízes com a ponta dentro da gengiva |', '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
for which, (name, count) in TEETH.items():
    group = [r for r in rows if r['arcada'] == which]
    out.append(f'| {which} | {len(group)} | {min(r["largura"] for r in group):.2f} | '
               f'{min(r["raiz"] for r in group):.2f} | {min(r["exposto"] for r in group):.2f} | '
               f'{max(r["exposto"] for r in group):.2f} | {sum(r["dentro"] for r in group)} |')
thinnest = min(rows, key=lambda r: r['largura'])
shallow = min(rows, key=lambda r: r['raiz'])
out += ['', f'**Menor largura encontrada: {thinnest["largura"]:.2f} mm** ({thinnest["dente"]}). '
        f'**Menor penetração da raiz na gengiva: {shallow["raiz"]:.2f} mm** ({shallow["dente"]}). '
        'D é o lado direito anatômico, E o esquerdo; 1 é o dente junto ao meio.']

# ------------------------------------------------------------ contatos
out += ['', '## Contatos entre as peças da boca', '', '| Verificação | Resultado |', '| --- | --- |']
for a, b in (('Dentes superiores', 'Dentes inferiores'), ('Dentes superiores', 'Gengiva inferior'),
             ('Dentes inferiores', 'Gengiva superior'), ('Dentes superiores', TONGUE),
             ('Dentes inferiores', TONGUE), ('Gengiva superior', 'Gengiva inferior')):
    n = len(trees[a].overlap(trees[b]))
    out.append(f'| {a} sem cruzar {b} | {check(n == 0, f"{a} cruza {b} ({n} pares)")} |')
for name in (*GUMS.values(), TONGUE):
    n = len(trees[name].overlap(tree4))
    out.append(f'| {name} apoiada na cabeça (malhas se cruzam) | {check(n > 0, name+" solta")} |')
for which, name in GUMS.items():
    verts = ctrl4[name][0]
    share = sum(inside(tree4, v) for v in verts)/len(verts)
    out.append(f'| {name}: parte dos vértices dentro da cabeça | {share:.0%} |')

shirt = BVHTree.FromPolygons(rec4[SHIRT][0], rec4[SHIRT][1])
hidden = [sum(inside(shirt, v) for v in verts if v.y > 5) for verts in (old, new)]
out += [f'| Vértices da frente da cabeça (Y > 5) dentro da camisa, V3 → V4 | {hidden[0]} → {hidden[1]} |']

out += ['', '## Alcance', '',
        'Não foram verificados espessura de parede entre a boca e o exterior, união das malhas, centro de massa, '
        'conectores, fatiamento ou ensaio físico. A largura de 0,9 mm é geométrica: a imprimibilidade depende do '
        'cupom do G3/G4. Nenhum STL ou 3MF foi gerado.', '',
        f'**Pendências numéricas: {len(bad)}**' + (' — '+'; '.join(bad) if bad else ''), '']
REPORT.write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
if bad:
    raise SystemExit('PENDÊNCIAS: '+'; '.join(bad))
