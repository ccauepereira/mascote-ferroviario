"""G2-01: crânio, focinho, maxila, nadadeira dorsal e pescoço da V3.

O campo da V3 é V2 + w·(novo − V2). O peso w vale 0 nas zonas protegidas (olhos,
supercílios, mandíbula, comissuras e abertura da boca), onde a superfície continua
sendo a da V2. As zonas são a leitura em 3D do atlas, que não traz máscaras.
Este é o arquivo a editar para ajustar a forma. Unidade: mm, eixos da V2.
"""
import math
import multiprocessing as mp
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import v02_anatomy as A
from v02_field import Sculpt, chain, ell, plate, polygonize, smax, spline

H, RELAX = .65, 9                       # mesma rede da V2
LO, HI = (-23, -33, 139), (23, 38, 202)

# ------------------------------------------------------------ zonas protegidas
RAMP = 1.6                              # mm de transição fora da zona
COLLAR = 155                            # abaixo daqui o pescoço é o da V2: a gola não muda


def grown(points, pad):
    return chain([(x, y, z, r+pad) for x, y, z, r in points])


BROW = [(3.4, 25, 177.9, 2.3), (6.8, 24.8, 179.7, 3.4), (11, 21.8, 182.8, 4),
        (14, 15.2, 184.6, 3.6), (14, 7, 184.2, 2.8)]
LID = [(6, 22.4, 175.6, 1.2), (10.6, 20.6, 174.8, 1.4), (14.8, 15.4, 176.6, 1.5)]
RAMUS = [(8.6, 21, 157, 4.5), (12.2, 13.8, 162.8, 4.5), (14.9, 7.5, 169, 4.5), (15.4, 1, 174, 4.4)]
ZONES = {
    'HEAD-EYE': [ell(A.EYE, (6.6, 6.8, 6.4)), grown(LID, .7), ell((9, 15.4, 183), (6.2, 6.8, 4.8))],
    'HEAD-BROW': [grown([(*BROW[0][:3], .6)]+BROW[1:], .6)],
    'HEAD-JAW': [grown(RAMUS, .5), ell((14.6, 9, 173.6), (3.6, 4.6, 3.6))],
}


LIP = [A.LIP_UPPER(i*.05)[0] for i in range(317)]


def mouth(x, y, z):
    """HEAD-JAW e HEAD-MOUTH: tudo abaixo da linha do lábio superior.

    Na ponta (y > 23) o limite desce: ali só há o rebordo inferior do focinho,
    que precisa recuar em diagonal até a arcada (F-003).
    """
    front = max(0, min(1, (y-23)/5))
    return max(3*(z-LIP[int(min(x, 15.8)*20+.5)]+4.5*front), -1-y)


def weight(x, y, z):
    """0 dentro das zonas protegidas, 1 a partir de RAMP mm delas."""
    x = abs(x)
    collar = COLLAR+7*max(0, min(1, (-12-y)/6))      # mais alta na nuca
    d = min(mouth(x, y, z), (z-collar)*RAMP/6)
    for fields in ZONES.values():
        if d <= 0:
            return 0.0
        for f in fields:
            d = min(d, f(x, y, z))
    if d <= 0:
        return 0.0
    t = min(1.0, d/RAMP)
    return t*t*(3-2*t)


# ------------------------------------------------------------ forma nova
# Nadadeira em (y, z), lida na REF-003: ataque convexo desde o alto da testa,
# ponta varrida para trás e fuga côncava até a nuca.
FIN_EDGE = [(5, 188.5), (.8, 191.2), (-5, 195), (-11.5, 198.2), (-18, 199.9), (-24, 200.3), (-27.6, 199.6),
            (-28.2, 198.4), (-26.6, 196.6), (-24.4, 193.4), (-22.9, 189), (-22.2, 184), (-22, 179),
            (-21.4, 174), (-19, 167)]
FIN_ROOT = [(-12, 166), (0, 176)]
# Focinho por seções (y, topo, fundo, meia largura), lido no perfil da REF-003 e
# na largura da REF-002. Abaixo da linha do lábio a boca da V2 recorta o volume.
SNOUT = [(8, 184, 158, 14.2), (14, 182.4, 159, 13.4), (20, 181, 160.4, 12.2), (25, 179.9, 162, 10.6),
         (29, 178.4, 163.3, 9), (32, 176.6, 164.8, 7.5), (34.2, 174.7, 166.6, 5.6),
         (35.6, 173.2, 168.6, 3.3), (36.3, 171.6, 170.6, .6)]
