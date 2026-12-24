"""Grava a V4 (G2-03) a partir da V3: troca a malha da cabeça e cria a boca.

V04_OUT=blender/blockout/mascote_sculpt_v04.blend blender -b \
    blender/blockout/mascote_sculpt_v03.blend --python-exit-code 1 -P scripts/sculpt_v04/build.py
"""
import json
import os
import sys
from pathlib import Path

import bpy
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import jaw as J
import mouth as M
from protected_blend import safe_output

HEAD = 'Cabeça • focinho e mandíbula'
NAMES = {'superior': ('Gengiva superior', 'Dentes superiores'), 'inferior': ('Gengiva inferior', 'Dentes inferiores')}
TONGUE = 'Língua'
OUT = safe_output(os.environ.get('V04_OUT'))
if Path(bpy.data.filepath).name != 'mascote_sculpt_v03.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v03.blend antes de rodar.')

head = bpy.data.objects[HEAD]
old = [v.co.copy() for v in head.data.vertices]
verts, faces = J.build()
top = max(p[2] for p in verts)
for p in verts:                         # mesmo ajuste de topo da V3
    if p[2] > 190:
        p[2] += (200-top)*(p[2]-190)/(top-190)

# Vértices fora da zona de edição voltam à posição exata da V3.
near = KDTree(len(verts))
for i, p in enumerate(verts):
    near.insert(p, i)
near.balance()
used, worst, lost = set(), 0.0, []
protected = [co for co in old if not J.edited(*co)]
for co in protected:
    _, i, dist = near.find(co)
    if dist > .3 or i in used:
        lost.append((round(dist, 3), tuple(round(c, 1) for c in co)))
        continue
    used.add(i)
    worst = max(worst, dist)
    verts[i][:] = co
print(f'Zona protegida: {len(protected)} vértices, {len(lost)} sem par, maior desvio prévio {worst:.4f} mm')
if lost:
    raise SystemExit(f'Zona protegida sem correspondência: {sorted(lost)[-12:]}')

# Nas dobras, a rede de 0,65 mm deixa picotes: alisa só ali (Taubin), sem tocar no resto.
fixed = {tuple(co) for co in protected}
loose = [i for i, p in enumerate(verts) if J.fold_window(*p) > 0 and tuple(p) not in fixed]
links = [set() for _ in verts]
for f in faces:
    for a, b in zip(f, f[1:]+f[:1]):
        links[a].add(b)
        links[b].add(a)
for _ in range(10):
    for step in (.5, -.52):
        moved = {}
        for i in loose:
            k = step*min(1, 3*J.fold_window(*verts[i]))
            near = sorted(links[i])
            moved[i] = [c+k*(sum(verts[n][ax] for n in near)/len(near)-c) for ax, c in enumerate(verts[i])]
        for i, p in moved.items():
            verts[i][:] = p
print(f'Dobras alisadas: {len(loose)} vértices')

material = head.data.materials[0]


def mesh(name, verts, faces, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if me.validate():
        raise SystemExit(f'Malha inválida: {name}')
    me.update()
    me.materials.append(material)
    me.polygons.foreach_set('use_smooth', [smooth]*len(me.polygons))
    return me


prev, name = head.data, head.data.name
me = mesh(name+'.v4', verts, faces)
head.data = me
bpy.data.meshes.remove(prev)
me.name = name
print(f'{HEAD}: {len(old)} -> {len(verts)} vértices')


def add(name, verts, faces):
    obj = bpy.data.objects.new(name, mesh(name, verts, faces))
    for collection in head.users_collection:
        collection.objects.link(obj)
    print(f'{name}: {len(verts)} vértices')
    return obj


tree = BVHTree.FromPolygons([v.co.copy() for v in head.data.vertices], [tuple(p.vertices) for p in head.data.polygons])
for which, (gum_name, teeth_name) in NAMES.items():
    half = M.arch(tree, which)
    add(gum_name, *M.gum(half))
    tv, tf, info, gap = M.teeth(half, which)
    obj = add(teeth_name, tv, tf)
    obj['dentes'] = json.dumps(info, ensure_ascii=False)
    print(f'{teeth_name}: {len(info)} dentes, folga entre vizinhos {gap:.2f} mm')
add(TONGUE, *M.tongue())

bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), compress=True)
print('Gravado:', OUT)
