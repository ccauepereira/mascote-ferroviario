"""Indicadores de custo da V9: volumes, massa teórica, camadas com mais de uma cor e trocas. Não é fatiamento.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v09/costs.py -- <saida.json>
Usa a V9 (V09_IN troca), a PARTS-01 e, se existir, a base privada. Nada é gravado no repositório.
"""
import json
import math
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import checks as C  # noqa: E402
from cells import shells, volume  # noqa: E402

PLA, LAYER = 1.24e-3, .2                                  # g/mm³ e mm
SKIN, FILL = 1.2, .15                                     # hipótese de fatiamento: parede de 1,2 mm e 15 % de miolo


def area(mesh):
    v = [Vector(p) for p in mesh[0]]
    return sum((v[f[1]]-v[f[0]]).cross(v[f[2]]-v[f[0]]).length/2+((v[f[2]]-v[f[0]]).cross(v[f[3]]-v[f[0]]).length/2 if len(f) == 4 else 0) for f in mesh[1])


def tri_volume(mesh):
    return volume(mesh[0], [t for f in mesh[1] for t in ([f] if len(f) == 3 else [(f[0], f[i], f[i+1]) for i in range(1, len(f)-1)])])


def spans(tree, origin, d):
    """Trechos dentro do sólido ao longo do raio."""
    out, start, at, base = [], None, Vector(origin), 0.0
    for _ in range(40):
        hit, n, _, dist = tree.ray_cast(at, d)
        if hit is None:
            break
        base += dist
        if n.dot(d) < 0:
            start = base if start is None else start
        elif start is not None:
            out.append((start, base))
            start = None
        at = hit+d*1e-3
        base += 1e-3
    return out


def frame(d):
    u = (Vector((1, 0, 0)) if abs(d.x) < .8 else Vector((0, 1, 0))).cross(d).normalized()
    return u, d.cross(u)


def layers(by_color, d, step=.8):
    """Camadas de 0,2 mm perpendiculares a `d`: quantas têm mais de uma cor e quantas trocas isso pede."""
    d = Vector(d).normalized()
    u, w = frame(d)
    pts = [Vector(p) for m in by_color.values() for p in m[0][::3]]
    lo = [min(p.dot(a) for p in pts) for a in (u, w, d)]
    hi = [max(p.dot(a) for p in pts) for a in (u, w, d)]
    count = math.ceil((hi[2]-lo[2])/LAYER)
    seen = [set() for _ in range(count+1)]
    for color, mesh in by_color.items():
        t = C.tree(mesh)
        for i in range(int((hi[0]-lo[0])/step)+1):
            for j in range(int((hi[1]-lo[1])/step)+1):
                o = u*(lo[0]+(i+.5)*step)+w*(lo[1]+(j+.5)*step)+d*(lo[2]-1)
                for a, b in spans(t, o, d):
                    for k in range(max(0, int((a-1)/LAYER+.5)), min(count, int((b-1)/LAYER+.5))):
                        seen[k].add(color)
    seen = [s for s in seen if s]
    mixed, changes, last = sum(len(s) > 1 for s in seen), 0, None
    for s in seen:
        changes += len(s)-1
        if last is not None and last not in s:
            changes += 1
        last = next(iter(s)) if len(s) == 1 else (last if last in s and len(s) == 1 else sorted(s, key=lambda c: c == last)[0])
    return {'camadas': len(seen), 'camadas_com_mais_de_uma_cor': mixed, 'trocas_estimadas': changes}


def owned(scene, order, step=.8):
    """Volume de cada objeto sem contar duas vezes o que se sobrepõe: ganha quem vem antes em `order`."""
    trees, out = {n: C.tree(scene[n]) for n in order}, dict.fromkeys(order, 0.0)
    box = {n: [f(v[k] for v in scene[n][0]) for f in (min, max) for k in range(2)] for n in order}
    d = Vector((0, 0, 1))
    for i in range(-80, 81):
        for j in range(-90, 100):
            x, y = (i+.5)*step, (j+.5)*step
            taken = []
            for n in order:
                b = box[n]
                if not (b[0] < x < b[2] and b[1] < y < b[3]):
                    continue
                for a, c in spans(trees[n], (x, y, -5), d):
                    free = [(a, c)]
                    for p, q in taken:
                        free = [s for lo, hi in free for s in ((lo, min(hi, p)), (max(lo, q), hi)) if s[1] > s[0]]
                    out[n] += sum(q-p for p, q in free)*step*step
                    taken += free
    return out


