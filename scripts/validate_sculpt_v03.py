"""Valida a V3 (G2-01) contra a V2 e grava reports/sculpt_v03_validation.md.

blender -b blender/blockout/mascote_sculpt_v03.blend --python-exit-code 1 \
        -P scripts/validate_sculpt_v03.py

Cotas e topologia usam as mesmas funções de validate_blockout_v02.py; as faixas
vêm de engineering/specifications/modeling_constraints.json. Sai com erro se
alguma verificação falhar.
"""
import hashlib
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
sys.dont_write_bytecode = True
import v02_anatomy as A
import v03_head as G

# measure(), topology(), load() e gap() do validador da V2, sem rodar o relatório dele
BASE = (ROOT/'scripts/validate_blockout_v02.py').read_text(encoding='utf-8')
exec(BASE.split('\nrec1, ctrl1 = load(V1)')[0])

V3 = ROOT/'blender/blockout/mascote_sculpt_v03.blend'
SPEC = json.loads((ROOT/'engineering/specifications/modeling_constraints.json').read_text(encoding='utf-8'))
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)
    return 'ok' if ok else '**FALHOU**'


def snapshot(path):
    """Tudo o que define cada objeto de malha, para comparar versões."""
    bpy.ops.wm.open_mainfile(filepath=str(path))
    out = {}
    for o in bpy.context.scene.objects:
        if o.type != 'MESH':
            continue
        out[o.name] = (
            [tuple(v.co) for v in o.data.vertices],
            [tuple(p.vertices) for p in o.data.polygons],
            tuple(tuple(r) for r in o.matrix_world),
            tuple((m.type, m.name, getattr(m, 'levels', None), getattr(m, 'render_levels', None))
                  for m in o.modifiers),
            tuple(m.name for m in o.data.materials),
        )
    return out


def self_hits(verts, faces):
    """Pares de faces que se cruzam sem compartilhar vértice."""
    tree = BVHTree.FromPolygons(verts, faces)
    sets = [set(f) for f in faces]
    return sum(a < b and not sets[a] & sets[b] for a, b in tree.overlap(tree))


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()


old, new = snapshot(V2), snapshot(V3)
out = ['# Validação da V3 (G2-01)', '',
       f'`mascote_sculpt_v03.blend` comparado com a V2, Blender {bpy.app.version_string}. '
       '**Aprovação dimensional e topológica não é aprovação visual**, que é do usuário.', '',
       '## Arquivos protegidos', '']
for item in SPEC['protected_files']:
    got = blob(ROOT/item['path'])
    out.append(f'- `{item["path"]}`: blob `{got[:12]}` — {check(got == item["git_blob"], item["path"]+" alterado")}')

out += ['', '## Objetos fora da tarefa', '']
check(set(old) == set(new), 'conjunto de objetos mudou')
others = sorted(n for n in old if n != HEAD)
same = [n for n in others if old[n] == new.get(n)]
check(len(same) == len(others), 'objeto protegido alterado: '+', '.join(set(others)-set(same)))
out.append(f'{len(same)} de {len(others)} malhas idênticas à V2 (vértices, faces, transformação, '
           f'modificadores e material): {", ".join(same)}.')
out.append(f'Malha alterada: `{HEAD}` ({len(old[HEAD][0])} → {len(new[HEAD][0])} vértices).')

# ---------------------------------------------------------- zonas protegidas na cabeça
ov = [Vector(v) for v in old[HEAD][0]]
nv = [Vector(v) for v in new[HEAD][0]]
kd = KDTree(len(nv))
for i, v in enumerate(nv):
    kd.insert(v, i)
kd.balance()


def grown(points, pad):
    return G._grown(points, pad)


ZONES = {
    'HEAD-EYE (até 6 mm do centro do olho)': lambda p: (Vector((abs(p.x), p.y, p.z))-Vector(A.EYE)).length < 6,
    'HEAD-BROW (arco superciliar)': lambda p: grown(
        [(3.4, 25, 177.9, 2.3), (6.8, 24.8, 179.7, 3.4), (11, 21.8, 182.8, 4),
         (14, 15.2, 184.6, 3.6), (14, 7, 184.2, 2.8)], 1.0)(abs(p.x), p.y, p.z) < 0,
    'HEAD-JAW/MOUTH (queixo, mandíbula e cavidade; Z < 162, Y > -1)': lambda p: p.z < 162 and p.y > -1,
    'Comissuras (dobra do lábio)': lambda p: grown(
        [(12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2), (15.4, 4, 177, 3)], 1.0)(abs(p.x), p.y, p.z) < 0,
    'Todas as zonas com peso 0 (definição em v03_head.py)': lambda p: G.weight(*p) == 0,
}
out += ['', '## Zonas protegidas dentro da malha da cabeça', '',
        'A malha é única; o atlas não traz máscaras 3D. Cada vértice da V2 na zona deve existir '
        'na V3 na mesma posição.', '',
        '| Zona | Vértices V2 | Idênticos | Maior desvio (mm) | Resultado |', '| --- | ---: | ---: | ---: | --- |']
