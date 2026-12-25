"""Renders coloridos da V9, com as chuteiras, os meiões e a base da PARTS-01. O arquivo não é salvo.

blender -b <v9>.blend -P scripts/sculpt_v09/render.py -- <pasta> [códigos, ex.: 01,05,70] [largura]
A base sai do arquivo privado references/private/parts_01/base.blend (scripts/parts_01/base.py).
"""
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generator  # noqa: E402

args = sys.argv[sys.argv.index('--')+1:]
out = Path(args[0]).resolve()
only = args[1].split(',') if len(args) > 1 and args[1] else None
width = int(args[2]) if len(args) > 2 else 900
scene, cmap = bpy.context.scene, generator.load()
BASE = generator.ROOT/'references/private/parts_01/base.blend'
if BASE.is_file():
    with bpy.data.libraries.load(str(BASE), link=False) as (src, dst):
        dst.objects = list(src.objects)
    for o in dst.objects:
        scene.collection.objects.link(o)
        o.data.materials.clear()
        o.data.materials.append(generator.material(o.name.split('.')[0].split('_')[1], cmap))
for m in bpy.data.materials:                              # as peças vinculadas usam as mesmas cores
    if m.name.startswith('PLA ') and m.name[4:] in cmap['palette']:
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.library and m.name in [s.name for s in o.data.materials if s]:
                o = o.make_local() if hasattr(o, 'make_local') else o
                o.data = o.data.copy()
                o.data.materials.clear()
                o.data.materials.append(generator.material(m.name[4:], cmap))
iris = generator.material('preto', cmap)
for o in bpy.data.objects:                                # só na imagem: a pupila que o pincel vai pintar (UD-018)
    if o.type == 'MESH' and o.name.startswith('Olho'):
        o.data = o.data.copy()
        o.data.materials.clear()
        o.data.materials.append(generator.material('branco', cmap))
        o.material_slots[0].link = 'DATA'
        generator.iris(o, iris)
# código: posição da câmera, alvo, largura ortográfica em mm, proporção
VIEWS = {
    '01_frente': ((0, 420, 104), (0, 0, 100), 172, 1.2), '02_costas': ((0, -420, 104), (0, 0, 100), 172, 1.2),
    '03_perfil_esquerdo': ((-420, 0, 104), (0, 6, 100), 172, 1.2), '04_perfil_direito': ((420, 0, 104), (0, 6, 100), 172, 1.2),
    '05_tres_quartos': ((-250, 330, 190), (0, 4, 98), 190, 1.2), '06_tres_quartos_costas': ((250, -330, 190), (0, 0, 98), 190, 1.2),
    '70_escudo_do_peito': ((0, 300, 132), (0, 18, 126), 40, 1), '71_escudo_do_peito_de_lado': ((210, 220, 150), (0, 18, 126), 40, 1),
    '72_escudo_do_short': ((-150, 270, 88), (-24, 13, 77.5), 20, 1), '73_punho_direito': ((190, 230, 135), (38, -6, 131), 32, 1),
    '74_punho_esquerdo_costas': ((-170, -250, 140), (-37, -8, 130), 32, 1), '75_gola': ((60, 280, 215), (0, 2, 154), 52, 1),
    '76_gola_costas': ((-40, -280, 200), (0, -14, 158), 52, 1), '77_cos_e_barra_frente': ((50, 300, 118), (0, 0, 103), 58, 1),
    '78_cos_e_barra_costas': ((-60, -300, 125), (0, -6, 103), 58, 1), '79_short': ((-60, 300, 88), (0, 0, 82), 70, 1),
    '80_short_perfil': ((-300, 30, 86), (0, 0, 84), 60, 1), '81_faixas_perfil': ((-300, 60, 128), (0, 0, 122), 66, 1),
    '82_short_costas': ((-60, -300, 110), (0, -6, 86), 70, 1)}
out.mkdir(parents=True, exist_ok=True)
for o in list(scene.objects):
    if o.type == 'LIGHT':
        bpy.data.objects.remove(o)
for where, power, size in (((-190, 300, 330), 2.6, 160), ((280, 210, 210), 1.3, 200), ((120, -300, 300), 2.2, 160), ((-260, -160, 180), 1.0, 200)):
    lamp = bpy.data.lights.new('Luz', 'AREA')
    lamp.energy, lamp.size = power*4.2e5, size
    o = bpy.data.objects.new('Luz', lamp)
    scene.collection.objects.link(o)
    o.location = where
    o.rotation_euler = (Vector((0, 0, 100))-o.location).to_track_quat('-Z', 'Y').to_euler()
world = scene.world or bpy.data.worlds.new('Mundo')
scene.world, world.use_nodes = world, True
world.node_tree.nodes['Background'].inputs[0].default_value = (.36, .39, .44, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = .4
scene.render.engine = 'CYCLES'
oidn = getattr(bpy.app.build_options, 'openimagedenoise', False)
scene.cycles.samples, scene.cycles.use_denoising = int(os.environ.get('V09_SAMPLES', 20 if oidn else 48)), oidn
scene.cycles.max_bounces = 2
scene.view_settings.view_transform = 'Standard'
scene.render.resolution_percentage = 100
for name, (pos, target, span, ratio) in VIEWS.items():
    if only and name[:2] not in only:
        continue
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    scene.collection.objects.link(cam)
    data.type, data.clip_end = 'ORTHO', 2000
    scene.render.resolution_x, scene.render.resolution_y = width, int(width*ratio)
    data.ortho_scale = span*max(1, ratio)
    cam.location = pos
    cam.rotation_euler = (Vector(target)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam
    scene.render.filepath = str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