# Narinas em fenda (x, z): de cima e fora para baixo e dentro, como na REF-002.
NOSTRIL = [(5.9, 172.0), (5.1, 170.8), (4.2, 169.6)]
NOSTRIL_R = (.95, 1.25, .9)
# Dobras branquiais em (y, z), arqueadas para trás.
GILLS = [[(-3.4, 180), (-7.4, 174.5), (-7.3, 167.5), (-3.6, 160)],
         [(-7.8, 181), (-11.9, 174.5), (-11.8, 167), (-7.9, 159)],
         [(-12.4, 179.5), (-16.3, 173.5), (-16.1, 166.5), (-12.2, 159)]]


def fin():
    poly = spline(FIN_EDGE, 3)+FIN_ROOT
    outline = plate(poly, lambda y, z: 99)

    def f(x, y, z):
        if abs(x) > 8:
            return abs(x)-4.3
        d = outline(0, y, z)                 # distância ao contorno, no plano YZ
        e = max(0, min(1, -d/2.4))
        half = 4.3-2.5*max(0, min(1, (z-183)/15))-3.5*max(0, min(1, (187-z)/14))
        return smax(d, abs(x)-half*(.3+.7*math.sqrt(e*(2-e))), .8)
    f.bound = (0, -11, 184, 27)
    return f


def snout():
    rows = spline(SNOUT, 6)
    y0, y1, step = rows[0][0], rows[-1][0], .1
    table = []
    for i in range(int((y1-y0)/step)+2):
        y = min(y0+i*step, y1)
        a, b = next((a, b) for a, b in zip(rows, rows[1:]) if y <= b[0])
        t = (y-a[0])/(b[0]-a[0])
        table.append([a[j]+(b[j]-a[j])*t for j in (1, 2, 3)]+[min(3, abs((b[3]-a[3])/(b[0]-a[0])))])

    def f(x, y, z):
        u = max(0, min(len(table)-1.001, (y-y0)/step))
        a, b, t = table[int(u)], table[int(u)+1], u-int(u)
        top, bot, hw, slope = (p+(q-p)*t for p, q in zip(a, b))
        rz, v = (top-bot)/2, z-(top+bot)/2
        k0 = math.hypot(x/hw, v/rz)
        k1 = math.hypot(x/hw**2, v/rz**2)
        d = k0*(k0-1)/k1 if k1 > 1e-9 else -min(hw, rz)
        d /= math.sqrt(1+slope*slope)
        return max(d, y-y1, y0-y)
    return f


def skull_cap(x, y, z):
    """Teto do crânio: cai para trás e deixa a lâmina destacada, como na REF-003."""
    t, up = max(0, 2-y), max(0, y-4)
    return (z-(191-.12*t-.0225*t*t-.02*x*x+.08*up*up))*.86


def gill_relief(x, y, z):
    """Pregas sobrepostas: borda cheia à frente de cada sulco, que morre nas pontas."""
    if x < 6 or not 157 < z < 184 or y > 3 or y < -22:
        return 0
    total = 0
    for pts, amp in zip(GILL_LINES, (1, .95, .8)):
        for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
            if z1 <= z <= z0:
                c = y0+(y1-y0)*(z-z0)/(z1-z0)
                slope = (y1-y0)/(z1-z0)
                s = (y-c)/math.sqrt(1+slope*slope)          # > 0 à frente do sulco
                fade = max(0, min(1, (pts[0][1]-z)/5, (z-pts[-1][1])/4))
                fade *= fade*(3-2*fade)
                total += amp*fade*(.55*math.exp(-((s-2.3)/1.5)**2)-1.1*math.exp(-(s/1.35)**2))
                break
    return total


GILL_LINES = [spline(g, 8) for g in GILLS]


def surface_y(f, x, z):
    y = 40.0
    while f(x, y, z) > 0:
        y -= .1
    return y


