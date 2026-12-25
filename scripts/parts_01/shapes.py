"""Forma da chuteira e do meião (lado D; o E é o espelho). Campos implícitos sobre as peças da V7.

Sistema local da chuteira: a = ao longo do pé (0 no centro do calcanhar, 23,5 no centro da biqueira),
b = lateral (positivo para fora), z global.
"""
import math

import common as C
import body
from body import HEEL, TOE, ell, loft
from mesh import Field, _tube, chain

SEAT = .6                                   # rebaixo da base; a sola desce isso abaixo de Z 12
SOLE = 12.0
LONG = math.dist(HEEL, TOE)
UA = ((TOE[0]-HEEL[0])/LONG, (TOE[1]-HEEL[1])/LONG)
UB = (UA[1], -UA[0])
STRIPES = (3.0, 5.1, 6.4, 8.4)              # distância à borda de cima: preta 3,0–5,1; vermelha 6,4–8,4 (REF-002/003)
CUFF = 9.5                                  # altura do punho dobrado
RIBS = {'punho': 40, 'perna': 20}
RIB, CUFF_UP = .58, .72
GROOVE = .3                                 # sulco de divisa: largura e profundidade
TOP = C.interfaces()['right_sock_top']
ANKLE = C.interfaces()['right_ankle']


def world(a, b, z):
    return HEEL[0]+a*UA[0]+b*UB[0], HEEL[1]+a*UA[1]+b*UB[1], z


def local(x, y):
    x, y = x-HEEL[0], y-HEEL[1]
    return x*UA[0]+y*UA[1], x*UB[0]+y*UB[1]


def step(lo, hi, v):
    t = max(0, min(1, (v-lo)/(hi-lo)))
    return t*t*(3-2*t)


class Stroke:
    """Relevo de seção arredondada ao longo de uma linha pousada na superfície."""

    def __init__(self, tube, width, height):
        self.tube, self.r, self.h = tube, width/2, height
        self.bound = (*tube.bound[:3], tube.bound[3]+width)

    def __call__(self, x, y, z):
        q = (self.tube(x, y, z)/self.r)**2
        return self.h*(1-q) if q < 1 else 0.0

    def clip(self, p, r):
        return Stroke(self.tube.clip(p, r), 2*self.r, self.h)


LOOP = C.sole_loop()
CELL, FROM = .25, (14.0, -19.0)


def _table():
    """Distância exata ao contorno em cada nó da grade de 0,25 mm; longe dele basta o sinal e um valor grande."""
    segs = [(a[0], a[1], b[0]-a[0], b[1]-a[1], (b[0]-a[0])**2+(b[1]-a[1])**2) for a, b in zip(LOOP, LOOP[1:]+LOOP[:1])]
    rows = []
    for j in range(ROWS_Y):
        y, row = FROM[1]+j*CELL, []
        for i in range(ROWS_X):
            x, best, odd = FROM[0]+i*CELL, 1e9, False
            for ax, ay, vx, vy, vv in segs:
                px, py = x-ax, y-ay
                t = (px*vx+py*vy)/vv
                t = 0.0 if t < 0 else 1.0 if t > 1 else t
                qx, qy = px-t*vx, py-t*vy
                d = qx*qx+qy*qy
                if d < best:
                    best = d
                if (ay > y) != (ay+vy > y) and px < vx*py/vy:
                    odd = not odd
            row.append(-math.sqrt(best) if odd else math.sqrt(best))
        rows.append(row)
    return rows


ROWS_X, ROWS_Y = 134, 186
_grid = []


def sole_edge(x, y):
    """Distância em planta ao contorno de left/right_sole (tabela bilinear da distância exata)."""
    if not _grid:
        _grid.extend(_table())
    u = min(max((x-FROM[0])/CELL, 0), ROWS_X-1.001)
    v = min(max((y-FROM[1])/CELL, 0), ROWS_Y-1.001)
    i, j = int(u), int(v)
    u, v = u-i, v-j
    a, b = _grid[j], _grid[j+1]
    return (a[i]*(1-u)+a[i+1]*u)*(1-v)+(b[i]*(1-u)+b[i+1]*u)*v


def sole_top(a):
    return 14.6+.35*step(12, 28, a)+.2*step(2, -7, a)


RIM = [(-20, 30.2), (-5.5, 30), (-2, 29), (3, 28.3), (6.5, 28.9), (9, 30), (40, 30)]


def rim(a):
    for (p, u), (q, v) in zip(RIM, RIM[1:]):
        if a <= q:
            t = (max(a, p)-p)/(q-p)
            return u+(v-u)*t*t*(3-2*t)
    return RIM[-1][1]


