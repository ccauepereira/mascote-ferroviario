"""Deriva proporções 2D e desvios da V2 a partir dos CSVs de marcos e medidas.

python3 scripts/es03/derive_proportions.py          # grava os dois CSVs
"""
import csv
import io
from pathlib import Path

FIGURE_MM = 188.0          # personagem: solas até o topo da crista
READING_ERROR_PX = 4       # erro estimado por marco (ver landmarks_2d.csv)
FIGURES = {  # vista: (marco do topo, marco das solas)
    'front': ('HEAD-FIN-001', 'BODY-SOLE-001'),
    'side_left': ('BODY-TOP-101', 'BODY-SOLE-101'),
    'back': ('BODY-TOP-201', 'BODY-SOLE-201'),
}
# (métrica, marco A, marco B, eixo). 'midA+B' = ponto médio de dois marcos.
PAIRS = [
    ('M-HEAD-HEIGHT', 'HEAD-FIN-001', 'HEAD-CHIN-001', 'y'),
    ('M-HEAD-HEIGHT', 'HEAD-FIN-101', 'HEAD-CHIN-101', 'y'),
    ('M-HEAD-WIDTH', 'HEAD-CHEEK-001', 'HEAD-CHEEK-002', 'x'),
    ('M-FIN-ABOVE-SKULL', 'HEAD-FIN-001', 'HEAD-CRANIUM-001', 'y'),
    ('M-EYE-SPACING', 'HEAD-EYE-001', 'HEAD-EYE-002', 'x'),
    ('M-EYE-HEIGHT', 'HEAD-EYE-001', 'BODY-SOLE-001', 'y'),
    ('M-EYE-HEIGHT', 'HEAD-EYE-101', 'BODY-SOLE-101', 'y'),
    ('M-SNOUT-HEIGHT', 'HEAD-SNOUT-002', 'BODY-SOLE-001', 'y'),
    ('M-SNOUT-HEIGHT', 'HEAD-SNOUT-101', 'BODY-SOLE-101', 'y'),
    ('M-CHIN-HEIGHT', 'HEAD-CHIN-001', 'BODY-SOLE-001', 'y'),
    ('M-CHIN-HEIGHT', 'HEAD-CHIN-101', 'BODY-SOLE-101', 'y'),
    ('M-MOUTH-WIDTH', 'HEAD-MOUTH-001', 'HEAD-MOUTH-002', 'x'),
    ('M-HEAD-DEPTH', 'HEAD-SNOUT-101', 'NECK-BACK-101', 'x'),
    ('M-SHOULDER-WIDTH', 'ARM-SHOULDER-001', 'ARM-SHOULDER-002', 'x'),
    ('M-ARM-WIDTH', 'ARM-OUTER-001', 'ARM-OUTER-002', 'x'),
    ('M-WAIST-WIDTH', 'CLOTH-WAIST-001', 'CLOTH-WAIST-002', 'x'),
    ('M-WAIST-HEIGHT', 'CLOTH-WAISTBAND-001', 'BODY-SOLE-001', 'y'),
    ('M-SHORTS-HEM-WIDTH', 'CLOTH-HEM-001', 'CLOTH-HEM-002', 'x'),
    ('M-SHORTS-HEM-HEIGHT', 'CLOTH-HEM-003', 'BODY-SOLE-001', 'y'),
    ('M-SOCKTOP-HEIGHT', 'LEG-SOCK-001', 'BODY-SOLE-001', 'y'),
    ('M-SOCKS-WIDTH', 'LEG-SOCK-002', 'LEG-SOCK-003', 'x'),
    ('M-FIST-BOTTOM', 'HAND-FIST-004', 'BODY-SOLE-001', 'y'),
    ('M-FIST-WIDTH', 'HAND-FIST-001', 'HAND-FIST-002', 'x'),
    ('M-FIST-HEIGHT', 'HAND-FIST-003', 'HAND-FIST-004', 'y'),
    ('M-SHOE-OUTER', 'CLEAT-OUT-001', 'CLEAT-OUT-002', 'x'),
    ('M-SHOE-SPACING', 'midCLEAT-OUT-001+CLEAT-IN-001', 'midCLEAT-IN-002+CLEAT-OUT-002', 'x'),
    ('M-SHOE-WIDTH', 'CLEAT-OUT-001', 'CLEAT-IN-001', 'x'),
    ('M-SHOE-LENGTH', 'CLEAT-FRONT-101', 'CLEAT-HEEL-101', 'x'),
    ('M-CHEST-DEPTH', 'TORSO-CHEST-101', 'TORSO-BACK-101', 'x'),
    ('M-SNOUT-BEYOND-CHEST', 'HEAD-SNOUT-101', 'TORSO-CHEST-101', 'x'),
    ('M-TAIL-LATERAL', 'BODY-AXIS-001', 'TAIL-SIDE-001', 'x'),
    ('M-TAIL-TIP-HEIGHT', 'TAIL-TIP-001', 'BODY-SOLE-001', 'y'),
    ('M-TAIL-TIP-HEIGHT', 'TAIL-TIP-101', 'BODY-SOLE-101', 'y'),
    ('M-TAIL-LOW-HEIGHT', 'TAIL-LOW-001', 'BODY-SOLE-001', 'y'),
    ('M-TAIL-LOW-HEIGHT', 'TAIL-LOW-101', 'BODY-SOLE-101', 'y'),
    ('M-TAIL-REACH', 'HEAD-SNOUT-101', 'TAIL-BACK-101', 'x'),
    ('M-JAW-SETBACK', 'HEAD-SNOUT-101', 'HEAD-JAW-101', 'x'),
]
P_HEADER = ['proportion_id', 'metric_id', 'ref_id', 'view', 'from_landmark', 'to_landmark', 'axis',
            'pixels', 'figure_height_px', 'ratio', 'estimate_mm', 'reading_error_mm', 'source_type']
