"""Cabeça da V6: o contorno aprovado da V5 mais as camadas de face_details.json.

As massas de base ficam aqui; posição, tamanho e intensidade de cada detalhe
vêm do catálogo. Unidade: mm. Sistema da cabeça = eixos do BLEND antes da
inclinação de P29; o pescoço fica nos eixos do BLEND. Cotas lidas por estimativa
na REF-002 e na REF-003.
"""
import importlib.util
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from catalog import Catalog
from mesh import BUMP, Field, chain, polygonize, smooth
from v02_field import ell, loft, plate, smax, spline


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE.parent/path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


V3 = _load('sculpt_v03_head', 'sculpt_v03/head.py')
CAT = Catalog()
LO, HI = (-24, -34, 139), (24, 42, 202)

# ------------------------------------------------------------ pose (P29)
_a = math.radians(CAT.p('P29')['angle_deg'])*CAT.t('P29')
_c, _s = math.cos(_a), math.sin(_a)
PY, PZ = CAT.p('P29')['pivot']


def bell(p, c, r):
    """1 no centro, 0 a partir de 2,2 r."""
    d = math.dist(p, c)/r
    return math.exp(-d*d) if d < 2.2 else 0.0


def _shift(x, y, z):
    """Assimetria proposital (P6 e P7), só no lado X+: quanto o ponto da cabeça sobe."""
    if x <= 0:
        return 0.0
    side = min(1, x/4)
    lip, brow = CAT.p('P6'), CAT.p('P7')
    up = CAT.t('P6')*lip['lift']*bell((x, y, z), lip['center'], lip['radius'])
    down = CAT.t('P7')*brow['drop']*bell((x, y, z), brow['center'], brow['radius'])
    return side*side*(3-2*side)*(up-down)


def untilt(x, y, z):
    """BLEND → cabeça, sem desfazer a assimetria."""
    y, z = y-PY, z-PZ
    return x, PY+y*_c-z*_s, PZ+z*_c+y*_s


def to_head(x, y, z):
    x, y, z = untilt(x, y, z)
    return x, y, z-_shift(x, y, z)


def tilt(x, y, z):
    """Cabeça → BLEND, só com a inclinação: os globos dos olhos não seguem P6 e P7."""
    y, z = y-PY, z-PZ
    return x, PY+y*_c+z*_s, PZ+z*_c-y*_s


def to_world(x, y, z, side=None):
    """Cabeça → BLEND. `side` força o lado da assimetria em pontos sobre X = 0."""
    return tilt(x, y, z+_shift(x if side is None else side*abs(x), y, z))


# ------------------------------------------------------------ boca
CORNER = (15.2, 9, 173.0)
UPPER = [(0, 33.2, 164.6), (4, 32.4, 164.8), (8, 29, 165.9), (11, 23.5, 167.6), (13.2, 17.5, 169.8),
         (14.5, 12.5, 171.6), CORNER]
LOWER = [(0, 23.55, 153.7), (4, 22.9, 154.2), (7.2, 20.6, 155.8), (10, 17.2, 158.4), (12.3, 13.7, 162.6),
         (14.1, 10.8, 167.6), CORNER]
_wave = CAT.t('P21')*CAT.p('P21')['amplitude']
UPPER = [(x, y, z+_wave*(math.cos(x/8*math.tau)-1)*.5*(-1) if x <= 8 else z) for x, y, z in UPPER]


def table(pairs):
    """Tabela densa de uma spline: f(a) devolve o valor e a inclinação."""
    pts = spline(sorted(pairs), 8)
    segs = [(a[0], b[0], a[1], (b[1]-a[1])/((b[0]-a[0]) or 1e-9)) for a, b in zip(pts, pts[1:])]

    def exact(v):
        for a, b, z, s in segs:
            if v <= b:
                break
        return z+(v-a)*s, s
    first, step = pts[0][0], .02
    cells = [exact(first+(i+.5)*step) for i in range(int((pts[-1][0]-first)/step)+1)]

    def f(v):
        i = min(len(cells)-1, max(0, int((v-first)/step)))
        z, s = cells[i]
        return z+(v-first-(i+.5)*step)*s, s
    return f


