"""Mede e confere as peças da PARTS-01. Só leitura dos .blend; o corpo (V8) é aberto apenas para medir.

blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- pecas <resultado.json>
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- base <resultado.json>
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- encaixe <resultado.json>
"""
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C
import base as B
import shapes as F

ARGS = sys.argv[sys.argv.index('--')+1:]
RAYS = [Vector(r).normalized() for r in ((.2713, .1931, .9429), (-.8713, .3331, .2929), (.1177, -.9341, -.3713))]
rows, failed = [], []


def check(name, value, ok, limit):
    rows.append({'item': name, 'valor': value, 'limite': limit, 'ok': bool(ok)})
    if not ok:
        failed.append(name)
    print('ok   ' if ok else 'FALHA', name, value, '|', limit, flush=True)


def load(path, prefix=''):
    """{nome: (vértices, faces)} de um .blend, com modificadores, em coordenadas globais."""
    with bpy.data.libraries.load(str(path), link=False) as (src, dst):
        dst.objects = list(src.objects)
    out, graph = {}, None
    objs = [o for o in dst.objects if o and o.type == 'MESH']
    for o in objs:
        bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        m = o.evaluated_get(graph).to_mesh()
        out[prefix+o.name.split('.')[0]] = [tuple(o.matrix_world @ v.co) for v in m.vertices], [tuple(p.vertices) for p in m.polygons]
    for o in list(dst.objects):
        if o:
            bpy.data.objects.remove(o)
    return out


def crossings(tree, p, ray):
    hits, at = 0, Vector(p)
    while True:
        hit = tree.ray_cast(at, ray)
        if hit[0] is None:
            return hits
        hits, at = hits+1, hit[0]+ray*2e-4


def overlap(a, b):
    """Maior penetração entre duas malhas fechadas, em mm: vértices e centros de face de uma dentro da outra."""
    deep = 0.0
    key = lambda m, q: tuple(sorted(tuple(round(c, 4) for c in m[i]) for i in q))
    shared = {key(a[0], q) for q in a[1]} & {key(b[0], q) for q in b[1]}   # faces idênticas nas duas: contato, não penetração
    for (v, f), (w, g) in ((a, b), (b, a)):
        tree = BVHTree.FromPolygons(w, g)
        box = [(min(p[i] for p in w), max(p[i] for p in w)) for i in range(3)]
        points = v+[tuple(sum(v[i][k] for i in q)/len(q) for k in range(3)) for q in f if key(v, q) not in shared]
        for p in points:
            if not all(lo < c < hi for c, (lo, hi) in zip(p, box)):
                continue
            d = tree.find_nearest(p)[3]
            if d <= max(deep, 1e-4):
                continue
            if all(crossings(tree, p, r) % 2 for r in RAYS):
                deep = d
    return deep


def beyond(white, stripe, depth, lo, hi):
    """Quanto o branco entra na faixa lo–hi ou a listra sai dela, em mm. Exato: os sólidos são separados por planos."""
    out = max(max(lo-d, d-hi) for d in map(depth, stripe[0]))
    side = [depth(p) for p in white[0]]
    for f in white[1]:
        a, b = min(side[i] for i in f), max(side[i] for i in f)
        out = max(out, min(b-lo, hi-a))      # triângulo inteiro de um lado da faixa dá ≤ 0
    return max(out, 0.0)


def wave(polar):
    """Maior ondulação do contorno: raio de cada ponto contra a parábola ajustada à vizinhança de ±10° (a curva da perna não conta)."""
    from mathutils import Matrix
    out = 0.0
    for a, r in polar:
        near = [(((b-a+math.pi) % (2*math.pi)-math.pi)/math.radians(10), q-r) for b, q in polar]
        near = [(x, q) for x, q in near if abs(x) < 1]
        m = Matrix([[sum(x**(i+j) for x, _ in near) for j in range(3)] for i in range(3)])
        out = max(out, abs((m.inverted() @ Vector([sum(q*x**i for x, q in near) for i in range(3)]))[0]))
    return out


