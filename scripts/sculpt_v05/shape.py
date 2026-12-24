"""Cabeça integrada da V5: uma forma nova, sem misturar com a V2, V3 ou V4.

Só a nadadeira aprovada e o teto do crânio vêm da V3. Unidade: mm, eixos da V2
(X+ direita anatômica, Y+ frente, Z+ topo). Cotas lidas por estimativa na
REF-002 (largura e altura) e na REF-003 (profundidade). Este é o arquivo a
editar para ajustar a forma.
"""
import importlib.util
import math
import multiprocessing as mp
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from v02_field import Sculpt, chain, ell, loft, polygonize, smax, spline


def _v3():
    spec = importlib.util.spec_from_file_location('sculpt_v03_head', HERE.parent/'sculpt_v03/head.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


V3 = _v3()
H, RELAX = .65, 9
LO, HI = (-23, -33, 139), (23, 43, 202)

# ------------------------------------------------------------ boca
# Contornos dos lábios em (|x|, y, z), do meio até a comissura, que é comum aos dois.
CORNER = (15.4, 9, 173.2)
UPPER = [(0, 33.2, 164.6), (4, 32.4, 164.8), (8, 29, 165.9), (11, 23.5, 167.6), (13.3, 17.5, 169.8),
         (14.7, 12.5, 171.7), CORNER]
LOWER = [(0, 23.15, 153.7), (4, 22.55, 154.2), (7.2, 20.5, 155.8), (10, 17.2, 158.4), (12.4, 13.7, 162.6),
         (14.3, 10.8, 167.6), CORNER]


def table(pairs):
    """Interpolação linear de uma spline densa: f(a) e a inclinação, a crescente."""
    pts = spline(sorted(pairs), 8)
    segs = [(a[0], b[0], a[1], (b[1]-a[1])/((b[0]-a[0]) or 1e-9)) for a, b in zip(pts, pts[1:])]

    def f(v):
        for a, b, z, s in segs:
            if v <= b:
                break
        return z+(v-a)*s, s
    return f


LIP_UPPER = table([(p[0], p[2]) for p in UPPER])       # z em função de |x|: vista de frente
LIP_LOWER = table([(p[0], p[2]) for p in LOWER])
SIDE_UPPER = table([(p[1], p[2]) for p in UPPER])      # z em função de y: vista de perfil
SIDE_LOWER = table([(p[1], p[2]) for p in LOWER])


def gape_front(x, y, z):
    """Abertura vista de frente: entre os dois contornos, da comissura para dentro."""
    x = min(abs(x), CORNER[0])
    (zu, su), (zl, sl) = LIP_UPPER(x), LIP_LOWER(x)
    up = (z-zu)/math.sqrt(1+su*su)
    dn = (zl-z)/math.sqrt(1+sl*sl)
    return smax(smax(smax(up, dn, .5), 5-y, 2), abs(x)-CORNER[0], .5)


def gape_side(x, y, z):
    """Abertura vista de perfil: tira a bochecha que taparia os dentes."""
    yy = max(9, min(33, y))
    (zu, su), (zl, sl) = SIDE_UPPER(yy), SIDE_LOWER(min(yy, 23.15))
    up = (z-zu)/math.sqrt(1+su*su)
    dn = (zl-z)/math.sqrt(1+min(sl*sl, 4))
    return smax(smax(up, dn, .8), smax(9.6-y, 9.5-abs(x), .8), .8)


# ------------------------------------------------------------ olhos
EYE = (10.5, 17.0, 177.8)           # centro do globo direito
EYE_R = 4.2
OPEN = (3.12, 2.3)                  # meia abertura das pálpebras em x e z

# Supercílio: arco grosso que desce da têmpora até a ponte do nariz (x, y, z, raio).
BROW = [(2.6, 24.6, 178.4, 1.5), (5.3, 23.9, 180.2, 2.2), (8.6, 22.4, 182.2, 2.55),
        (11.3, 19.4, 183.1, 2.35), (13, 14.8, 182.2, 1.8), (13.4, 11, 180.4, 1.1)]

# Narinas pequenas, embaixo e na lateral do bulbo (x, z).
NOSTRIL = [(6.4, 171.1), (5.4, 169.9)]
NOSTRIL_R = (.8, 1.0)

# Dobras em (y, z) e ganho: a primeira contorna a comissura; as outras são brânquias.
FOLDS = [([(7.6, 179.5), (5.0, 174.5), (5.6, 167.5), (8.2, 161)], .75, 11),
         ([(-2.6, 180), (-6.6, 174.5), (-6.5, 167.5), (-2.8, 160)], 1.0, 6),
         ([(-8.6, 181), (-12.7, 174.5), (-12.6, 167), (-8.7, 159)], .95, 6),
         ([(-14.6, 179), (-18.4, 173.5), (-18.2, 166.5), (-14.4, 159)], .8, 6)]
FOLD_LINES = [(spline(g, 8), amp, x0) for g, amp, x0 in FOLDS]


def fold_relief(x, y, z):
    """Pregas largas e rasas: metade da profundidade das brânquias da V3."""
    if x < 6 or not 157 < z < 184 or y > 12 or y < -23:
        return 0
    total = 0
    for pts, amp, x0 in FOLD_LINES:
        if x < x0:
            continue
        for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
            if z1 <= z <= z0:
                c = y0+(y1-y0)*(z-z0)/(z1-z0)
                slope = (y1-y0)/(z1-z0)
                s = (y-c)/math.sqrt(1+slope*slope)          # > 0 à frente do sulco
                fade = max(0, min(1, (pts[0][1]-z)/6, (z-pts[-1][1])/5, (x-x0)/3))
                fade *= fade*(3-2*fade)
                total += amp*fade*(.28*math.exp(-((s-2.6)/1.8)**2)-.55*math.exp(-(s/1.9)**2))
                break
    return total


# Contorno de baixo da mandíbula visto de frente (|x|, z): um sulco raso a separa do pescoço.
JAW_EDGE = spline([(9, 149.6), (13.4, 154), (16.4, 160), (17.8, 166), (18.2, 171)], 8)


def jaw_edge(x, y, z):
    if x < 7 or not 147 < z < 173 or not -1 < y < 19:
        return 0
    near = min(math.hypot(x-a, z-b) for a, b in JAW_EDGE)
    fade = max(0, min(1, (x-7)/4, (172-z)/4, (y+1)/4))
    return fade*(.3*math.exp(-((near-2.2)/1.3)**2)-.7*math.exp(-(near/1.1)**2))


def surface_y(f, x, z):
    y = 44.0
    while f(x, y, z) > 0:
        y -= .1
    return y


def new_head():
    s = Sculpt(mirror=True)
    # Crânio em ovo: estreito em cima, cheio atrás
    s.add(ell((0, -3, 176.6), (14.6, 21, 13.8)))
    s.add(ell((0, -7, 171.5), (16.6, 16.6, 15)), 4)
    s.add(ell((0, 6, 181.8), (11.6, 13, 8.6)), 4)
    s.add(ell((8.3, 11, 178.4), (6.6, 9.6, 7)), 3)
    # Bochechas: a parte mais larga, na altura da boca
    s.add(ell((10.5, 1.5, 169.2), (8.1, 12.5, 10)), 4.5)
    s.keep(V3.skull_cap, 5)
    # Pescoço quase reto, das bochechas à gola, recuado atrás do queixo
    s.add(loft([(139, -7.5, 17.2, 13), (148, -7.5, 18.2, 13.6), (156, -7.5, 18.8, 14.2),
                (164, -7.8, 18.8, 15), (170, -8, 17, 15), (176, -8.5, 13, 13.4), (182, -8, 8, 9)]), 3.5)
    # Focinho: ponte, bulbo redondo e a almofada da maxila
    s.add(chain([(0, 16, 180.6, 5.2), (0, 25.5, 175.8, 4.6), (0, 31.5, 173.4, 4.2)]), 3.5)
    s.add(ell((0, 33.2, 172), (7.7, 6.6, 4.6)), 3.2)
    s.add(ell((0, 23, 170.2), (10.8, 10.2, 5.4)), 2.8)
    s.add(ell((0, 30, 169), (7.8, 6, 3.9)), 3)
    s.add(chain([(0, 28.4, 168.4, 4), (6, 26.4, 169.6, 4.4), (10.2, 20.2, 171.6, 4.4),
                 (13, 13, 173.6, 4.3), (14.6, 6, 175.2, 3.9)]), 3)
    # Mandíbula curta e redonda, masseter, assoalho e queixo
    s.add(chain([(0, 17.6, 153.5, 4.1), (5.6, 16.8, 154.1, 4.1), (9.6, 13.8, 157, 4.1),
                 (12.6, 10.4, 161.8, 4.1), (14.4, 7, 167.2, 4.1), (15, 4.5, 173, 3.5)]), 2)
    s.add(ell((0, 8, 154.8), (10.2, 13, 5.6)), 2.5)
    s.add(ell((0, 18.5, 153.85), (6.6, 5.2, 4.4)), 3)
    s.add(ell((12, 3.5, 163.6), (6.2, 9.2, 8.6)), 3)
    # Boca
    s.cut(gape_front, 1.0)
    s.cut(gape_side, 1.0)
    s.cut(ell((0, 13, 161), (9.8, 13, 7.6)), 1.5)
    # Lábios: rolos finos que se encontram na comissura, sem degrau
    s.add(chain([(x, y-1.3, z+1.45, r) for (x, y, z), r in zip(UPPER, (1.7, 1.7, 1.7, 1.7, 1.7, 1.65, 1.5))]), 1.6)
    s.add(chain([(x, y-1.0, z-1.3, r) for (x, y, z), r in zip(LOWER, (1.4, 1.4, 1.4, 1.4, 1.45, 1.5, 1.5))]), 1.2)
    # Aro das pálpebras, assentado na face; depois a órbita
    ring = []
    for i in range(13):
        a = math.tau*i/12
        x, z = EYE[0]+(OPEN[0]+.5)*math.cos(a), EYE[2]+(OPEN[1]+.45)*math.sin(a)
        ring.append((x, min(surface_y(s, x, z), EYE[1]+EYE_R+.6)-.3, z, .65))
    s.cut(ell((EYE[0], EYE[1]+4.6, EYE[2]), (OPEN[0], 5.4, OPEN[1])), .8)
    s.cut(ell(EYE, (EYE_R-.25,)*3), .4)
    s.add(chain(ring, 5), 1.0)
    s.add(chain(BROW), 1.7)
    # Sulco mediano raso da testa
    s.bump(lambda x, y, z: -.45*math.exp(-(x/1.4)**2)*max(0, min(1, (y-5)/5, (25-y)/5)) if z > 180 else 0)
    s.add(V3.fin(), 2.8)
    pts = [(x, surface_y(s, x, z)-.55, z, r) for (x, z), r in zip(NOSTRIL, NOSTRIL_R)]
    s.cut(chain(pts), .9)
    s.bump(fold_relief)
    s.bump(jaw_edge)
    return s


# ------------------------------------------------------------ malha
def _slab(bi):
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
    """Malha da cabeça V5. O resultado não depende do número de processos."""
    head, cache = new_head(), {}
    _slab.field = head
    if sys.platform.startswith('linux') and workers > 1:
        with mp.get_context('fork').Pool(workers) as pool:
            for part in pool.imap_unordered(_slab, range(0, math.ceil(HI[0]/(4*H))+1)):
                cache.update(((i*H, j*H, k*H), v) for (i, j, k), v in part.items())

    def field(x, y, z):
        v = cache.get((x, y, z))
        return head(x, y, z) if v is None else v
    field.mirror = True
    verts, faces = polygonize(field, LO, HI, H, RELAX)
    top = max(p[2] for p in verts)
    for p in verts:                         # topo da nadadeira em Z = 200
        if p[2] > 190:
            p[2] += (200-top)*(p[2]-190)/(top-190)
    return verts, faces
