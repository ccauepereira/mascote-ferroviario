"""Renders do G3 com as câmeras e luzes da V9. Nada é salvo no BLEND.

blender -b blender/production/g3_v02.blend -P scripts/g3/render.py -- <pasta> <códigos> [largura]
Código 90: vista explodida. A base vem de references/private/g3/base.blend, se existir.
"""
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT/'scripts/sculpt_v09/render.py'
sys.path[:0] = [str(SOURCE.parent)]
# recuo de cada peça na explodida, em mm; a primeira chave que casa com o nome vale
APART = [('base_corpo', (0, 0, -62)), ('base_topo', (0, 0, -44)), ('pino_base', (0, 0, -34)), ('chuteira', (0, 0, -24)), ('pino_tornozelo', (0, 0, -15)),
         ('meiao', (0, 0, -4)), ('pino_perna', (0, 0, 13)), ('perna', (0, 0, 12)), ('short', (0, 0, 30)), ('plaquinha_short', (0, 34, 30)),
         ('pino_central', (66, 40, -22)), ('tronco_1', (0, 0, 46)), ('tronco_2', (0, 0, 60)), ('tronco_3', (0, 0, 74)), ('tronco_4', (0, 0, 88)),
         ('tronco_5', (0, 0, 106)), ('plaquinha_peito', (0, 40, 96)), ('pino_pescoco', (-58, 0, 128)), ('cabeca', (0, 0, 142)), ('garganta', (0, 0, 118)),
         ('arcada_superior', (0, 42, 142)), ('arcada_inferior', (0, 46, 130)), ('lingua', (0, 70, 122)), ('olho', (0, 48, 150))]


def move(part):
    side = 1 if part.endswith('_D') or '_D_' in part else -1
    for key, d in (('punho', (14, 0, 92)), ('pino_ombro', (30, 0, 70)), ('braco', (42, 0, 62))):
        if part.startswith(key):
            return side*d[0], d[1], d[2]
    return next((d for k, d in APART if part.startswith(k)), (0, 0, 0))


def hook(views):
    for o in bpy.data.objects:
        if 'iris' in o:                                    # só na imagem: a pupila que o pincel vai pintar
            generator.iris(o, generator.material('preto', generator.load()))
        if o.type == 'MESH' and (o.name.startswith('cupom') or o.name.startswith('pino') and only != ['90']):
            o.hide_render = True
    views['90_explodida'] = (-330, 420, 250), (0, 4, 137), 372, 1.25
    if only == ['90']:
        for o in bpy.data.objects:
            if 'peca' in o:
                o.location += Vector(move(o['peca']))
        centers = {}                                       # para as etiquetas do manual (manual.py)
        for o in bpy.data.objects:
            if 'peca' in o and not o.hide_render:
                v = [o.location+Vector(c) for c in o.bound_box]
                centers.setdefault(o['peca'], []).append([sum(p[k] for p in v)/8 for k in range(3)])
        Path(_args[0]).mkdir(parents=True, exist_ok=True)
        (Path(_args[0])/'centros.json').write_text(json.dumps({n: c[0] for n, c in centers.items()}))


import generator  # noqa: E402
text = SOURCE.read_text(encoding='utf-8')
text = text.replace("generator.ROOT/'references/private/parts_01/base.blend'", "generator.ROOT/'references/private/g3/base.blend'")
text = text.replace('out.mkdir(parents=True, exist_ok=True)', 'hook(VIEWS)\nout.mkdir(parents=True, exist_ok=True)', 1)
_args = sys.argv[sys.argv.index('--')+1:]
only = _args[1].split(',')
exec(compile(text, str(SOURCE), 'exec'), {'__name__': '__main__', '__file__': str(SOURCE), 'hook': hook})
