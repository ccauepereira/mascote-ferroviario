"""Peças de produção do G3 a partir da V9.1 e da PARTS-01 (roda dentro do Blender, uma etapa por processo).

    blender -b --factory-startup --python-exit-code 1 -P scripts/g3/build.py -- malhas
    ... -- tronco      ... -- membro_D (e membro_E, short)      ... -- cabeca      ... -- pe_D      ... -- juntar

Etapas e memória: cada uma guarda as peças em G3_CACHE (pasta fora do git) e usa menos de 2 GB. `juntar` grava
blender/production/g3_v02.blend. A base sai de plinth.py: deriva do escudo e fica fora do git.
"""
import json
import math
import os
import pickle
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import solid as K  # noqa: E402

ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT/'scripts/sculpt_v09')]
import cells  # noqa: E402
import crest  # noqa: E402
import emblems  # noqa: E402
import generator  # noqa: E402

V91, PARTS = ROOT/'blender/blockout/mascote_sculpt_v09_1.blend', ROOT/'blender/parts/parts_01/parts_01.blend'
OUT = ROOT/'blender/production/g3_v02.blend'
CACHE = Path(os.environ['G3_CACHE'])
JOINTS = json.loads((ROOT/'engineering/specifications/g3_joints.json').read_text(encoding='utf-8'))
FIT, CLEAR = JOINTS['contour_clearance_per_side_mm'], JOINTS['pin_clearance_mm']
CREST = json.loads((ROOT/'engineering/specifications/g3_emblems.json').read_text(encoding='utf-8'))
FLAP = 3.0                      # espessura da aba da fatia vermelha atrás do escudo
SHIRT, SHORTS, HEAD = 'Camisa • caixa torácica', 'Shorts • pelve e coxas', 'Cabeça • focinho e mandíbula'
START = time.time()


# ------------------------------------------------------------------ entrada e saída
def raw(name, v91=False):
    """Malha de origem: a do G3 (o short com o escudo da UD-036), se houver; com v91=True, sempre a da V9.1."""
    path = CACHE/'malhas_g3'/(name+'.pkl')
    v, f = pickle.loads((CACHE/'malhas'/(name+'.pkl') if v91 or not path.is_file() else path).read_bytes())
    return v, K.triangles(f)


def keep(name, solid, color):
    """Guarda um sólido de cor de uma peça."""
    (CACHE/'pecas').mkdir(parents=True, exist_ok=True)
    bad = K.unbalanced(solid[1])
    print(f'{time.time()-START:6.1f} s  {name}_{color}: {len(solid[1])} triângulos, {K.volume(*solid):.0f} mm³, '
          f'{K.shells(solid[1])} corpo(s), {bad} abertas, {K.crossed(solid[1])} tocadas', flush=True)
    if bad:
        raise SystemExit(f'{name}: sólido aberto')
    (CACHE/'pecas'/f'{name}@{color}.pkl').write_bytes(pickle.dumps(solid, -1))


def hole(pin):
    a, b = Vector(pin['from_mm']), Vector(pin['to_mm'])
    s = pin['size_mm']+CLEAR
    return K.box((a+b)/2, (s, s, (b-a).length), K.frame(b-a, pin['hint']))


def drill(part, solid):
    return K.minus(solid, *[hole(p) for p in JOINTS['pins'] if part in p['parts']])


