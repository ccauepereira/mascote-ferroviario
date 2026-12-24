"""G2-01: crânio, focinho, nadadeira dorsal e pescoço sobre a cabeça da V2.

A cabeça da V2 é uma única malha com olhos, supercílios, boca e mandíbula, que
são protegidos nesta tarefa. O campo da V3 é V2 + w·(novo − V2), com w = 0
dentro das zonas protegidas: ali a superfície é a mesma por construção.
As zonas são a interpretação em 3D do atlas, que não traz máscaras.
"""
import math

import v02_anatomy as A
from v02_field import Sculpt, chain, ell, plate

H, RELAX = .65, 9                      # mesma rede da V2
LO, HI = (-23, -32, 139), (23, 38, 202)

# ------------------------------------------------------------ zonas protegidas
RAMP = 2.0  # mm de transição fora da zona


def _grown(points, pad):
    return chain([(x, y, z, r+pad) for x, y, z, r in points])


_PROTECTED = [
    # HEAD-EYE: globo, pálpebra inferior e teto da órbita
    ell(A.EYE, (7.4, 7.4, 7.4)),
    _grown([(6, 22.4, 175.6, 1.2), (10.6, 20.6, 174.8, 1.4), (14.8, 15.4, 176.6, 1.5)], 2),
    ell((9, 15.4, 183), (6.4, 7, 5)),
    # HEAD-BROW
    _grown([(3.4, 25, 177.9, 2.3), (6.8, 24.8, 179.7, 3.4), (11, 21.8, 182.8, 4),
            (14, 15.2, 184.6, 3.6), (14, 7, 184.2, 2.8)], 1.5),
    # HEAD-JAW: ramo e comissuras
    _grown([(8.6, 21, 157, 4.5), (12.2, 13.8, 162.8, 4.5), (14.9, 7.5, 169, 4.5),
            (15.4, 1, 174, 4.4)], .8),
    _grown([(12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2), (15.4, 4, 177, 3)], 1.2),
]


def _lower_face(x, y, z):
    """HEAD-JAW, HEAD-MOUTH e HEAD-TEETH: tudo abaixo da linha do lábio superior.

    Na ponta (y > 27) o rebordo do lábio superior pertence ao focinho, que pede
    o recuo "por baixo até a arcada" (F-003); ali o limite desce.
    """
    front = max(0, min(1, (y-27)/3))
    return max(z-(A.LIP_UPPER(min(x, 15.8))[0]+1.0-4.5*front), -1-y)


def weight(x, y, z):
    """0 nas zonas protegidas, 1 a partir de RAMP mm delas."""
    x = abs(x)
    d = _lower_face(x, y, z)
    if d <= 0:
        return 0.0
    for f in _PROTECTED:
        d = min(d, f(x, y, z))
        if d <= 0:
            return 0.0
    t = min(1.0, d/RAMP)
    return t*t*(3-2*t)


# ------------------------------------------------------------ forma nova
NOSTRIL = ((3.6, 170.6), (5.6, 172.8))   # fenda em (x, z), de dentro (baixa) para fora
NOSTRIL_R, NOSTRIL_SINK = .9, .7
# Dobras branquiais em (y, z) na lateral do pescoço, côncavas para a frente.
GILLS = [
    [(-2.4, 179), (-5.6, 173.5), (-5.4, 167), (-2, 159.5)],
    [(-7.4, 179), (-10.6, 173), (-10.2, 166.5), (-6.6, 159)],
    [(-12.4, 176.5), (-15.2, 171), (-14.6, 165.5), (-11.4, 160)],
]
GILL_DEPTH, GILL_SIGMA, GILL_RIDGE = 1.25, 1.15, .5

# Nadadeira em (y, z): ataque convexo, ponta varrida e fuga côncava.
FIN = [(8, 186), (2, 191.6), (-5.5, 196.8), (-12, 199.5), (-18, 200.5), (-23, 200.2),
       (-28.4, 197.6), (-25, 195.6), (-22.2, 191.8), (-20.8, 186.5), (-21, 181),
       (-22.8, 175), (-12, 173), (2, 178)]


def skull_cap(x, y, z):
    """Teto do crânio: desce para trás e deixa a lâmina da nadadeira destacada."""
    if y > 6 or z < 170:
        return -10
    cap = 191.6+.62*(y+1)-.008*x*x
    return (z-cap)*.85


def fin_half(y, z):
    """Meia espessura: base larga, afinando para a ponta."""
    return 4.3-2.4*max(0, min(1, (z-184)/15))


def _surface_y(f, x, z, lo=18.0, hi=46.0):
    """Maior y em que o campo cruza zero na linha (x, z)."""
    y = hi
    while y > lo and f(x, y, z) > 0:
        y -= .25
    a, b = y, y+.25
    for _ in range(30):
        m = (a+b)/2
        a, b = (m, b) if f(x, m, z) < 0 else (a, m)
    return (a+b)/2


def _surface_x(f, y, z):
    x = 30.0
    while x > 0 and f(x, y, z) > 0:
        x -= .25
    a, b = x, x+.25
    for _ in range(30):
        m = (a+b)/2
        a, b = (m, b) if f(m, y, z) < 0 else (a, m)
    return (a+b)/2


def underside(x, y, z):
    """Volume removido sob a ponta: plano de (y 34,4; z 165,3) a (y 36,7; z 171,8).

    Recuar mais deixaria a mandíbula protegida (G2-03) à frente do lábio.
    """
    n = math.hypot(6.5, 2.3)
    d = -((y-34.4)*6.5-(z-165.3)*2.3)/n
    return max(d, 27-y)