LIP_UPPER = table([(p[0], p[2]) for p in UPPER])       # z em função de |x|: vista de frente
LIP_LOWER = table([(p[0], p[2]) for p in LOWER])


def lip_sheet(points, front):
    """Altura do lábio em planta: (|x|, y) → (z, 1/inclinação), em tabela bilinear.

    Fora da linha do lábio vale o ponto mais próximo dela, então a bochecha é cortada
    na mesma altura vista de frente e de perfil; por dentro vale a curva frontal.
    """
    pts = spline(points, 10)
    step, nx, ny = .25, 96, 168

    def exact(x, y):
        best = None
        for a, b in zip(pts, pts[1:]):
            vx, vy = b[0]-a[0], b[1]-a[1]
            t = max(0, min(1, ((x-a[0])*vx+(y-a[1])*vy)/((vx*vx+vy*vy) or 1e-9)))
            dx, dy = x-a[0]-t*vx, y-a[1]-t*vy
            d = math.hypot(dx, dy)
            if best is None or d < best[0]:
                rise = (b[2]-a[2])/(math.hypot(vx, vy) or 1e-9)
                best = d, a[2]+t*(b[2]-a[2]), rise, vx*dy-vy*dx
        d, z, rise, cross = best
        w = max(0, min(1, (d-.6)/2.4)) if cross < 0 else 0        # a curva vai do meio ao canto: dentro é à direita
        w *= w*(3-2*w)
        fz, fs = front(min(x, CORNER[0]))
        return z+(fz-z)*w, 1/math.sqrt(1+(rise+(fs-rise)*w)**2)
    grid = [[exact(i*step, j*step) for j in range(ny)] for i in range(nx)]

    def f(x, y):
        u, v = min(nx-1.001, x/step), max(0, min(ny-1.001, y/step))
        i, j = int(u), int(v)
        u, v = u-i, v-j
        (a, p), (b, q), (c, r), (d, t) = grid[i][j], grid[i+1][j], grid[i][j+1], grid[i+1][j+1]
        k, l, m, n = (1-u)*(1-v), u*(1-v), (1-u)*v, u*v
        return a*k+b*l+c*m+d*n, p*k+q*l+r*m+t*n
    return f


SHEET_UPPER, SHEET_LOWER = lip_sheet(UPPER, LIP_UPPER), lip_sheet(LOWER, LIP_LOWER)


def gape(x, y, z):
    """Abertura da boca, entre os dois lábios."""
    (zu, nu), (zl, nl) = SHEET_UPPER(x, y), SHEET_LOWER(x, y)
    # No canto a fresta fica mais fina que a malha: fecha ali, em vez de sair rasgada
    close = .4*math.exp(-((y-CORNER[1])**2+(z-CORNER[2])**2)/6)
    return smax(smax((z-zu)*nu, (zl-z)*nl, .5)+close, 5-y, 1.5)


# ------------------------------------------------------------ barriga branca (P1)
BORDER = spline([(z, y) for y, z in reversed(CAT.p('P1')['side'])], 8)
_plan = spline(LOWER, 6)


def border(y, z):
    """Distância à divisa vista de perfil: positiva para a frente."""
    for (a, ya), (b, yb) in zip(BORDER, BORDER[1:]):
        if z <= b:
            break
    m = (yb-ya)/(b-a)
    return (y-ya-m*(min(z, BORDER[-1][0])-a))/math.sqrt(1+m*m)


