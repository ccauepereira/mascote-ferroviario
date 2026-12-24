"""Olhos, gengivas, língua e dentes da V6, como objetos próprios fechados.

Tudo é construído no sistema da cabeça e levado ao BLEND por shape.to_world, que
aplica a assimetria (P6, P7) e a inclinação (P29). Reaproveita o tubo da V4.
"""
import importlib.util
import math
from pathlib import Path

from mathutils import Vector

import shape as S
from mesh import Field, chain, polygonize
from v02_field import ell

CAT = S.CAT


def _v4():
    spec = importlib.util.spec_from_file_location('sculpt_v04_mouth', Path(__file__).resolve().parents[1]/'sculpt_v04/mouth.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


M4 = _v4()
# Metade de cada arco em (x, y), do meio para a comissura.
ARCH = {'superior': [(0, 30.9), (3.5, 30.2), (7, 27.5), (9.8, 23.1), (11.6, 18.4), (12.5, 14.4), (12.8, 12.7)],
        'inferior': [(0, 21.4), (3.4, 20.9), (6.6, 19), (9.0, 16.2), (10.9, 12.9), (12.2, 9.8)]}
SINK = {'superior': .15, 'inferior': 0}
KEY = {'superior': 'upper', 'inferior': 'lower'}
_t = CAT.p('R-TEETH')
GUM_R, GUM_RZ = _t['gum_radius']


def sizes(which):
    """(meia base, meia espessura, altura) do meio ao canto, com P23."""
    rows = [list(r) for r in _t[KEY[which]]]
    if which == 'superior':
        rows[0][2] += CAT.t('P23')*CAT.p('P23')['extra']
    return rows


def wall(tree, x, y, up):
    mid = (S.LIP_LOWER(min(x, 15))[0]+S.LIP_UPPER(min(x, 15))[0])/2
    hit = tree.ray_cast(Vector((x+.011, y, mid)), Vector((0, 0, 1 if up else -1)), 12)[0]
    if hit is None:
        raise SystemExit(f'Sem parede da boca em x={x:.1f} y={y:.1f}')
    return hit.z


def arch(tree, which):
    """Eixo do cordão gengival, meia arcada: do meio à comissura."""
    plan = M4.dense(ARCH[which])
    z = [wall(tree, p.x, p.y, which == 'superior') for p in plan]
    for _ in range(4):
        z = [sum(z[abs(i+k) if i+k < len(z) else len(z)-1] for k in range(-6, 7))/13 for i in range(len(z))]
    return [Vector((p.x, p.y, h+SINK[which])) for p, h in zip(plan, z)]


def layout(half, which):
    """Posição de cada dente ao longo da meia arcada: [(s do centro, meia base)], comprimentos e folga."""
    steps = [0.0]
    for p, q in zip(half, half[1:]):
        steps.append(steps[-1]+(q-p).length)
    rows = sizes(which)
    gap = (steps[-1]-.3-2*sum(r[0] for r in rows))/(len(rows)-.5)
    s, spots = gap/2, []
    for r in rows:
        spots.append((s+r[0], r[0]))
        s += 2*r[0]+gap
    return spots, steps, gap


def gum(half, which):
    """Cordão gengival fino; com P22 ele recua no meio do dente e avança entre os vizinhos."""
    spots, steps, _ = layout(half, which)
    amp = CAT.t('P22')*CAT.p('P22')['amplitude']*(-1 if which == 'superior' else 1)
    waved = []
    for p, s in zip(half, steps):
        c, a = min(spots, key=lambda q: abs(q[0]-s)/q[1])
        u = min(1, abs(s-c)/a)
        waved.append(Vector((p.x, p.y, p.z+amp*(u*u-.45))))
    old = M4.GUM_R, M4.GUM_RZ
    M4.GUM_R, M4.GUM_RZ = GUM_R, GUM_RZ
    try:
        return M4.gum(waved)
    finally:
        M4.GUM_R, M4.GUM_RZ = old


def tooth(root, axis, along, a, b, height, taper):
    """Dente de lâmina larga: a face afina mais rápido que a espessura."""
    u = (along-axis*along.dot(axis)).normalized()
    v = axis.cross(u).normalized()
    length = GUM_RZ+height
    tip = root+axis*length
    ds = [height*q for q in (.015, .05, .11, .2, .32, .47, .64, .82, 1)]+[length]

    def half(d, m, power):
        return m*(1-(1-min(1, d/height))**taper[0])**power
    radii = [(half(d, a, taper[1]), half(d, b, taper[2])) for d in ds]
    verts, faces = M4.sweep([tip-axis*d for d in ds], [(u, v)]*len(ds), radii)
    verts[-2] = tip.copy()
    return verts, faces, tip


def teeth(half, which):
    """Todos os dentes de uma arcada numa malha, um sólido fechado por dente."""
    spots, steps, gap = layout(half, which)

    def at(s):
        i = next((i for i in range(1, len(steps)) if steps[i] >= s), len(steps)-1)
        t = (s-steps[i-1])/(steps[i]-steps[i-1])
        return half[i-1].lerp(half[i], t), (half[i]-half[i-1]).normalized()

    down = Vector((0, 0, -1 if which == 'superior' else 1))
    angle = math.radians(_t['outward_deg']-CAT.t('P23')*CAT.p('P23')['inward_deg'])
    verts, faces, info = [], [], []
    for n, ((s, _), (a, b, height)) in enumerate(zip(spots, sizes(which)), 1):
        p, t = at(s)
        for side, name in ((1, 'D'), (-1, 'E')):
            root = Vector((side*p.x, p.y, p.z))
            along = Vector((side*t.x, t.y, t.z))
            out = Vector((along.y, -along.x, 0)).normalized()*side
            if out.dot(Vector((root.x, root.y-6, 0))) < 0:
                out = -out
            up = (down-along*down.dot(along)).normalized()
            axis = (up*math.cos(angle)+out*math.sin(angle)).normalized()
            sink = .3*CAT.t('P22')               # a gengiva recortada recua no meio do dente
            root, height = root-axis*sink, height+sink
            vs, fs, tip = tooth(root, axis, along, a, b, height, _t['taper'][KEY[which]])
            base = len(verts)
            info.append({'dente': f'{which[0].upper()}{name}{n}', 'primeiro': base, 'vertices': len(vs),
                         'ponta': list(tip), 'raiz': list(root), 'altura': height})
            verts += vs
            faces += [tuple(i+base for i in f) for f in fs]
    return verts, faces, info, gap


def tongue():
    s = Field()
    s.add(ell((0, 8, 155.6), (7, 9, 2.6)))
    s.add(ell((0, 13, 155.6), (5.4, 4.6, 2.1)), 2)
    if CAT.t('P12'):
        s.add(ell(tuple(CAT.p('P12')['tip']), tuple(CAT.p('P12')['radii'])), 1.6, CAT.t('P12'))
    s.cut(chain([(0, 2, 159.2, .7), (0, 9, 159, .8), (0, 16, 159.4, .6)]), 1)
    return polygonize(s, (-9, -3, 151), (9, 22, 161), .5, 4)


def gaze_frame():
    """Olhar e eixos do disco da íris."""
    p = CAT.p('R-EYE')
    up = math.radians(p['gaze_up_deg'])
    gaze = Vector((p['gaze_x'], math.cos(up), math.sin(up))).normalized()
    side = gaze.cross(Vector((0, 0, 1))).normalized()
    return gaze, side, side.cross(gaze)


def iris_ring(n=72):
    """Contorno da íris sobre o globo, para o validador medir a cobertura da pálpebra."""
    p = CAT.p('R-EYE')
    r, iris = p['radius'], p['iris_radius']
    gaze, side, top = gaze_frame()
    c = Vector(p['center'])+gaze*math.sqrt(r*r-iris*iris)
    return [tuple(c+(side*math.cos(math.tau*i/n)+top*math.sin(math.tau*i/n))*iris) for i in range(n)]


def eye(segments=96):
    """Globo direito em anéis em volta do olhar: íris rebaixada, pupila funda e ponto de brilho."""
    p = CAT.p('R-EYE')
    r, iris, pupil = p['radius'], p['iris_radius'], p['pupil_radius']
    gaze, side, top = gaze_frame()
    glint, soft = CAT.t('P20')*CAT.p('P20')['radius'], .06
    gx, gz = CAT.p('P20')['offset']
    floor = math.sqrt(r*r-iris*iris)-p['iris_depth']

    def step(d):
        t = max(0, min(1, .5+d/(2*soft)))
        return t*t*(3-2*t)

    def height(u, v):
        """Altura ao longo do olhar no ponto (u, v) da vista frontal do globo."""
        q = math.hypot(u, v)
        ball = math.sqrt(max(0, r*r-q*q))
        h = ball+(floor-ball)*step(iris-q)
        h -= p['pupil_depth']*step(pupil-q)
        if glint:                                  # pino de topo plano, na altura do globo
            h += (math.sqrt(r*r-iris*iris)+.1-h)*step(glint+.45*(1-CAT.t('P20'))-math.hypot(u-gx, v-gz))
        return h
    q, radii = .1, []
    while q < iris+.4:
        radii.append(q)
        q += .06
    c = Vector(p['center'])
    rings = [[(rho*math.cos(math.tau*i/segments), rho*math.sin(math.tau*i/segments)) for i in range(segments)] for rho in radii]
    verts = [c+gaze*height(0, 0)]+[c+side*u+top*v+gaze*height(u, v) for ring in rings for u, v in ring]
    first = math.asin(radii[-1]/r)
    back = [first+(math.pi-first)*k/44 for k in range(1, 44)]
    for a in back:
        verts += [c+gaze*(r*math.cos(a))+(side*math.cos(math.tau*i/segments)+top*math.sin(math.tau*i/segments))*r*math.sin(a) for i in range(segments)]
    verts.append(c-gaze*r)
    n, last = len(radii)+len(back), len(verts)-1
    at = lambda k, i: 1+k*segments+i % segments
    faces = [(0, at(0, i), at(0, i+1)) for i in range(segments)]
    faces += [(at(k, i), at(k+1, i), at(k+1, i+1), at(k, i+1)) for k in range(n-1) for i in range(segments)]
    faces += [(at(n-1, i), last, at(n-1, i+1)) for i in range(segments)]
    if (side.cross(top)).dot(gaze) < 0:
        faces = [f[::-1] for f in faces]
    return [tuple(v) for v in verts], faces
