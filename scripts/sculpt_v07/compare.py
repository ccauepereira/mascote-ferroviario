"""Compara V6, V7 e referências nas quatro vistas ortográficas.

python3 scripts/sculpt_v07/compare.py <v6.pkl> <v7.pkl> [saída.json]      (pickles de export.py)

Grava engineering/measurements/v07_contour_comparison.csv e v07_landmark_comparison.csv, ou só o JSON
quando `saída.json` é dado. Tolerância da distância média: o erro de leitura já registrado em
reference_proportions.csv (1,00 mm na REF-002 e 1,97 mm na REF-003), ponderado pelos pontos de cada
vista; P95: o dobro. Os valores vêm da ES-03, anteriores à V7.
"""
import csv
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import project as P  # noqa: E402

READING = {'front': 1.00, 'back': 1.97, 'side_left': 1.97, 'side_right': 1.97}
NAMES = {'front': 'frente', 'back': 'costas', 'side_left': 'perfil esquerdo', 'side_right': 'perfil direito'}
CONTOUR = ['region', 'view', 'v6_mean_mm', 'v6_p95_mm', 'v6_max_mm', 'v7_mean_mm', 'v7_p95_mm', 'v7_max_mm', 'v7_width_error_mm',
           'mean_tolerance_mm', 'p95_tolerance_mm', 'within', 'trend', 'source_type']
LANDMARK = ['metric_id', 'name', 'view', 'reference_mm', 'v6_mm', 'v7_mm', 'v7_deviation_mm', 'tolerance_mm', 'within', 'source_type', 'notes']


class Seen:
    """Medidas simples sobre a máscara de uma vista."""

    def __init__(self, mask, view):
        self.px, self.view = mask.load(), view

    def points(self, *groups):
        codes = {P.CODE[g] for g in groups}
        k = 1 if self.view in ('back', 'side_right') else -1
        return [(((x+.5)/P.S-P.U0)*k, P.Z1-(y+.5)/P.S) for y in range(P.H) for x in range(P.W) if self.px[x, y] in codes]


def span(pts, axis, at=None):
    """Extensão em um eixo; `at` limita a uma faixa de ±0,3 mm em altura."""
    vs = [p[axis] for p in pts if at is None or abs(p[1]-at) < .3]
    return max(vs)-min(vs)+1/P.S if vs else math.nan


def metrics(masks):
    f, s = Seen(masks['front'], 'front'), Seen(masks['side_left'], 'side_left')
    shirt, arms, shorts = f.points('camisa_C'), f.points('braco_D', 'braco_E'), f.points('short_C')
    socks, right_sock = f.points('meiao_D', 'meiao_E'), f.points('meiao_D')
    shoes, right_shoe = f.points('chuteira_D', 'chuteira_E'), f.points('chuteira_D')
    tail, fist = s.points('cauda_C'), [p for p in f.points('braco_D') if p[1] < 99]
    side_shirt, side_shoe = s.points('camisa_C', 'braco_E'), s.points('chuteira_E')
    chest = [p for p in side_shirt if p[1] > 128]
    top = max((p for p in tail if p[0] < -40), key=lambda p: p[1], default=(0, math.nan))
    hem = [p[1] for p in shirt if abs(p[0]) < 2]
    return {
        'M-SHOULDER-WIDTH': span(shirt, 0, 143), 'M-ARM-WIDTH': span(arms, 0), 'M-WAIST-WIDTH': span(shirt+shorts, 0, 102.5),
        'M-WAIST-HEIGHT': min(hem)-12, 'M-SHORTS-HEM-WIDTH': span(shorts, 0, 69.5), 'M-SHORTS-HEM-HEIGHT': min(p[1] for p in shorts)-12,
        'M-SOCKTOP-HEIGHT': max(p[1] for p in right_sock)-12, 'M-SOCKS-WIDTH': span(socks, 0),
        'M-FIST-BOTTOM': min(p[1] for p in fist)-12, 'M-FIST-WIDTH': span(fist, 0, 89.4),
        'M-SHOE-OUTER': span(shoes, 0), 'M-SHOE-WIDTH': span(right_shoe, 0), 'M-SHOE-LENGTH': span(side_shoe, 0),
        'M-CHEST-DEPTH': span(chest, 0), 'M-TAIL-TIP-HEIGHT': top[1]-12, 'M-TAIL-LOW-HEIGHT': min(p[1] for p in tail)-12,
        'TAIL-BACK-Y': min(p[0] for p in tail)}


