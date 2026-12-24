"""G2-03: mandíbula, lábio inferior e dobras das comissuras da V4.

A V4 é a V3 fora da zona de edição. Dentro dela:
- abaixo da linha do lábio superior, o campo passa a ser o da mandíbula curta;
- atrás das comissuras, duas dobras são somadas como relevo sobre a própria V3.
Este é o arquivo a editar para ajustar a forma. Unidade: mm, eixos da V2.
"""
import importlib.util
import math
import multiprocessing as mp
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import v02_anatomy as A
from v02_field import Sculpt, chain, ell, polygonize, smax, spline

_spec = importlib.util.spec_from_file_location('head_v3', SCRIPTS/'sculpt_v03'/'head.py')
V3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V3)

H, RELAX, LO, HI = V3.H, V3.RELAX, V3.LO, V3.HI

# ------------------------------------------------------------ mandíbula nova
# Lábio inferior em U (x, y, z, raio). Na V2/V3 a frente ia até Y 32,9.
LIP = [(0, 18.2, 154.1, 4.7), (4.5, 17.4, 154.5, 4.7), (8.6, 15.2, 156.4, 4.6),
       (11.8, 11.8, 160.8, 4.5), (14.9, 7.5, 169, 4.5), (15.4, 1, 174, 4.4)]   # o fim é o da V2
# Rebordo que sobe na frente da gengiva e a assenta.
RIM = [(0, 21.4, 153.6, 1.15), (4.5, 20.6, 153.9, 1.15), (8.4, 18.2, 154.6, 1.15),
       (11.3, 14.4, 155.4, 1.1), (13.3, 10.6, 158, 1.1), (14.5, 7.6, 163, 1.0)]
# Borda do lábio inferior vista de perfil (y, z), lida na REF-003: deixa a arcada à mostra.
SIDE = [(3, 178), (5, 173), (6.5, 167.4), (8, 162.4), (10, 158.4), (12, 156), (14.5, 154.8),
        (18, 154.2), (22, 153.8), (40, 153.8)]


def side_edge(y):
    for (y0, z0), (y1, z1) in zip(SIDE, SIDE[1:]):
        if y <= y1:
            break
    return z0+(z1-z0)*(max(y, y0)-y0)/(y1-y0), (z1-z0)/(y1-y0)


def side_gape(x, y, z):
    """Vão entre a borda lateral do lábio inferior e a linha do lábio superior."""
    edge, slope = side_edge(y)
    under = z-A.LIP_UPPER(min(abs(x), 15.8))[0]+.2           # não alcança a maxila
    return smax(smax((edge-z)/math.sqrt(1+slope*slope), under, .4), 5.6-y, 3)


def jaw_field():
    """Campo da V2 com a mandíbula encurtada; usado só abaixo do lábio superior."""
    s = Sculpt(mirror=True)
    s.add(ell((0, -2, 177.3), (16.2, 20.5, 14.4)))
    s.add(ell((11.5, 1, 171.5), (7.6, 13, 9)), 5)
    s.add(chain([(0, 30, 168, 3.8), (7, 26.8, 169, 4), (12, 19, 172, 4.3), (14.4, 11.5, 175, 4.2),
                 (15.4, 4, 177, 3)]), 3)
    s.add(ell((0, 4, 157.8), (11.6, 15, 7)), 2)                  # corpo da mandíbula
    s.add(ell((0, 11, 154.6), (8.5, 9, 4.7)), 2.5)               # assoalho até o queixo
    s.add(chain(LIP), 1.6)
    s.add(ell((0, 17.5, 153.6), (6, 5.4, 3.8)), 3)               # queixo
    s.add(ell((9.4, 5, 163.5), (5.6, 9, 9.5)), 2.5)              # masseter
    s.add(ell((0, -7, 157), (21, 15, 18)), 1.5)
    s.add(ell((0, -12.5, 170), (12, 12, 16)), 6)
    s.cut(A.gape, 1.0)
    s.cut(A.gape_side, 1.0)
    s.cut(side_gape, 1.2)
    s.cut(ell((0, 8, 160.4), (8.8, 11, 6.2)), 1.5)               # recesso da boca
    s.add(chain(RIM), 1.0)
    s.add(chain([(14.3, 7.2, 164.5, 1.1), (14.8, 6, 168.4, 1.1)]), 1.5)     # arredonda o canto
    return s


# ------------------------------------------------------------ zona de edição
RAMP = 1.5              # mm de transição
BELOW_LIP = .9          # distância mínima abaixo da linha do lábio superior
NECK_Y, NECK_Z = 6, 156  # abaixo de Z 156 só se edita à frente de Y 6 (o resto é pescoço)


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t*t*(3-2*t)


def jaw_weight(x, y, z):
    """0 = superfície da V3; 1 = mandíbula nova."""
    x = abs(x)
    lip = A.LIP_UPPER(min(x, 15.8))[0]
    return smooth(min(lip-BELOW_LIP-z, y+.5, max(y-NECK_Y, z-NECK_Z))/RAMP)


# ------------------------------------------------------------ dobras das comissuras
# Arcos em (y, z) concêntricos à comissura, à frente das pregas branquiais da G2-01.
FOLDS = [[(3.6, 176.4), (1.6, 173.6), (1.3, 169), (3.2, 163.6), (6.4, 158.6)],
         [(.6, 177), (-1.8, 173), (-2.1, 167.6), (-.2, 161.4), (3, 156.2)]]
FOLD_LINES = [spline(f, 8) for f in FOLDS]
FOLD_BOX = {'x': 9.5, 'y': (-3.6, 4.6), 'z': (155, 175.6)}


def fold_window(x, y, z):
    x, (y0, y1), (z0, z1) = abs(x), FOLD_BOX['y'], FOLD_BOX['z']
    return smooth((x-FOLD_BOX['x'])/2)*smooth((y-y0)/2.2)*smooth((y1-y)/1.2)*smooth((z-z0)/3)*smooth((z1-z)/3)


def fold_relief(x, y, z):
    """Sulco com a borda do lado da boca levantada; negativo afunda."""
    win = fold_window(x, y, z)
    if not win:
        return 0.0
    total = 0.0
    for line in FOLD_LINES:
        best, s = 1e9, 0.0
        for (y0, z0), (y1, z1) in zip(line, line[1:]):
            vy, vz = y1-y0, z1-z0
            t = max(0, min(1, ((y-y0)*vy+(z-z0)*vz)/(vy*vy+vz*vz)))
            d = math.hypot(y-y0-t*vy, z-z0-t*vz)
            if d < best:
                best = d
                s = d if (y-y0)*(-vz)+(z-z0)*vy > 0 else -d      # > 0 do lado da boca
        total += .45*math.exp(-((s-1.9)/1.3)**2)-1.05*math.exp(-(s/1.25)**2)   # largo para a rede de 0,65
    return win*total


def edited(x, y, z):
    """Verdadeiro onde a V4 pode diferir da V3."""
    return jaw_weight(x, y, z) > 0 or fold_window(x, y, z) > 0


class Head:
    mirror = True

    def __init__(self):
        self.base, self.jaw = V3.Head(), jaw_field()

    def __call__(self, x, y, z):
        w = jaw_weight(x, y, z)
        if w == 1:
            d = self.jaw(x, y, z)
        else:
            d = self.base(x, y, z)
            if w:
                d = (1-w)*d+w*self.jaw(x, y, z)
        if -3 < d < 3:
            d -= fold_relief(x, y, z)
        return d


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
    """Malha da cabeça V4, na mesma rede da V3."""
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