def new_head():
    s = Sculpt(mirror=True)
    # Crânio, têmporas e testa
    s.add(ell((0, -2, 177.3), (16.2, 20.5, 14.4)))
    s.add(ell((11.5, 1, 171.5), (7.6, 13, 9)), 5)
    s.add(ell((5, -2, 182.6), (8.6, 16.5, 8.6)), 6)
    s.add(ell((8, 6, 181.6), (7.6, 10.4, 6.6)), 4)
    # Focinho: cone de dorso reto, planos laterais cheios até o lábio, lóbulo alto
    s.add(chain([(0, 10, 180.5, 8), (0, 17, 176.4, 7.2)]), 4)
    s.add(snout(), 3)
    # Maxila até a comissura (V2)
    s.add(chain([(12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2), (15.4, 4, 177, 3)]), 3)
    # Mandíbula, queixo e masseter (V2; a zona protegida mantém a superfície)
    s.add(ell((0, 9, 157.8), (11.6, 18, 7)), 2)
    s.add(chain([(0, 27.6, 154.2, 4.7), (4.6, 26.2, 154.7, 4.7)]+RAMUS), 1.6)
    s.add(ell((0, 27, 153.4), (6, 5.2, 3.6)), 3)
    s.add(ell((9.4, 5, 163.5), (5.6, 9, 9.5)), 2.5)
    # Pescoço e nuca
    s.add(ell((0, -7, 157), (21, 15, 18)), 1.5)
    s.add(ell((0, -12.5, 168), (13.5, 12, 15)), 6)
    s.keep(skull_cap, 5)
    # Boca e órbitas (V2)
    s.cut(A.gape, 1.0)
    s.cut(A.gape_side, 1.0)
    s.cut(ell((0, 13.6, 160.4), (8.8, 12.6, 6.2)), 1.5)
    s.cut(ell((10.9, 21, 178.4), (5.4, 6.4, 3.8), (0, -22, 0)), 1.4)
    # Supercílios e pálpebra (V2)
    s.add(chain(BROW), 2.6)
    s.add(ell((9, 15.4, 183), (5.4, 6, 4)), 1)
    s.add(chain(LID), 1.8)
    s.add(ell((14.8, 12, 178.4), (2.8, 4.4, 4)), 2)
    # Sulco mediano raso da testa
    s.bump(lambda x, y, z: -.5*math.exp(-(x/1.3)**2)*max(0, min(1, (y-5)/5, (25-y)/5)) if z > 180 else 0)
    s.add(fin(), 2.8)
    pts = [(x, surface_y(s, x, z)-1, z, r) for (x, z), r in zip(NOSTRIL, NOSTRIL_R)]
    s.cut(chain(pts), .5)
    s.bump(gill_relief)
    return s


class Head:
    """Campo da V3: V2 nas zonas protegidas, forma nova fora delas."""
    mirror = True

    def __init__(self):
        self.old, self.new = A.head(), new_head()

    def __call__(self, x, y, z):
        w = weight(x, y, z)
        if w == 0:
            return self.old(x, y, z)
        new = self.new(x, y, z)
        return new if w == 1 else (1-w)*self.old(x, y, z)+w*new


# ------------------------------------------------------------ malha
def _slab(bi):
    """Valores da rede num corte de blocos em X (mesma seleção de polygonize)."""
    f, b, out = _slab.field, 4*H, {}
    reach = b*.87*1.6+.6
    for bj in range(math.floor(LO[1]/b)-1, math.ceil(HI[1]/b)+1):
        for bk in range(math.floor(LO[2]/b)-1, math.ceil(HI[2]/b)+1):
            if abs(f((bi+.5)*b, (bj+.5)*b, (bk+.5)*b)) > reach:
                continue
            for i in range(bi*4, bi*4+5):
                for j in range(bj*4, bj*4+5):
                    for k in range(bk*4, bk*4+5):
                        if (i, j, k) not in out:
                            out[i, j, k] = f(i*H, j*H, k*H)
    return out


def build(workers=4):
    """Malha da cabeça V3. O resultado não depende do número de processos."""
    head, cache = Head(), {}
    _slab.field = head
    if sys.platform.startswith('linux') and workers > 1:
        with mp.get_context('fork').Pool(workers) as pool:
            for part in pool.imap_unordered(_slab, range(0, math.ceil(HI[0]/(4*H))+1)):
                cache.update(((i*H, j*H, k*H), v) for (i, j, k), v in part.items())

    def field(x, y, z):
        v = cache.get((x, y, z))
        return head(x, y, z) if v is None else v
    field.mirror = True
    return polygonize(field, LO, HI, H, RELAX)
