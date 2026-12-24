"""Grava a V5 (revisão integrada da cabeça) a partir da V4.

V05_OUT=blender/blockout/mascote_sculpt_v05.blend blender -b \
    blender/blockout/mascote_sculpt_v04.blend --python-exit-code 1 -P scripts/sculpt_v05/build.py

Só as malhas da cabeça mudam: cabeça, olhos, gengivas, língua e dentes. O corpo,
a camisa e a gola ficam como estão.
"""
import json
import os
import sys
from pathlib import Path

import bpy
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import parts as P
import shape as S
from protected_blend import safe_output

HEAD = 'Cabeça • focinho e mandíbula'
NAMES = {'superior': ('Gengiva superior', 'Dentes superiores'), 'inferior': ('Gengiva inferior', 'Dentes inferiores')}
TONGUE = 'Língua'
OUT = safe_output(os.environ.get('V05_OUT'))
if Path(bpy.data.filepath).name != 'mascote_sculpt_v04.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v04.blend antes de rodar.')


def replace(name, verts, faces):
    """Troca a geometria de um objeto, mantendo nome, coleção, material e propriedades."""
    obj = bpy.data.objects[name]
    old = obj.data
    mesh = bpy.data.meshes.new(old.name+' novo')
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    if mesh.validate(verbose=True):
        raise SystemExit(f'{name}: malha precisou de correção')
    for m in old.materials:
        mesh.materials.append(m)
    mesh.polygons.foreach_set('use_smooth', [True]*len(mesh.polygons))
    obj.data = mesh
    mesh_name = old.name
    bpy.data.meshes.remove(old)
    mesh.name = mesh_name
    print(f'{name}: {len(mesh.vertices)} vértices')
    return obj


verts, faces = S.build()
head = replace(HEAD, verts, faces)

right, eye_faces = P.eye()
replace('Olho D', right, eye_faces)
replace('Olho E', [(-x, y, z) for x, y, z in right], [f[::-1] for f in eye_faces])

tree = BVHTree.FromPolygons([v.co.copy() for v in head.data.vertices], [list(f.vertices) for f in head.data.polygons])
for which, (gum_name, teeth_name) in NAMES.items():
    half = P.arch(tree, which)
    replace(gum_name, *P.gum(half))
    vs, fs, info, gap = P.teeth(half, which)
    replace(teeth_name, vs, fs)['dentes'] = json.dumps(info, ensure_ascii=False)
    print(f'Arcada {which}: {len(info)} dentes, folga entre bases {gap:.2f} mm')
replace(TONGUE, *P.tongue())

OUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), copy=True)
print(f'Gravado: {OUT}')