def belly(x, y, z):
    """Positivo na zona branca: queixo e garganta, à frente da divisa e fora da boca."""
    x = abs(x)
    d = border(y, z)
    top = (SHEET_UPPER(x, y)[0]+SHEET_LOWER(x, y)[0])/2-z
    if min(d, top) < -1:
        return min(d, top)
    floor = 152.5+.025*x*x+1.0*max(0, x-8)-z      # abaixo do piso da boca
    if y < CORNER[1]:                             # atrás da comissura a pele está dos lados
        return min(d, top, max(x-15, floor))
    best = None                                   # para dentro da linha do lábio de baixo, em planta
    for a, b in zip(_plan, _plan[1:]):
        vx, vy = b[0]-a[0], b[1]-a[1]
        t = max(0, min(1, ((x-a[0])*vx+(y-a[1])*vy)/(vx*vx+vy*vy)))
        dx, dy = x-a[0]-t*vx, y-a[1]-t*vy
        q = math.hypot(dx, dy)
        if best is None or q < abs(best):
            best = q if vx*dy-vy*dx < 0 else -q
    return min(d, top, max(.8-best, floor))


def border_groove(x, y, z):
    p = CAT.p('P1')
    q = border(y, z)/(p['groove_width']/1.665)
    if abs(q) > 2.5:
        return 0.0
    fade = max(0, min(1, (171.5-z)/3))
    return -p['groove_depth']*fade*math.exp(-q*q)


# ------------------------------------------------------------ olho
_eye = CAT.p('R-EYE')
EYE, EYE_R = tuple(_eye['center']), _eye['radius']
_low = _eye['lower_lid']['drop']-CAT.t('P30')*CAT.p('P30')['raise']


def upper_lid(x, y, z):
    """Negativo do lado coberto pela pálpebra de cima. O plano passa perto do centro do globo."""
    m, h = _eye['upper_lid']['slope'], _eye['upper_lid']['rise']/EYE_R
    return -(z-EYE[2]-m*(x-EYE[0])-h*(y-EYE[1]))/math.sqrt(1+m*m+h*h)


def lower_lid(x, y, z):
    m, h = _eye['lower_lid']['slope'], -_low/EYE_R
    return (z-EYE[2]-m*(x-EYE[0])-h*(y-EYE[1]))/math.sqrt(1+m*m+h*h)


def bounded(f, center, radius):
    f.bound = (*center, radius)
    return f


def lid(plane, thickness):
    """Casca de pálpebra: segue o globo e termina em borda curta."""
    def f(x, y, z):
        r = math.dist((x, y, z), EYE)
        return smax(smax(r-EYE_R-thickness, plane(x, y, z), .7), EYE_R-1-r, .2)
    return bounded(f, EYE, EYE_R+thickness)


# ------------------------------------------------------------ nadadeira
def fin(top):
    """Nadadeira da V3, encurtada para a ponta parar em Z = 200 depois da inclinação."""
    lead = CAT.t('P16')*CAT.p('P16')['lead']
    base = 186.0
    k = (top-base)/(200.3-base)
    low = lambda z: base+(z-base)*k if z > base else z
    poly = [(y, low(z)) for y, z in spline(V3.FIN_EDGE, 3)]+V3.FIN_ROOT
    outline = plate(poly, lambda y, z: 99)
    front = [(y, low(z)) for y, z in spline(V3.FIN_EDGE[:6], 4)]

    def f(x, y, z):
        if x > 8:
            return x-4.3
        d = outline(0, y, z)
        e = max(0, min(1, -d/2.4))
        half = 4.3-2.5*max(0, min(1, (z-183)/13))-3.5*max(0, min(1, (187-z)/14))
        near = min(math.hypot(y-a, z-b) for a, b in front) if lead else 9
        half = max(half, 1.9)*(.36+.64*math.sqrt(e*(2-e)))+lead*math.exp(-((near-1.6)/1.5)**2)
        return smax(d, x-half, .8)
    return bounded(f, (0, -11, 184), 27)


