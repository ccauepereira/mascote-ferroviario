"""Grava a V9 (bordas da roupa, assentos, cores e plaquinhas) a partir da V8 e do color_map.json.

V09_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v08.blend --python-exit-code 1 -P scripts/sculpt_v09/build.py

Só a camisa e o short mudam. As duas são independentes: V09_ONLY=camisa (ou short) V09_CACHE=<pasta> esculpe uma
e guarda; depois, V09_CACHE sozinho monta a V9 com as duas guardadas. Sem nada disso, faz tudo em sequência.
"""
import math
import os
import pickle
import subprocess
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v08'), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import cells  # noqa: E402
import edges  # noqa: E402
import emblems  # noqa: E402
import generator  # noqa: E402
import refine  # noqa: E402
from protected_blend import safe_output  # noqa: E402

START = time.time()
log = lambda *a: print(f'{time.time()-START:6.1f} s ', *a, flush=True)
SHIRT, SHORTS = 'Camisa • caixa torácica', 'Shorts • pelve e coxas'


def current(name):
    mesh = bpy.data.objects[name].data
    return [tuple(v.co) for v in mesh.vertices], [tuple(p.vertices) for p in mesh.polygons]


def garment(name, cmap, svg):
    """Bordas, assentos e rebaixos de uma peça: (vértices, triângulos, {plaquinha: {cor: malha}}, medidas)."""
    verts, faces = current(name)
    spec = cmap['garment_edges']
    own = [e for e in cmap['emblems'] if e['object_id'] == name]
    if name == SHIRT:
        sleeve = {s: cells.Surface(b['geometry']) for b in cmap['boundaries'] for s, t in ((1, 'D'), (-1, 'E')) if b['boundary_id'] == 'camisa.separador_manga_'+t}
        folds, surface = spec['dobras'], refine.Surface(verts, faces)
        strokes = []
        for key, f in folds['paths'].items():
            op = {'frame': f['frame'], 'path': f['path'], 'op': 'groove', 'depth': folds['depth_mm'], 'width': folds['width_mm'], 'fade': folds['fade_mm']}
            strokes.append(refine.stroke(surface, op, key, 1.0, None))
        strokes += [refine.mirrored(s) for s in strokes]
        verts, tris, top = edges.apply(verts, faces, edges.Shirt(spec, sleeve), strokes)
    else:
        t = emblems.tree(verts, faces)
        marks = [emblems.Emblem(e, t, svg) for e in own]

        def keep_out(p):
            if p[0] > 0 or p[1] < 0:
                return 1.0
            d = min(0.0 if m.inside(*m.local(p)[:2]) else emblems.distance(m.local(p)[:2], m.outer) for m in marks)
            return edges.smooth((d-.8)/.8)
        verts, tris, top = edges.apply(verts, faces, edges.Shorts(spec, keep_out))
    log(name, 'bordas:', len(verts), 'vértices, maior passo', round(top, 2))
    plaques, report = {}, {}
    for e in own:
        c, reach = Vector((e['front_xz_mm'][0], 0, e['front_xz_mm'][1])), 130*e['scale_mm_per_unit']+6
        if e['shape'] == 'estrela':
            reach = e['star_radius_units']*e['scale_mm_per_unit']+4
        part, own_tris, origin, rest = edges.local(verts, tris, lambda p: p[1] > 0 and math.hypot(p[0]-c.x, p[2]-c.z) < reach)
        mark = emblems.Emblem(e, emblems.tree(part, own_tris), svg)
        margin = e['blend_mm']

        def near(p, mark=mark, margin=margin):
            u, v, h = mark.local(p)
            if abs(u) > mark.size+3 or abs(v) > mark.size+3 or abs(h-mark.height(u, v)) > 4:
                return False
            return mark.inside(u, v) or emblems.distance((u, v), mark.outer) < margin+.2
        part, own_tris = refine.subdivide(part, own_tris, .3, near)
        moved = mark.blend(part, own_tris)
        part, own_tris = mark.recess([tuple(v) for v in part], own_tris)
        verts, tris = edges.merge(verts, rest, part, own_tris, origin)
        plaques[e['emblem_id']] = mark.plaque()
        mark.report['roupa_movida_ate_mm'] = round(moved, 2)
        report[e['emblem_id']] = mark.frame()
        log(e['emblem_id'], mark.report)
    return verts, tris, plaques, report


def clean(path):
    """Zera a cópia do caminho absoluto da biblioteca (o Blender a refaz ao abrir) e comprime: o arquivo é público."""
    data, here = path.read_bytes(), str(generator.ROOT).encode()
    at = data.find(here)
    while at >= 0:
        end = data.index(b'\0', at)
        data = data[:at]+bytes(end-at)+data[end:]
        at = data.find(here, end)
    path.write_bytes(subprocess.run(['zstd', '-q', '-c', '-10', '-T4'], input=data, stdout=subprocess.PIPE, check=True).stdout)


def main():
    if Path(bpy.data.filepath).name != 'mascote_sculpt_v08.blend':
        raise SystemExit('Abra blender/blockout/mascote_sculpt_v08.blend antes de rodar.')
    only, cache = os.environ.get('V09_ONLY'), os.environ.get('V09_CACHE')
    cmap, made = generator.load(), {}
    for name, short in ((SHIRT, 'camisa'), (SHORTS, 'short')):
        if only and only != short:
            continue
        file = Path(cache)/(short+'.pkl') if cache else None
        key = generator.fingerprint(name, cmap)
        if file and not only:
            saved = pickle.loads(file.read_bytes())
            if saved['key'] != key:
                raise SystemExit(f'{file.name} foi feito com outro color_map.json: rode de novo com V09_ONLY={short}')
            made[name] = saved['made']
        else:
            made[name] = garment(name, cmap, emblems.paths())
            if file:
                file.write_bytes(pickle.dumps({'key': key, 'made': made[name]}))
    if only and cache:
        return
    out = safe_output(os.environ.get('V09_OUT'))
    for name, (verts, tris, plaques, frames) in made.items():
        gap = cells.open_edges(tris)
        if gap:
            raise SystemExit(f'{name}: {gap} arestas abertas antes das cores')
        generator.paint_object(name, verts, tris, cmap)
        generator.add_plaques(plaques, cmap, frames)
        log(name, 'cores prontas')
    generator.finish(cmap)
    out.parent.mkdir(parents=True, exist_ok=True)
    for lib in bpy.data.libraries:                         # vínculo relativo à pasta canônica: vale em qualquer computador
        lib.filepath = '//'+os.path.relpath(bpy.path.abspath(lib.filepath), generator.ROOT/'blender/blockout')
    bpy.ops.wm.save_as_mainfile(filepath=str(out), copy=True, compress=False, relative_remap=False)
    clean(out)
    log('Gravado', out)


if __name__ == '__main__':
    main()