def upper():
    """Cabedal liso, sem costuras nem cadarço."""
    s = Field()
    row = lambda *pts: chain([(*world(a, 0, z), r) for a, z, r in pts], 3)
    last = row((0, 17.6, 7.7), (6, 17.6, 7.2), (10, 17.2, 7), (14.5, 16.7, 7.25), (19, 16.1, 7.65), (23.4, 15.9, 7.95))

    def low(x, y, z):                        # biqueira mais baixa que larga
        k = 1+.2*step(6, 18, local(x, y)[0])
        return last(x, y, 16+(z-16)*k if z > 16 else z)
    low.bound = last.bound
    s.add(low)
    s.add(row((8.5, 24.6, 5.7), (12.5, 21.6, 6.2), (17.4, 17.9, 6.3), (22, 15.9, 5.9)), 2.2)
    s.add(loft([(17, 17.7, 32.4, -14.6, 3), (22, 17.7, 32, -14.5, 3.4), (26, 17.6, 31.7, -14, 3.6), (30.4, 17.5, 31.6, -13.6, 3.6)], 2.4), 1.6)
    s.keep(lambda x, y, z: z-rim(local(x, y)[0]), .9)
    return s


def side(field, a, turn):
    """Ponto da superfície saindo do miolo do pé: turn em graus, 0 para cima e 90 para fora."""
    t = math.radians(turn)
    at = lambda r: world(a, r*math.sin(t), 17+r*math.cos(t))
    return _root(field, at, 3, 20)


def above(field, a, b):
    """Ponto da superfície vindo de cima."""
    return _root(field, lambda r: world(a, b, 40-r), 25, 2)


def _root(field, at, r0, r1):
    n = 50
    last = r0
    for i in range(n+1):
        r = r0+(r1-r0)*i/n
        if field(*at(r)) > 0:
            lo, hi = last, r
            for _ in range(14):
                m = (lo+hi)/2
                lo, hi = (lo, m) if field(*at(m)) > 0 else (m, hi)
            return at((lo+hi)/2)
        last = r
    raise ValueError('linha fora da superfície')


def fine(points, n=4):
    """Pontos intermediários no plano de controle, antes de pousar na superfície."""
    from v02_field import spline
    return spline([tuple(map(float, p)) for p in points], n)


def ankle_plug():
    """Superfície do meião, sem canelado, dentro da boca da chuteira."""
    s = Field()
    s.add(loft(body.SOCK, 2.25))
    return s


ROWS = [11.3+1.85*i for i in range(6)]       # 6 pares de ilhoses, 5 cruzamentos
SEAM_W, SEAM_D = 1.3, 1.2                    # alvo do campo; na malha ficam ≥ 0,8 × 0,5