def fin_top():
    """Altura da ponta, no sistema da cabeça, que cai em Z = 200 no BLEND."""
    return min((200-PZ+(y-PY)*_s)/_c+PZ for y in (-20.5, -24))


# ------------------------------------------------------------ relevos do catálogo
DIRECTION = {'front': (0, 1, 0), 'side': (1, 0, 0), 'top': (0, 0, 1), 'below': (0, 0, -1), 'back': (0, -1, 0)}
LIFT = {'front': lambda u, v: (u, 0, v), 'back': lambda u, v: (u, 0, v), 'side': lambda u, v: (0, u, v),
        'top': lambda u, v: (u, v, 0), 'below': lambda u, v: (u, v, 0)}
START = {'front': 44, 'side': 26, 'top': 204, 'below': -140, 'back': 40}


def project(f, view, u, v):
    """Ponto da superfície visto de `view` na posição (u, v)."""
    d, p, s = DIRECTION[view], LIFT[view](u, v), START[view]
    at = lambda s: f(*(a+b*s for a, b in zip(p, d)))
    while (gap := at(s)) > 0:
        s -= max(.4, gap*.5)                       # passo longo longe da pele, curto perto dela
        if s < START[view]-75:
            raise SystemExit(f'Relevo fora da malha: {view} {u:.1f}, {v:.1f}')
    lo, hi = s, s+1.2
    for _ in range(12):
        m = (lo+hi)/2
        lo, hi = (m, hi) if at(m) <= 0 else (lo, m)
    return tuple(a+b*lo for a, b in zip(p, d))


def line(points, depth, width, fade, shoulder):
    """Sulco (depth > 0) ou nervura (< 0) de seção gaussiana; `width` é a largura a meia altura."""
    w = width/1.665
    lengths = [0]
    for a, b in zip(points, points[1:]):
        lengths.append(lengths[-1]+math.dist(a, b))
    total = lengths[-1]
    middle = points[0][0] < .3                     # começa no plano de simetria: sem afinar ali
    segs = [(a, tuple(q-p for p, q in zip(a, b)), (l1-l0)**2 or 1e-9, l0, l1-l0)
            for a, b, l0, l1 in zip(points, points[1:], lengths, lengths[1:])]
    center = tuple(sum(p[i] for p in points)/len(points) for i in range(3))
    reach = 3*w+(1.6*width if shoulder else 0)
    radius = max(math.dist(center, p) for p in points)+reach
    return _stroke(segs, (*center, radius), depth, width, w, shoulder, fade, total, middle, reach)


def _stroke(segs, bound, depth, width, w, shoulder, fade, total, middle, reach):
    def f(x, y, z):
        best, at = 1e9, 0
        for a, v, vv, l0, length in segs:
            px, py, pz = x-a[0], y-a[1], z-a[2]
            t = max(0, min(1, (px*v[0]+py*v[1]+pz*v[2])/vv))
            d = (px-t*v[0])**2+(py-t*v[1])**2+(pz-t*v[2])**2
            if d < best:
                best, at = d, l0+t*length
        d = math.sqrt(best)
        if d > reach:
            return 0.0
        e = min(1, ((total-at) if middle else min(at, total-at))/fade+.12)
        e = e*e*(3-2*e)
        return -depth*e*(math.exp(-(d/w)**2)-shoulder*math.exp(-((d-1.6*width)/(1.1*w))**2))

    def clip(p, r):
        ds = []
        for a, v, vv, _, _ in segs:
            q = [p[i]-a[i] for i in range(3)]
            t = max(0, min(1, sum(q[i]*v[i] for i in range(3))/vv))
            ds.append(math.sqrt(sum((q[i]-t*v[i])**2 for i in range(3))))
        top = min(ds)+2*r
        return _stroke([g for g, d in zip(segs, ds) if d <= top], bound, depth, width, w, shoulder, fade, total, middle, reach)
    f.bound, f.clip = bound, clip
    return f


