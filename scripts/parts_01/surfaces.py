"""Transforma os campos em malha (Python puro, sem Blender) e grava em pickle para o build.py.

python3 scripts/parts_01/surfaces.py <sock|shoe> <pasta> [passo em mm, padrão 0,25]
"""
import math
import pickle
import sys
from itertools import product
from pathlib import Path

sys.dont_write_bytecode = True
import shapes as F
from mesh import polygonize

BOX = {'sock': ((6, -22, 23), (36, 10, 60)), 'shoe': ((13, -19, 8), (46, 26, 36))}

COARSE = 4.0


class Scout:
    """O mesmo campo, com uma grade grossa que dispensa os blocos longe da superfície."""

    def __init__(self, field, lo, hi):
        self.field, self.far, self.close = field, {}, {}
        for i, j, k in product(*(range(math.floor((a-3)/COARSE), math.ceil((b+3)/COARSE)) for a, b in zip(lo, hi))):
            self.far[i, j, k] = field(*((c+.5)*COARSE for c in (i, j, k)))

    def __call__(self, *a):
        return self.field(*a)

    def near(self, x, y, z, r):
        d = self.far.get((math.floor(x/COARSE), math.floor(y/COARSE), math.floor(z/COARSE)))
        if d is not None and abs(d) > 1.35*(COARSE*.87+r)+1.5:
            return d, self.field.ops
        key = math.floor(x/2), math.floor(y/2), math.floor(z/2)
        d = self.close.get(key)
        if d is None:
            d = self.close[key] = self.field(*((c+.5)*2 for c in key))
        if abs(d) > 1.35*(1.74+r)+1:
            return d, self.field.ops
        return self.field.near(x, y, z, r)


if __name__ == '__main__':
    name, out = sys.argv[1], Path(sys.argv[2])
    step = float(sys.argv[3]) if len(sys.argv) > 3 else .25
    out.mkdir(parents=True, exist_ok=True)
    data = polygonize(Scout(getattr(F, name)(), *BOX[name]), *BOX[name], step, relax=1, workers=4)
    (out/f'{name}.pkl').write_bytes(pickle.dumps(data))
    print(name, len(data[0]), 'vértices')