TABLE = [('M-SHOULDER-WIDTH', 'Largura dos deltoides em Z 143', 'front', 'altura do marco ARM-SHOULDER-001/002'),
         ('M-ARM-WIDTH', 'Largura total com os braços', 'front', ''), ('M-WAIST-WIDTH', 'Largura da cintura em Z 102,5', 'front', ''),
         ('M-WAIST-HEIGHT', 'Altura da barra da camisa sobre o cós, no eixo', 'front', ''),
         ('M-SHORTS-HEM-WIDTH', 'Largura do short na bainha, em Z 69,5', 'front', ''),
         ('M-SHORTS-HEM-HEIGHT', 'Altura do ponto baixo da bainha', 'front', ''),
         ('M-SOCKTOP-HEIGHT', 'Altura do ponto alto da borda do meião', 'front', 'borda inclinada; marco lido entre os dois lados'),
         ('M-SOCKS-WIDTH', 'Largura externa dos meiões', 'front', ''), ('M-FIST-BOTTOM', 'Altura da base do punho', 'front', ''),
         ('M-FIST-WIDTH', 'Largura do punho em Z 89,4', 'front', ''), ('M-SHOE-OUTER', 'Largura externa das chuteiras', 'front', ''),
         ('M-SHOE-WIDTH', 'Largura de uma chuteira', 'front', ''), ('M-SHOE-LENGTH', 'Comprimento da chuteira no perfil', 'side_left', 'extensão em Y, não ao longo do pé'),
         ('M-CHEST-DEPTH', 'Profundidade do peito', 'side_left', ''), ('M-TAIL-TIP-HEIGHT', 'Altura da ponta da cauda', 'side_left', ''),
         ('M-TAIL-LOW-HEIGHT', 'Altura do arco inferior da cauda', 'side_left', '')]


def width_error(view, mask, polygons, zone, group, keep):
    """Mediana do erro absoluto de largura, linha a linha, do lado visível da região."""
    a, b = Seen(P.reference_mask(view, polygons), view), Seen(mask, view)
    out = []
    for side in ('C', 'D', 'E'):
        name = f'{group}_{side}'
        if name not in polygons:
            continue
        rows = []
        for s in (a, b):
            line = {}
            for u, z in s.points(name):
                if keep(view, u, z):
                    lo, hi = line.get(z, (99, -99))
                    line[z] = min(lo, u), max(hi, u)
            rows.append(line)
        out += [abs((rows[0][z][1]-rows[0][z][0])-(rows[1][z][1]-rows[1][z][0])) for z in rows[0].keys() & rows[1].keys()]
    return sorted(out)[len(out)//2] if out else math.nan


def _width(args):
    import pickle
    view, mask, polygons = args
    return {(z, view): width_error(view, mask, polygons, z, g, k) for z, g, k, _ in P.ZONES}


def run(old, new, root=P.ROOT):
    import multiprocessing as mp
    zones6, masks6 = P.compare_all(old, root)
    zones7, masks7 = P.compare_all(new, root)
    ref = P.reference(root)
    with mp.get_context('fork').Pool(4) as pool:
        widths = {k: v for part in pool.map(_width, [(v, masks7[v], ref[v]) for v in P.FRAME]) for k, v in part.items()}
    contour = []
    for zone, *_ in P.ZONES:
        for view in ['todas', *P.FRAME]:
            a = [r for r in zones6.get(zone, []) if view in ('todas', r[3])]
            b = [r for r in zones7.get(zone, []) if view in ('todas', r[3])]
            if not b:
                continue
            tol = sum(READING[r[3]] for r in b)/len(b)
            v6, v7 = P.summary(a) if a else (math.nan,)*3, P.summary(b)
            ws = [w for (z, v), w in widths.items() if z == zone and view in ('todas', v) and not math.isnan(w)]
            contour.append([zone, view, *v6, *v7, sum(ws)/len(ws) if ws else math.nan, tol, 2*tol, bool(v7[0] <= tol and v7[1] <= 2*tol),
                            'melhorou' if v7[0] < v6[0]-.1 else 'piorou' if v7[0] > v6[0]+.1 else 'igual'])
    m6, m7 = metrics(masks6), metrics(masks7)
    with open(Path(root)/'engineering/measurements/reference_proportions.csv', newline='', encoding='utf-8') as f:
        target = {(r['metric_id'], r['view']): (float(r['estimate_mm']), float(r['reading_error_mm'])) for r in csv.DictReader(f)}
    marks = []
    for key, name, view, note in TABLE:
        value, error = target[key, view]
        # Duas leituras independentes em cada medida: erro combinado, com fator 2.
        tol = 2*error
        marks.append([key, name, view, value, m6[key], m7[key], m7[key]-value, tol, bool(abs(m7[key]-value) <= tol), note])
    return {'contour': contour, 'landmark': marks, 'extra': {'v6': m6, 'v7': m7}}


def cell(v):
    return f'{v:.2f}' if isinstance(v, float) else ('sim' if v else 'não') if isinstance(v, bool) else v


if __name__ == '__main__':
    result = run(*sys.argv[1:3])
    if len(sys.argv) > 3:
        Path(sys.argv[3]).write_text(json.dumps(result, ensure_ascii=False), encoding='utf-8')
    else:
        for name, header, body in (('v07_contour_comparison', CONTOUR, [r+['reference_estimate'] for r in result['contour']]),
                                   ('v07_landmark_comparison', LANDMARK, [r[:-1]+['reference_estimate', r[-1]] for r in result['landmark']])):
            with open(P.ROOT/f'engineering/measurements/{name}.csv', 'w', newline='', encoding='utf-8') as f:
                csv.writer(f, lineterminator='\n').writerows([header, *[[cell(v) for v in r] for r in body]])
            print(f'engineering/measurements/{name}.csv: {len(body)} linhas')
