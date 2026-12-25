"""Conferências da V9 (rodam dentro do Blender); o validador e as sabotagens usam as mesmas.

A cena é {objeto: (vértices, faces)}; `paint` é {peça: [cor de cada face, ou None]}. Cada conferência devolve
um Result com linhas (…, situação) e as pendências. Situação: 'ok', 'marcado' (o usuário decide) ou 'falha'.
"""
import csv
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v08'), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import cells  # noqa: E402
import edges  # noqa: E402
import emblems  # noqa: E402
import generator  # noqa: E402
import interfaces  # noqa: E402
import project as P  # noqa: E402
from protected_blend import git_blob  # noqa: E402

V8 = ROOT/'blender/blockout/mascote_sculpt_v08.blend'
CANON = ROOT/'blender/blockout/mascote_sculpt_v09.blend'
CONTRACT = ROOT/'engineering/interfaces/body_interfaces.json'
CONTRACT_BLOB = '79e3cea47a48c02cb2b8993e627eb24e4a0f3c65'     # versão 2.0.0, sem as interfaces da cauda (PC-004)
PARTS_BLOB = 'a8dbc28d94b67c9a3ebeef932184096778636d26'
CSV, MARKS = ROOT/'engineering/measurements/color_boundaries_2d.csv', ROOT/'engineering/measurements/color_emblems_2d.csv'
SHIRT, SHORTS = 'Camisa • caixa torácica', 'Shorts • pelve e coxas'
HEAD = ['Cabeça • focinho e mandíbula', 'Dentes inferiores', 'Dentes superiores', 'Gengiva inferior', 'Gengiva superior', 'Língua', 'Olho D', 'Olho E']


class Result:
    def __init__(self):
        self.rows, self.bad, self.marked = [], [], []

    def check(self, ok, row, message, mark=False):
        self.rows.append([*map(str, row), 'ok' if ok else 'marcado' if mark else 'falha'])
        if not ok:
            (self.marked if mark else self.bad).append(message)


def load(path, wanted=None):
    """Malhas do próprio arquivo (os vínculos da PARTS-01 ficam de fora) e a cor de cada face da roupa."""
    bpy.ops.wm.open_mainfile(filepath=str(path))
    scene, paint, frames = {}, {}, {}
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.library is None and (wanted is None or wanted(o.name)):
            m = o.matrix_world
            still = m.is_identity
            scene[o.name] = [tuple(v.co) if still else tuple(m @ v.co) for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]
            names = [s.name[6:] if s and s.name.startswith('Cor · ') else None for s in o.data.materials]
            if o.name in (SHIRT, SHORTS):
                paint[o.name] = [names[p.material_index] if p.material_index < len(names) else None for p in o.data.polygons]
            if 'assento' in o:
                frames[o.name.rsplit('_', 1)[0]] = json.loads(o['assento'])
    return scene, paint, frames


def tree(mesh):
    return BVHTree.FromPolygons([Vector(v) for v in mesh[0]], mesh[1])


# ------------------------------------------------------------------ geometria protegida
def protected(before, after, new_objects, contract=CONTRACT, changed=()):
    """`changed`: objetos que uma decisão do usuário mandou trocar depois da V9 (geometry_changes no color_map)."""
    r = Result()
    head = [n for n in HEAD if before.get(n) != after.get(n)]
    r.check(not head, ('Cabeça V6 (8 objetos)', '0,000 mm: malhas idênticas, vértice a vértice' if not head else 'mudou: '+', '.join(head)), f'cabeça mudou: {head}')
    body = [n for n in before if n not in HEAD and n not in (SHIRT, SHORTS) and n not in changed]
    moved = [n for n in body if before[n] != after.get(n)]
    r.check(not moved, (f'Demais objetos da V8 ({len(body)}): braços, mãos, pernas, peças simples'+('' if 'Cauda' in changed else ' e cauda'), '0,000 mm: malhas idênticas' if not moved else 'mudou: '+', '.join(moved)),
            f'corpo mudou: {moved}')
    extra = sorted(set(after)-set(before)-new_objects)
    r.check(not extra, ('Objetos novos', ', '.join(sorted(new_objects))), f'objetos inesperados: {extra}')
    limits = json.loads((ROOT/'engineering/specifications/modeling_constraints.json').read_text(encoding='utf-8'))
    wrong = [i['path'] for i in limits['protected_files'] if git_blob(ROOT/i['path']) != i['git_blob'] and 'v09' not in i['path']]
    r.check(not wrong, ('Arquivos V1 a V8', 'mesmo hash do git'), f'arquivo protegido mudou: {wrong}')
    ok = git_blob(contract) == CONTRACT_BLOB
    r.check(ok, ('body_interfaces.json', 'congelado, mesmo hash'), 'contrato de interfaces mudou')
    r.check(git_blob(generator.PARTS) == PARTS_BLOB, ('parts_01.blend', '0,000 mm: arquivo idêntico, usado por vínculo'), 'PARTS-01 mudou')
    return r


