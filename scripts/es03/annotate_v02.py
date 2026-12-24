"""Desenha os marcos 3D sobre os renders existentes da V2 (não salva o BLEND).

python3 scripts/es03/annotate_v02.py
"""
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BLEND = ROOT/'blender/blockout/mascote_blockout_v02.blend'
# vista: (render de origem, regiões anotadas; None = todas)
VIEWS = {
    '01_frontal': None,
    '03_lateral_esquerda': None,
    '06_cabeca_frontal': ('HEAD-FIN', 'HEAD-CRANIUM', 'HEAD-SNOUT', 'HEAD-JAW', 'HEAD-EYE', 'HEAD-BROW'),
    '07_cabeca_lateral': ('HEAD-FIN', 'HEAD-CRANIUM', 'HEAD-SNOUT', 'HEAD-JAW', 'HEAD-EYE', 'HEAD-BROW', 'NECK'),
}
CLOSES = {'06_cabeca_frontal': ((0, 300, 175), (0, 5, 174), 62),
          '07_cabeca_lateral': ((-300, 5, 173), (0, 5, 173), 74)}


def inside_blender(target):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    scene = bpy.context.scene
    with open(ROOT/'engineering/measurements/landmarks.csv', newline='', encoding='utf-8') as f:
        marks = list(csv.DictReader(f))
    result = {}
    for view in VIEWS:
        if view in CLOSES:
            pos, aim, width = CLOSES[view]
            data = bpy.data.cameras.new(view)
            cam = bpy.data.objects.new(view, data)
            scene.collection.objects.link(cam)
            data.type, data.ortho_scale = 'ORTHO', width
            cam.location = pos
            cam.rotation_euler = (Vector(aim)-cam.location).to_track_quat('-Z', 'Y').to_euler()
            size = (720, 720)
        else:
            cam, size = bpy.data.objects[view], (640, 720)
        scene.render.resolution_x, scene.render.resolution_y = size
        bpy.context.view_layer.update()
        frontal = view in ('01_frontal', '06_cabeca_frontal')
        points = []
        for m in marks:
            if not m['y'] and not frontal:   # Y indeterminado: só aparece de frente
                continue
            p = Vector((float(m['x']), float(m['y'] or 0), float(m['z'])))
            c = world_to_camera_view(scene, cam, p)
            points.append([m['landmark_id'], m['region_id'], m['source_type'], c.x*size[0], (1-c.y)*size[1]])
        result[view] = points
    Path(target).write_text(json.dumps(result))


def main():
    from PIL import Image, ImageDraw, ImageFont
    with tempfile.TemporaryDirectory() as tmp:
        data = Path(tmp)/'projecao.json'
        subprocess.run(['blender', '-b', str(BLEND), '--python-exit-code', '1', '-P', __file__, '--', str(data)],
                       check=True, capture_output=True)
        projected = json.loads(data.read_text())
    out = ROOT/'inspection/reverse_engineering/v02_analysis'
    out.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default(size=12)
    for view, regions in VIEWS.items():
        im = Image.open(ROOT/f'inspection/blockout_v02/{view}.png').convert('RGB')
        margin = 170
        canvas = Image.new('RGB', (im.width+2*margin, im.height), (245, 245, 245))
        canvas.paste(im, (margin, 0))
        d = ImageDraw.Draw(canvas)
        chosen = [p for p in projected[view] if regions is None or p[1] in regions]
        # rótulos em duas colunas laterais, ligados ao ponto
        left = sorted((p for p in chosen if p[3] < im.width/2), key=lambda p: p[4])
        right = sorted((p for p in chosen if p[3] >= im.width/2), key=lambda p: p[4])
        for column, side in ((left, 0), (right, 1)):
            last = -14
            ys = []
            for p in column:
                last = max(p[4]-7, last+14)
                ys.append(last)
            over = max(0, (ys[-1]+14)-im.height) if ys else 0
            for i in range(len(ys)-1, -1, -1):
                limit = im.height-14 if i == len(ys)-1 else ys[i+1]-14
                ys[i] = min(ys[i]-over, limit) if over else ys[i]
            for (ident, _, source, x, y), ly in zip(column, ys):
                color = (0, 100, 190) if source == 'blender_measurement' else (190, 90, 0)
                lx = 4 if side == 0 else im.width+margin+6
                anchor = lx+d.textlength(ident, font=font)+2 if side == 0 else lx-2
                d.line([(anchor, ly+7), (margin+x, y)], fill=color, width=1)
                d.ellipse([margin+x-3, y-3, margin+x+3, y+3], outline=color, width=2)
                d.text((lx, ly), ident, font=font, fill=color)
        d.text((margin+4, 4), f'V2 · {view} · azul: medido · laranja: alvo de projeto', font=font, fill=(40, 40, 40))
        canvas.save(out/f'{view}_marcos.png', optimize=True)
        print('anotado', view, len(chosen))


if __name__ == '__main__':
    if 'bpy' in sys.modules:
        inside_blender(sys.argv[sys.argv.index('--')+1])
    else:
        main()