def new_head():
    s = Sculpt(mirror=True)
    # Crânio, têmporas e testa (iguais à V2)
    s.add(ell((0, -2, 177.3), (16.2, 20.5, 14.4)))
    s.add(ell((11.5, 1, 171.5), (7.6, 13, 9)), 5)
    s.add(ell((5, -2, 182.6), (8.6, 16.5, 8.6)), 6)
    s.add(ell((8, 6, 181.6), (7.6, 10.4, 6.6)), 4)
    # Focinho cônico: dorso descendente até uma ponta alta, lobos mais estreitos
    s.add(chain([(0, 10, 180.5, 8), (0, 19.5, 175.3, 6.6), (0, 27, 173, 5.2),
                 (0, 33.1, 171.7, 3.35)]), 3.5)
    s.add(ell((5.2, 21.6, 171), (7.5, 11.3, 6.2)), 3.5)
    # Maxila, mandíbula, queixo e masseter (iguais à V2)
    s.add(chain([(0, 30, 168, 3.8), (7, 26.8, 169, 4), (12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2),
                 (15.4, 4, 177, 3)]), 3)
    s.add(ell((0, 9, 157.8), (11.6, 18, 7)), 2)
    s.add(chain([(0, 27.6, 154.2, 4.7), (4.6, 26.2, 154.7, 4.7), (8.6, 21, 157, 4.5),
                 (12.2, 13.8, 162.8, 4.5), (14.9, 7.5, 169, 4.5), (15.4, 1, 174, 4.4)]), 1.6)
    s.add(ell((0, 27, 153.4), (6, 5.2, 3.6)), 3)
    s.add(ell((9.4, 5, 163.5), (5.6, 9, 9.5)), 2.5)
    # Pescoço e nuca
    s.add(ell((0, -7, 157), (21, 15, 18)), 1.5)
    s.add(ell((0, -12.5, 170), (12, 12, 16)), 6)
    s.keep(skull_cap, 3.5)
    # Rebordo do lábio superior: fica alinhado ao queixo, que é da G2-03
    s.add(ell((0, 29, 166.8), (6.4, 3.6, 3.2)), 2.5)
    # Face inferior do focinho recua em diagonal até a arcada superior
    s.cut(underside, 1.8)
    # Boca e órbitas (iguais à V2)
    s.cut(A.gape, 1.0)
    s.cut(A.gape_side, 1.0)
    s.cut(ell((0, 13.6, 160.4), (8.8, 12.6, 6.2)), 1.5)
    s.cut(ell((10.9, 21, 178.4), (5.4, 6.4, 3.8), (0, -22, 0)), 1.4)
    # Supercílios, pálpebra e sulco do rosnado (iguais à V2)
    s.add(chain([(3.4, 25, 177.9, 2.3), (6.8, 24.8, 179.7, 3.4), (11, 21.8, 182.8, 4),
                 (14, 15.2, 184.6, 3.6), (14, 7, 184.2, 2.8)]), 2.6)
    s.add(ell((9, 15.4, 183), (5.4, 6, 4)), 1)
    s.add(chain([(6, 22.4, 175.6, 1.2), (10.6, 20.6, 174.8, 1.4), (14.8, 15.4, 176.6, 1.5)]), 1.8)
    s.add(ell((14.8, 12, 178.4), (2.8, 4.4, 4)), 2)
    fold = chain([(8.4, 32, 172, 0), (12.4, 23, 174, 0), (15.6, 13.6, 178, 0)])
    s.bump(lambda x, y, z: -.6*math.exp(-(fold(x, y, z)/1.7)**2))
    # Sulco mediano da testa, raso
    s.bump(lambda x, y, z: -.5*math.exp(-(x/1.7)**2)*max(0, min(1, (y-5)/6, (27-y)/6))
           * max(0, min(1, (z-178)/4)))
    # Nadadeira dorsal
    s.add(plate(FIN, fin_half), 4.5)
    # Narinas em fenda, assentadas sobre a superfície já formada
    (x0, z0), (x1, z1) = NOSTRIL
    pts = []
    for t in (0, .5, 1):
        x, z = x0+(x1-x0)*t, z0+(z1-z0)*t
        pts.append((x, _surface_y(s, x, z)-NOSTRIL_SINK, z, NOSTRIL_R*(1 if t == .5 else .85)))
    s.cut(chain(pts), .5)
    # Três dobras branquiais largas e rasas
    lines = [chain([(_surface_x(s, y, z), y, z, 0) for y, z in g]) for g in GILLS]

    def gills(x, y, z):
        if y > 4 or z > 184:
            return 0
        d = [f(x, y, z) for f in lines]
        # As pontas de cada dobra morrem suaves, sem poço.
        fade = [max(0, min(1, (z-g[-1][1]+1)/5, (g[0][1]+1-z)/5)) for g in GILLS]
        groove = max(t*math.exp(-(v/GILL_SIGMA)**2) for v, t in zip(d, fade))
        ridge = max(t*math.exp(-((v-2.4)/1.2)**2) for v, t in zip(d, fade))
        return GILL_RIDGE*ridge*(1-groove)-GILL_DEPTH*groove
    s.bump(gills)
    return s


class Blend:
    """Campo da V3: V2 nas zonas protegidas, forma nova fora delas."""
    mirror = True

    def __init__(self):
        self.old, self.new = A.head(), new_head()

    def __call__(self, x, y, z):
        w = weight(x, y, z)
        if w == 0:
            return self.old(x, y, z)
        new = self.new(x, y, z)
        if w == 1:
            return new
        old = self.old(x, y, z)
        return old+w*(new-old)