def dot(p, depth, radius, soft=False):
    def f(x, y, z):
        d = math.dist((x, y, z), p)/radius
        return -depth*math.exp(-d**(2 if soft else 4)) if d < 2.2 else 0.0
    return bounded(f, p, radius*2.2)


def reliefs(field):
    """Relevos do catálogo, assentados na superfície lisa de `field` (sistema da cabeça ou do pescoço)."""
    calm = Field(field.pose)
    calm.ops = list(field.ops)
    made = []
    for key, t, op in CAT.operations('relief'):
        neck = op.get('space') == 'neck'
        surface = calm if neck else (lambda x, y, z: calm(*to_world(-x, y, z)))
        if op['op'] == 'dots':
            pts = [project(surface, op['view'], u, v) for u, v in op['points']]
            for p in pts:
                p = p if neck else (abs(p[0]), p[1], p[2])
                made.append((key, t, neck, [p], dot(p, op['depth'], op['radius'], op.get('soft'))))
        else:
            path = spline([tuple(p) for p in op['path']], 5)
            pts = [project(surface, op['view'], u, v) for u, v in path]
            sign = 1 if op['op'] == 'groove' else -1
            made.append((key, t, neck, pts, line(pts, sign*op['depth'], op['width'], op['fade'], op['shoulder'])))
    return made


SHAPES = {'chain': lambda o: chain([tuple(p) for p in o['points']]),
          'ellipsoid': lambda o: bounded(ell(tuple(o['center']), tuple(o['radii']), o.get('rotation')),
                                         tuple(o['center']), max(o['radii']))}


def masses(s, stage):
    for s.label, t, o in CAT.operations(stage):
        f, neck = SHAPES[o['shape']](o), o['space'] == 'neck'
        (s.add if o['op'] == 'add' else s.cut)(f, o['k'], t, neck)
    s.label = None


