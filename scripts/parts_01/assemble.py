"""Junta as peças com a V8 para inspeção (a V8 é só lida; nada do corpo é gravado no projeto).

blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/assemble.py -- <destino fora do git>.blend [--base arquivo.blend]

Os meiões, as chuteiras e a base da V8 dão lugar às peças novas. As cores do corpo são só de inspeção.
"""
import sys
from pathlib import Path

import bmesh
import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C

args = sys.argv[sys.argv.index('--')+1:]
out = Path(args[0]).resolve()
base = Path(args[args.index('--base')+1]).resolve() if '--base' in args else None
if out.is_relative_to(C.ROOT) and not out.is_relative_to(C.PRIVATE):
    raise SystemExit('A montagem não vai para o repositório.')
PAINT = {'Argila · pele': (.2, .21, .225, 1), 'Argila · barriga branca': (.62, .63, .64, 1), 'Argila · tecido': (.86, .86, .86, 1), 'Argila · olhos': (.9, .9, .9, 1)}
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
for path in (C.BODY, C.BLEND, base):
    if not path:
        continue
    with bpy.data.libraries.load(str(path), link=False) as (src, dst):
        dst.objects = [n for n in src.objects if not n.startswith(('Meião', 'Chuteira', 'Escudo'))]
    for o in dst.objects:
        if o.type == 'MESH':
            o.name = o.name.split('.')[0]
            if o.name.startswith('Perna'):   # a perna termina no topo do meião; o corpo original não muda
                item, bm = C.interfaces()[('right' if o.name.endswith('D') else 'left')+'_sock_top'], bmesh.new()
                bm.from_mesh(o.data)
                bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=item['position_mm'], plane_no=item['normal_vector'], clear_inner=True)
                bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1], sides=0)
                bm.to_mesh(o.data)
                bm.free()
            bpy.context.scene.collection.objects.link(o)
        else:
            bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if m.name in PAINT:
        m.diffuse_color = PAINT[m.name]
for o in bpy.data.objects:
    if o.name.startswith('Dentes'):
        o.data.materials.clear()
        o.data.materials.append(bpy.data.materials['Argila · olhos'])
unit = bpy.context.scene.unit_settings
unit.system, unit.scale_length, unit.length_unit = 'METRIC', .001, 'MILLIMETERS'
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
