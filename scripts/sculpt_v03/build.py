"""Grava a V3 (G2-01) a partir da V2. Só a malha da cabeça é trocada.

V03_OUT=blender/blockout/mascote_sculpt_v03.blend blender -b \
    blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 -P scripts/sculpt_v03/build.py
"""
import os
import sys
from pathlib import Path

import bpy
from mathutils.kdtree import KDTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import head as G
from protected_blend import safe_output

HEAD = 'Cabeça • focinho e mandíbula'
OUT = safe_output(os.environ.get('V03_OUT'))
if Path(bpy.data.filepath).name != 'mascote_blockout_v02.blend':
    raise SystemExit('Abra blender/blockout/mascote_blockout_v02.blend antes de rodar.')

obj = bpy.data.objects[HEAD]
old = [v.co.copy() for v in obj.data.vertices]
verts, faces = G.build()
top = max(p[2] for p in verts)
for p in verts:                         # topo da nadadeira exatamente em 200 mm, como na V2
    if p[2] > 190:
        p[2] += (200-top)*(p[2]-190)/(top-190)

# A suavização da rede espalha centésimos de mm para dentro das zonas protegidas.
# Cada vértice da V2 com w = 0 volta à posição exata no vértice correspondente.
near = KDTree(len(verts))
for i, p in enumerate(verts):
    near.insert(p, i)
near.balance()
used, worst, lost = set(), 0.0, []
protected = [co for co in old if G.weight(*co) == 0]
for co in protected:
    _, i, dist = near.find(co)
    if dist > .2 or i in used:
        lost.append((round(dist, 3), tuple(round(c, 1) for c in co)))
        continue
    used.add(i)
    worst = max(worst, dist)
    verts[i][:] = co
print(f'Zona protegida: {len(protected)} vértices, {len(lost)} sem par, maior desvio prévio {worst:.4f} mm')
if lost:
    raise SystemExit(f'Zona protegida sem correspondência: {sorted(lost)[-12:]}')

prev, name, mat = obj.data, obj.data.name, obj.data.materials[0]
me = bpy.data.meshes.new(name+'.v3')
me.from_pydata(verts, [], faces)
if me.validate():
    raise SystemExit('Malha inválida')
me.update()
me.materials.append(mat)
me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
obj.data = me
bpy.data.meshes.remove(prev)
me.name = name
print(f'{HEAD}: {len(old)} -> {len(verts)} vértices')
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), compress=True)
print('Gravado:', OUT)
