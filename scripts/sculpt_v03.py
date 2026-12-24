"""Grava a V3 (G2-01) a partir da V2. Só troca a malha da cabeça.

blender -b blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 \
        -P scripts/sculpt_v03.py

V3_OUT muda o destino; V1 e V2 são recusados.
"""
import os
import sys
from pathlib import Path

import bpy
from mathutils.kdtree import KDTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
sys.dont_write_bytecode = True
import v03_head as G
from v02_field import polygonize

HEAD = 'Cabeça • focinho e mandíbula'
OUT = Path(os.environ.get('V3_OUT', ROOT/'blender/blockout/mascote_sculpt_v03.blend')).resolve()

assert Path(bpy.data.filepath).name == 'mascote_blockout_v02.blend', 'Abra a V2 antes de rodar'
assert OUT.name not in ('mascote_blockout_v01.blend', 'mascote_blockout_v02.blend')

obj = bpy.data.objects[HEAD]
old = [v.co.copy() for v in obj.data.vertices]
verts, faces = polygonize(G.Blend(), G.LO, G.HI, G.H, G.RELAX)
top = max(p[2] for p in verts)
for p in verts:  # topo da nadadeira exatamente em 200 mm, como na V2
    if p[2] > 190:
        p[2] += (200-top)*(p[2]-190)/(top-190)

# A suavização espalha centésimos de mm para dentro das zonas protegidas.
# Todo vértice da V2 com w = 0 volta à posição exata no vértice correspondente.
near = KDTree(len(verts))
for i, p in enumerate(verts):
    near.insert(p, i)
near.balance()
used, worst = set(), 0.0
protected = [co for co in old if G.weight(*co) == 0]
for co in protected:
    _, i, dist = near.find(co)
    assert dist < .2 and i not in used, f'sem correspondente para {tuple(co)}: {dist:.3f} mm'
    used.add(i)
    worst = max(worst, dist)
    verts[i][:] = co
print(f'Zona protegida: {len(protected)} vértices reassentados, maior desvio prévio {worst:.4f} mm')

mat = obj.data.materials[0]
prev = obj.data
name = prev.name
me = bpy.data.meshes.new(name+'.v3')
me.from_pydata(verts, [], faces)
assert not me.validate(), 'malha inválida'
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
