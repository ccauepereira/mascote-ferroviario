"""Grava a V6 (expressão e detalhes do rosto e do pescoço) a partir da V5.

V06_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v05.blend \
    --python-exit-code 1 -P scripts/sculpt_v06/build.py

V06_PHASE=A, B ou C escolhe até que fase do catálogo construir (padrão C) e
V06_H o passo da malha da cabeça (padrão 0,4 mm; valores maiores só para rascunho).
Só as malhas da cabeça mudam. O corpo, a camisa e a gola ficam como estão.
"""
import json
import os
import sys
import time
from pathlib import Path

import bpy
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import parts as P
import shape as S
import zones
from protected_blend import safe_output

HEAD = 'Cabeça • focinho e mandíbula'
NAMES = {'superior': ('Gengiva superior', 'Dentes superiores'), 'inferior': ('Gengiva inferior', 'Dentes inferiores')}
OUT = safe_output(os.environ.get('V06_OUT'))
if Path(bpy.data.filepath).name != 'mascote_sculpt_v05.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v05.blend antes de rodar.')


START = time.time()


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
    print(f'{time.time()-START:5.1f} s  {name}: {len(mesh.vertices)} vértices')
    return obj


world = lambda verts: [S.to_world(*v) for v in verts]
still = lambda verts: [S.tilt(*v) for v in verts]
verts, faces, white = zones.split(*S.build(float(os.environ.get('V06_H', .4))))
head = replace(HEAD, verts, faces)
zones.paint(head, white)

right, eye_faces = P.eye()
iris = P.iris_ring()
replace('Olho D', still(right), eye_faces)['iris'] = json.dumps(still(iris))
replace('Olho E', still([(-x, y, z) for x, y, z in right]), [f[::-1] for f in eye_faces])['iris'] = json.dumps(
    still([(-x, y, z) for x, y, z in iris]))

# As arcadas se apoiam no lado sem a elevação de P6; to_world a aplica depois.
calm = [S.untilt(-x, y, z) for x, y, z in verts]
tree = BVHTree.FromPolygons(calm, faces)
for which, (gum_name, teeth_name) in NAMES.items():
    half = P.arch(tree, which)
    vs, fs = P.gum(half, which)
    replace(gum_name, world(vs), fs)
    vs, fs, info, gap = P.teeth(half, which)
    for t in info:
        t['ponta'], t['raiz'] = list(S.to_world(*t['ponta'])), list(S.to_world(*t['raiz']))
    replace(teeth_name, world(vs), fs)['dentes'] = json.dumps(info, ensure_ascii=False)
    print(f'Arcada {which}: {len(info)} dentes, folga entre bases {gap:.2f} mm')
vs, fs = P.tongue()
replace('Língua', world(vs), fs)

OUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), copy=True)
print(f'Gravado: {OUT}')