def resampled(old, new):
    """A malha da V8 com cada vértice levado à superfície da V9: mesma forma da V9, mesmos pontos de medida da V8."""
    t = tree(new)
    return [tuple(t.find_nearest(Vector(v))[0]) for v in old[0]], old[1]


def contract(scene, old, path=CONTRACT):
    """As interfaces medidas de novo na V9 contra o contrato congelado.

    O plano dos braços é um ajuste por vértices da barra da manga, e o corte de cor acrescenta vértices sem mover
    a superfície. Por isso ele é medido nos pontos da V8 levados à superfície da V9; o resto, direto na malha.
    """
    r = Result()
    pure = {n: m for n, m in scene.items() if not n.startswith(('Escudo', 'escudo', 'estrela'))}
    if 'Cauda' not in pure:                               # retirada (UD-034): a medição só precisa dela para as interfaces dela
        pure['Cauda'] = old['Cauda']
    even, body = {**pure, SHIRT: resampled(old[SHIRT], scene[SHIRT])}, interfaces.body
    same = {f'{side}_arm': interfaces.on_rim(even, (f'{side}_arm', 'ARM-UPPER', ['CLOTH-SHIRT'], 'plano da barra da manga'), SHIRT, (s*.37, 0, -.93),
                                             lambda x, y, z, s=s: s*x > 30 and z < 136, f'Braço {tag}', True) for side, (tag, s) in interfaces.SIDES.items()}
    doc = json.loads(Path(path).read_text(encoding='utf-8'))
    now = {i['interface_id']: i for i in interfaces.measure(pure)}
    now.update(same)
    for item in doc['interfaces']:
        got = now.get(item['interface_id'])
        if 'source_geometry_file' in item or got is None:
            continue
        if item['source_object'] not in scene:
            r.rows.append([item['interface_id'], '—', '—', f'sem uso: {item["source_object"]} foi retirada', 'ok'])
            continue
        move = math.dist(item['position_mm'], got['position_mm'])
        turn = math.degrees(math.acos(max(-1, min(1, sum(a*b for a, b in zip(item['normal_vector'], got['normal_vector']))))))
        size = max(abs(item['nominal_dimensions_mm'][k]-got['nominal_dimensions_mm'][k]) for k in ('width_u', 'width_v'))
        r.check(move <= .1 and turn <= .5 and size <= .1, (item['interface_id'], f'{move:.3f}', f'{turn:.2f}', f'{size:.3f}'),
                f'interface {item["interface_id"]}: posição {move:.2f} mm, normal {turn:.1f}°, seção {size:.2f} mm')
    return r


