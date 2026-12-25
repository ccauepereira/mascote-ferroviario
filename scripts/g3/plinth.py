"""Base do G3 (G3-02): corpo preto oco com nervuras e topo do escudo em placa separada. Roda dentro do Blender.

    ... -P scripts/g3/plinth.py

Deriva do escudo do clube: as peças ficam em G3_CACHE e só são exportadas para pastas fora do git.
Contorno, altura, chanfro, assento das solas e desenho são os da PARTS-01.

    topo   z 10,8 a 12     placa de 1,2 mm nas três cores; o preto do desenho vai até o fundo da placa
    corpo  z 0 a 10,8      teto de 1,2 mm que apoia a placa, parede de 1,2 mm na borda, nervuras, aberto embaixo
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]/'scripts/parts_01')]
import build as B  # noqa: E402  (antes da PARTS-01, que tem um módulo com o mesmo nome)
import solid as K  # noqa: E402
import base as P  # noqa: E402  (scripts/parts_01/base.py)

WIDTH, HEEL = 145.1, -15.77
SHELL, SPLIT = 1.2, P.HEIGHT-P.INLAY
RIB, RIB_LOW = 1.2, 4.8                                  # nervura: largura e altura de onde começa
WINDOW, PITCH = 8.0, 11.0
BOSS = 5+B.CLEAR+2*(SHELL+.1)                            # bloco em volta do furo do pino


def region_solid(verts, cells, rim, color):
    """Uma cor da placa: o mosaico da PARTS-01 cortado em z 10,8."""
    ups = {}
    for ids, c, seat, edge in cells:
        if c == color:
            ups[ids] = {i: P.HEIGHT-P.CHAMFER if edge and i in rim else P.HEIGHT-P.SEAT if seat else P.HEIGHT for i in ids}
    index, out, faces = {}, [], []

    def at(i, z):
        k = i, round(z, 6)
        if k not in index:
            index[k] = len(out)
            out.append((*verts[i], z))
        return index[k]
    side = {(a, b): u for ids, u in ups.items() for a, b in zip(ids, ids[1:]+ids[:1])}
    middle = P.HEIGHT-P.SEAT                             # a parede sempre tem um vértice nesta altura

    def stack(i, lo, hi):
        return [at(i, z) for z in sorted({round(lo, 6), round(hi, 6)} | ({middle} if lo+1e-9 < middle < hi-1e-9 else set()))]

    def wall(a, b, la, ha, lb, hb):
        left, right = stack(a, la, ha), stack(b, lb, hb)
        i = j = 0
        while i < len(left)-1 or j < len(right)-1:
            if j < len(right)-1 and (i == len(left)-1 or j <= i):
                faces.append((left[i], right[j], right[j+1]))
                j += 1
            else:
                faces.append((left[i], right[j], left[i+1]))
                i += 1
    for ids, u in ups.items():
        faces += [tuple(at(i, u[i]) for i in ids), tuple(at(i, SPLIT) for i in ids[::-1])]
    for (a, b), u in side.items():
        o = side.get((b, a))
        if o is None:
            wall(a, b, SPLIT, u[a], SPLIT, u[b])
        elif u[a]+u[b] > o[a]+o[b]+1e-9:
            wall(a, b, o[a], u[a], o[b], u[b])
    return K.repair(out, faces)


def ribs(outer, feet):
    """Nervuras: uma cruz sob cada sola, passando pelos dois pinos, e as que levam a carga até a borda."""
    by = {p['id']: p['from_mm'] for p in B.JOINTS['pins'] if 'base_corpo' in p['parts']}
    inner = P.offset(outer, SHELL/2)
    lines = []

    def across(p, d):
        """Trecho da reta p + t·d dentro da borda."""
        ts = []
        for a, b in zip(inner, inner[1:]+inner[:1]):
            ex, ey = b[0]-a[0], b[1]-a[1]
            det = d[0]*-ey+ex*d[1]
            if abs(det) > 1e-9:
                t = ((a[0]-p[0])*-ey+ex*(a[1]-p[1]))/det
                s = (d[0]*(a[1]-p[1])-d[1]*(a[0]-p[0]))/det
                if 0 <= s <= 1:
                    ts.append(t)
        return tuple(tuple(p[k]+t*d[k] for k in (0, 1)) for t in (min(ts), max(ts)))
    heel, toe = by['pino_base_D_calcanhar'], by['pino_base_D_antepé']
    for y in (heel[1], toe[1]):                           # duas travessas, de borda a borda, sob os dois pés
        lines.append(across((0, y), (1, 0)))
    for t in 'DE':                                        # uma longitudinal sob cada pé
        a, b = by[f'pino_base_{t}_calcanhar'], by[f'pino_base_{t}_antepé']
        d = [b[k]-a[k] for k in (0, 1)]
        lines.append(across(a[:2], d))
    return lines


def bar(a, b, width, low, high):
    n = math.dist(a, b)
    d = ((b[0]-a[0])/n, (b[1]-a[1])/n, 0)
    return K.box(((a[0]+b[0])/2, (a[1]+b[1])/2, (low+high)/2), (n, width, high-low), K.frame((0, 0, 1), d))


def windows(outer, feet):
    """Janelas de 8 mm no teto, longe das solas, das nervuras e da borda: a placa de 1,2 mm vence esse vão sem afundar."""
    lines, out = ribs(outer, feet), []
    half = WINDOW/2
    for i in range(-7, 8):
        for j in range(-6, 9):
            x, y = i*PITCH, j*PITCH
            corners = [(x+a*half, y+b*half) for a in (-1, 0, 1) for b in (-1, 0, 1)]
            if all(P.inside(p, outer) and P.edge_dist(p, outer) > 5 for p in corners) \
                    and all(not P.inside(p, f) and P.edge_dist(p, f) > 3 for p in corners for f in feet.values()) \
                    and all(P.C.seg_dist(p, a, b) > RIB/2+1.2 for p in corners for a, b in lines):
                out.append((x, y))
    return out


def main():
    svg, feet = P.paths(), P.soles()
    shape = P.regions(WIDTH, HEEL, svg)
    verts, cells, rim = P.mosaic(shape, {t: B.grown(list(f), B.FIT) for t, f in feet.items()})      # assento com folga por contorno
    for color in ('preto', 'branco', 'vermelho'):
        B.keep('base_topo', B.drill('base_topo', region_solid(verts, cells, rim, color)), color)
    outer = shape['contorno'][0]
    body = K.minus(K.extrude(outer, 0, SPLIT), K.extrude(P.offset(outer, SHELL), -1, SPLIT-SHELL))
    for a, b in ribs(outer, feet):
        body = K.plus(body, bar(a, b, RIB, RIB_LOW, SPLIT-.3))
    for p in B.JOINTS['pins']:
        if 'base_corpo' in p['parts']:
            x, y, z = p['from_mm']
            body = K.plus(body, K.box((x, y, (z-SHELL+SPLIT-.3)/2), (BOSS, BOSS, SPLIT-.3-z+SHELL)))
    holes = windows(outer, feet)
    print(len(holes), 'janelas no teto', flush=True)
    for x, y in holes:
        body = K.minus(body, K.box((x, y, SPLIT-SHELL/2), (WINDOW, WINDOW, SHELL+1)))
    B.keep('base_corpo', B.drill('base_corpo', body), 'preto')


if __name__ == '__main__':
    main()