for name, inside in ZONES.items():
    d = [kd.find(v)[2] for v in ov if inside(v)]
    exact = sum(x < 1e-6 for x in d)
    out.append(f'| {name} | {len(d)} | {exact} | {max(d):.6f} | '
               f'{check(bool(d) and exact == len(d), "zona alterada: "+name)} |')
kn = KDTree(len(ov))
for i, v in enumerate(ov):
    kn.insert(v, i)
kn.balance()
moved = [v for v in nv if kn.find(v)[2] > .05]
out += ['', f'Vértices da V3 a mais de 0,05 mm de qualquer vértice da V2: {len(moved)}; limites X '
        f'±{max(abs(v.x) for v in moved):.1f}, Y {min(v.y for v in moved):.1f} a {max(v.y for v in moved):.1f}, '
        f'Z {min(v.z for v in moved):.1f} a {max(v.z for v in moved):.1f}.']

# ---------------------------------------------------------- cotas
rec2, _ = load(V2)
m2 = measure(rec2)
rec, ctrl = load(V3)
m3 = measure(rec)
out += ['', '## Cotas', '', '| Grandeza (mm) | V2 | V3 | Faixa | Resultado |', '| --- | ---: | ---: | --- | --- |']
limits = {x['metric']: (x['min'], x['max']) for x in SPEC['limits']}
check(set(limits) <= set(m3), 'métrica da especificação sem medição')
for k in m3:
    r = limits.get(k)
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    verdict = '—' if r is None else check(r[0]-1e-4 <= m3[k] <= r[1]+1e-4, 'cota fora: '+k)
    out.append(f'| {k} | {m2[k]:.2f} | {m3[k]:.2f} | {band} | {verdict} |')
top = max(v.z for v in rec[HEAD][0])
out += ['', f'Topo da nadadeira: Z = {top:.4f} mm — {check(abs(top-200) < .001, "topo diferente de 200")}.']


def skull_top(vs):
    return max(v.z for v in vs if abs(v.x) > 7)


def nape_to_fin(vs):
    return max(v.y for v in vs)-min(v.y for v in vs if v.z > 190)


out.append(f'Nadadeira acima do crânio (topo − maior Z com |X| > 7): {200-skull_top(ov):.2f} → '
           f'{200-skull_top(nv):.2f} mm (leitura da REF-002: 9,59). Recuo máximo da nadadeira '
           f'(Y mínimo acima de Z 190): {min(v.y for v in ov if v.z > 190):.2f} → '
           f'{min(v.y for v in nv if v.z > 190):.2f}.')

# ---------------------------------------------------------- malha
out += ['', '## Topologia das malhas de controle', '',
        '| Malha | Vértices | Bordas abertas | Arestas > 2 faces | Degeneradas | Ilhas | Túneis | Resultado |',
        '| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |']
for n in sorted(ctrl):
    t = topology(*ctrl[n])
    out.append(f'| {n} | {len(ctrl[n][0])} | {t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]:g} | '
               f'{check(not any(t[:3]) and t[3] == 1 and t[4] == 0, "topologia: "+n)} |')
hv, hf = [Vector(v) for v in new[HEAD][0]], new[HEAD][1]
h2, h3 = self_hits(ov, old[HEAD][1]), self_hits(hv, hf)
out += ['', f'Autointerseções na cabeça (pares de faces sem vértice comum): V2 {h2}, V3 {h3} — '
        f'{check(h3 <= h2, "cabeça com autointerseção nova")}.']
asym = max(kd.find(Vector((-v.x, v.y, v.z)))[2] for v in nv)
out.append(f'Simetria da cabeça, maior desvio ao espelho: {asym:.4f} mm — {check(asym < .05, "cabeça assimétrica")}.')

# espessura da nadadeira: raio para dentro a partir de cada vértice da lâmina
tree = BVHTree.FromPolygons(hv, hf)
normals = [Vector() for _ in hv]
for f in hf:
    a, b, c, d = (hv[i] for i in f)
    n = (c-a).cross(d-b)
    for i in f:
        normals[i] += n
chords = []
for v, n in zip(hv, normals):
    if v.z > 190 and v.y < -6 and n.length:
        n.normalize()
        hit = tree.ray_cast(v-n*.01, -n)
        if hit[0]:
            chords.append(hit[3]+.01)
chords.sort()
out.append(f'Espessura da nadadeira acima de Z 190: mínima {chords[0]:.2f} mm, percentil 1 '
           f'{chords[len(chords)//100]:.2f} mm, mediana {chords[len(chords)//2]:.2f} mm. '
           'Não há espessura mínima calibrada; isso é da etapa G3/G4.')

out += ['', '## Alcance', '',
        'Não foram verificados: união entre peças, espessura mínima de fabricação, fatiamento, '
        'impressão e abertura em Blender 4.3.2. Nenhum STL ou 3MF foi gerado.', '',
        f'**Resultado: {"todas as verificações passaram" if not errors else "FALHAS: "+"; ".join(errors)}.**', '']
(ROOT/'reports/sculpt_v03_validation.md').write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
assert not errors, errors
