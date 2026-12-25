"""Grava a V8 (musculatura e mãos) a partir da V7.2.

V08_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v07_2.blend \
    --python-exit-code 1 -P scripts/sculpt_v08/build.py

V08_PHASE=A, B, C ou D diz até que fase construir (padrão D): A mãos, B braços e ombros, C pernas,
D tronco. V08_H multiplica o passo das malhas (maior só para rascunho). Cabeça, cauda, meiões,
chuteiras, short, base, câmeras e luzes ficam como na V7.2.
"""
import os
import sys
import time
from pathlib import Path

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import body  # noqa: E402
import details  # noqa: E402
import hand  # noqa: E402
import pieces  # noqa: E402
import refine  # noqa: E402
from mesh import polygonize  # noqa: E402
from protected_blend import safe_output  # noqa: E402

SHIRT = 'Camisa • caixa torácica'
OUT = safe_output(os.environ.get('V08_OUT'))
SCALE = float(os.environ.get('V08_H', 1))
WORKERS = int(os.environ.get('V08_WORKERS', 6))
# V08_ONLY=hand,arm,leg,shirt reconstrói só essas peças num rascunho já montado (para iterar)
ONLY = set(filter(None, os.environ.get('V08_ONLY', '').split(',')))
want = lambda piece: not ONLY or piece in ONLY
if not ONLY and Path(bpy.data.filepath).name != 'mascote_sculpt_v07_2.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v07_2.blend antes de rodar.')
CAT = details.Catalog()
START = time.time()


class Above:
    """O campo cortado por baixo na altura `z0` (o pulso: dali para baixo é a mão).

    Nos últimos 1,6 mm a borda afina 0,35 mm, para acabar por dentro da mão sem deixar degrau.
    """

    def __init__(self, f, z0):
        self.f, self.z0 = f, z0

    def __call__(self, x, y, z, ops=None):
        return max(self.f(x, y, z, ops)+self.tuck(z), self.z0-z)

    def tuck(self, z):
        return .35*pieces.smoothstep((self.z0+1.6-z)/1.6)

    def near(self, x, y, z, r):
        d, ops = self.f.near(x, y, z, r)
        return max(d+self.tuck(z), self.z0-z), ops


def mesh_from(name, verts, faces):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    if mesh.validate(verbose=True):
        raise SystemExit(f'{name}: malha precisou de correção')
    mesh.polygons.foreach_set('use_smooth', [True]*len(mesh.polygons))
    return mesh


def replace(name, verts, faces):
    """Troca a geometria de um objeto, mantendo nome, coleção e material."""
    obj = bpy.data.objects[name]
    old, label = obj.data, obj.data.name
    mesh = mesh_from(label+' novo', verts, faces)
    for m in old.materials:
        mesh.materials.append(m)
    obj.data = mesh
    if old.users == 0:
        bpy.data.meshes.remove(old)
    mesh.name = label
    print(f'{time.time()-START:6.1f} s  {name}: {len(mesh.vertices)} vértices', flush=True)


def create(name, like, verts, faces):
    """Objeto novo, na mesma coleção e com o mesmo material de `like`."""
    model = bpy.data.objects[like]
    mesh = mesh_from(name, verts, faces)
    for m in model.data.materials:
        mesh.materials.append(m)
    obj = bpy.data.objects.new(name, mesh)
    for c in model.users_collection:
        c.objects.link(obj)
    print(f'{time.time()-START:6.1f} s  {name}: {len(mesh.vertices)} vértices', flush=True)


def unpinch(verts, faces):
    """Separa os vértices em que duas partes da superfície só se encostam (conta como meio túnel)."""
    fans = {}
    for n, f in enumerate(faces):
        for i, v in enumerate(f):
            fans.setdefault(v, []).append((n, f[i-1], f[(i+1) % len(f)]))
    verts, faces = [tuple(v) for v in verts], [list(f) for f in faces]
    for v, around in fans.items():
        groups = []
        for n, a, b in around:
            touching = [g for g in groups if {a, b} & g[0]]
            merged = ({a, b}.union(*(g[0] for g in touching)), [n]+[m for g in touching for m in g[1]])
            groups = [g for g in groups if g not in touching]+[merged]
        for near, own in groups[1:]:
            at = [sum(verts[u][k] for u in near)/len(near)-verts[v][k] for k in range(3)]
            size = sum(c*c for c in at)**.5 or 1.0
            for n in own:
                faces[n] = [len(verts) if u == v else u for u in faces[n]]
            verts.append(tuple(verts[v][k]+.02*at[k]/size for k in range(3)))
    return verts, [tuple(f) for f in faces]


