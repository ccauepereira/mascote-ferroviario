"""Tamanho real de cada relevo: a malha salva contra a mesma cabeça sem aquela camada.

python3 scripts/sculpt_v06/ablate.py <vertices.json> <saida.json> [processos]
O JSON de entrada traz [ponto, área] de cada vértice, exportados do BLEND. Para cada
operação do catálogo o campo é avaliado sem ela nos vértices próximos: a distância do
vértice a essa superfície é o relevo que ficou na malha, já com a perda da suavização.
Só conta onde a receita também tem o relevo: malha amassada ou alisada não passa.
Largura = área acima da meia altura ÷ comprimento; em covinhas, o diâmetro do círculo
de mesma área.
"""
import json
import math
import multiprocessing as mp
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
CELL = 3.0
_g = {}


def kept(v, p):
    """Relevo presente na malha e na receita, no mesmo sentido e no mesmo ponto."""
    if abs(v) < .25:                               # abaixo disso não muda o resultado
        return abs(v)
    expected = v-_g['full'](*p)
    return min(abs(v), abs(expected)) if v*expected > 0 else 0.0


def values(field, bound, neck):
    """(relevo, área) nos vértices do lado X+ dentro de `bound`."""
    import shape as S
    cx, cy, cz, r = bound
    wx, wy, wz = (cx, cy, cz) if neck else S.to_world(cx, cy, cz, side=1)
    n = math.ceil((r+1.5)/CELL)+1
    i0, j0, k0 = (round(v/CELL) for v in (wx, wy, wz))
    out = []
    for i in range(i0-n, i0+n+1):
        for j in range(j0-n, j0+n+1):
            for k in range(k0-n, k0+n+1):
                for (x, y, z), a in _g['grid'].get((i, j, k), ()):
                    p = (abs(x), y, z) if neck else S.to_head(x, y, z)
                    if x >= 0 and math.dist((abs(p[0]), p[1], p[2]), (cx, cy, cz)) < r:
                        out.append((kept(field(x, y, z), (x, y, z)), a))
    return out


def measure(tag):
    from mesh import BUMP, Field
    full = _g['full']
    own = [i for i, t in enumerate(full.tags) if t == tag]
    rest = Field(full.pose)
    rest.ops = [o for i, o in enumerate(full.ops) if i not in own]
    rows = []
    for i in own:
        kind, f, _, _, neck = full.ops[i]
        got = values(rest, f.bound, neck)
        top = max((v for v, _ in got), default=0)
        rows.append((top, sum(a for v, a in got if v > top/2), f.bound))
    depth = min(r[0] for r in rows)
    if len(rows) > 1 or tag.split('#')[0] in ('P9', 'P14'):       # covinhas: a menor delas
        return tag, depth, min(2*math.sqrt(r[1]*(2 if r[2][0] < .3 else 1)/math.pi) for r in rows)
    path = _g['paths'].get(tag)
    if path is None:
        return tag, depth, None
    length = sum(math.dist(a, b) for a, b in zip(path, path[1:]))
    # Os extremos afinam: conta só o trecho em que o relevo passa da meia altura.
    ends = 1 if path[0][0] < .3 else 2
    return tag, depth, rows[0][1]/max(length*.45, length-ends*.44*_g['fade'][tag])


# Camadas que são parâmetro de outra massa: o campo é refeito sem elas, e só esta região é lida.
REGION = {'P16': lambda x, y, z: z > 186 and y < 2, 'P21': lambda x, y, z: y > 22 and x < 9 and 158 < z < 170,
          'P30': lambda x, y, z: 4 < x < 16 and y > 12 and 168 < z < 182}


def rebuilt(key):
    code = ('import json, sys; sys.path[:0] = [%r, %r]; import shape as S; f = S.new_head(); '
            'print(json.dumps([f(*p) for p in json.load(sys.stdin)]))' % (str(HERE), str(HERE.parent)))
    pts = [p for cell in _g['grid'].values() for p, _ in cell if REGION[key](*p)][::2]
    done = subprocess.run([sys.executable, '-c', code], input=json.dumps(pts), capture_output=True, text=True,
                          env=dict(os.environ, V06_OFF=key, PYTHONDONTWRITEBYTECODE='1'), check=True)
    return key, max(kept(v, p) for v, p in zip(json.loads(done.stdout.splitlines()[-1]), pts)), None


def drift(part):
    """Maior distância entre a malha e a receita, num pedaço da amostra de vértices."""
    return f'MALHA{part}', *max((abs(_g['full'](*p)), p) for p in _g['sample'][part::PARTS])


PARTS = 24


def job(tag):
    if isinstance(tag, int):
        return drift(tag)
    return rebuilt(tag) if tag in REGION else measure(tag)


if __name__ == '__main__':
    import shape as S
    source, target = sys.argv[1:3]
    grid = {}
    for p, a in json.loads(Path(source).read_text()):
        if p[0] >= -.2:
            grid.setdefault(tuple(round(v/CELL) for v in p), []).append((p, a))
    full = S.new_head()
    calm = S.Field(full.pose)
    n = next(i for i, o in enumerate(full.ops) if o[0] == S.BUMP) if S.CAT.t('P8') else len(full.ops)
    calm.ops = full.ops[:n]
    paths = {k: pts for k, _, _, pts, _ in S.reliefs(calm)} if n < len(full.ops) else {}
    fade = {k: o.get('fade', 0) for k, _, o in S.CAT.operations('relief')}
    sample = [p for cell in grid.values() for p, _ in cell][::3]
    _g.update(sample=sample, grid=grid, full=full, paths=paths, fade=fade)
    tags = [k for k in REGION if S.CAT.t(k)]+sorted({t for t in full.tags if t})+list(range(PARTS))
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    with mp.get_context('fork').Pool(workers) as pool:
        result = {t: [d, w] for t, d, w in pool.imap_unordered(job, tags, 1)}
    result['MALHA'] = max(result.pop(f'MALHA{i}') for i in range(PARTS))
    Path(target).write_text(json.dumps(result, indent=1))
