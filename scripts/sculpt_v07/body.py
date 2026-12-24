"""Forma do corpo da V7: seções lidas dos contornos das referências e as massas principais.

Cada peça é um campo implícito, em mm e em coordenadas globais (docs/geometry_spec.md). As linhas de
`loft` trazem as cotas do contorno: altura, limites em X (REF-002) e em Y (REF-003). As massas
musculares ficam dentro delas. Só contorno e volumes primários; o detalhe fino é da G2-14 em diante.
A peça do lado E é o espelho da D.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
from mesh import Field, chain, polygonize  # noqa: E402
from v02_field import spline  # noqa: E402

SOLE = 12.0


def curve(rows, step=.25):
    """Tabela das colunas de `rows` por altura, com interpolação cúbica monótona (sem ondas entre cotas)."""
    rows = sorted(rows)
    zs = [r[0] for r in rows]
    cols = []
    for c in range(1, len(rows[0])):
        v = [r[c] for r in rows]
        d = [(v[i+1]-v[i])/(zs[i+1]-zs[i]) for i in range(len(v)-1)]
        m = [d[0]]+[0 if a*b <= 0 else 2*a*b/(a+b) for a, b in zip(d, d[1:])]+[d[-1]]
        cols.append((v, m))
    lo, count = zs[0], int(round((zs[-1]-zs[0])/step))+1
    table, i = [], 0
    for n in range(count):
        z = min(lo+n*step, zs[-1])
        while i < len(zs)-2 and z > zs[i+1]:
            i += 1
        h = zs[i+1]-zs[i]
        t = (z-zs[i])/h
        a, b, e, g = (1+2*t)*(1-t)**2, t*(1-t)**2, t*t*(3-2*t), t*t*(t-1)
        table.append(tuple(a*v[i]+b*h*m[i]+e*v[i+1]+g*h*m[i+1] for v, m in cols))
    return lo, zs[-1], step, table


def loft(rows, n=2.3, grow=0.0, cy=None):
    """Sólido por seções (z, x mínimo, x máximo, y de trás, y da frente), de canto arredondado."""
    lo, hi, step, table = curve(rows)
    last = len(table)-1

    def f(x, y, z):
        s = (min(max(z, lo), hi)-lo)/step
        i = min(int(s), last-1)
        t = s-i
        a, b = table[i], table[i+1]
        x0, x1, y0, y1 = (p+t*(q-p) for p, q in zip(a, b))
        mx = (x0+x1)/2
        my = (y0+y1)/2 if cy is None else cy
        dx, dy = x-mx, y-my
        rx, ry = (x1-x0)/2+grow, (y1-my if dy > 0 else my-y0)+grow
        q = (abs(dx)/rx)**n+(abs(dy)/ry)**n
        if q < 1e-3:
            d = -min(rx, ry)
        else:
            q = q**(1/n)
            r = math.hypot(dx, dy)
            sx, sy = (b[1 if dx > 0 else 0]-a[1 if dx > 0 else 0])/step, (b[3 if dy > 0 else 2]-a[3 if dy > 0 else 2])/step
            d = max(r*(1-1/q)/math.sqrt(1+(sx*dx/r)**2+(sy*dy/r)**2), -min(rx, ry))
        return max(d, lo-z, z-hi)
    xs, ys = [r[1] for r in rows]+[r[2] for r in rows], [r[3] for r in rows]+[r[4] for r in rows]
    c = ((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, (lo+hi)/2)
    f.bound = (*c, math.dist(c, (max(xs), max(ys), hi))+abs(grow)+1)
    return f


def ell(c, r, turn=(0, 0, 0)):
    """Elipsoide girado em graus em torno de X, Y e Z, nessa ordem."""
    a, b, g = (math.radians(t) for t in turn)
    ca, sa, cb, sb, cg, sg = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(g), math.sin(g)
    m = ((cg*cb, sg*cb, -sb), (cg*sb*sa-sg*ca, sg*sb*sa+cg*ca, cb*sa), (cg*sb*ca+sg*sa, sg*sb*ca-cg*sa, cb*ca))

    def f(x, y, z):
        p = (x-c[0], y-c[1], z-c[2])
        u = [sum(k*v for k, v in zip(row, p)) for row in m]
        k0 = math.sqrt(sum((v/s)**2 for v, s in zip(u, r)))
        k1 = math.sqrt(sum((v/s**2)**2 for v, s in zip(u, r)))
        return k0*(k0-1)/k1 if k1 > 1e-9 else -min(r)
    f.bound = (*c, max(r))
    return f


def both(*parts, k=1.0):
    """Interseção suave de vários campos, com o limite do primeiro."""
    def f(x, y, z):
        d = parts[0](x, y, z)
        for p in parts[1:]:
            v = p(x, y, z)
            h = k-abs(d-v)
            d = max(d, v)+(h*h/(4*k) if h > 0 else 0)
        return d
    f.bound = parts[0].bound
    return f


# ------------------------------------------------------------------ linhas da roupa
def collar(x, y):
    """Altura da gola junto ao pescoço: a mesma da V6, para não mexer na pele aprovada."""
    pts = [(-40, 159.0), (-21, 159.6), (-17.3, 160.4), (-13.3, 160.3), (-8.5, 159.5), (-3, 156.5), (.6, 153), (2.7, 151.3), (4.1, 150),
           (17, 147.2), (40, 147)]
    for (a, u), (b, v) in zip(pts, pts[1:]):
        if y <= b:
            return u+(v-u)*(max(y, a)-a)/(b-a)
    return pts[-1][1]


def shirt_hem(x, y):
    return 100.7+.0052*min(x*x, 600)+max(0, 12-y)*.085


def cuff(x, y):
    return 128.2+.4*(x-37.9)


def shorts_hem(x, y):
    return 66+.0028*x*x-.02*y


def sock_top(x, y):
    return 53.5+.12*(x-21)-.1*(y+6)


def shoe_top(x, y):
    """Boca da chuteira ao longo do pé: contraforte atrás, rebaixo no tornozelo e língua na frente."""
    a = ((x-HEEL[0])*(TOE[0]-HEEL[0])+(y-HEEL[1])*(TOE[1]-HEEL[1]))/math.dist(HEEL, TOE)
    pts = [(-19, 29.4), (-3.2, 29.2), (0, 26.8), (3, 25.4), (6.2, 26.8), (8.9, 29.6), (11, 31.6), (14.5, 32.5), (40, 33)]
    for (p, u), (q, v) in zip(pts, pts[1:]):
        if a <= q:
            t = (max(a, p)-p)/(q-p)
            return u+(v-u)*t*t*(3-2*t)
    return pts[-1][1]


# ------------------------------------------------------------------ peças
TORSO = [(98, -21.7, 21.7, -21.9, 17), (102, -22.3, 22.3, -22.5, 17.6), (105, -22.8, 22.8, -22.7, 18.3), (109.4, -21.8, 21.8, -21.9, 18.5),
         (114, -22.2, 22.2, -22.8, 19), (118, -24, 24, -24.2, 19.4), (121, -26.2, 26.2, -25.5, 19.5), (124.5, -28.4, 28.4, -27, 19.5),
         (130, -31, 31, -29, 19.3), (135, -32, 32, -30, 18.3), (139, -32, 32, -30.4, 16.6), (143, -31, 31, -30.2, 14.4), (148, -29, 29, -29.2, 10.6),
         (153, -26.6, 26.6, -27.8, 5.6), (158, -24.8, 24.8, -26.2, 2), (164, -23, 23, -24.4, -1)]
SLEEVE = [(116, 28.6, 48.6, -24.6, 5.2), (124, 28, 48.2, -24.7, 5.1), (128, 27.6, 47.7, -24.6, 5), (132, 27, 46.7, -24.4, 4.8),
          (136, 26, 44.9, -24.2, 4.6), (140, 25, 43.5, -23.9, 4.6), (144, 24, 43.1, -23.4, 4.2), (147, 23, 42.1, -22.8, 3.4),
          (150, 22, 40.2, -21.6, 2), (152.8, 21, 37, -19.6, -.4), (154.8, 20.4, 33, -17, -3), (156.6, 21.4, 28, -14, -6), (157.6, 23.4, 25.4, -11, -9)]


def shirt():
    s = Field()
    s.add(loft(TORSO, 2.4, cy=-6))
    s.add(ell((11.6, 8.8, 131.8), (13, 12, 11), (14, 0, -8)), 4)                        # peitoral
    s.add(ell((12.5, -19, 139), (15, 12.4, 14.5), (8, 0, 0)), 5)                        # escápula e dorsal alto
    s.add(ell((20.6, -13, 124.5), (7, 10.8, 14), (0, 14, 0)), 5)                        # dorsal, borda do V
    s.add(chain([(12, -15.5, 158.4, 5), (20, -13.6, 155.6, 5), (27, -11.4, 151.8, 4.6), (33, -9.8, 147.8, 4.6)]), 4)      # trapézio
    s.add(both(loft(SLEEVE, 2.2, cy=-9.8), lambda x, y, z: (cuff(x, y)-z)/1.08, k=.8), 4.5)     # deltoide e manga
    s.cut(chain([(0, 23.6, 143, 2.2), (0, 23.4, 132, 3.4), (0, 23.6, 120, 2)]), 4)     # entre os peitorais
    s.cut(chain([(0, -34.4, 154, 2.4), (0, -35, 140, 4), (0, -31.6, 126, 4), (0, -26.2, 112, 2)]), 5)   # sulco da coluna
    s.keep(lambda x, y, z: (z-collar(x, y)-.4)/1.15, 3)
    s.keep(lambda x, y, z: (shirt_hem(x, y)-z)/1.05, .8)
    return s


PELVIS = [(80.5, -23, 23, -9, 11), (84, -27.8, 27.8, -18, 16.6), (88, -27.3, 27.3, -21, 17.2), (92, -25.8, 25.8, -22.6, 17.1),
          (96, -24.1, 24.1, -23, 16.7), (100, -22.4, 22.4, -22.6, 16.6), (106, -21.2, 21.2, -21, 16.2)]
SHORT_LEG = [(62, 5, 31.6, -16.4, 14.2), (66, 4.2, 31.4, -16.6, 14.4), (70, 3.1, 31, -16.9, 14.9), (75, 1.6, 30.4, -17.9, 15.8), (80, .1, 29.2, -18.8, 16.5),
             (84, -2, 28, -19.4, 16.6), (90, -4, 24, -17, 14), (97, -4, 16, -12, 9)]


def shorts():
    s = Field()
    s.add(loft(PELVIS, 2.4, cy=-3))
    s.add(loft(SHORT_LEG, 2.5), 2.5)
    s.add(ell((10.8, -12.8, 92.5), (12, 11.4, 10)), 3)                                  # glúteo
    s.add(ell((0, 9.5, 91), (8.5, 8.4, 8)), 4)                                       # volume do gancho
    s.cut(chain([(0, -28.5, 90, 3), (0, -25.5, 80, 4), (0, -21, 70, 3)]), 4)           # entre os glúteos, sob a cauda
    s.bump(lambda x, y, z: -.55*math.exp(-((z-(shirt_hem(x, y)-3.3))/.75)**2))         # borda de baixo do cós
    s.keep(lambda x, y, z: (shorts_hem(x, y)-z)/1.05, .8)
    s.keep(lambda x, y, z: z-104.4, .8)
    return s


LEG = [(24, 19.6, 29.6, -11, .2), (30, 19.4, 29.8, -11.8, .8), (37, 17.6, 30.2, -13, 1.4), (43, 13.6, 31, -15, 3), (48, 11.8, 31.4, -16.4, 4.4),
       (52, 11.4, 31.2, -16.6, 5), (55.5, 11.3, 30.8, -15.9, 6), (58.5, 11.4, 29.6, -14.2, 7.2), (62, 10, 28.2, -12.2, 9), (65.5, 8.4, 28.2, -12.6, 10.4),
       (69, 7.6, 28.2, -13.6, 11), (77, 8.6, 26.4, -12.6, 10.4)]


def leg():
    s = Field()
    s.add(loft(LEG, 2.2, grow=-.6))
    s.add(ell((13.9, 3.8, 66.8), (6.2, 6.8, 7.4), (0, -20, 0)), 2)                      # vasto medial, a gota
    s.add(ell((25.4, 2, 69.4), (4, 7.8, 8.4), (0, 8, 0)), 2)                        # vasto lateral
    s.add(ell((20.8, 5.2, 73.2), (5.2, 6, 8)), 1.6)                                     # reto femoral
    s.add(ell((21.5, 4, 59.9), (4.9, 4.9, 5.2), (-10, 0, 0)), 1.1)                      # patela
    s.add(chain([(21.4, 4.4, 55.4, 2.6), (21.4, 3.2, 51, 2.4), (21.8, 2, 44, 2.2)]), 1.6)     # tendão e tíbia
    s.cut(chain([(14.9, 9.4, 58.8, .7), (15.6, 8.4, 55.6, 1), (17.4, 8, 53, .8)]), 2.6)
    s.cut(chain([(27.6, 8.4, 60.5, .6), (27.4, 7.8, 57, .8), (25.8, 7.7, 53.4, .7)]), 2.6)
    s.add(chain([(13.6, -8.6, 73, 3.8), (13, -9, 65, 3.4), (13.4, -8.6, 60, 2.6)]), 1.8)       # isquiotibiais
    s.add(chain([(23.6, -8.6, 73, 3.8), (25, -8.8, 65, 3.4), (26, -8.6, 60, 2.6)]), 1.8)
    s.cut(chain([(19.4, -17.4, 68, 2), (19.6, -16, 62.5, 2.8), (20.6, -18.2, 57, 1.8), (21, -19, 51, 1.6)]), 2.5)   # fossa atrás do joelho
    s.add(ell((16.4, -8.8, 52), (5.4, 8, 9.4), (0, 0, 0)), 1.6)                         # panturrilha, cabeça medial
    s.add(ell((26, -8.8, 52.8), (5.2, 7.8, 9)), 1.6)                                    # panturrilha, cabeça lateral
    return s


SOCK = [(24, 18.6, 30.7, -12.2, 1.2), (28, 18.5, 30.6, -12.6, 1.3), (31, 18.3, 30.7, -12.8, 1.7), (33.5, 17.9, 30.8, -13, 2.2), (37, 16.6, 31.2, -14.2, 2.9),
        (40, 14.7, 31.8, -15.4, 3.6), (43, 12.7, 32.2, -16.8, 4.7), (47.5, 11, 32.5, -18.1, 6), (50, 10.6, 32.7, -18.2, 6.5), (53, 10.7, 32.5, -17.9, 6.6),
        (58, 11, 32, -17, 6.6)]


def sock():
    s = Field()
    s.add(loft(SOCK, 2.25))
    s.add(ell((16.6, -10.4, 48), (5.4, 7.8, 8), (10, 0, 0)), 2.5)                       # panturrilha em diamante
    s.add(ell((26.6, -10, 49), (5.6, 7.7, 8), (10, 0, 0)), 2.5)
    s.cut(chain([(21, -20.4, 52, 1.6), (21, -20.4, 46, 2), (22.6, -18.4, 39, 1.4)]), 3)
    s.keep(lambda x, y, z: z-sock_top(x, y), .8)
    return s


# Pé: segmento do calcanhar à ponta, aberto 22° para fora; a largura da sola é a do contorno frontal.
HEEL, TOE, FOOT = (25.3, -7.3), (34.0, 14.5), 8.2


def plan(x, y):
    """Distância em planta ao eixo do pé e posição ao longo dele (0 no calcanhar, 1 na ponta)."""
    vx, vy = TOE[0]-HEEL[0], TOE[1]-HEEL[1]
    t = max(0, min(1, ((x-HEEL[0])*vx+(y-HEEL[1])*vy)/(vx*vx+vy*vy)))
    return math.hypot(x-HEEL[0]-t*vx, y-HEEL[1]-t*vy), t


def shoe():
    s = Field()

    def slab(x, y, z):
        d, t = plan(x, y)
        waist = 1.0*math.exp(-((t-.42)/.2)**2)
        a, b = d-(FOOT-waist), abs(z-14.2)-2.2
        h = 1.6-abs(a-b)
        return max(a, b)+(h*h/6.4 if h > 0 else 0)
    slab.bound = (29.6, 3.6, 14.2, 21)
    s.add(slab)
    axis = lambda t, z, r: (HEEL[0]+t*(TOE[0]-HEEL[0]), HEEL[1]+t*(TOE[1]-HEEL[1]), z, r)
    s.add(chain([axis(0, 17.6, 8.2), axis(.25, 17.6, 7.6), axis(.6, 16.6, 7.7), axis(1, 15, 8)]), 3)      # cabedal
    s.add(chain([axis(.38, 25.4, 5.6), axis(.55, 21.6, 6.4), axis(.76, 18.2, 6.6), axis(1, 15.8, 6.7)]), 2.5)     # peito do pé
    s.add(loft([(18, 17.4, 32.6, -15.4, 3), (22, 17.3, 32.2, -15.2, 3.6), (26, 17.4, 31.8, -14.4, 3.6), (30, 17.7, 31.6, -13.6, 3.6),
                (33, 18.4, 31.2, -13, 3.4)], 2.4), 2)                                    # contraforte e boca
    s.keep(lambda x, y, z: (z-shoe_top(x, y))/1.25, 1)
    s.keep(lambda x, y, z: SOLE-z, .5)
    return s


# Linha média da cauda no plano sagital (y, z, raio no plano), pela REF-003.
TAIL = [(-13, 103, 4.4), (-17.5, 98.6, 5.6), (-21.6, 92, 7), (-23.7, 84.5, 8.4), (-25, 76, 9.5), (-28, 68.4, 10), (-33.4, 63.9, 9.5), (-39.4, 64.6, 8.7),
        (-44.2, 68.6, 7.4), (-46.9, 74.4, 5.4), (-47.6, 80.4, 3.6), (-47.2, 85, 2.1), (-46.6, 87.6, .95)]
FLAT = 1.13                                  # a cauda é mais alta que larga: 19,6 × 17,2 mm na barriga


def tail():
    """Dois trechos do mesmo tubo, unidos no fundo do gancho para a curva interna não formar vinco."""
    s = Field()
    line = spline([(0, y, z, r) for y, z, r in TAIL], 8)
    low = min(range(len(line)), key=lambda i: line[i][2])
    for part in (line[:low+1], line[low:]):
        tube = chain(part, 1)
        f = _scaled(tube, tube.bound)
        f.clip = lambda p, r, tube=tube: _scaled(tube.clip((p[0]*FLAT, p[1], p[2]), r*FLAT), tube.bound)
        s.add(f, 3)
    return s


def _scaled(g, bound):
    f = lambda x, y, z: g(x*FLAT, y, z)
    f.bound = bound
    return f


ARM = [(82.5, 42, 48, -1, 6), (86, 40, 50.2, -4.6, 9.6), (90, 39, 51, -6.4, 9.8), (94, 39, 51.7, -8.4, 8.2), (97.5, 39, 52, -10.6, 6.6), (101, 38.4, 52.2, -13.4, 5.2), (105, 35, 52.6, -16, 4.4),
       (109, 32.8, 52.8, -17.8, 3.8), (113, 32, 52.3, -18.6, 2.8), (117, 31.8, 51.2, -19.4, 1.9), (120, 30.4, 50.4, -20.6, 2.2), (123, 28.8, 48.8, -22.2, 3),
       (127, 28, 47, -23.2, 3.6), (133, 28, 44, -22.6, 3), (140, 28.4, 41.8, -21, 1)]


def arm():
    s = Field()
    s.add(loft(ARM, 2.2, grow=-.8))
    s.add(ell((36, -4.4, 125.4), (7.8, 8.4, 8.6), (0, -6, 0)), .9)                      # bíceps
    s.add(ell((41.6, -16, 122.4), (4.4, 6.2, 7.6), (8, 6, 0)), 1.2)                     # tríceps, cabeça lateral
    s.add(ell((35.6, -14.4, 123.6), (6.2, 8.4, 7.8), (6, -4, 0)), 1.2)                    # tríceps, cabeça longa
    s.add(ell((46, -10, 124.4), (3.4, 5.6, 7.4), (0, -8, 0)), 1.2)                      # braquial e fim do deltoide
    s.add(ell((41, -16.6, 113.8), (3.2, 2.6, 4)), 3)                                      # cotovelo
    s.add(chain([(46.6, -8, 121.4, 3.2), (47.6, -4.2, 116.6, 5.2), (47.4, -1.8, 111.4, 5), (46.8, .8, 105, 3.6), (46.4, 2.6, 99, 2.8)]), .9)  # braquiorradial
    s.add(chain([(37.4, -5.6, 116, 3.6), (36.8, -4.6, 110.6, 4.5), (38.8, -2.4, 104.8, 3.7), (42, .6, 98.6, 2.8)]), 1.1)       # flexores do punho
    s.add(chain([(47, -13.4, 116, 3), (49, -12, 110, 4.3), (48.6, -8.6, 103, 4), (48.2, -4.4, 97, 3.6)]), 1.1)         # extensores
    s.add(chain([(37.4, -13.4, 114.6, 3.4), (37.4, -12.4, 108.6, 4.4), (41.2, -8.4, 101.6, 3.4), (43, -4.6, 96, 3)]), 1.1)      # flexor ulnar
    hand(s)
    return s


def hand(s):
    """Punho fechado: dorso para fora, nós dos dedos embaixo, dedos dobrados para dentro e polegar na frente."""
    s.add(ell((45.4, 3.6, 90.4), (6, 9, 8.6), (-24, 0, 0)), 3)                          # dorso
    s.add(ell((41, 4.6, 88.6), (5.6, 8, 6.4)), 1.5)
    s.add(ell((41.6, 0, 88.4), (5.6, 5.6, 6.8)), 1.5)                                       # palma
    for y, z, r in ((9.6, 84.7, 3.5), (5.6, 82.4, 3.5), (1.8, 81.5, 3.4), (-1.7, 82.2, 3.2)):
        s.add(chain([(47, y-1.6, z+4.4, r), (46.6, y, z+.4, r), (43, y+.1, z-.1, r), (40, y+.2, z, r), (37.8, y+.2, z+3, r-.4), (38.6, y-.2, z+6.4, r-.6)], 4), .5)
    s.add(chain([(45, 4, 96.8, 3.6), (40.6, 6.4, 94.8, 3.9), (37, 8.9, 91.6, 3.9), (35.6, 10.1, 88, 3.2), (36.2, 10.5, 85.6, 2.6)], 5), .7)     # polegar


# nome: (campo, limites, passo da malha em mm, espelhar)
PIECES = {
    'Camisa • caixa torácica': (shirt, (-51, -35, 96), (51, 25, 164), .55, False),
    'Shorts • pelve e coxas': (shorts, (-35, -28, 62), (35, 21, 107), .55, False),
    'Cauda': (tail, (-12, -56, 50), (12, -4, 110), .5, False),
    'Braço': (arm, (25, -28, 74), (57, 17, 142), .45, True),
    'Perna': (leg, (3, -21, 22), (35, 14, 84), .45, True),
    'Meião': (sock, (6, -22, 22), (36, 10, 60), .45, True),
    'Chuteira': (shoe, (13, -19, 10), (46, 26, 36), .45, True),
}


def build(name, scale=1.0, workers=6):
    """{objeto: (vértices, faces)} da peça e do seu espelho."""
    field, lo, hi, h, mirror = PIECES[name]
    verts, faces = polygonize(field(), lo, hi, h*scale, relax=3, workers=workers)
    if name == 'Chuteira':
        for v in verts:                      # sola lisa e plana (UD-008)
            if v[2] < SOLE+.05:
                v[2] = SOLE
    if not mirror:
        return {name: (verts, faces)}
    return {f'{name} D': (verts, faces), f'{name} E': ([[-x, y, z] for x, y, z in verts], [tuple(f[::-1]) for f in faces])}
