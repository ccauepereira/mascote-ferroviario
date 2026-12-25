"""Renders de inspeção (Workbench) do .blend aberto. O arquivo não é salvo.

blender -b <arquivo>.blend -P scripts/parts_01/render.py -- <pasta> <vistas separadas por vírgula>
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index('--')+1:]
out, only = Path(args[0]).resolve(), args[1].split(',')
VIEWS = {  # posição, alvo, largura em mm, (largura, altura) em px
    'frente': ((0, 480, 99), (0, 0, 99), 214, (760, 1000)), 'costas': ((0, -480, 99), (0, 0, 99), 214, (760, 1000)),
    'perfil_esquerdo': ((-480, 0, 99), (0, 0, 99), 214, (760, 1000)), 'perfil_direito': ((480, 0, 99), (0, 0, 99), 214, (760, 1000)),
    'tres_quartos': ((-278, 405, 209), (0, 0, 94), 226, (800, 1000)),
    'alto': ((0, 330, 330), (0, 0, 76), 236, (800, 1000)),
    'chuteira_tres_quartos': ((170, 260, 130), (29, 4, 21), 54, (900, 720)), 'chuteira_dentro': ((-170, 230, 120), (29, 4, 21), 54, (900, 720)),
    'chuteira_perfil': ((300, -20, 24), (29, 4, 22), 52, (900, 560)), 'chuteira_cima': ((29.6, 4, 300), (29.6, 3.6, 20), 50, (760, 900)),
    'chuteira_frente': ((60, 300, 60), (29, 4, 21), 44, (760, 640)), 'chuteira_costas': ((60, -300, 60), (29, 0, 21), 44, (760, 640)),
    'pes_frente': ((0, 300, 60), (0, 0, 34), 104, (1100, 660)),
    'meiao_frente': ((60, 300, 60), (22, -5, 41), 38, (760, 760)), 'meiao_perfil': ((300, 0, 50), (22, -5, 41), 38, (760, 760)),
    'meiao_costas': ((0, -300, 60), (22, -5, 41), 38, (760, 760)),
    'base_cima': ((0, 14, 400), (0, 12, 6), 172, (1000, 940)), 'base_frente': ((0, 300, 230), (0, 6, 6), 172, (1100, 760)),
    'base_tres_quartos': ((-190, 260, 170), (0, -2, 6), 160, (1100, 760)),
}
scene = bpy.context.scene
scene.render.engine = 'BLENDER_WORKBENCH'
scene.view_settings.view_transform, scene.view_settings.exposure = 'Standard', .75
look = scene.display.shading
look.light, look.studio_light, look.color_type = 'STUDIO', 'Default', 'MATERIAL'
look.show_cavity, look.cavity_type, look.cavity_ridge_factor, look.cavity_valley_factor = True, 'BOTH', 1.2, 1.4
look.show_shadows, look.shadow_intensity, look.show_specular_highlight = True, .25, True
scene.display.render_aa = '16'
scene.render.film_transparent = False
scene.world = scene.world or bpy.data.worlds.new('mundo')
scene.world.color = (.45, .47, .5)
VIEW_COLORS = {'PLA preto': (.03, .03, .033, 1), 'PLA branco': (1, 1, 1, 1), 'PLA vermelho': (.5, .006, .012, 1)}
for m in bpy.data.materials:                  # preto clareado só para o relevo aparecer
    if m.name in VIEW_COLORS:
        m.diffuse_color = VIEW_COLORS[m.name]
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.startswith(('chuteira', 'meiao')):
        o.data.use_auto_smooth, o.data.auto_smooth_angle = True, math.radians(38)
        o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
out.mkdir(parents=True, exist_ok=True)
for name in only:
    pos, target, width, (w, h) = VIEWS[name]
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    scene.collection.objects.link(cam)
    data.type, data.ortho_scale, data.clip_end = 'ORTHO', width, 3000     # largura no maior lado da imagem
    cam.location = pos
    cam.rotation_euler = (Vector(target)-cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = w, h, 100
    scene.render.filepath = str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
