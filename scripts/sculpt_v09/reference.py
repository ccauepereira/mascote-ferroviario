"""Lê as divisas de cor na REF-002/003 (Pillow; sem Blender) e grava só números, em pixels da referência.

python3 scripts/sculpt_v09/reference.py

O canal verde separa branco (≈ 200) de vermelho e de preto (≈ 15): cada divisa é o ponto em que ele cruza
a metade entre os dois lados, com fração de pixel. As imagens são privadas (UD-014); o CSV só tem coordenadas.
"""
import csv
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts/sculpt_v07'))
import project as P  # noqa: E402

CSV = ROOT/'engineering/measurements/color_boundaries_2d.csv'
IMAGES = {'front': 'REF-002.jpeg', 'back': 'REF-003.jpeg', 'side_left': 'REF-003.jpeg', 'side_right': 'REF-003.jpeg'}
# Cantos dos escudos e centros das estrelas na REF-002, em mm (u, z): cruzamento das retas ajustadas às bordas do
# contorno preto (meia altura no verde) e, nas estrelas, meio da caixa dos pixels dourados.
MARKS = {'escudo_peito': {'topo_direita': (13.36, 135.27), 'topo_esquerda': (-13.27, 135.27), 'ponta': (0.0, 109.71)},
         'escudo_short': {'topo_direita': (-19.2, 75.97), 'topo_esquerda': (-26.68, 77.25), 'ponta': (-24.25, 68.12)},
         'estrela_short': {'centro': (-23.12, 78.20)}}
MARKS_CSV = ROOT/'engineering/measurements/color_emblems_2d.csv'
# (região, vista, u de, u até, z de baixo, z de cima, passo em mm); u e z na escala da V8
WINDOWS = [
    ('camisa', 'front', 14.6, 26.0, 106, 137, .4), ('camisa', 'front', -26.0, -14.6, 106, 137, .4),
    ('camisa', 'back', -22.0, 22.0, 107, 137, .5),
    ('camisa', 'side_left', 5.5, 19.5, 107, 137, .5), ('camisa', 'side_right', 4.5, 19.0, 107, 137, .5),
    ('punho_D', 'front', 29.2, 45.5, 122, 138, .4), ('punho_E', 'front', -45.5, -29.2, 122, 138, .4),
    ('punho_D', 'back', 26.0, 43.0, 122, 138, .4), ('punho_E', 'back', -43.0, -26.0, 122, 138, .4),
    ('punho_E', 'side_left', -23.5, 3.2, 122, 138, .5), ('punho_D', 'side_right', -23.5, 2.2, 122, 138, .5)]


def pixel(view, u, z):
    k, sole, x0, m0, sign = P.FRAME[view]
    return x0+(u-m0)*k/sign, sole-(z-12)*k


def runs(column):
    """Trechos escuros no verde de uma coluna, de cima para baixo: [(começo, fim, cor)] com fração de pixel."""
    out, start = [], None
    g = [c[1] for c in column]
    for i in range(1, len(g)):
        for a, b, down in ((g[i-1], g[i], True), (g[i], g[i-1], False)):
            if a >= 100 > b:
                at = i-1+(g[i-1]-100)/(g[i-1]-g[i])
                if down:
                    start = at
                elif start is not None:
                    mid = column[int((start+at)/2+.5)]
                    out.append((start, at, 'vermelho' if mid[0] > 2.2*max(mid[1], 1)+40 else 'preto'))
                    start = None
    if start is not None:                                 # o preto do punho encosta no braço cinza
        mid = column[min(len(column)-1, int(start+3))]
        out.append((start, None, 'vermelho' if mid[0] > 2.2*max(mid[1], 1)+40 else 'preto'))
    return out


def refine(column, at):
    """Meio exato entre os dois patamares ao lado da divisa."""
    i = int(at)
    lo, hi = max(0, i-4), min(len(column)-1, i+5)
    a, b = column[lo][1], column[hi][1]
    half = (a+b)/2
    for j in range(lo, hi):
        p, q = column[j][1], column[j+1][1]
        if (p-half)*(q-half) <= 0 and p != q:
            return j+(p-half)/(p-q)
    return at


def rim(column, start):
    """Fim do preto do punho: a borda da barra, onde o verde sobe do preto (≈ 15–35) para o cinza do braço."""
    i = int(start)+2
    low = min(range(i, min(i+14, len(column))), key=lambda j: column[j][1])
    for j in range(low, len(column)-1):
        if column[j+1][1] >= column[low][1]+22:
            a, b, half = column[j][1], column[j+1][1], column[low][1]+22
            return j+(half-a)/(b-a) if b > a else j
    return len(column)-1


def read(root=ROOT):
    from PIL import Image
    rows, images = [], {}
    for region, view, u0, u1, z0, z1, step in WINDOWS:
        name = IMAGES[view]
        im = images.setdefault(name, Image.open(root/'references/private'/name).convert('RGB').load())
        n = round((u1-u0)/step)
        for i in range(n+1):
            u = u0+(u1-u0)*i/n
            x, top = pixel(view, u, z1)
            x, y0, y1 = round(x), int(top), int(pixel(view, u, z0)[1])
            column = [im[x, y] for y in range(y0, y1)]
            found = runs(column)
            if [c for *_, c in found[:2]] != ['vermelho', 'preto'] or not 3 < found[0][1]-found[0][0]:
                continue
            red, black = found[0], found[1]
            edges = [('vermelha_topo', red[0]), ('vermelha_base', red[1]), ('preta_topo', black[0])]
            if region == 'camisa':
                edges.append(('preta_base', black[1]))
            else:
                rows.append((region, 'barra', view, x, round(y0+rim(column, black[0]), 2)))
            for key, at in edges:
                if at is not None:
                    rows.append((region, key, view, x, round(y0+refine(column, at), 2)))
    return steady(rows)


def steady(rows):
    """Tira as colunas em que algo passa na frente da faixa: a espessura lida foge da mediana da vista."""
    column = {}
    for region, key, view, x, y in rows:
        column.setdefault((region, view), {}).setdefault(x, {})[key] = y
    bad = set()
    for (region, view), xs in column.items():
        k = P.FRAME[view][0]
        for a, b, limit in (('vermelha_topo', 'vermelha_base', .8), ('vermelha_base', 'preta_topo', .8), ('preta_topo', 'preta_base', .8), ('preta_topo', 'barra', .7)):
            sizes = sorted((c[b]-c[a])/k for c in xs.values() if a in c and b in c)
            if sizes:
                mid = sizes[len(sizes)//2]
                bad |= {(region, view, x) for x, c in xs.items() if a in c and b in c and abs((c[b]-c[a])/k-mid) > limit}
    return [r for r in rows if (r[0], r[2], r[3]) not in bad]


if __name__ == '__main__':
    rows = read()
    with open(CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['region', 'boundary', 'view', 'x_px', 'y_px'])
        w.writerows(rows)
    with open(MARKS_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['emblem', 'point', 'view', 'x_px', 'y_px'])
        for name, points in MARKS.items():
            for point, (u, z) in points.items():
                w.writerow([name, point, 'front', *(round(c, 2) for c in pixel('front', u, z))])
    seen = {}
    for region, key, view, x, y in rows:
        seen.setdefault((region, key, view), []).append(P.to_mm(view, x, y))
    for k, v in seen.items():
        v.sort()
        print(*k, len(v), ' '.join(f'({u:.0f},{z:.1f})' for u, z in v[::max(1, len(v)//7)]))
