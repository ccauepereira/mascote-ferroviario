"""Caminho da cauda da V7.2 (UD-021). Só a cauda difere da V7; o resto da receita é o de sculpt_v07.

Raiz igual à da V7, descida pelo centro das costas, desvio para o lado esquerdo anatômico (X−) por trás da
perna e gancho para trás e para cima, com a ponta por fora da perna esquerda, como na REF-002.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import body  # noqa: E402
from mesh import Field, chain, polygonize  # noqa: E402
from v02_field import spline  # noqa: E402

KEEP_ABOVE = 89.0      # acima desta altura o eixo é o mesmo da V7 (a interface tail_root fica em Z 90,5)
# Depois da raiz: (x, y, z, raio no plano). X− é o lado esquerdo do mascote.
TURN = [(-10, -27, 82.5, 7.7), (-14, -30.2, 79.1, 8.1), (-18.5, -34, 72.2, 8.8), (-20.7, -35.7, 59.2, 9.3), (-24.5, -36, 49.5, 9.5),
        (-31.5, -36.5, 45, 8.8), (-39, -38.5, 46.5, 7.8), (-44.5, -41, 52, 6.5), (-46.5, -43, 58.4, 4.9),
        (-45.8, -44.5, 62.9, 3.0), (-44.6, -45.2, 65.5, .9)]
OFFSET = 200.0         # o motor espelha em X; a cauda é calculada longe do eixo para não se duplicar
ROOT_AT, ROOT_UP = (-22.14, 90.499), (.3264, .9452)     # (y, z) e normal (y, z) de tail_root no contrato
BLEND = 6.0            # abaixo desse plano, a forma da V7 passa para a nova ao longo desta altura
TAPER, THIN = 8.0, .85  # o trecho novo nasce com 85% do raio e chega a 100% 8 mm abaixo, sem engrossar a emenda
BOX = ((-58, -58, 24), (12, -4, 110))
STEP = .5


def line(steps=8):
    """Eixo da cauda, denso: [(x, y, z, raio)]."""
    old = spline([(0, y, z, r) for y, z, r in body.TAIL], steps)
    cut = next(i for i, p in enumerate(old) if p[2] < KEEP_ABOVE)
    start, before = old[cut], old[max(cut-steps, 0)]
    new = spline([before, start, *TURN], steps)
    return old[:cut]+new[steps:]


def tail():
    """Campo da cauda: o da V7 acima de `tail_root`, o caminho novo abaixo, sem emenda entre os dois."""
    return Morph(body.tail(), path())


def path():
    """Caminho novo. Mesma seção da V7: mais alta que larga, em trechos unidos no fundo do gancho."""
    s = Field(pose=lambda x, y, z: (x+OFFSET, y, z))
    axis = line()
    cut = next(i for i, p in enumerate(axis) if p[2] < KEEP_ABOVE)
    pts = [(x*body.FLAT+OFFSET, y, z, r) for x, y, z, r in axis]
    low = min(range(len(pts)), key=lambda i: pts[i][2])
    top = pts[cut-1][2]
    for part in (pts[cut-1:low+1], pts[low:]):
        s.add(_tube([(x, y, z, r*_grow((top-z)/TAPER)) for x, y, z, r in part]), 3)
    s.add(_tube(pts[:cut+1]), 2)
    return s


def _grow(t):
    t = min(1.0, max(0.0, t))
    return THIN+(1-THIN)*t*t*(3-2*t)


class Morph:
    """Passagem gradual de um campo para outro conforme a distância abaixo do plano da raiz.

    Cortar o tubo novo num plano deixava um degrau, e somar os dois engrossava a seção aprovada. Aqui o peso é
    zero do plano para cima (a raiz é a da V7, ponto por ponto) e um a partir de `BLEND` mm abaixo dele.
    """

    def __init__(self, above, below):
        self.above, self.below = above, below

    def __call__(self, x, y, z, ops=None):
        t = -((y-ROOT_AT[0])*ROOT_UP[0]+(z-ROOT_AT[1])*ROOT_UP[1])/BLEND
        a, b = ops or (None, None)
        if t <= 0:
            return self.above(x, y, z, a)
        if t >= 1:
            return self.below(x, y, z, b)
        w = t*t*(3-2*t)
        d = (1-w)*self.above(x, y, z, a)+w*self.below(x, y, z, b)
        # A mistura pode variar mais depressa que uma distância; encolher o valor mantém o sinal e a poda segura.
        return d*(1-2*w*(1-w))

    def near(self, x, y, z, r):
        ops = self.above.near(x, y, z, r)[1], self.below.near(x, y, z, r)[1]
        return self(x, y, z, ops), ops


def _tube(part):
    tube = chain(part, 1)
    flat = lambda u: (u-OFFSET)*body.FLAT+OFFSET
    f = lambda x, y, z: tube(flat(x), y, z)
    c = tube.bound
    f.bound = ((c[0]-OFFSET)/body.FLAT+OFFSET, c[1], c[2], c[3])
    f.clip = lambda p, r: _clipped(tube.clip((flat(p[0]), p[1], p[2]), r*body.FLAT), flat, f.bound)
    return f


def _clipped(tube, flat, bound):
    g = lambda x, y, z: tube(flat(x), y, z)
    g.bound = bound
    return g


def build(scale=1.0, workers=6):
    """(vértices, faces) da cauda."""
    return polygonize(tail(), *BOX, STEP*scale, relax=3, workers=workers)