def new_head():
    s = Field(to_head)
    # Crânio em ovo: estreito em cima, cheio atrás
    s.add(ell((0, -3, 176.6), (14.6, 21, 13.8)))
    s.add(ell((0, -7, 171.5), (16.6, 16.6, 15)), 4)
    s.add(ell((0, 6, 181.8), (11.6, 13, 8.6)), 4)
    s.add(ell((8.3, 10, 178.4), (6.6, 9.6, 7)), 3)
    s.add(ell((10.5, 1.5, 169.6), (8.0, 12.2, 9.4)), 4.5)
    s.keep(V3.skull_cap, 5)
    # Pescoço: coluna larga e reta até a gola, recuada atrás da mandíbula
    s.add(loft([(139, -7.5, 17.8, 12.6), (148, -7.5, 19.3, 12.8), (156, -7.6, 19.7, 13), (164, -8, 19.2, 13.8),
                (170, -8.4, 17.2, 14.6), (176, -9, 13, 13.4), (182, -9, 8, 9)]), 2.2, neck=True)
    # Focinho: ponte, bulbo redondo e a almofada da maxila
    s.add(chain([(0, 16, 180.6, 5.2), (0, 25.5, 175.8, 4.7), (0, 31.5, 173.4, 4.2)]), 3)
    s.add(ell((0, 33.2, 172), (7.7, 6.6, 4.6)), 2.4)
    s.add(ell((0, 23, 170.2), (10.8, 10.2, 5.4)), 2.4)
    s.add(ell((0, 30, 169), (7.8, 6, 3.9)), 2.6)
    s.add(chain([(0, 28.4, 168.4, 4), (6, 26.4, 169.6, 4.4), (10.2, 20.2, 171.6, 4.4),
                 (13, 13, 173.4, 4.2), (14.4, 6, 174.8, 3.8)]), 2.6)
    if CAT.t('P15'):                               # plano superior da ponte
        trim, fall = CAT.p('P15')['trim'], (175.8+4.7-180.6-5.2)/9.5
        length = math.sqrt(1+fall*fall)

        def roof(x, y, z):
            """Fatia acima do plano da ponte, só entre a testa e o bulbo."""
            return smax((185.8+fall*(y-16)-trim-z)/length, max(x-7, 23-y, y-31), 2.4)
        s.label = 'P15'
        s.cut(bounded(roof, (0, 26, 182), 14), CAT.p('P15')['k'], CAT.t('P15'))
        s.label = None
    # Mandíbula curta: corpo, assoalho que sobe atrás do queixo e queixo redondo
    s.add(chain([(0, 17.7, 153.9, 3.9), (5.6, 16.9, 154.5, 3.9), (9.6, 13.8, 157.2, 3.9),
                 (12.4, 10.4, 161.8, 3.9), (14.1, 7, 167.2, 3.9), (14.8, 4.5, 172.6, 3.5)]), 1.6)
    s.add(ell((0, 9, 156.4), (9.6, 10, 4.6)), 2)
    s.add(ell((0, 18.6, 153.5), (6.4, 5.3, 4.1)), 2.2)
    s.add(ell((11.6, 4.2, 165.4), (5.4, 7.4, 7)), 2.4)
    masses(s, 'mass')
    # Boca
    s.cut(gape, .6)
    s.cut(ell((0, 13, 161), (9.8, 13, 7.6)), 1.5)
    s.add(chain([(0, 11.6, 152.8, 2.3), (4.6, 11.2, 153.6, 2.3), (7.4, 8.6, 156.6, 2.4), (9.4, 6.6, 159.4, 2.4), (11.6, 6, 161, 2.2)]), .8)   # piso, acima da curva do queixo
    # Lábios: bordas finas que se encontram na comissura
    up, lo = CAT.p('R-SMILE')['upper_lip_radius'], CAT.p('R-SMILE')['lower_lip_radius']
    ramp = lambda r, i: r[0]+(r[1]-r[0])*i/6
    s.add(chain([(x, y-ramp(up, i)*.8, z+ramp(up, i)*.9, ramp(up, i)) for i, (x, y, z) in enumerate(UPPER)]), .9)
    s.add(chain([(x, y-ramp(lo, i)*.75, z-ramp(lo, i)*.9, ramp(lo, i)) for i, (x, y, z) in enumerate(LOWER)]), .8)
    # Órbita, pálpebras e bolsa
    s.cut(ell((EYE[0], EYE[1]+3.6, EYE[2]), tuple(_eye['orbit'])), .8)
    s.cut(ell(EYE, (EYE_R-.25,)*3), .3)
    s.add(lid(upper_lid, _eye['lid_thickness']), .5)
    s.add(lid(lower_lid, _eye['lid_thickness']), .5)
    if CAT.t('P4'):
        r, off, ring = CAT.p('P4')['radius'], CAT.p('P4')['offset'], []
        for i in range(11):                        # arco abaixo da pálpebra, do canto de dentro ao de fora
            a = math.radians(205+i*12.5)
            dx, dz = math.cos(a), math.sin(a)*.86
            size = EYE_R+off
            deep = math.sqrt(max(.1, 1-(dx*dx+dz*dz)*.62))
            ring.append((EYE[0]+size*dx*.86, EYE[1]+size*deep*.78+CAT.p('P4')['push']*(1-(i/5-1)**2)-1.5*abs(i/5-1)**10, EYE[2]+.4+size*dz*.8, r*(.35+.65*math.sin(math.pi*i/10))))
        s.label = 'P4'
        s.add(chain(ring, 4), .8, CAT.t('P4'))
        s.label = None
    pad = CAT.p('R-BROW')
    s.add(chain([tuple(p) for p in pad['bone']]), pad['bone_k'], CAT.t('R-BROW'))
    m = _eye['upper_lid']['slope']
    edge, slant = EYE[2]+_eye['upper_lid']['rise']+pad['edge_gap'], math.sqrt(1+m*m)

    def placa(slab):
        """Placa com a face de baixo cortada rente à pálpebra: borda dura."""
        def f(x, y, z):
            return smax(slab(x, y, z), (edge+m*(x-EYE[0])-z)/slant, .5)
        f.bound, f.clip = slab.bound, lambda p, r: placa(slab.clip(p, r))
        return f
    s.add(placa(chain([tuple(p) for p in pad['pad']])), pad['k'], CAT.t('R-BROW'))
    masses(s, 'face')
    s.add(fin(fin_top()), 2.4)
    # Narinas
    n, wide = CAT.p('R-SNOUT'), CAT.t('P28')*CAT.p('P28')['grow']
    on_face = lambda x, z: project(lambda a, b, c: s(*to_world(-a, b, c)), 'front', x, z)
    holes = [(*on_face(x, z), r*(1+wide)) for (x, z), r in zip(n['nostril'], n['nostril_radius'])]
    if CAT.t('P28'):
        (x0, y0, z0, _), (x1, y1, z1, r1) = holes
        c, ux, uz = ((x0+x1)/2, (z0+z1)/2), (x0-x1)/2, (z0-z1)/2
        size = math.hypot(ux, uz)
        rim = []
        for i in range(13):
            a = math.tau*i/12
            u, v = math.cos(a)*(size+r1+.45)/size, math.sin(a)*(r1+.45)/size
            x, z = c[0]+ux*u-uz*v, c[1]+uz*u+ux*v
            rim.append((*on_face(x, z), CAT.p('P28')['rim']))
        s.label = 'P28'
        s.add(chain([(x, y-.15, z, r) for x, y, z, r in rim], 3), .7, CAT.t('P28'))
        s.label = None
    sink = n['nostril_sink']
    s.cut(chain([(x, y-sink, z, r) for x, y, z, r in holes]), .7)
    if CAT.t('P27'):
        s.label = 'P27'
        s.add(collar_roll(s), .8, CAT.t('P27'), neck=True)
    lines = reliefs(s)
    if CAT.t('P1'):
        s.label = 'P1'
        s.bump(bounded(border_groove, (0, 5, 158), 30), CAT.t('P1'))
    for s.label, t, neck, _, f in lines:
        s.bump(f, t, neck)
    return s