def zones(name, cmap, old, frames):
    """Onde a tarefa podia mexer nesta peça: função ponto → nome da zona ou None."""
    spec, own = cmap['garment_edges'], [e for e in cmap['emblems'] if e['object_id'] == name]
    import refine
    field = None
    if name == SHIRT:
        sleeve = {s: cells.Surface(b['geometry']) for b in cmap['boundaries'] for s, t in ((1, 'D'), (-1, 'E')) if b['boundary_id'] == 'camisa.separador_manga_'+t}
        step, f = edges.Shirt(spec, sleeve), spec['dobras']
        surface = refine.Surface(*old)
        strokes = [refine.stroke(surface, {'frame': p['frame'], 'path': p['path'], 'op': 'groove', 'depth': f['depth_mm'], 'width': f['width_mm'], 'fade': f['fade_mm']}, k, 1, None)
                   for k, p in f['paths'].items()]
        field = refine.Field(strokes+[refine.mirrored(s) for s in strokes])
    else:
        step = edges.Shorts(spec, lambda p: 1.0)
    marks = [emblems.Emblem(e, frames[e['emblem_id']], emblems.paths()) for e in own]
    near = [(m, m.spec['blend_mm']+.6, m.size*1.5+3) for m in marks]
    around = [(0, 0, 0)]+[(a*.5, b*.5, c*.5) for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]

    def label(p):
        for m, reach, far in near:
            if abs(p[0]-m.o.x) < far and abs(p[2]-m.o.z) < far and p[1] > 0:
                u, v, _ = m.local(p)
                if m.inside(u, v) or emblems.distance((u, v), m.outer) < reach:
                    return 'assento '+m.id
        if not step.zone(p) and not step.zone((p[0], p[1], p[2]+.6)) and not step.zone((p[0], p[1], p[2]-.6)):
            return None
        if any(step((p[0]+a, p[1]+b, p[2]+c)) for a, b, c in around) or field and field.at(p):
            if name == SHIRT:
                return 'gola' if p[2] > 143 else 'punhos' if step.sleeve[1 if p[0] > 0 else -1](p) > -.6 and p[2] < 140 else 'barra e dobras'
            return 'cós' if p[2] > 90 else 'bainhas'
        return None
    return label


def drift(name, cmap, old, new, frames):
    """V8 × V9 nos dois sentidos: fora das zonas tem de ser 0,000; dentro, o máximo de cada zona."""
    import refine
    old = old[0], refine.triangles(*old)                 # mesma diagonal dos quadriláteros que a construção usa
    r, label, worst, out = Result(), zones(name, cmap, old, frames), {}, 0.0
    for a, b in ((old, new), (new, old)):
        t = tree(b)
        for v in a[0]:
            d = t.find_nearest(Vector(v))[3]
            if d > 2e-5:
                z = label(v)
                if z is None:
                    out = max(out, d)
                else:
                    worst[z] = max(worst.get(z, 0), d)
    r.check(out < 5e-4, (name, 'fora das zonas editadas', f'{out:.3f}'), f'{name}: {out:.3f} mm fora das zonas editadas')
    for z, d in sorted(worst.items()):
        r.check(d < 1.3, (name, z, f'{d:.2f}'), f'{name}: {d:.2f} mm em {z}')
    return r


# ------------------------------------------------------------------ cores
def painted(scene, paint, cmap):
    """Toda face da roupa tem uma cor da paleta, e é a cor que o color_map manda ali."""
    r = Result()
    for name in (SHIRT, SHORTS):
        verts, faces = scene[name]
        blank = sum(c not in cmap['palette'] for c in paint[name])
        r.check(blank == 0, (name, f'{len(faces)} faces, {blank} sem cor'), f'{name}: {blank} face(s) sem cor')
        cuts = {b['boundary_id']: cells.Surface(b['geometry']) for b in cmap['boundaries'] if b['object_id'] == name}
        rules = [(r_['cells'], r_['material_color']) for r_ in cmap['regions'] if r_['object_id'] == name and 'cells' in r_]
        wrong = 0
        for f, color in zip(faces, paint[name]):
            p = [sum(verts[i][k] for i in f)/len(f) for k in range(3)]
            value = {}

            def sign(k):
                if k not in value:
                    value[k] = cuts[k](p)
                return value[k]
            if not any(c == color and all(sign(k)*s > -.006 for k, s in need.items()) for need, c in rules):
                wrong += 1
        r.check(wrong == 0, (name, f'{wrong} faces com cor diferente da do color_map'), f'{name}: {wrong} faces com a cor errada')
    whole = {x['object_id'] for x in cmap['regions'] if 'cells' not in x}
    names = [o.name for o in bpy.data.objects if o.type == 'MESH']
    lost = [n for n in names if n not in (SHIRT, SHORTS) and n not in whole and not n.startswith(('Meião', 'Chuteira', 'Escudo'))]
    r.check(not lost, ('Demais objetos', f'{len(whole)} objetos com região no color_map'), f'objeto sem região de cor: {lost}')
    return r


