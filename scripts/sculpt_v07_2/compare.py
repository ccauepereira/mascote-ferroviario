"""Contorno e marcos da cauda, V7 × V7.2, contra a REF-002 (frente) e a REF-003 (costas e perfis).

python3 scripts/sculpt_v07_2/compare.py <v07.pkl> <v07_2.pkl>     (pickles de sculpt_v07/export.py)

Grava engineering/measurements/v07_2_tail_comparison.csv. O polígono de frente da cauda está em
v07_2_tail_ref002.csv; os de costas e perfil são os da V7 (body_contours_2d.csv). Onde as duas
referências discordam, o desvio é registrado e não "corrigido" (UD-021).
"""
import csv
import multiprocessing as mp
import pickle
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'sculpt_v07'))
import project as P  # noqa: E402

FRONT = 'engineering/measurements/v07_2_tail_ref002.csv'
OUT = 'engineering/measurements/v07_2_tail_comparison.csv'
FIELDS = ['metric', 'view', 'ref_id', 'reference_mm', 'v7_mm', 'v7_2_mm', 'source_type', 'notes']
REF = {'front': 'REF-002', 'back': 'REF-003', 'side_left': 'REF-003', 'side_right': 'REF-003'}
# De frente a cauda passa atrás de tudo, e as bordas cortadas pela perna não medem a cauda.
P.ORDER['front'] = ['cauda', *P.ORDER['front']]
P.HIDDEN['front'] = {('cauda', g) for g in ('perna', 'meiao', 'chuteira', 'short', 'camisa', 'braco')}
P.ZONES = [z for z in P.ZONES if z[1] != 'cauda']+[('Cauda', 'cauda', lambda v, u, z: True, 1.5)]


def polygons():
    out = P.reference()
    with open(P.ROOT/FRONT, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            u, z = P.to_mm('front', float(r['x_px']), float(r['y_px']))
            out['front'].setdefault(r['group'], []).append((u, z, r['status']))
    return out


def _job(args):
    source, view, polys = args
    meshes = pickle.loads(Path(source).read_bytes())
    zones, mask = P.compare(view, meshes, polys)
    px = mask.load()
    pts = [(((x+.5)/P.S-P.U0)*(1 if view in ('back', 'side_right') else -1), P.Z1-(y+.5)/P.S)
           for y in range(P.H) for x in range(P.W) if px[x, y] == P.CODE['cauda_C']]
    rows = [r for items in zones.values() for r in items if r[4] == 'cauda_C']
    return source, view, (P.summary(rows) if rows else None), pts


def landmarks(view, pts):
    """{marca: valor} de uma vista, em mm (altura sobre a sola)."""
    if not pts:
        return {}
    if view == 'front':
        far = [p for p in pts if p[0] < -38]
        return {'ponta, altura sobre a sola': max(p[1] for p in far)-12 if far else None,
                'fundo do arco, altura sobre a sola': min(p[1] for p in pts)-12,
                'extremo lateral, |X|': max(abs(p[0]) for p in pts)}
    if view.startswith('side'):
        y = [-p[0] if view == 'side_right' else p[0] for p in pts]
        return {'fundo do arco, altura sobre a sola': min(p[1] for p in pts)-12,
                'alcance para trás, |Y|': max(abs(v) for v in y)}
    return {'fundo do arco, altura sobre a sola': min(p[1] for p in pts)-12,
            'extremo lateral, |X|': max(abs(p[0]) for p in pts)}


def main(old, new):
    polys = polygons()
    with mp.get_context('fork').Pool(4) as pool:
        got = {(s, v): (c, p) for s, v, c, p in pool.map(_job, [(s, v, polys[v]) for s in (old, new) for v in P.FRAME])}
    rows = []
    for view in P.FRAME:
        for i, label in enumerate(('contorno, distância média', 'contorno, P95', 'contorno, máxima')):
            a, b = got[old, view][0], got[new, view][0]
            rows.append([label, view, REF[view], '', a and f'{a[i]:.2f}', b and f'{b[i]:.2f}', 'reference_estimate', ''])
        mine = [(u, z) for u, z, _ in polys[view].get('cauda_C', [])]
        ref, a, b = landmarks(view, mine), landmarks(view, got[old, view][1]), landmarks(view, got[new, view][1])
        for k in b:
            note = ''
            if view == 'front' and k.startswith('ponta'):
                note = 'a V7 não mostrava a ponta por fora da perna'
            fmt = lambda v: '' if v is None else f'{v:.2f}'
            rows.append([k, view, REF[view], fmt(ref.get(k)), fmt(a.get(k)), fmt(b.get(k)), 'reference_estimate', note])
    with open(P.ROOT/OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(FIELDS)
        w.writerows(rows)
    for r in rows:
        print('{:36} {:11} ref {:>6}  V7 {:>6}  V7.2 {:>6}'.format(r[0], r[1], str(r[3]), str(r[4]), str(r[5])))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