def weld(verts, faces, tol=.002):
    """Recolhe arestas quase nulas do poligonizador (viram faces degeneradas), sem abrir a malha."""
    verts, faces = [tuple(v) for v in verts], [list(f) for f in faces]
    around = {}
    for n, f in enumerate(faces):
        for v in f:
            around.setdefault(v, set()).add(n)
    short = {(min(a, b), max(a, b)) for f in faces for a, b in zip(f, f[1:]+f[:1])
             if sum((verts[a][k]-verts[b][k])**2 for k in range(3)) < tol*tol}
    dead = set()
    for a, b in sorted(short):
        if not around.get(a) or not around.get(b):
            continue
        both = around[a] & around[b]
        near = lambda v: {u for n in around[v] for u in faces[n]}-{a, b}
        opposite = {u for n in both for u in faces[n]}-{a, b}
        if len(both) != 2 or near(a) & near(b) != opposite:      # recolher criaria aresta com 3 faces
            continue
        for n in both:
            dead.add(n)
            for v in faces[n]:
                around[v].discard(n)
        for n in around.pop(b):
            faces[n] = [a if v == b else v for v in faces[n]]
            around[a].add(n)
    index, kept = {}, []
    for n, f in enumerate(faces):
        if n not in dead:
            kept.append(tuple(index.setdefault(v, len(index)) for v in f))
    return [verts[v] for v in index], kept


def left(verts, faces):
    return [[-x, y, z] for x, y, z in verts], [tuple(f[::-1]) for f in faces]


def current(name):
    mesh = bpy.data.objects[name].data
    return [tuple(v.co) for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]


params = CAT.p('R-HAND')
arm_field = pieces.arm(CAT)
cut = params['wrist']['cut_z']
center = pieces.axis(pieces.ARM)

# mãos: malha de 0,16 mm, sem alisamento, e nenhuma aresta acima de 0,2 mm
if want('hand'):
    verts, faces = polygonize(hand.Hand(params, arm_field, body.ell), (26, -12, 73), (58, 19, 106), .16*SCALE, relax=0, workers=WORKERS)
    verts, faces, _ = refine.apply(verts, faces, list(CAT.operations('hand', True)), None, [], everywhere=.19*SCALE)
    verts, faces = unpinch(*weld(verts, faces))
    if 'Mão D' in bpy.data.objects:
        replace('Mão D', verts, faces)
        replace('Mão E', *left(verts, faces))
    else:
        create('Mão D', 'Braço D', verts, faces)
        create('Mão E', 'Braço D', *left(verts, faces))

# braços: cortados no pulso; a mão entra 3 mm por dentro
if want('arm'):
    verts, faces = polygonize(Above(arm_field, cut-.4), (25, -28, cut-2), (57, 17, 142), .35*SCALE, relax=2, workers=WORKERS)
    verts, faces, _ = refine.apply(verts, faces, list(CAT.operations('arm', True)), center, ['right_arm'])
    replace('Braço D', verts, faces)
    replace('Braço E', *left(verts, faces))

if CAT.reached('C') and want('leg'):
    verts, faces = polygonize(pieces.leg(CAT), (3, -21, 22), (35, 14, 84), .35*SCALE, relax=2, workers=WORKERS)
    verts, faces, _ = refine.apply(verts, faces, list(CAT.operations('leg', True)), pieces.axis([(r[0], r[1], r[2], r[3], r[4]) for r in body.LEG]),
                                   ['right_sock_top', 'right_shorts_hem'])
    replace('Perna D', verts, faces)
    replace('Perna E', *left(verts, faces))

ops = list(CAT.operations('shirt', True))
if ops and want('shirt'):
    if CAT.reached('D'):
        verts, faces = polygonize(pieces.shirt(CAT), (-51, -35, 96), (51, 25, 164), .55*SCALE, relax=3, workers=WORKERS)
    else:
        verts, faces = current(SHIRT)
    verts, faces, _ = refine.apply(verts, faces, ops, center, ['shirt_hem', 'neck', 'right_arm', 'left_arm'], both=True)
    replace(SHIRT, verts, faces)

OUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), copy=True, compress=True)
print(f'{time.time()-START:6.1f} s  Gravado: {OUT}')