def key(verts, f):
    p = [tuple(round(c, 4) for c in verts[i]) for i in f]
    k = p.index(min(p))
    return tuple(p[k:]+p[:k])


def solids(label, by_color, skin=None):
    """Sólidos fechados e complementares: cada face é da pele (de um só) ou divisa (de dois, em sentidos opostos)."""
    r, count, total = Result(), {}, 0.0
    for color, (v, f) in by_color.items():
        gap, vol = cells.open_edges(f), cells.volume(v, f)
        total += vol
        r.check(gap == 0 and vol > 0, (label, color, len(v), cells.shells(f), gap, f'{vol:.1f}'), f'{label} {color}: {gap} arestas abertas, volume {vol:.1f}')
        for t in f:
            k = key(v, t)
            count[k] = count.get(k, 0)+1
    turned = lambda k: (k[0], *k[:0:-1])
    single = {k for k in count if turned(k) not in count}
    twice = sum(n > 1 for n in count.values())
    if skin is None:
        gap = cells.open_edges(weld_faces(single))
        r.check(twice == 0 and gap == 0, (label, 'todas', '—', '—', gap, f'{total:.1f}'), f'{label}: cores com lacuna ou sobreposição ({gap} arestas, {twice} faces repetidas)')
        return r, total
    outer = {key(skin[0], t) for t in skin[1]}
    lost, loose = len(outer-single), len(single-outer)
    vol = cells.volume(*skin)
    r.check(twice == 0 and lost == 0 and loose == 0 and abs(total-vol) < .5,
            (label, 'todas', '—', '—', f'{lost} faces da pele sem dono, {loose} faces de divisa sem par', f'{total:.1f} = peça {vol:.1f}'),
            f'{label}: lacuna ou sobreposição entre cores ({lost} faces da pele sem dono, {loose} divisas sem par, {total-vol:.1f} mm³)')
    return r, total


def weld_faces(keys):
    index = {}
    return [tuple(index.setdefault(p, len(index)) for p in k) for k in keys]


def recolor(scene, cmap, name=SHIRT):
    """Sólidos e pele da peça como o gerador os faz a partir da malha salva."""
    cx, region = generator.partition(name, *scene[name], cmap)
    v, f, owner = cx.skin()
    return generator.solids(cx, region), (v, f), [region[c]['material_color'] for c in owner]


# ------------------------------------------------------------------ contra a referência
KINDS = {('branco', 'vermelho'): 'vermelha_topo', ('vermelho', 'branco'): 'vermelha_base', ('branco', 'preto'): 'preta_topo', ('preto', 'branco'): 'preta_base'}


def rises(verts, faces, m, n, a, b):
    """A face `m` fica acima da aresta a–b? Decide pela face que mais se afasta dela: numa lasca o centro engana."""
    a, b = Vector(a), Vector(b)
    along, best = (b-a).normalized(), (0.0, 0.0, 1)
    for q, sign in ((m, 1), (n, -1)):
        for i in faces[q]:
            d = Vector(verts[i])-a
            d -= along*d.dot(along)
            best = max(best, (d.length, d.z, sign))
    return best[1]*best[2] > 0


def borders(mesh, colors):
    """Arestas onde a cor da pele muda: [(tipo, ponto médio)]."""
    verts, faces = mesh
    owner, out = {}, []
    for n, f in enumerate(faces):
        for a, b in zip(f, (*f[1:], f[0])):
            m = owner.pop((b, a), None)
            if m is None:
                owner[a, b] = n
            elif colors[m] != colors[n]:
                top, low = (m, n) if rises(verts, faces, m, n, verts[a], verts[b]) else (n, m)
                p = tuple((verts[a][k]+verts[b][k])/2 for k in range(3))
                out.append((KINDS.get((colors[top], colors[low])), p))
    return out


