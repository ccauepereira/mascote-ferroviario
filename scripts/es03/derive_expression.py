"""Deriva engineering/measurements/expression_measures.csv dos marcos 2D da REF-002 e da REF-003.

python3 scripts/es03/derive_expression.py
São estimativas de leitura em imagem com perspectiva, sem calibração (reference_estimate).
scripts/sculpt_v06/validate.py mede as mesmas grandezas na malha.
"""
import csv
import io
import math
from pathlib import Path

NAME = 'engineering/measurements/expression_measures.csv'
MARKS = 'engineering/measurements/landmarks_2d.csv'
HEADER = ['measure_id', 'region_id', 'name', 'ref_id', 'view', 'landmarks', 'reference_value', 'unit',
          'tolerance', 'minimum', 'frame', 'source_type', 'method']
# Escala de leitura em px/mm: largura da cabeça (REF-002) e altura da figura (REF-003).
SCALE = {'REF-002': 8.03, 'REF-003': 4.1}


def angle(a, b):
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/(math.hypot(*a)*math.hypot(*b))))


def outputs(root):
    with open(Path(root)/MARKS, newline='', encoding='utf-8') as f:
        marks = {r['landmark_id']: (float(r['x_px']), float(r['y_px']), r['ref_id'], r['view']) for r in csv.DictReader(f)}
    rows = []

    def add(ident, region, name, ids, value, unit, tolerance, minimum, frame, method):
        pts = [marks[i] for i in ids]
        assert len({p[2:] for p in pts}) == 1, ident
        rows.append([ident, region, name, pts[0][2], pts[0][3], ';'.join(ids), f'{value(*pts):.2f}', unit,
                     tolerance, minimum, frame, 'reference_estimate', method])

    def mm(px, p):
        return px/SCALE[p[2]]

    def cover(c, low, a, b):
        r, dx, dy = low[1]-c[1], b[0]-a[0], b[1]-a[1]
        d = (dx*(c[1]-a[1])-dy*(c[0]-a[0]))/math.hypot(dx, dy)
        return (r-d)/(2*r)

    head, final = 'cabeça', 'pose final'
    add('EXP-IRIS-COVER', 'HEAD-EYE', 'Íris coberta pela pálpebra de cima', ['HEAD-EYE-003', 'HEAD-EYE-004', 'HEAD-EYE-005', 'HEAD-EYE-006'],
        cover, 'fração', '0.10', '', head, 'corda da borda da pálpebra sobre o diâmetro da íris, na perpendicular à borda')
    add('EXP-BROW-LEAD', 'HEAD-BROW', 'Supercílio à frente do olho, de perfil', ['HEAD-BROW-101', 'HEAD-EYE-102'],
        lambda a, b: mm(b[0]-a[0], a), 'mm', '3', '2', head, 'distância horizontal entre a frente do supercílio e a frente do olho')
    add('EXP-BROW-ANGLE', 'HEAD-BROW', 'Inclinação da borda do supercílio', ['HEAD-EYE-005', 'HEAD-EYE-006'],
        lambda a, b: math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])), '°', '10', '', head, 'reta da borda de baixo do supercílio sobre o olho, contra a horizontal')
    add('EXP-CORNER-EYE', 'HEAD-MOUTH', 'Canto da boca abaixo do centro da íris', ['HEAD-EYE-003', 'HEAD-MOUTH-003'],
        lambda a, b: mm(b[1]-a[1], a), 'mm', '1.5', '', head, 'diferença vertical')
    add('EXP-CORNER-SNOUT', 'HEAD-MOUTH', 'Canto da boca abaixo do centro da ponta do focinho', ['HEAD-SNOUT-002', 'HEAD-MOUTH-003'],
        lambda a, b: mm(b[1]-a[1], a), 'mm', '1.5', '', head, 'diferença vertical')
    add('EXP-SNOUT-FACE', 'HEAD-SNOUT', 'Largura do focinho ÷ largura do rosto', ['HEAD-SNOUT-003', 'HEAD-SNOUT-004', 'HEAD-CHEEK-001', 'HEAD-CHEEK-002'],
        lambda a, b, c, d: (b[0]-a[0])/(d[0]-c[0]), 'razão', '0.06', '', head, 'asas do focinho sobre largura máxima da cabeça')
    add('EXP-MOUTH-OPEN', 'HEAD-MOUTH', 'Abertura da boca, altura ÷ largura', ['HEAD-MOUTH-004', 'HEAD-MOUTH-005', 'HEAD-MOUTH-003', 'HEAD-MOUTH-006'],
        lambda a, b, c, d: (b[1]-a[1])/(d[0]-c[0]), 'razão', '0.06', '', head, 'vão entre os lábios no meio sobre a distância entre os cantos')
    add('EXP-TOOTH-GAP', 'HEAD-TEETH', 'Espaço entre dentes ÷ largura do dente', ['HEAD-TEETH-001', 'HEAD-TEETH-002', 'HEAD-TEETH-003'],
        lambda a, b, c: (c[0]-b[0])/(b[0]-a[0]), 'razão', '0.10', '', head, 'dentes centrais de cima, junto à gengiva')
    add('EXP-JAW-NECK', 'NECK', 'Ângulo entre a mandíbula, por baixo, e o pescoço', ['HEAD-CHIN-101', 'NECK-102', 'NECK-103'],
        lambda a, b, c: angle((a[0]-b[0], a[1]-b[1]), (c[0]-b[0], c[1]-b[1])), '°', '25', '', final, 'ângulo no ponto mais fundo da curva sob o queixo')
    add('EXP-NECK-SIDE', 'NECK', 'Pescoço visível de cada lado da mandíbula', ['NECK-001', 'HEAD-JAW-001'],
        lambda a, b: mm(b[0]-a[0], a), 'mm', '2', '', final, 'distância horizontal entre o contorno do pescoço e o da mandíbula, de frente')
    out = io.StringIO()
    w = csv.writer(out, lineterminator='\n')
    w.writerow(HEADER)
    w.writerows(rows)
    return {NAME: out.getvalue()}


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    for name, text in outputs(root).items():
        (root/name).write_text(text, encoding='utf-8')
        print(f'gerado {name}')