def solids(meshes):
    for name, (v, f) in meshes.items():
        check(f'{name}: malha fechada', C.closed(f), C.closed(f) == 0 and C.volume(v, f)[0] > 0, '0 arestas sem par, volume positivo')


def relief(skin, line, verts, reach):
    """(afastamento lateral, deslocamento) dos vértices ao redor do trecho central de uma linha."""
    mid = line[len(line)//5:len(line)-len(line)//5]
    out = []
    for p in verts:
        if min(math.dist(p, q[:3]) for q in mid) < reach+.6:
            d = min(C.seg_dist(p, a[:3], b[:3]) for a, b in zip(mid, mid[1:]))
            h = skin(*p)
            out.append((math.sqrt(max(0, d*d-h*h)), h))
    return [q for q in out if q[0] < reach]


def width_at(pairs, level):
    """Largura do relevo: dobro do afastamento em que a média do deslocamento cruza `level`."""
    bins = {}
    for d, h in pairs:
        bins.setdefault(int(d/.08), []).append(h)
    last = 0
    for k in sorted(bins):
        m = sum(bins[k])/len(bins[k])
        if (level < 0 and m > level) or (level > 0 and m < level):
            break
        last = (k+1)*.08
    return 2*last


def pieces():
    M = load(C.BLEND)
    I = C.interfaces()
    names = [f'chuteira_{t}_preto' for t in 'DE']+[f'meiao_{t}_{c}' for t in 'DE' for c in ('branco', 'preto', 'vermelho')]
    check('objetos esperados', sorted(M), sorted(M) == sorted(names), 'chuteira (1 cor) e meião (3 cores) por lado')
    solids(M)
    top, n = Vector(F.TOP['position_mm']), Vector(F.TOP['normal_vector'])
    for t, (side, s) in C.SIDES.items():
        shoe, white = M[f'chuteira_{t}_preto'], M[f'meiao_{t}_branco']
        check(f'{t}: casca única da chuteira', C.shells(len(shoe[0]), shoe[1]), C.shells(len(shoe[0]), shoe[1]) == 1, '1')
        sole, ankle, rim = (I[f'{side}_{k}'] for k in ('sole', 'ankle', 'sock_top'))
        d = C.deviation(sole, *shoe)
        check(f'{t}: pegada × {side}_sole', round(d, 3), d <= .1, '≤ 0,1 mm')
        low = [p for p in shoe[0] if p[2] < F.SOLE-F.SEAT+.02]
        flat = max(p[2] for p in low)-min(p[2] for p in low)
        check(f'{t}: sola plana (Z {F.SOLE-F.SEAT:.1f})', round(flat, 4), flat < .01 and abs(min(p[2] for p in shoe[0])-F.SOLE+F.SEAT) < .01, 'plana em 0,01 mm')
        # boca: contorno interno da chuteira logo acima do fundo do alojamento; meião logo acima do corte
        for label, mesh in (('boca da chuteira', shoe), ('meião', white)):
            want = C.outline(ankle)
            c = tuple(sum(p[i] for p in want)/len(want) for i in range(3))
            loops = C.S.level(*mesh, [(p[2]-c[2]-.02) or 1e-12 for p in mesh[0]])
            got = min(loops, key=lambda l: max(C.loop_gap(p, l) for p in want[::4]))
            d = max(max(C.loop_gap(p, got) for p in want), max(C.loop_gap(p, want) for p in got))
            check(f'{t}: {label} × {side}_ankle', round(d, 3), d <= .1, '≤ 0,1 mm')
        d = C.deviation(rim, *white)
        check(f'{t}: meião × {side}_sock_top', round(d, 3), d <= .1, '≤ 0,1 mm')
        v = overlap(shoe, white)
        check(f'{t}: penetração chuteira–meião', round(v, 4), v < .02, '< 0,02 mm')
        depth = lambda p: F.below_top(s*p[0], p[1], p[2])
        for a, color, (lo, hi) in (('branco', 'preto', F.STRIPES[:2]), ('branco', 'vermelho', F.STRIPES[2:])):
            v = beyond(white, M[f'meiao_{t}_{color}'], depth, lo, hi)
            check(f'{t}: penetração {a}–{color}', round(v, 4), v < .005, '< 0,005 mm além do plano de divisa')
        v = overlap(M[f'meiao_{t}_preto'], M[f'meiao_{t}_vermelho'])
        check(f'{t}: penetração preto–vermelho', round(v, 4), v < .005, '< 0,005 mm')
        black, red = [depth(p) for p in M[f'meiao_{t}_preto'][0]], [depth(p) for p in M[f'meiao_{t}_vermelho'][0]]
        got = [min(black), max(black), min(red), max(red)]
        e = max(abs(a-b) for a, b in zip(got, F.STRIPES))
        check(f'{t}: planos das listras (mm abaixo da borda)', [round(g, 3) for g in got], e < .005, str(F.STRIPES))
        tree = KDTree(len(white[0]))
        for i, p in enumerate(white[0]):
            tree.insert(p, i)
        tree.balance()
        for k, cuts in (('preto', F.STRIPES[:2]), ('vermelho', F.STRIPES[2:])):
            mine = [p for p in M[f'meiao_{t}_{k}'][0] if min(abs(depth(p)-c) for c in cuts) < 1e-3]
            far = max(tree.find(p)[2] for p in mine)
            check(f'{t}: divisa {k}–branco, maior vão', round(far, 4), len(mine) > 100 and far < .005, '< 0,005 mm')
    # relevos, no lado D
    parts = {}
    F.shoe(parts)
    skin, verts = parts['pele'], M['chuteira_D_preto'][0]
    for name in ('gáspea', 'biqueira', 'lateral'):
        q = relief(skin, parts['costuras'][name][0], verts, 1.1)
        depth, wide = -min(h for _, h in q), width_at(q, -.12)
        check(f'costura {name}: profundidade × largura', [round(depth, 2), round(wide, 2)], depth >= .5 and wide >= .8, '≥ 0,5 × ≥ 0,8 mm')
    ups, wides = [], []
    for line in parts['cadarço'][:-1]:
        q = relief(skin, line[1:5], verts, 1.0)
        ups.append(max(h for _, h in q))
        wides.append(width_at(q, ups[-1]/2))
    check('cadarço: menor relevo × menor largura a meia altura', [round(min(ups), 2), round(min(wides), 2)], min(ups) >= .5 and min(wides) >= .9, '≥ 0,5 × ≥ 0,9 mm')
    check('cadarço: cruzamentos', len(F.ROWS)-1, 5 <= len(F.ROWS)-1 <= 6, '5 a 6')
    band = [(p[2], B.edge_dist(p[:2], B.soles()['D'])) for p in verts if 12.05 < p[2] < 14.5 and F.local(*p[:2])[0] > 26]
    deep = max(d for z, d in band if 13.2 < z < 14)
    check('friso da sola: profundidade', round(deep, 2), deep >= .5, '≥ 0,5 mm')
    tops = [F.sole_top(a) for a in (-7, 0, 5, 12, 20, 28)]
    check('borda da sola: altura', [round(min(tops)-12, 2), round(max(tops)-12, 2)], min(tops) >= 14.5 and max(tops) <= 15, '2,5 a 3 mm')
    sock = tuple(M['meiao_D_branco'][k] for k in (0, 1))
    for name, z in (('perna', 41.5), ('tornozelo', 31.6), ('punho', None)):
        at, nn = ((22, -5.7, z), (0, 0, 1)) if z else (tuple(top-8.9*n), tuple(n))
        polar = [(math.atan2(p[1]-F.center(p[2])[1], p[0]-F.center(p[2])[0]), math.dist(p[:2], F.center(p[2]))) for p in C.S.section(*sock, at, nn)]
        w = wave(polar)
        check(f'meião liso, {name}: maior ondulação', round(w, 3), w <= .1, '≤ 0,1 mm')
    out = {n: {'volume': round(C.volume(*m)[0], 1), 'centro': [round(c, 3) for c in C.volume(*m)[1]]} for n, m in M.items()}
    for t in 'DE':
        box = [[round(f(p[i] for p in M[f'chuteira_{t}_preto'][0]), 2) for f in (min, max)] for i in range(3)]
        out[f'caixa_chuteira_{t}'] = box
    return out


def clip_top(mesh, item):
    """Parte da perna acima do plano de sock_top; abaixo dele a peça nova já ocupa o volume."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in mesh[0]]
    for f in mesh[1]:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=item['position_mm'], plane_no=item['normal_vector'], clear_inner=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1], sides=0)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.verts.index_update()
    return [tuple(v.co) for v in bm.verts], [tuple(v.index for v in f.verts) for f in bm.faces]


def base():
    P, M, body = load(C.BLEND), load(C.PRIVATE/'base.blend'), load(C.BODY)
    I, svg, feet = C.interfaces(), B.paths(), B.soles()
    solids(M)
    xs = [p[0] for v, _ in M.values() for p in v]
    ys = [p[1] for v, _ in M.values() for p in v]
    zs = [p[2] for v, _ in M.values() for p in v]
    width, depth, height = max(xs)-min(xs), max(ys)-min(ys), max(zs)-min(zs)
    heel = min(p[1] for t in 'DE' for p in P[f'chuteira_{t}_preto'][0])
    least = B.smallest(heel, svg, feet)
    check('largura usada × mínima calculada', [round(width, 2), round(least, 2)], 0 <= width-least <= .11, 'mínima arredondada para cima em 0,1 mm')
    check('altura total', round(height, 3), abs(height-12) < .001, '12 mm')
    shape = B.regions(width, heel, svg)
    ratio = depth/width
    check('proporção do escudo', round(ratio, 4), abs(ratio-152.245/163.01) < .001, '0,934')
    # contorno medido na malha × contorno do SVG
    loop = shape['contorno'][0]
    wall = [p[:2] for p in M['base_preto'][0] if p[2] < .01 and B.edge_dist(p[:2], loop) < .3]
    d = max(min(math.dist(q, p) for q in wall) for p in loop)
    check('contorno × SVG', round(d, 4), d < .01, '≤ 0,01 mm')
    band = shape['faixa_preta'][0]
    gap = heel-max(p[1] for p in band)
    letters = [p for l in shape['letras_FAC'] for p in l]
    check('faixa FAC livre atrás dos calcanhares', round(gap, 2), gap >= 1.95, '≥ 2 mm')
    check('letras atrás dos calcanhares', round(heel-max(p[1] for p in letters), 2), max(p[1] for p in letters) < heel-2, '≥ 2 mm')
    into = lambda k: min(B.edge_dist(p, shape[k][0])*(1 if B.inside(p, shape[k][0]) else -1) for f in feet.values() for p in f)
    check('solas dentro da base', round(into('contorno'), 2), into('contorno') >= 2.999, '≥ 3 mm até o contorno (base compacta)')
    check('solas × limite da área branca', round(into('borda_branca'), 2), into('borda_branca') >= -.5, '≥ −0,5 mm: cobre a borda branca e no máximo encosta na preta')
    # assento: contorno do rebaixo na malha × pegada da chuteira
    for t in 'DE':
        seat = [p for n, (v, _) in M.items() for p in v if abs(p[2]-11.4) < 1e-4 and B.edge_dist(p[:2], feet[t]) < .5]
        d = max(B.edge_dist(p[:2], feet[t]) for p in seat)
        check(f'{t}: assento × sola', round(d, 4), len(seat) > 40 and d < .1, '≤ 0,1 mm, 0,6 mm de profundidade')
        v = max(overlap(P[f'chuteira_{t}_preto'], m) for m in M.values())
        check(f'{t}: chuteira × base, penetração no assento', round(v, 3), v < .1, '≤ 0,1 mm (folga nominal zero)')
    # cores: partição exata do volume
    verts, cells, rim = B.mosaic(shape, feet)
    whole = B.solid(verts, [(i, 'preto', s, e) for i, _, s, e in cells], rim, 'preto')
    a, b = C.volume(*whole)[0], sum(C.volume(*m)[0] for m in M.values())
    check('cores sem sobreposição nem vão (soma × todo)', [round(b, 2), round(a, 2)], abs(a-b) < .05, 'iguais em 0,05 mm³')
    for p, q in (('preto', 'branco'), ('preto', 'vermelho'), ('branco', 'vermelho')):
        v = overlap(M['base_'+p], M['base_'+q])
        check(f'penetração {p}–{q}', round(v, 4), v < .005, '< 0,005 mm')
    # massa: densidade uniforme
    total, c, parts = 0.0, [0.0]*3, {}
    for t, (side, _) in C.SIDES.items():
        parts['Perna '+t] = clip_top(body[f'Perna {t}'], I[f'{side}_sock_top'])
    parts.update({n: m for n, m in body.items() if not n.startswith(('Perna', 'Meião', 'Chuteira', 'Escudo'))})
    figure = {**parts, **P}
    for name, mesh in {**figure, **M}.items():
        v, g = C.volume(*mesh)
        total += v
        for k in range(3):
            c[k] += v*g[k]
    c = [k/total for k in c]
    only, g = 0.0, [0.0]*3
    for mesh in figure.values():
        v, q = C.volume(*mesh)
        only += v
        for k in range(3):
            g[k] += v*q[k]
    g = [k/only for k in g]
    foot = shape['contorno'][0]
    for label, p in (('conjunto com a base', c), ('só o mascote, sobre a base', g)):
        m = B.edge_dist(p[:2], foot)*(1 if B.inside(p[:2], foot) else -1)
        check(f'centro de massa, {label}: margem', round(m, 1), m >= B.MASS_MARGIN, '≥ 8 mm')
    tail = min(p[2] for p in body['Cauda'][0])-12
    check('cauda acima da base', round(tail, 1), tail >= 20, '≥ 20 mm (não toca)')
    over = max(-B.edge_dist(p[:2], foot)*(1 if B.inside(p[:2], foot) else -1) for p in body['Cauda'][0])
    check('cabe na menor mesa', [round(width, 1), round(depth, 1)], max(width, depth) <= 210, '220 × 220 mm com 5 mm de borda')
    top = max(p[2] for v, _ in body.values() for p in v)
    check('altura do conjunto', round(top, 2), 199.5 <= top <= 200.5, '199,5 a 200,5 mm')
    pins = {}
    for t, (_, s) in C.SIDES.items():
        pins[t] = []
        for label, a in (('calcanhar', 1.0), ('antepé', 18.5)):
            x, y, _ = F.world(a, 0, 0)
            p = (s*x, y)
            z = sorted(C.S.level(*P[f'chuteira_{t}_preto'], [q[0]-p[0] or 1e-9 for q in P[f'chuteira_{t}_preto'][0]]), key=len)[-1]
            roof = 27.0 if label == 'calcanhar' else min(q[2] for q in z if abs(q[1]-p[1]) < .4 and q[2] > 16)
            pins[t].append({'id': f'{t}_{label}', 'posicao_mm': [round(p[0], 2), round(p[1], 2), 12.0], 'direcao': [0, 0, 1],
                            'distancia_ao_contorno_da_sola_mm': round(B.edge_dist(p, feet[t]), 2), 'material_acima_do_plano_da_sola_mm': round(roof-12, 1),
                            'material_na_base_abaixo_do_assento_mm': 11.4})
    options = {}
    for label, kw in (('solas a 3 mm do contorno (compacta, escolhida)', {}), ('solas na área branca, 3 mm (pedido original)', {'region': 'borda_branca'}), ('solas na área branca, sem margem', {'region': 'borda_branca', 'margin': 0})):
        w = B.smallest(heel, svg, feet, **kw)
        options[label] = [round(w, 1), round(w*152.245/163.01, 1)]
    for w in (116, 125, 135, 153.6):
        options[f'{w} mm: margem até a borda branca'] = round(B.fits(w, heel, svg, feet, region='borda_branca', margin=0), 1)
    return {'largura_mm': round(width, 2), 'profundidade_mm': round(depth, 2), 'altura_mm': 12.0, 'largura_minima_mm': round(least, 3), 'escala_mm_por_unidade': round(width/163.01, 5),
            'y_ponta_mm': round(max(ys), 2), 'y_fundo_mm': round(min(ys), 2), 'calcanhar_y_mm': round(heel, 2), 'faixa_comeca_y_mm': round(max(p[1] for p in band), 2),
            'centro_de_massa_conjunto_mm': [round(k, 2) for k in c], 'centro_de_massa_mascote_mm': [round(k, 2) for k in g],
            'cauda_passa_do_contorno_mm': round(over, 1), 'pinos_sugeridos': pins, 'alternativas': options}


def fit():
    """Encaixe das peças no corpo aprovado: perna no topo do meião e folgas com o resto."""
    P, body, I = load(C.BLEND), load(C.BODY), C.interfaces()
    for t, (side, _) in C.SIDES.items():
        item, sock = I[f'{side}_sock_top'], P[f'meiao_{t}_branco']
        o, n = Vector(item['position_mm']), Vector(item['normal_vector']).normalized()
        u = n.orthogonal().normalized()
        w = n.cross(u)
        flat = lambda mesh, d: [((Vector(p)-o).dot(u), (Vector(p)-o).dot(w)) for p in C.S.section(*mesh, tuple(o+d*n), tuple(n))]
        rim = flat(sock, -.02)
        out = max(B.edge_dist(p, rim)*(-1 if B.inside(p, rim) else 1) for p in flat(body[f'Perna {t}'], .02))
        check(f'{t}: perna para fora do topo do meião', round(max(out, 0), 3), out <= .1, '≤ 0,1 mm')
        leg = clip_top(body[f'Perna {t}'], item)
        check(f'{t}: perna cortada fechada', C.closed(leg[1]), C.closed(leg[1]) == 0, '0 arestas sem par')
        v = overlap(leg, sock)
        check(f'{t}: penetração perna–meião', round(v, 4), v < .02, '< 0,02 mm')
    tail = BVHTree.FromPolygons(*body['Cauda'])
    d = min(tail.find_nearest(p)[3] for m in P.values() for p in m[0])
    check('folga entre a cauda e as peças', round(d, 2), d >= 2, '≥ 2 mm')
    high = max(p[2] for m in P.values() for p in m[0])
    near = sorted(n for n, m in body.items() if min(p[2] for p in m[0]) < high and not n.startswith(('Perna', 'Meião', 'Chuteira', 'Escudo', 'Cauda')))
    check('outras partes do corpo na altura das peças', near, not near, 'nenhuma')
    return {'corpo': str(C.BODY.relative_to(C.ROOT)), 'folga_cauda_mm': round(d, 2)}


for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
data = {'pecas': pieces, 'base': base, 'encaixe': fit}[ARGS[0]]()
Path(ARGS[1]).write_text(json.dumps({'verificacoes': rows, 'medidas': data, 'pendencias': failed}, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
print(len(rows), 'verificações;', len(failed), 'pendência(s)', failed)
sys.exit(1 if failed else 0)
