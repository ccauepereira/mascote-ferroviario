"""Regras medidas da cauda na V7.2, só com Pillow (sem Blender).

python3 scripts/sculpt_v07_2/rules.py <malhas.pkl>     (pickle de sculpt_v07/export.py)

Vistas ortográficas a 4 px/mm. `measure` devolve os números; o validador decide o que passa.
"""
import json
import math
import pickle
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'sculpt_v07'))
import project as P  # noqa: E402

SHORTS = 'Shorts • pelve e coxas'
LEFT_LEG = [SHORTS, 'Perna E', 'Meião E', 'Chuteira E']
LOWER = ['Perna D', 'Perna E', 'Meião D', 'Meião E', 'Chuteira D', 'Chuteira E']


def mask(view, meshes, names):
    """Pixels cobertos pelas peças `names`, como conjunto de (coluna, linha)."""
    im = P.project(view, {n: meshes[n] for n in names if n in meshes})
    px = im.load()
    return {(x, y) for y in range(P.H) for x in range(P.W) if px[x, y]}


def to_mm(view, x, y):
    u = (x+.5)/P.S-P.U0
    return (u if view in ('back', 'side_right') else -u), P.Z1-(y+.5)/P.S


def nearest3(points, cloud, cell=6.0):
    grid = {}
    for p in cloud:
        grid.setdefault(tuple(int(c//cell) for c in p), []).append(p)
    best = 1e9
    for p in points:
        i, j, k = (int(c//cell) for c in p)
        r = 0
        while r <= 1+int(min(best, 60)//cell):
            for a in range(i-r, i+r+1):
                for b in range(j-r, j+r+1):
                    for c in (range(k-r, k+r+1) if a in (i-r, i+r) or b in (j-r, j+r) else (k-r, k+r)):
                        for q in grid.get((a, b, c), ()):
                            d = math.dist(p, q)
                            if d < best:
                                best = d
            r += 1
    return best


def measure(meshes, tip=None):
    """`tip` = (x, z) do fim do eixo; sem ele usa o ponto mais baixo em Y da malha."""
    tail = meshes['Cauda'][0]
    body_names = [n for n in meshes if n not in ('Cauda',)]
    front_tail = mask('front', meshes, ['Cauda'])
    front_body = mask('front', meshes, body_names)
    seen = front_tail-front_body
    leg = mask('front', meshes, LEFT_LEG)
    edge = {}                                                  # X mais externo da perna esquerda em cada linha
    for x, y in leg:
        X = to_mm('front', x, y)[0]
        edge[y] = min(edge.get(y, 0), X)
    inside = [(x, y) for x, y in seen if to_mm('front', x, y)[0] > edge.get(y, 0)]
    outside = [to_mm('front', x, y) for x, y in seen if (x, y) not in set(inside)]
    end = max(line_end(tail), key=lambda v: v[2])
    near_tip = [(x, y) for x, y in front_tail if math.dist(to_mm('front', x, y), (end[0], end[2])) < 5]
    out_hem = [v[2] for v in meshes[SHORTS][0] if v[0] < -20]                  # bainha do lado esquerdo
    others = mask('front', meshes, [n for n in body_names if not n.startswith('Escudo')])
    tip_gap = min((math.dist(to_mm('front', *a), to_mm('front', *b)) for a in near_tip for b in others
                   if abs(a[0]-b[0]) < 80 and abs(a[1]-b[1]) < 80), default=99.0)
    zs = [to_mm('front', x, y)[1] for x, y in seen]
    out = {'front_seen': len(seen), 'front_between_legs': len(inside),
           'between_box': [(round(min(c), 1), round(max(c), 1)) for c in zip(*(to_mm('front', *p) for p in inside))] if inside else None,
           'front_outside_x': min((x for x, _ in outside), default=0.0), 'front_outside_z': (min(zs, default=0), max(zs, default=0)),
           'tip_z': end[2], 'tip_x': end[0], 'tip_y': end[1], 'tip_front_gap': tip_gap,
           'hem_z': min(out_hem), 'sock_top_z': max(v[2] for v in meshes['Meião E'][0]),
           'low_z': min(v[2] for v in tail), 'rear_y': min(v[1] for v in tail), 'left_x': min(v[0] for v in tail)}
    # costas: centro da cauda por altura, de cima para baixo, até começar o desvio
    rows = {}
    for x, y in mask('back', meshes, ['Cauda']):
        X, Z = to_mm('back', x, y)
        rows.setdefault(round(Z), []).append(X)
    mid = {z: (min(v)+max(v))/2 for z, v in rows.items()}
    top = max(mid)
    turn = next((z for z in range(top, 0, -1) if z in mid and abs(mid[z]) > 1), None)
    out['back_centred_from'] = top
    out['back_turn_z'] = turn
    out['back_right_of_centre'] = max((mid[z] for z in mid if turn and z <= turn), default=0.0)
    sample = tail[::3]
    out['gap_legs'] = min(nearest3(sample, meshes[n][0][::3]) for n in LOWER if n in meshes)
    out['gap_arms'] = min(nearest3(sample, meshes[n][0][::3]) for n in ('Braço D', 'Braço E'))
    out['gap_shorts_below_80'] = nearest3([v for v in tail if v[2] < 80], meshes[SHORTS][0])
    base = [n for n in meshes if n.startswith('Escudo')]
    out['gap_base'] = min(v[2] for v in tail)-12.0 if not base else nearest3(sample, meshes[base[0]][0])
    return out


def line_end(tail):
    """Os vértices do fim do eixo: o topo da parte mais distante do plano médio e atrás do joelho."""
    low = [v for v in tail if v[0] < -38 and v[2] > 55]
    return low or tail


if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as f:
        got = measure(pickle.load(f))
    if len(sys.argv) > 2:                            # o validador, dentro do Blender, lê o JSON
        Path(sys.argv[2]).write_text(json.dumps(got), encoding='utf-8')
    for k, v in got.items():
        print(f'{k:22} {v}')