def against_reference(mesh, colors, cmap, tolerance=1.5):
    """Cada divisa lida na REF-002/003 contra a mesma divisa vista na malha, na mesma coluna da imagem."""
    r, found = Result(), {}
    sleeve = {s: cells.Surface(b['geometry']) for b in cmap['boundaries'] for s, t in ((1, 'D'), (-1, 'E')) if b['boundary_id'] == 'camisa.separador_manga_'+t}
    for kind, p in borders(mesh, colors):
        s = 1 if p[0] > 0 else -1
        if abs(sleeve[s](p)) < .02:                       # dobra da axila: encontro manga–tronco, não é divisa de faixa
            continue
        part = 'camisa' if sleeve[s](p) < 0 else 'punho_'+('D' if s > 0 else 'E')
        for view, axis, near in (('front', 0, p[1]), ('back', 0, -p[1]), ('side_left', 1, -p[0]), ('side_right', 1, p[0])):
            found.setdefault((part, kind, view, round(p[axis]/.4)), []).append((near, p[2], p[axis]))
    arm = {1: edges.plane('right_arm'), -1: edges.plane('left_arm')}
    body, look = tree(mesh), {'front': (0, 1, 0), 'back': (0, -1, 0), 'side_left': (-1, 0, 0), 'side_right': (1, 0, 0)}

    def hem(view, u, z):
        """Altura em que a barra da manga acaba nesta coluna, descendo da listra."""
        d, last = Vector(look[view]), None
        while z > 118:
            at, n = body.ray_cast((Vector((u, 0, z)) if view in ('front', 'back') else Vector((0, u, z)))+d*200, -d)[:2]
            rim = at is not None and n.dot(Vector((.395 if at.x > 0 else -.395, 0, -.919))) > .8       # já é a face de baixo da barra
            if at is None or rim or last and (at-last).length > 1.2:
                return z
            last, z = at, z-.08
        return None
    columns = {}
    with open(CSV, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            u, z = P.to_mm(row['view'], float(row['x_px'])+.5, float(row['y_px'])+.5)
            columns.setdefault((row['region'], row['view'], round(u, 3)), {})[row['boundary']] = z
    gaps, along = {}, {}
    for (region, view, u), want in columns.items():
        got = {}
        for kind in want:
            near = found.get((region, kind, view, round(u/.4)))
            if near:
                front = max(near)[0]
                h = [q[1] for q in near if q[0] > front-.6]
                got[kind] = sum(h)/len(h)
        for kind in want:
            if kind != 'barra':
                gaps.setdefault((region, kind, view), []).extend([got[kind]-want[kind]] if kind in got else [])
        if 'barra' in want and 'preta_topo' in got:
            edge = hem(view, u, got['preta_topo']-.1)
            if edge:
                gaps.setdefault((region, 'barra', view), []).append(edge-want['barra'])
                for kind in got:
                    along.setdefault((region, kind, view), []).append((got[kind]-edge)-(want[kind]-want['barra']))
    p95 = lambda ds: sorted(map(abs, ds))[int(.95*(len(ds)-1))]
    seen = {}
    for (region, kind, view), ds in sorted(gaps.items()):
        unsure = 1.0 if view == 'front' else 1.97
        if len(ds) < 5:
            r.check(False, (region, kind, view, len(ds), '—', '—', '—', f'±{unsure:.2f}'), f'{region} {kind}: não vista em {view}')
            continue
        far, own = p95(ds), along.get((region, kind, view))
        cells_ = (region, 'barra (forma da V8)' if kind == 'barra' else kind, view, len(ds), f'{sum(ds)/len(ds):+.2f}', f'{far:.2f}', f'{p95(own):.2f}' if own else '—', f'±{unsure:.2f}')
        text = f'{region} {kind} em {view}: P95 {far:.2f} mm (média {sum(ds)/len(ds):+.2f})'
        if kind == 'barra':                               # não é cor: é a barra da manga, congelada com a interface
            r.check(far <= tolerance, cells_, f'{region}: a barra da manga da V8 (congelada) está a até {far:.2f} mm da referência em {view} (média {sum(ds)/len(ds):+.2f})', mark=True)
        elif own:
            seen.setdefault(f'{region}.{kind}', []).append(far)
            if p95(own) > tolerance:
                r.check(False, cells_, text+f'; {p95(own):.2f} mm em relação à barra')
            else:
                r.check(far <= tolerance, cells_, text+f'; em relação à barra só {p95(own):.2f} mm: o resto é a barra congelada da V8', mark=True)
        else:
            seen.setdefault(f'{region}.{kind}', []).append(far)
            r.check(far <= tolerance, cells_, text, mark=far <= 2.2)
    return r, {k: round(max(v), 2) for k, v in seen.items()}


def emblem_marks(scene, cmap, tolerance=1.5):
    """Cantos dos escudos e centros das estrelas contra a REF-002, somado o deslocamento que o usuário pediu (UD-033)."""
    r, seen = Result(), {}
    want = {}
    with open(MARKS, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            want.setdefault(row['emblem'], {})[row['point']] = P.to_mm('front', float(row['x_px']), float(row['y_px']))
    shift = {e['emblem_id'].split('_')[1]: e.get('moved_from_reference_mm', (0, 0)) for e in cmap['emblems'] if e['shape'] == 'escudo'}
    scale = {e['emblem_id']: (e['front_xz_mm'], e.get('scaled_from_reference', 1)) for e in cmap['emblems']}
    hem, seam = edges.plane('left_shorts_hem'), cmap['garment_edges']['bainhas']
    clear = min(-hem(p) for p in scene['escudo_short_preto'][0])-seam['from_interface_mm']-seam['width_mm']
    r.check(clear > 0, ('escudo_short', 'acima da costura da bainha (UD-033)', '—', '—', f'{clear:.2f} de folga'), f'escudo_short: encosta na costura da bainha ({clear:.2f} mm)')
    for name, points in want.items():
        for point, (u, z) in points.items():
            u, z = u+shift[name.split('_')[1]][0], z+shift[name.split('_')[1]][1]
            if name in scale:                              # reduzido pelo usuário em torno do próprio centro
                (cu, cz), k = scale[name]
                u, z = cu+(u-cu)*k, cz+(z-cz)*k
            if point.startswith('centro'):
                own = [v for n, m in scene.items() if n.startswith(name) and n.endswith('dourado') for v in m[0]]
                xs, zs = [v[0] for v in own], [v[2] for v in own]
                got = (min(xs)+max(xs))/2, (min(zs)+max(zs))/2
            else:
                own = scene[name+'_preto'][0]
                aim = {'topo_direita': (1, 1.6), 'topo_esquerda': (-1, 1.6), 'ponta': (0, -1)}[point]
                roll = math.radians(next(e['roll_deg'] for e in cmap['emblems'] if e['emblem_id'] == name))
                aim = aim[0]*math.cos(roll)+aim[1]*math.sin(roll), -aim[0]*math.sin(roll)+aim[1]*math.cos(roll)
                v = max(own, key=lambda v: v[0]*aim[0]+v[2]*aim[1])
                got = v[0], v[2]
            d = math.dist(got, (u, z))
            seen[name] = max(seen.get(name, 0), d)
            r.check(d <= tolerance, (name, point, f'({u:.1f}; {z:.1f})', f'({got[0]:.1f}; {got[1]:.1f})', f'{d:.2f}'), f'{name} {point}: {d:.2f} mm da referência')
    return r, {k: round(v, 2) for k, v in seen.items()}


def crossing(scene, colors, cmap, frames):
    """Divisa da roupa dentro do contorno de um escudo: só pode existir no fundo do rebaixo, coberta pela plaquinha."""
    r = Result()
    lines = [p for _, p in borders(scene[SHIRT], colors)]
    for e in cmap['emblems']:
        if e['object_id'] != SHIRT:
            r.check(True, (e['emblem_id'], 'short de uma cor só: não há divisa', '0'), '')
            continue
        mark = emblems.Emblem(e, frames[e['emblem_id']], emblems.paths())
        top = hidden = 0
        for p in lines:
            if p[1] > 0 and abs(p[0]-mark.o.x) < 20 and abs(p[2]-mark.o.z) < 20:
                u, v, h = mark.local(p)
                if mark.inside(u, v) and emblems.distance((u, v), mark.outer) > .05:
                    if h > mark.height(u, v)-e['recess_depth_mm']+.05:
                        top += 1
                    else:
                        hidden += 1
        r.check(top == 0, (e['emblem_id'], f'{hidden} trechos escondidos no fundo do rebaixo', top), f'{e["emblem_id"]}: divisa atravessa o escudo em {top} trechos')
    return r


def under(scene, cmap, frames):
    """Material sob os rebaixos e medidas das plaquinhas."""
    r, need = Result(), cmap['parameters']
    for e in cmap['emblems']:
        mark, t = emblems.Emblem(e, frames[e['emblem_id']], emblems.paths()), tree(scene[e['object_id']])
        least = 99.0
        xs, ys = [p[0] for p in mark.outer], [p[1] for p in mark.outer]
        for i in range(24):
            for j in range(24):
                p = min(xs)+(max(xs)-min(xs))*(i+.5)/24, min(ys)+(max(ys)-min(ys))*(j+.5)/24
                if mark.inside(*p):
                    floor = t.ray_cast(mark.at(*p, mark.height(*p)+3), -mark.n)[0]
                    if floor:
                        beyond = t.ray_cast(floor-mark.n*.02, -mark.n)[0]
                        least = min(least, (beyond-floor).length if beyond else 0)
        r.check(least >= need['min_under_recess_mm'], (e['emblem_id'], 'material abaixo do rebaixo', f'{least:.1f}', f'≥ {need["min_under_recess_mm"]:g}'),
                f'{e["emblem_id"]}: só {least:.1f} mm abaixo do rebaixo')
        # os traços do desenho, em unidades do SVG: contorno, borda branca, haste das letras, divisória
        s = e['scale_mm_per_unit']
        if e['shape'] == 'escudo':
            strokes = {'contorno preto': 3.65, 'borda branca': 5.82, 'haste das letras': 5.49, 'divisória branca': 16.1, 'miolo do A': 3.6}
            thin = {k: v*s for k, v in strokes.items() if v*s < need['min_detail_mm']}
            r.check(not thin, (e['emblem_id'], 'menor traço', f'{min(strokes.values())*s:.2f}', f'≥ {need["min_detail_mm"]:g}'),
                    f'{e["emblem_id"]}: traços abaixo de {need["min_detail_mm"]:g} mm: '+', '.join(f'{k} {v:.2f}' for k, v in thin.items()), mark=True)
            h = mark.report['altura_mm']
            r.check(h >= need['min_readable_shield_mm'], (e['emblem_id'], 'altura do escudo', f'{h:.1f}', f'≥ {need["min_readable_shield_mm"]:g} para ler as letras'),
                    f'{e["emblem_id"]}: {h:.1f} mm de altura, risco de letra ilegível', mark=True)
        r.check(e['thickness_mm'] >= 1.2 and e['proud_mm'] > 0, (e['emblem_id'], 'espessura / acima da roupa', f'{e["thickness_mm"]:g} / {e["proud_mm"]:g}', '1,2 / 0,4'),
                f'{e["emblem_id"]}: plaquinha fina')
    return r


def topology(scene):
    r = Result()
    for name in (SHIRT, SHORTS):
        v, f = scene[name]
        gap, parts, vol = cells.open_edges(f), cells.shells(f), cells.volume(v, f)
        r.check(gap == 0 and parts == 1 and vol > 0, (name, parts, gap, f'{vol:.0f}'), f'{name}: {gap} arestas abertas, {parts} corpos')
    return r


# ------------------------------------------------------------------ bordas da roupa
def reliefs(cmap, old, new, frames, only=None):
    """Relevo e largura a meia altura das bordas, medidos na malha contra a V8."""
    r, need = Result(), cmap['parameters']
    for name in (only,) if only else (SHIRT, SHORTS):
        label, base = zones(name, cmap, old[name], frames), tree(old[name])
        verts, faces = new[name]
        height, tag = {}, {}
        for i, v in enumerate(verts):
            at, n, _, d = base.find_nearest(Vector(v))
            if d > .02:
                height[i] = (Vector(v)-at).dot(n)
                tag[i] = label(v)
        groups = {}
        for f in faces:
            z = tag.get(f[0]) or tag.get(f[1]) or tag.get(f[2])
            if z and not z.startswith('assento'):
                a, b, c = (Vector(verts[i]) for i in f)
                groups.setdefault(z, []).append((sum(height.get(i, 0) for i in f)/3, (b-a).cross(c-a).length/2, (a+b+c)/3))
        for z, rows in sorted(groups.items()):
            if z == 'barra e dobras':
                rows = [x for x in rows if x[0] < 0]       # as dobras; o rolinho da barra é medido por perfil
                z = 'dobras'
            hs = sorted(abs(x[0]) for x in rows)
            peak = hs[int(.97*(len(hs)-1))]
            area = sum(x[1] for x in rows if abs(x[0]) > peak/2)
            width = area/run(z, rows, peak, cmap)
            r.check(peak >= need['min_relief_mm']-.02 and width >= need['min_width_mm'], (z, f'{peak:.2f}', f'{width:.2f}', f'≥ {need["min_relief_mm"]:g} × {need["min_width_mm"]:g}'),
                    f'{z}: relevo {peak:.2f}, largura {width:.2f} mm')
    if only == SHORTS:
        return r
    t = tree(new[SHIRT])
    crest = edges.table(cmap['garment_edges']['barra_da_camisa']['crest_deg_z'])
    rolls = []
    for g in range(0, 360, 15):
        d = Vector((math.sin(math.radians(g)), math.cos(math.radians(g)), 0))
        z = crest(d.x, d.y-2.8)
        radius = lambda z: (lambda h: h and (h-Vector((0, -2.8, z))).dot(d))(t.ray_cast(Vector((0, -2.8, z))+d*60, -d)[0])
        near, above = [radius(z+k*.3) for k in range(-3, 4)], [radius(z+k*.3) for k in range(6, 15)]
        rolls.append(max(x for x in near if x)-min(x for x in above if x))
    mid = sorted(rolls)[len(rolls)//2]
    r.check(mid >= need['min_relief_mm'], ('barra da camisa (rolinho sobre a cintura)', f'{mid:.2f}', '≥ 2', f'≥ {need["min_relief_mm"]:g} × {need["min_width_mm"]:g}'),
            f'barra da camisa: relevo {mid:.2f} mm')
    return r


def run(zone, rows, peak, cmap):
    """Comprimento da borda, para tirar a largura média da área."""
    if zone == 'gola':
        pts = edges.neck_curve()
        return 2*sum(math.dist(a, b) for a, b in zip(pts, pts[1:]+pts[:1]))      # o cordão tem um lado à vista e um dentro do pescoço
    if zone == 'dobras':
        return 2*sum(math.dist(a, b) for f in cmap['garment_edges']['dobras']['paths'].values() for a, b in zip(f['path'], f['path'][1:]))
    turns = {}
    for h, a, c in rows:                                  # perímetro por setores em torno do centro de cada lado
        if abs(h) > peak/2:
            s = 0 if zone == 'cós' else (1 if c.x > 0 else -1)
            turns.setdefault(s, []).append(c)
    total = 0.0
    for s, cs in turns.items():
        m = sum(cs, Vector())/len(cs)
        ring = {}
        for c in cs:
            ring.setdefault(int(math.degrees(math.atan2(c.y-m.y, c.x-m.x))//6), []).append(c)
        mid = [sum(v, Vector())/len(v) for _, v in sorted(ring.items())]
        total += sum((a-b).length for a, b in zip(mid, mid[1:]+mid[:1]) if (a-b).length < 6)
    return total