def meshes():
    """Uma malha por arquivo, para cada etapa ler só o que usa."""
    (CACHE/'malhas').mkdir(parents=True, exist_ok=True)
    meta = {'iris': {}, 'assento': {}}
    for path in (V91, PARTS):
        bpy.ops.wm.open_mainfile(filepath=str(path))
        for o in bpy.data.objects:
            if o.type != 'MESH' or o.library or o.users_collection and o.users_collection[0].name == generator.HIDDEN:
                continue
            m = o.matrix_world
            o.data.calc_loop_triangles()                   # a mesma diagonal que o Blender mostra nas faces de quatro lados
            tris = o.data.loop_triangles
            data = [tuple(m @ v.co) for v in o.data.vertices], [tuple(t.vertices) for t in tris]
            (CACHE/'malhas'/(o.name+'.pkl')).write_bytes(pickle.dumps(data, -1))
            names = [s.material.name if s.material else '' for s in o.material_slots]
            colors = names[0] if len(set(names)) == 1 else [names[t.material_index] for t in tris]
            (CACHE/'cores').mkdir(exist_ok=True)
            (CACHE/'cores'/(o.name+'.pkl')).write_bytes(pickle.dumps(colors, -1))
            if 'iris' in o:
                meta['iris'][o.name] = json.loads(o['iris'])
            if 'assento' in o:
                meta['assento'][o.name.rsplit('_', 1)[0]] = json.loads(o['assento'])
    (CACHE/'meta.json').write_text(json.dumps(meta), encoding='utf-8')


# ------------------------------------------------------------------ plaquinhas (G3-03)
def emblem_specs():
    """As plaquinhas do color_map (V9.1) com as trocas do G3."""
    cmap = generator.load()
    for e in cmap['emblems']:
        e.update(CREST['emblems'].get(e['emblem_id'], {}))
    return cmap


def drawing(name):
    svg = emblems.paths()
    return crest.reinforced(svg, CREST['reinforcement']) if name == 'escudo_short' else svg


def emblem(name, v91=False):
    spec = next(e for e in (generator.load() if v91 else emblem_specs())['emblems'] if e['emblem_id'] == name)
    seats = json.loads((CACHE/'meta.json').read_text(encoding='utf-8'))['assento']
    if not v91:
        seats.update(json.loads((CACHE/'malhas_g3/assento.json').read_text(encoding='utf-8')))
    return emblems.Emblem(spec, seats[name], emblems.paths() if v91 else drawing(name))


def star_place(spec, roll):
    """Centro da estrela no plano do escudo, já com a inclinação dele: `beside_crest_mm` é (para o lado, para cima)."""
    (x, y), a = spec['beside_crest_mm'], math.radians(roll)
    return x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a)


def short_crest():
    """O short da V8 com a receita da V9 e o escudo da UD-036: bordas iguais às da V9.1, rebaixo e plaquinhas novos."""
    import importlib.util
    sys.path[:0] = [str(ROOT/'scripts'/n) for n in ('sculpt_v08', 'sculpt_v07', 'sculpt_v06')]+[str(ROOT/'scripts')]
    how = importlib.util.spec_from_file_location('build_v09', ROOT/'scripts/sculpt_v09/build.py')
    v9 = importlib.util.module_from_spec(how)
    how.loader.exec_module(v9)
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/'blender/blockout/mascote_sculpt_v08.blend'))
    cmap, svg = emblem_specs(), drawing('escudo_short')
    whole = cmap['emblems']                                # primeiro só o escudo; as estrelas usam o plano e o eixo dele
    cmap['emblems'] = [e for e in whole if e['emblem_id'] == 'escudo_short']
    crest_mark = emblems.Emblem(cmap['emblems'][0], v9.garment(SHORTS, cmap, svg)[3]['escudo_short'], svg)
    cmap['emblems'] = whole
    for e in whole:
        if e['object_id'] == SHORTS and 'beside_crest_mm' in e:
            u, v = star_place(e, crest_mark.spec['roll_deg'])
            at = crest_mark.at(u, v, crest_mark.height(0, 0))
            e['seat_with'] = {'n': list(crest_mark.n), 'at': list(at)}
            e['front_xz_mm'] = [round(at.x, 2), round(at.z, 2)]
    verts, tris, plaques, frames = v9.garment(SHORTS, cmap, svg)
    out = CACHE/'malhas_g3'
    out.mkdir(parents=True, exist_ok=True)
    (out/(SHORTS+'.pkl')).write_bytes(pickle.dumps((verts, tris), -1))
    for name, colors in plaques.items():
        for color, mesh in colors.items():
            (out/f'{name}_{color}.pkl').write_bytes(pickle.dumps(mesh, -1))
    (out/'assento.json').write_text(json.dumps(frames), encoding='utf-8')
    e = emblem('escudo_short')
    print('traços do escudo do short (mm):', crest.strokes(drawing('escudo_short'), e.spec['scale_mm_per_unit']), flush=True)


