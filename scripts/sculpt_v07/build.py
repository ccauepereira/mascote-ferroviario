"""Grava a V7 (contorno do corpo) a partir da V6.

V07_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v06.blend \
    --python-exit-code 1 -P scripts/sculpt_v07/build.py

V07_PHASE=A, B ou C diz até que fase construir (padrão C); V07_H multiplica o passo da malha
(padrão 1; maior só para rascunho). Só as malhas do corpo mudam: cabeça, olhos, boca, base,
câmeras e luzes ficam como estão. O punho passa a fazer parte da malha do braço, sem emenda.
"""
import os
import sys
import time
from pathlib import Path

import bpy

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import body
from protected_blend import safe_output

PHASES = {'A': ('Perna', 'Meião', 'Chuteira', 'Cauda'), 'B': ('Braço',), 'C': ('Camisa • caixa torácica', 'Shorts • pelve e coxas')}
MERGED = {'Punho fechado D': 'Braço D', 'Punho fechado E': 'Braço E'}
OUT = safe_output(os.environ.get('V07_OUT'))
PHASE = os.environ.get('V07_PHASE', 'C')
SCALE = float(os.environ.get('V07_H', 1))
if Path(bpy.data.filepath).name != 'mascote_sculpt_v06.blend':
    raise SystemExit('Abra blender/blockout/mascote_sculpt_v06.blend antes de rodar.')
START = time.time()


def replace(name, verts, faces):
    """Troca a geometria de um objeto, mantendo nome, coleção e material."""
    obj = bpy.data.objects[name]
    if any(abs(obj.matrix_world[i][j]-(i == j)) > 1e-9 for i in range(4) for j in range(4)):
        obj.matrix_world = [[float(i == j) for j in range(4)] for i in range(4)]
    obj.modifiers.clear()                    # a subdivisão da V2 não vale para a malha densa
    old, label = obj.data, obj.data.name
    mesh = bpy.data.meshes.new(label+' novo')
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    if mesh.validate(verbose=True):
        raise SystemExit(f'{name}: malha precisou de correção')
    for m in old.materials:
        mesh.materials.append(m)
    mesh.polygons.foreach_set('use_smooth', [True]*len(mesh.polygons))
    obj.data = mesh
    if old.users == 0:
        bpy.data.meshes.remove(old)
    mesh.name = label
    print(f'{time.time()-START:5.1f} s  {name}: {len(mesh.vertices)} vértices')


for phase in 'ABC'[:'ABC'.index(PHASE)+1]:
    for piece in PHASES[phase]:
        for name, (verts, faces) in body.build(piece, SCALE).items():
            replace(name, verts, faces)
    if phase == 'B':
        for fist in MERGED:
            mesh = bpy.data.objects[fist].data
            bpy.data.objects.remove(bpy.data.objects[fist])
            if mesh.users == 0:
                bpy.data.meshes.remove(mesh)

OUT.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), copy=True, compress=True)
print(f'Gravado: {OUT}')