def main(out):
    cmap = C.generator.load()
    scene, paint, frames = C.load(Path(os.environ.get('V09_IN', C.CANON)))
    cx, region = C.generator.partition(C.SHIRT, *scene[C.SHIRT], cmap)
    shirt = C.generator.solids(cx, region)
    regions = {}
    for c, r in region.items():
        regions[r['region_id']] = regions.get(r['region_id'], 0)+volume(*cx.solid({c}))
    lines = C.borders(scene[C.SHIRT], paint[C.SHIRT])
    spread = {}
    for kind, p in lines:
        if abs(p[0]) < 28:
            spread.setdefault(kind, []).append(p[2])
    report = {'camisa_por_regiao_mm3': regions, 'altura_ocupada_pelas_divisas_do_tronco_mm': {k: [round(min(v), 2), round(max(v), 2)] for k, v in spread.items()}}
    pieces = {'camisa inteira': (shirt, {'em pé': (0, 0, 1), 'deitada de costas': (0, 1, 0), 'de lado': (1, 0, 0)})}
    for e in cmap['emblems']:
        if e['shape'] == 'escudo':
            own = {n.rsplit('_', 1)[1]: m for n, m in scene.items() if n.rsplit('_', 1)[0] == e['emblem_id']}
            f = frames[e['emblem_id']]
            pieces['plaquinha '+e['emblem_id']] = own, {'deitada, costas na mesa': f['n'], 'em pé': f['up']}
    parts = {}
    with bpy.data.libraries.load(str(C.generator.PARTS)) as (src, dst):
        dst.objects = list(src.objects)
    for o in dst.objects:
        parts[o.name] = [tuple(v.co) for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]
    sock = {n.rsplit('_', 1)[1]: m for n, m in parts.items() if n.startswith('meiao_D')}
    top = next(i for i in json.loads(C.CONTRACT.read_text())['interfaces'] if i['interface_id'] == 'right_sock_top')['normal_vector']
    pieces['meião (cada)'] = sock, {'listras paralelas à mesa': top, 'em pé': (0, 0, 1), 'deitado': (0, 1, 0)}
    # as mesmas peças separadas na borda da roupa
    sleeves = {}
    for t in 'DE':
        cuff = {}
        for c, r in region.items():
            if r['region_id'].startswith(f'camisa.punho_{t}'):
                cuff.setdefault(r['material_color'], set()).add(c)
        sleeves[t] = {k: cx.solid(v) for k, v in cuff.items()}
    normal = next(b for b in cmap['boundaries'] if b['boundary_id'] == 'punho_D.vermelha_topo')['geometry']['normal']
    pieces['punho separado (cada)'] = sleeves['D'], {'listras paralelas à mesa': normal, 'em pé': (0, 0, 1)}
    body = {}
    for c, r in region.items():
        if not r['region_id'].startswith('camisa.punho_'):
            body.setdefault(r['material_color'], set()).add(c)
    pieces['camisa sem os punhos'] = {k: cx.solid(v) for k, v in body.items()}, {'em pé': (0, 0, 1), 'deitada de costas': (0, 1, 0)}
    report['pecas'] = {n: {'volume_por_cor_mm3': {k: round(volume(*m)) for k, m in s.items()}, 'orientacoes': {o: layers(s, d) for o, d in ds.items()}} for n, (s, ds) in pieces.items()}
    # volumes sem contagem dupla
    solid = {**{n: m for n, m in scene.items() if not n.startswith(('Meião', 'Chuteira', 'Escudo'))}, **parts}
    order = [*parts, *[n for n in solid if n.startswith(('escudo_', 'estrela_'))], C.SHIRT, C.SHORTS, *C.HEAD[1:], C.HEAD[0], 'Mão D', 'Mão E', 'Braço D', 'Braço E', 'Perna D', 'Perna E', 'Cauda']
    order = [n for n in order if n in solid]               # a V9.1 não tem cauda (UD-034)
    unique = owned(solid, order)
    color = {}
    for r in cmap['regions']:
        if 'cells' not in r:
            color.setdefault(r['object_id'], r['material_color'])
    rows, totals = {}, {}
    for n in order:
        raw, own, a = tri_volume(solid[n]), unique[n], area(solid[n])
        light = min(own, a*SKIN*own/raw)
        rows[n] = {'cor': color.get(n, 'várias' if n == C.SHIRT else 'branco'), 'volume_modelado_mm3': round(raw), 'volume_sem_sobreposicao_mm3': round(own), 'area_mm2': round(a),
                   'massa_macica_g': round(own*PLA, 2), 'massa_com_miolo_g': round((light+FILL*(own-light))*PLA, 2), 'corpos': shells([f[:3] for f in solid[n][1]])}
    for n, row in rows.items():
        if n == C.SHIRT:
            whole = sum(volume(*m) for m in shirt.values())
            for k, m in shirt.items():
                share = volume(*m)/whole
                t = totals.setdefault(k, [0, 0, 0])
                for q, key_ in enumerate(('volume_sem_sobreposicao_mm3', 'massa_macica_g', 'massa_com_miolo_g')):
                    t[q] += row[key_]*share
        else:
            t = totals.setdefault(row['cor'], [0, 0, 0])
            for q, key_ in enumerate(('volume_sem_sobreposicao_mm3', 'massa_macica_g', 'massa_com_miolo_g')):
                t[q] += row[key_]
    report['objetos'], report['por_cor'] = rows, {k: [round(x, 1) for x in v] for k, v in totals.items()}
    report['mascote_sem_base'] = [round(sum(v[q] for v in totals.values()), 1) for q in range(3)]
    Path(out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'objetos'}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--')+1])
