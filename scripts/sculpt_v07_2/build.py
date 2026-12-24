"""Grava a V7.2 a partir da V7, trocando só a malha da cauda.

V072_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v07.blend \
    --python-exit-code 1 -P scripts/sculpt_v07_2/build.py
"""
import os
import sys
from pathlib import Path

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import tail  # noqa: E402
from protected_blend import safe_output  # noqa: E402

OUT = safe_output(os.environ.get('V072_OUT'))
if Path(bpy.data.filepath).name != 'mascote_sculpt_v07.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v07.blend antes de rodar.')
obj = bpy.data.objects['Cauda']
old, label = obj.data, obj.data.name
verts, faces = tail.build()
mesh = bpy.data.meshes.new(label+' novo')
mesh.from_pydata([tuple(v) for v in verts], [], faces)
if mesh.validate(verbose=True):
    raise SystemExit('Cauda: malha precisou de correção')
for m in old.materials:
    mesh.materials.append(m)
mesh.polygons.foreach_set('use_smooth', [True]*len(mesh.polygons))
obj.data = mesh
if old.users == 0:
    bpy.data.meshes.remove(old)
mesh.name = label
OUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), copy=True, compress=True)
print(f'Cauda: {len(mesh.vertices)} vértices\nGravado: {OUT}')
