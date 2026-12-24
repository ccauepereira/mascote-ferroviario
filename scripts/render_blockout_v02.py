"""Renders de inspeção com argila única e luz da V1, para qualquer das versões.

blender -b <arquivo.blend> -P scripts/render_blockout_v02.py -- <pasta> [vistas]
As cinco vistas gerais usam as câmeras salvas no BLEND. Os closes são definidos
aqui, iguais para V1 e V2. O arquivo aberto não é salvo.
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
    '06_cabeca_frontal': ((0, 300, 175), (0, 5, 174), 62),
    '07_cabeca_lateral': ((-300, 5, 173), (0, 5, 173), 74),
    '08_cabeca_tres_quartos': ((-190, 230, 205), (0, 6, 172), 66),
    '09_ombro_biceps': ((190, 240, 150), (34, 0, 133), 58),
    '10_antebraco_punho': ((210, 210, 105), (43, 3, 95), 52),
    '11_raiz_cauda': ((-170, -240, 140), (-6, -20, 78), 84),
    '12_boca_frontal': ((0, 300, 163), (0, 10, 163), 40),
    '13_boca_perfil': ((-300, 12, 163), (0, 12, 163), 40),
    '14_boca_tres_quartos': ((-190, 230, 192), (-2, 14, 162), 40),
    '15_cabeca_costas': ((0, -300, 180), (0, -5, 173), 62),
    '16_cabeca_lateral_direita': ((300, 5, 173), (0, 5, 173), 74),
    '17_olhos': ((0, 300, 190), (0, 15, 179), 34),
    '18_olho_tres_quartos': ((-210, 215, 195), (-9, 14, 178), 27),
    '19_focinho': ((-150, 250, 125), (0, 25, 170), 34),
    '20_pescoco_perfil': ((-300, 30, 160), (0, 0, 160), 46),
    '21_pescoco_tres_quartos': ((-230, 190, 150), (-4, 4, 158), 48),
    '22_nadadeira': ((-300, 0, 215), (0, -12, 188), 40),
    '23_cabeca_tres_quartos_direita': ((190, 230, 205), (0, 6, 172), 66),
}
views = [(o.name, o, (640, 720)) for o in sorted(scene.objects, key=lambda o: o.name)
         if o.type == 'CAMERA']
for name, (pos, target, width) in CLOSES.items():
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    scene.collection.objects.link(cam)
    data.type, data.ortho_scale, data.clip_end = 'ORTHO', width, 2000
    cam.location = pos
    cam.rotation_euler = (Vector(target)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    views.append((name, cam, (720, 720)))
out.mkdir(parents=True, exist_ok=True)
oidn = getattr(bpy.app.build_options, 'openimagedenoise', False)
scene.cycles.samples = 32 if oidn else 64
scene.cycles.use_denoising = oidn
print('Denoise OIDN:', oidn)
for name, cam, (w, h) in views:
    if only and name[:2] not in only:
        continue
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = w, h
    scene.render.filepath = str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