def grown(loop, d):
    """Contorno afastado d para fora, com as quinas em ponta limitadas (serve ao escudo e à estrela)."""
    if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(loop, loop[1:]+loop[:1])) < 0:
        loop = loop[::-1]
    out = []
    for p, q, r in zip(loop[-1:]+loop[:-1], loop, loop[1:]+loop[:1]):
        a, b = math.dist(p, q), math.dist(q, r)
        n = ((q[1]-p[1])/a, -(q[0]-p[0])/a), ((r[1]-q[1])/b, -(r[0]-q[0])/b)
        w = max(.35, 1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append(tuple(q[i]+d*(n[0][i]+n[1][i])/w for i in (0, 1)))
    return out


def back(e):
    """Altura do plano das costas: a plaquinha tem pelo menos a espessura da V9.1 em todo ponto."""
    return min(e.height(*p) for p in emblems.dense(e.outer, .4))-e.spec['recess_depth_mm']


def seat(e):
    """O que sai da roupa: o contorno com folga, do fundo plano até passar da superfície."""
    return K.extrude(grown(e.outer, FIT), back(e)-FIT/2, 8, e.at)


def plaque(group, names):
    """Plaquinhas da V9.1 com as costas levadas ao plano; a frente e o contorno não mudam."""
    colors = {}
    for name in names:
        e = emblem(name)
        low, flat = -e.spec['recess_depth_mm'], back(e)
        for color in dict.fromkeys(e.colors.values()):
            v, f = raw(f'{name}_{color}')
            out = []
            for p in v:
                a, b, h = e.local(p)
                if abs(h-e.height(a, b)-low) < 2e-3:
                    p = tuple(e.at(a, b, flat))
                out.append(p)
            colors.setdefault(color, []).append((out, f))
    for color, s in colors.items():
        keep(group, K.merge(*s), color)


# ------------------------------------------------------------------ etapas (G3-04 e G3-06)
SLICES = {'tronco_1_barra': ('branco', ['camisa.barra']), 'tronco_2_faixa_preta': ('preto', ['camisa.faixa_preta']), 'tronco_3_meio': ('branco', ['camisa.entre_faixas']),
          'tronco_4_faixa_vermelha': ('vermelho', ['camisa.faixa_vermelha']), 'tronco_5_peito': ('branco', ['camisa.peito_e_ombros', 'camisa.manga_D', 'camisa.manga_E']),
          **{f'punho_{t}@{c}': (c, [f'camisa.punho_{t}_{c}']) for t in 'DE' for c in ('vermelho', 'branco', 'preto')}}


def torso():
    """Fatias e punhos, pelas fronteiras da G2-15: as células do mapa de cores já são os sólidos."""
    cx, region = generator.partition(SHIRT, *raw(SHIRT), generator.load())
    (CACHE/'fatias').mkdir(exist_ok=True)
    for name, (_, own) in SLICES.items():
        s = K.repair(*cx.solid({c for c, r in region.items() if r['region_id'] in own}))
        (CACHE/'fatias'/(name+'.pkl')).write_bytes(pickle.dumps(s, -1))


def slices(names):
    # D2: atrás do escudo a fatia vermelha desce numa aba com o contorno do escudo; as de baixo recebem
    # o mesmo recorte, com a folga por contorno
    e = emblem('escudo_peito')
    deep, outline = back(e)-FLAP, grown(e.outer, FIT)
    for name in names:
        s, part = pickle.loads((CACHE/'fatias'/(name+'.pkl')).read_bytes()), name.split('@')[0]
        if part == 'tronco_4_faixa_vermelha':
            s = K.minus(K.plus(s, K.extrude(e.outer, deep, back(e)+.5, e.at)), seat(e))
        elif part in ('tronco_3_meio', 'tronco_2_faixa_preta'):
            s = K.minus(s, K.extrude(outline, deep, 8, e.at))
        elif part == 'tronco_5_peito':
            s = K.minus(s, seat(emblem('estrela_peito_D')), seat(emblem('estrela_peito_E')))
        keep(part, drill(part, s), SLICES[name][0])


def limb(t):
    side = {'D': 'right', 'E': 'left'}[t]
    faces = json.loads((ROOT/'engineering/interfaces/body_interfaces.json').read_text(encoding='utf-8'))['interfaces']
    i = next(f for f in faces if f['interface_id'] == side+'_sock_top')
    cx = cells.Complex(*raw('Perna '+t))                  # a perna termina no topo do meião
    cx.cut('corte', cells.Surface({'type': 'plana', 'point': i['position_mm'], 'normal': i['normal_vector']}))
    leg = cx.solid({c for c, s in cx.cells.items() if s['corte'] == 1})
    keep('perna_'+t, drill('perna_'+t, K.minus(leg, K.crop(raw(SHORTS), K.bounds(leg)))), 'cinza')
    arm = raw('Braço '+t)
    arm = K.plus(arm, raw('Mão '+t))
    keep('braco_'+t, drill('braco_'+t, K.minus(arm, K.crop(raw(SHIRT), K.bounds(arm)))), 'cinza')


def shorts():
    s = raw(SHORTS)
    s = K.minus(s, K.crop(raw(SHIRT), K.bounds(s)), *[seat(emblem(n)) for n in ('escudo_short', 'estrela_short_D', 'estrela_short_E')])
    keep('short', drill('short', s), 'branco')
    plaque('plaquinha_short', ['escudo_short', 'estrela_short_D', 'estrela_short_E'])


def arch(gum, head, way, limit, trim):
    """Trilho vertical embutido no eixo da gengiva: (sólido, sólido com folga). `way` = +1 entra para cima, −1 para baixo."""
    cy = sum(sorted(v[1] for v in gum[0])[:200])/200-3
    rows = {}
    for x, y, z in gum[0]:
        rows.setdefault(round(math.atan2(x, y-cy)/.09), []).append((x, y, z))
    line = [tuple((min(p[k] for p in r)+max(p[k] for p in r))/2 for k in range(3)) for _, r in sorted(rows.items()) if len(r) > 8][trim:-trim]
    body = K.tree(head)
    deep = []
    for x, y, z in line:
        hits, at = [], Vector((x, y, z))
        for _ in range(8):
            h, n, *_ = body.ray_cast(at, Vector((0, 0, way)))
            if h is None:
                break
            hits.append((abs(h.z-z), n.z*way))
            at = h+Vector((0, 0, way*1e-3))
        leave = next((d for d, n in hits if n > 0), 0)    # onde o trilho sairia do outro lado da cabeça
        deep.append(max(.25, min(limit, leave-JOINTS['minimum_wall_mm']-FIT-.15)))
    deep = [min(deep[max(0, i-2):i+3]) for i in range(len(deep))]

    def rail(half, extra, early):
        verts, tris, n = [], [], len(line)
        for i, (x, y, z) in enumerate(line):               # quatro cantos por estação; trilho e rebaixo têm a mesma malha
            a, b = line[max(0, i-1)], line[min(n-1, i+1)]
            d = math.hypot(b[0]-a[0], b[1]-a[1])
            u = (b[1]-a[1])/d*half, -(b[0]-a[0])/d*half
            near, far = z-way*early, z+way*(deep[i]+extra)
            tail = FIT if half > .55 and i in (0, n-1) else 0  # folga também nas duas pontas do trilho
            x, y = x+(x-line[1 if i == 0 else n-2][0])/d*tail, y+(y-line[1 if i == 0 else n-2][1])/d*tail
            verts += [(x+u[0], y+u[1], near), (x-u[0], y-u[1], near), (x-u[0], y-u[1], far), (x+u[0], y+u[1], far)]
        for i in range(n-1):
            for k in range(4):
                p, q = 4*i+k, 4*i+(k+1) % 4
                tris += [(p, q, q+4), (p, q+4, p+4)]
        e = 4*(n-1)
        tris += [(2, 1, 0), (3, 2, 0), (e, e+1, e+2), (e, e+2, e+3)]
        s = verts, tris
        return s if K.volume(*s) > 0 else (verts, [t[::-1] for t in tris])
    return rail(.55, 0, 0), rail(.55+FIT, FIT+.1, .5)      # sobra só nas pontas escondidas: no fundo e dentro da gengiva


def window(ball, head, axis):
    """Contorno, no plano perpendicular ao olhar, de onde o olho aparece entre as pálpebras."""
    u, v, w = K.frame(axis)
    c = Vector([(a+b)/2 for a, b in K.bounds(ball)])
    eye, skull, step = K.tree(ball), K.tree(head), .06
    n = int(5/step)

    def seen(i, j):
        at = c+u*(i*step)+v*(j*step)+w*30
        e, s = eye.ray_cast(at, -w)[3], skull.ray_cast(at, -w)[3]
        return e is not None and (s is None or e < s)
    grid = {(i, j) for i in range(-n, n+1) for j in range(-n, n+1) if seen(i, j)}
    best, left = set(), set(grid)
    while left:                                            # a maior mancha
        todo, blob = [left.pop()], set()
        while todo:
            p = todo.pop()
            blob.add(p)
            for q in ((p[0]+1, p[1]), (p[0]-1, p[1]), (p[0], p[1]+1), (p[0], p[1]-1)):
                if q in left:
                    left.remove(q)
                    todo.append(q)
        best = max(best, blob, key=len)
    edges = {}
    for i, j in best:                                      # contorno das células, anti-horário
        for a, b, out in (((i, j), (i+1, j), (i, j-1)), ((i+1, j), (i+1, j+1), (i+1, j)), ((i+1, j+1), (i, j+1), (i, j+1)), ((i, j+1), (i, j), (i-1, j))):
            if out not in best:
                edges.setdefault(a, []).append(b)
    loops = []
    while edges:
        a = next(iter(edges))
        loop = []
        while a in edges:
            loop.append(a)
            b = edges[a].pop()
            if not edges[a]:
                del edges[a]
            a = b
        loops.append(loop)
    loop = [((a-.5)*step, (b-.5)*step) for a, b in max(loops, key=len)]
    k = len(loop)
    loop = [tuple(sum(loop[(i+d) % k][m] for d in range(-4, 5))/9 for m in (0, 1)) for i in range(0, k, 4)]
    return loop, lambda a, b, h: tuple(c+u*a+v*b+w*h), len(best)*step*step


def near(solid, margin=4):
    """A cabeça só em volta de uma peça pequena."""
    return K.crop(raw(HEAD), K.bounds(solid), margin)


def pocket(name, solid):
    (CACHE/'rebaixos').mkdir(exist_ok=True)
    (CACHE/'rebaixos'/(name+'.pkl')).write_bytes(pickle.dumps(solid, -1))


CHUTE = (-9.0, 9.0), (-7.0, 2.0), (130.0, 169.0)          # bloco da garganta: entra por baixo e faz o fundo da boca


def throat():
    grow = lambda d: K.box([(a+b)/2 for a, b in CHUTE], [b-a-2*d for a, b in CHUTE])
    whole = raw(HEAD)
    chute = near(grow(0), 2.7)
    keep('garganta', K.minus(K.common(chute, grow(FIT)), K.crop(raw(SHIRT), CHUTE, 3.3)), 'vermelho_escuro')
    pocket('garganta', grow(0))
    tongue = raw('Língua')
    keep('lingua', K.minus(tongue, near(tongue)), 'vermelho_escuro')


def eased(solid, gap, x, y, z, seen):
    """Recua em `gap` mm a parede de fora das duas pontas de trás da arcada, só na parte escondida (faixas em joints.py).
    Depende só da posição: as duas cores continuam casadas."""
    def ramp(v, a, b):
        t = max(0.0, min(1.0, (v-a)/(b-a)))
        return t*t*(3-2*t)
    out = []
    for a, b, c in solid[0]:
        w = ramp(abs(a), *x)*ramp(b, *y)*ramp(c, *z[:2])*(1-ramp(c, *z[2:]))*(1-ramp(c+1.5*(b-13), *seen))
        out.append((a-math.copysign(gap*w, a), b, c))
    return out, solid[1]


def gums(name, gum, teeth, way):
    g, d = K.tidy(raw(gum)), K.tidy(raw(teeth))
    skull, ease = near(g), JOINTS['rails'][name].get('ease')
    rail, hollow = arch(g, skull, way, JOINTS['rails'][name]['limit'], JOINTS['rails'][name]['trim'])
    out = K.volume(*K.minus(rail, skull, g))               # o trilho não pode aparecer fora da gengiva
    print(f'{name}: trilho {K.volume(*rail):.1f} mm³, {out:.3f} mm³ à vista', flush=True)
    carved = K.minus(skull, hollow)
    white = [p for p in K.pieces(K.minus(d, carved)) if abs(K.volume(*p)) > 3]
    bead = K.minus(g, skull)
    both = K.plus(bead, rail)
    red = K.minus(both, d)                                 # o dente inteiro: cortar pelo dente já recortado daria faces coplanares
    print(f'{name}: gengiva à vista {K.volume(*bead):.1f}, com o trilho {K.volume(*both):.1f}, sem os dentes {K.volume(*red):.1f} mm³', flush=True)
    lost = [p for p in K.pieces(red) if abs(K.volume(*p)) < .02]
    print(f'{name}: {len(white)} dentes; {len(lost)} lascas vermelhas fora, {sum(abs(K.volume(*p)) for p in lost):.4f} mm³', flush=True)
    red, white = K.merge(*[p for p in K.pieces(red) if abs(K.volume(*p)) >= .02]), K.merge(*white)
    if ease:
        red, white = eased(red, **ease), eased(white, **ease)
    keep(name, red, 'vermelho_escuro')
    keep(name, white, 'branco')
    pocket(name, hollow)
    if ease:                                               # alívio na cabeça, escondido embaixo do último dente de cada lado, para onde a base dele recuou
        for side in (1, -1):
            a, b = (Vector((side*p[0], *p[1:])) for p in JOINTS['rails'][name]['relief_line'])
            pocket(f'{name}_alivio_{"DE"[side < 0]}', K.box((a+b)/2, (.8, .8, (b-a).length), K.frame(b-a)))


def eye(t):
    ball = raw('Olho '+t)
    ring = [Vector(p) for p in json.loads((CACHE/'meta.json').read_text(encoding='utf-8'))['iris']['Olho '+t]]
    axis = (sum(ring, Vector())/len(ring)-Vector([(a+b)/2 for a, b in K.bounds(ball)])).normalized()
    skull = near(ball)
    loop, to, area = window(ball, skull, axis)
    print(f'janela do olho {t}: {area:.1f} mm², olhar {tuple(round(k, 3) for k in axis)}', flush=True)
    hollow = K.extrude(grown(loop, FIT), -1.2-FIT, 3.2, to)
    plug = K.common(ball, K.extrude(grown(loop, -.03), -1.2, 9, to))
    keep('olho_'+t, K.minus(plug, K.minus(skull, hollow)), 'branco')
    pocket('olho_'+t, hollow)


def head():
    whole = raw(HEAD)
    body = K.minus(whole, K.crop(raw(SHIRT), K.bounds(whole)))
    for path in sorted((CACHE/'rebaixos').glob('*.pkl')):
        body = K.minus(body, pickle.loads(path.read_bytes()))
    parts = K.pieces(drill('cabeca', body))
    lost = [p for p in parts if abs(K.volume(*p)) < .02]    # lascas soltas entre o canal e o alívio da arcada
    print(f'cabeca: {len(lost)} lascas soltas fora, {sum(abs(K.volume(*p)) for p in lost):.5f} mm³', flush=True)
    keep('cabeca', K.merge(*[p for p in parts if abs(K.volume(*p)) >= .02]), 'cinza')


def shoes(sides):
    for t in sides:
        shoe = raw(f'chuteira_{t}_preto')
        around = K.tree(shoe)
        for color in ('branco', 'preto', 'vermelho'):
            v, f = raw(f'meiao_{t}_{color}')
            if color == 'branco':                          # o tornozelo entra na boca da chuteira: folga só no que ela esconde
                cx, cy = (sum(p[k] for p in v if p[2] < 28)/sum(1 for p in v if p[2] < 28) for k in (0, 1))
                out = []
                for p in v:
                    d = around.find_nearest(Vector(p))[3] if 27.001 < p[2] < 34 or p[2] <= 27.001 else 9
                    s = FIT*max(0.0, min(1.0, (.15-d)/.1))
                    r = math.hypot(p[0]-cx, p[1]-cy) or 1
                    out.append((p[0]-(p[0]-cx)/r*s, p[1]-(p[1]-cy)/r*s, p[2]) if s and r > 3 else p)
                v = out
            keep('meiao_'+t, drill('meiao_'+t, (v, f)), color)
        keep('chuteira_'+t, drill('chuteira_'+t, shoe), 'preto')


def pins():
    for p in JOINTS['pins']:
        a, b = Vector(p['from_mm']), Vector(p['to_mm'])
        keep(p['id'], K.box((a+b)/2, (p['size_mm'], p['size_mm'], p['pin_length_mm']), K.frame(b-a, p['hint'])), 'preto')


def write_stl(path, solid):
    import struct
    v = [struct.pack('<3f', *p) for p in solid[0]]
    flat = struct.pack('<3f', 0, 0, 0)                     # normal nula: o fatiador calcula pela ordem dos vértices
    data = bytearray(b'G3 mm'.ljust(80, b' ')+struct.pack('<I', len(solid[1])))
    for a, b, c in solid[1]:
        data += flat+v[a]+v[b]+v[c]+b'\0\0'
    path.write_bytes(data)


def reread(path):
    """Relê o STL como um fatiador: junta vértices iguais e confere se fecha."""
    data = path.read_bytes()
    count, index = int.from_bytes(data[80:84], 'little'), {}
    tris = [tuple(index.setdefault(data[84+50*i+12+12*k:84+50*i+24+12*k], len(index)) for k in range(3)) for i in range(count)]
    return count, K.unbalanced([t for t in tris if len(set(t)) == 3])


FIRST, STL, PRIVATE = ROOT/'fabrication/g3/stl', ROOT/'fabrication/g3/stl_v02', ROOT/'references/private/g3'


def export():
    """Um STL por peça e cor, nas coordenadas do projeto; o que leva o escudo não vai para o git. A pasta da v01 não é tocada:
    na stl_v02 ficam só as peças que mudaram."""
    STL.mkdir(parents=True, exist_ok=True)
    total, same = 0, 0
    for path in sorted((CACHE/'pecas').glob('*.pkl')):
        name = path.stem.replace('@qualquer', '').replace('@', '_').replace('antepé', 'antepe')+'.stl'
        solid = pickle.loads(path.read_bytes())
        write_stl(STL/name, solid)
        count, bad = reread(STL/name)
        total += (STL/name).stat().st_size
        if count != len(solid[1]) or bad:
            raise SystemExit(f'{name}: relido com {count} triângulos e {bad} arestas abertas')
        if (FIRST/name).is_file() and (FIRST/name).read_bytes() == (STL/name).read_bytes():
            (STL/name).unlink()
            same += 1
    print(f'{total/1e6:.0f} MB, todos fechados na releitura; {same} iguais aos da v01, mudaram: {sorted(p.name for p in STL.glob("*.stl"))}', flush=True)


def assemble():
    """blender/production/g3_v02.blend, sem a base; a base, que deriva do escudo, vai para references/private/g3/base.blend."""
    cmap = generator.load()
    meta = json.loads((CACHE/'meta.json').read_text(encoding='utf-8'))
    for base in (False, True):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        unit = bpy.context.scene.unit_settings
        unit.system, unit.scale_length, unit.length_unit = 'METRIC', .001, 'MILLIMETERS'
        for path in sorted((CACHE/'pecas').glob('*.pkl')):
            part, color = path.stem.split('@')
            if part.startswith('base') != base:
                continue
            v, f = pickle.loads(path.read_bytes())
            mesh = bpy.data.meshes.new(f'{part}_{color}')
            mesh.from_pydata(v, [], f)
            mesh.polygons.foreach_set('use_smooth', [True]*len(f))
            mesh.use_auto_smooth, mesh.auto_smooth_angle = True, math.radians(35)
            mesh.materials.append(generator.material('cinza' if color == 'qualquer' else color, cmap))
            o = bpy.data.objects.new(f'base_{color}' if base else f'{part}_{color}', mesh)
            o['peca'], o['cor'] = part, color
            if part.startswith('olho'):
                o['iris'] = json.dumps(meta['iris']['Olho '+part[-1]])
            group = 'Cupons' if part.startswith('cupom') else 'Pinos' if part.startswith('pino') else 'Peças'
            if group not in bpy.data.collections:
                bpy.context.scene.collection.children.link(bpy.data.collections.new(group))
            bpy.data.collections[group].objects.link(o)
            if group == 'Cupons':
                o.location.x = 120
                o.hide_render = True
        target = PRIVATE/'base.blend' if base else OUT
        if base and target.is_file():                      # a base não mudou desde a v01
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
        print(target.relative_to(ROOT), f'{target.stat().st_size/1e6:.0f} MB', flush=True)


if __name__ == '__main__':
    step = sys.argv[sys.argv.index('--')+1]
    if step in ('juntar', 'stl'):                          # versão aprovada não se regrava: mude OUT e STL para a próxima
        sys.path.append(str(ROOT/'scripts'))
        from protected_blend import safe_output
        safe_output(OUT)
    {'malhas': meshes, 'escudo': short_crest, 'tronco': torso, 'membro_D': lambda: limb('D'), 'membro_E': lambda: limb('E'), 'short': shorts, 'cabeca': head, 'garganta': throat,
     'arcada_sup': lambda: gums('arcada_superior', 'Gengiva superior', 'Dentes superiores', 1),
     'arcada_inf': lambda: gums('arcada_inferior', 'Gengiva inferior', 'Dentes inferiores', -1),
     'olhos': lambda: (eye('D'), eye('E')), 'pe_D': lambda: shoes('D'), 'pe_E': lambda: shoes('E'), 'pinos': pins, 'juntar': assemble, 'stl': export,
     'peito': lambda: slices(['tronco_5_peito']), 'vermelha': lambda: slices(['tronco_4_faixa_vermelha']), 'punhos': lambda: slices([n for n in SLICES if '@' in n]),
     'faixas': lambda: slices(['tronco_1_barra', 'tronco_2_faixa_preta', 'tronco_3_meio']),
     'plaquinha': lambda: plaque('plaquinha_peito', ['escudo_peito', 'estrela_peito_D', 'estrela_peito_E'])}[step]()
