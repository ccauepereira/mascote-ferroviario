"""Renders do corpo com argila única, na mesma luz e nas mesmas câmeras para V6 e V7.

blender -b <arquivo>.blend -P scripts/sculpt_v07/render.py -- <pasta> [vistas]
As cinco vistas gerais usam as câmeras salvas no BLEND; as demais são definidas aqui. O arquivo não é salvo.
"""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index('--')+1:]
out = Path(args[0]).resolve()
only = args[1].split(',') if len(args) > 1 else None
scene = bpy.context.scene
clay = bpy.data.materials.new('Argila única de inspeção')
clay.use_nodes = True
shader = clay.node_tree.nodes['Principled BSDF']
shader.inputs['Base Color'].default_value = (.27, .27, .27, 1)
shader.inputs['Roughness'].default_value = .7
bpy.context.view_layer.material_override = clay
# nome: posição da câmera, alvo, largura ortográfica em mm
CLOSES = {
    '30_tres_quartos_costas': ((-190, -230, 150), (0, -8, 100), 214),
    '31_ombros_e_bracos': ((120, 280, 150), (27, 0, 125), 78),
    '32_bracos_costas': ((150, -260, 140), (30, -6, 122), 78),
    '33_mao_frente': ((90, 280, 100), (43, 4, 91), 40),
    '34_mao_dentro': ((-160, 200, 95), (42, 4, 90), 40),
    '35_quadriceps_e_joelhos': ((60, 290, 85), (0, 0, 66), 74),
    '36_panturrilhas_e_meioes': ((130, -260, 70), (0, -4, 46), 80),
    '37_chuteiras': ((140, 250, 90), (0, 3, 24), 96),
    '38_insercao_da_cauda': ((-120, -260, 150), (0, -20, 88), 70),
    '39_cauda_perfil': ((-300, -28, 78), (0, -28, 78), 76),
    '40_tronco_e_cintura': ((110, 280, 130), (0, 0, 118), 100),
    '41_cintura_costas': ((-90, -280, 140), (0, -8, 112), 100),
    '42_cauda_tres_quartos': ((-230, -250, 120), (-22, -28, 68), 98),
    '43_cauda_perfil_inteira': ((-300, -30, 70), (0, -30, 70), 96),
    '44_raiz_perfil': ((-300, -30, 84), (0, -30, 84), 56),
    '45_raiz_costas': ((-6, -330, 90), (-6, -30, 84), 56),
}
views = [(o.name, o, (640, 720)) for o in sorted(scene.objects, key=lambda o: o.name) if o.type == 'CAMERA']
for name, (pos, target, width) in CLOSES.items():
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    scene.collection.objects.link(cam)
    data.type, data.ortho_scale, data.clip_end = 'ORTHO', width, 2000
    cam.location = pos
    cam.rotation_euler = (Vector(target)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    views.append((name, cam, (640, 720) if name.startswith('30') else (720, 720)))
out.mkdir(parents=True, exist_ok=True)
oidn = getattr(bpy.app.build_options, 'openimagedenoise', False)
scene.cycles.samples = 32 if oidn else 64
scene.cycles.use_denoising = oidn
for name, cam, (w, h) in views:
    if only and name[:2] not in only:
        continue
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = w, h
    scene.render.filepath = str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