D_HEADER = ['deviation_id', 'metric_id', 'region_id', 'ref_id', 'view', 'reference_mm', 'v02_mm',
            'v02_minus_reference_mm', 'difference_pct', 'reading_error_mm', 'assessment']


def read(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def derive(root):
    """Devolve (linhas de proporções, linhas de desvios)."""
    base = Path(root)/'engineering/measurements'
    marks = {m['landmark_id']: m for m in read(base/'landmarks_2d.csv')}
    v02 = {m['metric_id']: m for m in read(base/'v02_measurements.csv')}

    def point(name):
        if name.startswith('mid'):
            a, b = (marks[n] for n in name[3:].split('+'))
            return {**a, **{k: (float(a[k])+float(b[k]))/2 for k in ('x_px', 'y_px')}}
        return marks[name]

    props, devs = [], []
    for i, (metric, a, b, axis) in enumerate(PAIRS, 1):
        pa, pb = point(a), point(b)
        view = pa['view']
        top, sole = (marks[n] for n in FIGURES[view])
        figure = float(sole['y_px'])-float(top['y_px'])
        pixels = abs(float(pb[axis+'_px'])-float(pa[axis+'_px']))
        ratio = pixels/figure
        estimate = ratio*FIGURE_MM
        error = 2*READING_ERROR_PX*FIGURE_MM/figure
        props.append([f'P-{i:03d}', metric, pa['ref_id'], view, a, b, axis, f'{pixels:.1f}',
                      f'{figure:.0f}', f'{ratio:.4f}', f'{estimate:.2f}', f'{error:.2f}', 'reference_estimate'])
        current = float(v02[metric]['value'])
        diff = current-estimate
        state = 'compatible' if abs(diff) <= max(error, .05*estimate) else 'divergent'
        devs.append([f'D-{i:03d}', metric, v02[metric]['region_id'], pa['ref_id'], view, f'{estimate:.2f}',
                     f'{current:.2f}', f'{diff:+.2f}', f'{100*diff/estimate:+.1f}', f'{error:.2f}', state])
    return props, devs


def render(header, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator='\n')
    w.writerow(header)
    w.writerows(rows)
    return out.getvalue()


def outputs(root):
    props, devs = derive(root)
    return {'engineering/measurements/reference_proportions.csv': render(P_HEADER, props),
            'engineering/measurements/v02_deviations.csv': render(D_HEADER, devs)}


if __name__ == '__main__':
    ROOT = Path(__file__).resolve().parents[2]
    for name, text in outputs(ROOT).items():
        (ROOT/name).write_text(text, encoding='utf-8')
        print(name, len(text.splitlines())-1, 'linhas')