def shoe(parts=None):
    """Campo completo; `parts` recebe as linhas de detalhe para medição."""
    parts = {} if parts is None else parts
    s = upper()
    # acolchoado em volta da boca
    plug, ring = ankle_plug(), []
    cx, cy = ANKLE['position_mm'][:2]
    for i in range(29):
        t = 2*math.pi*i/28
        lo, hi = 3.0, 12.0
        dx, dy = math.cos(t), math.sin(t)
        for _ in range(30):
            m = (lo+hi)/2
            lo, hi = (m, hi) if plug(cx+m*dx, cy+m*dy, 28.5) < 0 else (lo, m)
        x, y = cx+(lo+.95)*dx, cy+(lo+.95)*dy
        ring.append((x, y, rim(local(x, y)[0])-1.0, 1.15))
    s.add(chain(ring, 1), 1.3)
    # lingueta: sai de baixo do cadarço e passa da boca
    tongue = chain([(*world(13.5, 0, 25.4), 1.6), (*world(11.2, 0, 28), 1.6), (*world(9.75, 0, 30.4), 1.45), (*world(9.6, 0, 31.6), 1.2)], 3)

    def wide(x, y, z):
        a, b = local(x, y)
        b = math.copysign(max(0, abs(b)-2.5), b)
        return tongue(*world(a, b, z))
    wide.bound = (*tongue.bound[:3], tongue.bound[3]+2.6)
    s.add(wide, .5)
    skin = Field()
    skin.ops, skin.tags = list(s.ops), list(s.tags)
    parts['pele'] = skin

    def counter(x, y, z):                    # reforço do calcanhar
        a, _ = local(x, y)
        edge = 5.2-(z-15)*.62 if z < 24 else -.38
        return .55*step(.35, -.35, a-edge)*step(14, 14.8, z)*step(27.4, 26.4, z)
    counter.bound = (*world(-2, 0, 21), 13)
    s.bump(counter)
    seams = {'contraforte': [[side(skin, a, k*t) for a, t in fine([(5.7, 101), (4.6, 88), (2.2, 66), (-.45, 43)])] for k in (1, -1)],
             'biqueira': [[side(skin, a, t) for a, t in fine([(18.3, 104), (19.2, 88), (21.6, 60), (23.8, 28), (24.6, 0), (23.8, -28), (21.6, -60), (19.2, -88), (18.3, -104)])]],
             'lateral': [[side(skin, a, k*t) for a, t in fine([(16.4, 53), (14.2, 72), (12, 90), (11, 103)])] for k in (1, -1)],
             'gáspea': [[above(skin, a, b) for a, b in fine([(8.1, 5), (9.6, 5.6), (12, 5.6), (16, 5.3), (19.6, 4.4), (21.7, 2.4), (22.1, 0), (21.7, -2.4),
                                                             (19.6, -4.4), (16, -5.3), (12, -5.6), (9.6, -5.6), (8.1, -5)])]]}
    parts['costuras'] = seams
    for group in seams.values():
        for line in group:
            s.bump(Stroke(chain([(*p, 0) for p in line], 1), SEAM_W, -SEAM_D))
    # cadarço cruzado: cada volta passa por cima da outra alternadamente
    eyes, laces = [], []
    for a in ROWS:
        for k in (1, -1):
            eyes.append(above(skin, a, k*4.05))
    def lace(p, q, over):
        line = []
        for i in range(13):
            t = i/12
            x, y, z = above(skin, p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1]))
            lift = .08+over*math.exp(-((t-.5)/.16)**2)-.5*step(.1, 0, min(t, 1-t))
            line.append((x, y, z+lift-.04, .63))
        return line
    for n, (a, c) in enumerate(zip(ROWS, ROWS[1:])):
        for k in (1, -1):
            laces.append(lace((a, k*3.75), (c, -k*3.75), .32 if (k > 0) == (n % 2 == 0) else 0))
    laces.append(lace((ROWS[-1], 3.75), (ROWS[-1], -3.75), 0))
    parts['cadarço'], parts['ilhoses'] = laces, eyes
    for x, y, z in eyes:
        s.cut(ell((x, y, z), (.62, .62, .75)), .1)
    for line in laces:
        s.add(chain(line, 1), .12)

    def sole(x, y, z):
        a, _ = local(x, y)
        p, q = sole_edge(x, y), z-sole_top(a)
        h = .5-abs(p-q)
        return max(p, q)+(h*h/2 if h > 0 else 0)
    sole.bound = (29.6, 3.6, 13, 21.5)
    s.add(sole, .15)

    def welt(x, y, z):                       # friso no meio da borda da sola
        q = ((z-13.6)/.6)**2
        return -.66*(1-q) if q < 1 and sole_edge(x, y) > -1.2 else 0.0
    welt.bound = (29.6, 3.6, 13.6, 21.5)
    s.bump(welt)
    return s


def below_top(x, y, z):
    """Distância à face de cima do meião, ao longo da normal do contrato."""
    o, n = TOP['position_mm'], TOP['normal_vector']
    return -((x-o[0])*n[0]+(y-o[1])*n[1]+(z-o[2])*n[2])


def center(z):
    """Centro do meião por altura."""
    t = (z-ANKLE['position_mm'][2])/(TOP['position_mm'][2]-ANKLE['position_mm'][2])
    return [p+t*(q-p) for p, q in zip(ANKLE['position_mm'][:2], TOP['position_mm'][:2])]


# rugas: altura, direção (graus; 90 = frente), abertura, inclinação (mm por radiano), relevo
FOLDS = [(33.4, 85, 55, .5, .55), (37, 60, 45, -.6, .5), (35.2, 255, 50, .5, .5)]


def sock(smooth=False):
    """Meião da V7 com punho, canelado e rugas. `smooth` devolve só a forma lisa com o punho."""
    s = body.sock()
    s.ops.pop()                              # a borda de cima passa a ser o plano do contrato
    s.tags.pop()

    def relief(x, y, z):
        d = below_top(x, y, z)
        fold = step(1.0, 1.9, d)*step(CUFF+.12, CUFF-.12, d)
        v = CUFF_UP*fold
        if smooth:
            return v
        cx, cy = center(z)
        t = math.atan2(y-cy, x-cx)
        if d < CUFF:
            return v-RIB*(.5-.5*math.cos(RIBS['punho']*t))*step(2, 2.8, d)*step(CUFF, CUFF-.5, d)
        v -= RIB*(.5-.5*math.cos(RIBS['perna']*t))*step(30, 30.8, z)*step(CUFF, CUFF+.6, d)
        for z0, deg, wide, tilt, up in FOLDS:
            e = (math.degrees(t)-deg+180) % 360-180
            if abs(e) < 2.4*wide and abs(z-z0) < 4:
                v += up*math.exp(-((z-z0-tilt*math.radians(e))/1.15)**2-(e/wide)**2)
        return v
    s.bump(relief)
    s.keep(lambda x, y, z: -below_top(x, y, z), .5)
    return s