# Altura da gola da V5 por azimute (graus a partir da frente), medida na camisa.
COLLAR = [(40, 151.2), (55, 153.2), (70, 156.4), (85, 159.6), (100, 161), (120, 160.4), (150, 159.4), (180, 160)]


def collar_roll(s):
    """P27: rolo de pele logo acima da gola, sem tocar na camisa."""
    p, pts = CAT.p('P27'), []
    for a, z in COLLAR:
        z += p['lift']
        dx, dy = math.sin(math.radians(a)), math.cos(math.radians(a))
        r = 30.0
        while s(-dx*r, -7.6+dy*r, z) > 0:
            r -= .1
        r -= p['radius']-p['out']
        pts.append((dx*r, -7.6+dy*r, z, p['radius']*(.5 if a == 40 else 1)))
    return chain(pts)


def build(h=.4, relax=5, workers=6):
    verts, faces = polygonize(new_head(), LO, HI, h, relax, workers)

    def on_fin(x, y, z):                    # a lâmina cruza a grade quase de raspão e sai em degraus
        x, y, z = to_head(x, y, z)
        return z > 187.5 and abs(x) < 5.5 and y < 4
    smooth(verts, faces, 25, on_fin)
    top = max(p[2] for p in verts)
    if abs(top-200) > .6:
        raise SystemExit(f'Ponta da nadadeira em Z {top:.2f}: ajuste fin_top()')
    for p in verts:                         # acerto fino do topo em Z = 200
        if p[2] > 194:
            p[2] += (200-top)*(p[2]-194)/(top-194)
    return verts, faces
