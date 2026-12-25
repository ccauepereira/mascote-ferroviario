"""Montagem virtual do G3 (G3-05): cada verificação é um processo, para rodarem juntas com pouca memória.

    ... -P scripts/g3/checks.py -- pecas | interferencia D|E|centro | aparencia <região> | expressao | encaixe <módulo> |
        montagem | estabilidade (depois de pecas)

Lê as peças de G3_PECAS (padrão: G3_CACHE/pecas) e grava G3_CHECKS/<nome>.json. `falhas` vazio é aprovação.
"""
import json
import math
import os
import pickle
import random
import sys
import time
from pathlib import Path

from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import build as B  # noqa: E402
import solid as K  # noqa: E402

PIECES = Path(os.environ.get('G3_PECAS', B.CACHE/'pecas'))
OUT = Path(os.environ.get('G3_CHECKS', B.CACHE/'checks'))
PLA, SKIN, FILL = 1.24e-3, 1.2, .15                       # g/mm³; hipótese de fatiamento da G3-01
DEEP = .02                                                # mm: menos que isso é contato, não interferência
START, bad = time.time(), []
WALL = B.JOINTS['minimum_wall_mm']


ONLY = [n for n in os.environ.get('G3_SO', '').split(',') if n]      # só estas peças (sabotagem)


def files():
    out = {}
    for p in sorted(PIECES.glob('*.pkl')):
        name, color = p.stem.split('@')
        if ONLY and name not in ONLY:
            continue
        out.setdefault(name, {})[color] = p
    return out


def load(name, box=None):
    """A peça inteira, com as cores juntas; `box` guarda só os triângulos que tocam a caixa."""
    parts = [pickle.loads(p.read_bytes()) for p in files()[name].values()]
    s = K.merge(*parts) if len(parts) > 1 else parts[0]
    return trim(s, box) if box else s


def trim(s, box, extra=None):
    v, f = s
    code = [sum(1 << (2*k+(1 if p[k] > hi else 0)) for k, (lo, hi) in enumerate(box) if not lo <= p[k] <= hi) for p in v]
    keep = [n for n, t in enumerate(f) if not math_and(code, t)]
    index, faces = {}, []
    for n in keep:
        faces.append(tuple(index.setdefault(i, len(index)) for i in f[n]))
    out = [v[i] for i in index], faces
    return (out, [extra[n] for n in keep] if isinstance(extra, list) else extra) if extra is not None else out


def math_and(code, t):
    c = code[t[0]]
    for i in t[1:]:
        c &= code[i]
    return c


def fail(text):
    bad.append(text)
    print('  FALHA', text, flush=True)


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    data = {'falhas': bad, 'segundos': round(time.time()-START, 1), **data}
    (OUT/(name+'.json')).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print(name, 'falhas:', len(bad), f'{time.time()-START:.0f} s', flush=True)


class Piece:
    """Uma árvore por cor: nas divisas internas as faces coincidem, e a paridade só vale cor a cor."""

    def __init__(self, solids):
        self.trees = [K.tree(s) for s in solids]

    def distance(self, p):
        return min(t.find_nearest(Vector(p))[3] for t in self.trees)

    def ray(self, at, d, reach=1e4):
        return min((h for h in (t.ray_cast(at, d, reach) for t in self.trees) if h[0] is not None), key=lambda h: h[3], default=(None,)*4)

    def inside(self, p):
        return any(inside(t, p) for t in self.trees)


def colors_of(name):
    return [pickle.loads(p.read_bytes()) for p in files()[name].values()]


def inside(tree, p):
    votes = 0
    for d in (Vector((.31, .22, .925)), Vector((-.71, .53, .46)), Vector((.12, -.93, -.35))):
        at, n, d = Vector(p), 0, d.normalized()
        for _ in range(60):
            h = tree.ray_cast(at, d)[0]
            if h is None:
                break
            n += 1
            at = h+d*1e-4
        votes += n % 2
    return votes >= 2


# ------------------------------------------------------------------ peças, furos e folga
def pieces():
    table, pins = {}, {p['id']: p for p in B.JOINTS['pins']}
    for name, colors in files().items():
        volume = shell = 0
        box = [[1e9, -1e9] for _ in range(3)]
        for color, path in colors.items():
            v, f = pickle.loads(path.read_bytes())
            opened, touched = K.unbalanced(f), K.crossed(f)
            if opened or touched:
                fail(f'{name} ({color}): {opened} arestas abertas, {touched} com mais de duas faces')
            vol = K.volume(v, f)
            if vol <= 0:
                fail(f'{name} ({color}): volume {vol:.2f}')
            volume += vol
            for k, (lo, hi) in enumerate(K.bounds((v, f))):
                box[k] = [min(lo, box[k][0]), max(hi, box[k][1])]
            shell += sum((Vector(v[b])-Vector(v[a])).cross(Vector(v[c])-Vector(v[a])).length for a, b, c in f)/2*SKIN
        size = [round(b-a, 1) for a, b in box]
        shell = min(shell, volume)
        table[name] = {'cores': list(colors), 'volume_mm3': round(volume), 'massa_g': round((shell+FILL*(volume-shell))*PLA, 2),
                       'macica_g': round(volume*PLA, 2), 'caixa_mm': size}
        if len(colors) > 4:
            fail(f'{name}: {len(colors)} cores')
        if sorted(size)[-2] > 220 or max(size) > 220:
            fail(f'{name}: {size} mm não cabe em 220 × 220')
    walls = {}
    for part in sorted({x for p in pins.values() for x in p['parts'] if not ONLY or x in ONLY}):
        if part not in table:
            fail(f'{part}: peça ausente')
            continue
        tree = Piece(colors_of(part))
        for p in pins.values():
            if part in p['parts']:
                walls[f'{p["id"]} em {part}'] = hole(tree, p, part)
    base = sum(table[n]['massa_g'] for n in ('base_corpo', 'base_topo') if n in table)
    if base > 45:
        fail(f'base com {base:.1f} g')
    save('pecas', {'pecas': table, 'furos': walls, 'base_g': round(base, 1)})


def hole(tree, pin, part):
    """Folga medida e menor parede em volta do furo de um pino."""
    a, b = Vector(pin['from_mm']), Vector(pin['to_mm'])
    u, v, w = K.frame(b-a, pin['hint'])
    half, length = pin['size_mm']/2, (b-a).length
    want = (pin['size_mm']+B.JOINTS['pin_clearance_mm'])/2
    gaps, rays, seen = [], {}, 0
    steps = int(length/.5)
    for n, d, e in ((0, u, v), (1, -u, v), (2, v, u), (3, -v, u)):
        for k in range(-3, 4):
            for i in range(1, steps):
                c = a+w*(i*length/steps)+e*(k/3*(half-.1))
                h, _, _, dist = tree.ray(c+d*(half-.6), d, 6)
                if h is None or not tree.distance(c+d*want) < .02:
                    if h is not None and dist-.6 < want-half-.02:
                        gaps.append((dist-.6)*2)           # material mais perto do pino do que devia
                    continue
                if dist-.6 > want-half+.03:                # passou raspando pela boca do furo
                    continue
                gaps.append((dist-.6)*2)
                at, run = h+d*.01, .01                     # segue enquanto houver material, mesmo trocando de cor
                if not tree.inside(at):
                    continue
                while run < 6:
                    g, _, _, s = tree.ray(at, d)
                    run += s
                    if not tree.inside(g+d*.006):
                        break
                    at, run = g+d*.006, run+.006
                rays.setdefault((n, k), []).append((i*length/steps, run))
    thin = 1e9
    for line in rays.values():                             # a cunha no último milímetro, onde a peça acaba, não é parede
        lo, hi = line[0][0], line[-1][0]
        for t, run in line:
            if lo+1 <= t <= hi-1 and run:
                thin = min(thin, run)
        seen += len(line)
    if not seen and not gaps:
        fail(f'{pin["id"]}: sem furo em {part}')
        return None
    if min(gaps) < B.JOINTS['pin_clearance_mm']-.03 or max(gaps) > B.JOINTS['pin_clearance_mm']+.03:
        fail(f'{pin["id"]} em {part}: folga medida {min(gaps):.2f} a {max(gaps):.2f} mm, pedida {B.JOINTS["pin_clearance_mm"]}')
    if not seen:
        return None
    if thin < WALL-.01:
        fail(f'{pin["id"]} em {part}: parede de {thin:.2f} mm')
    span = [t for line in rays.values() for t, _ in line]
    return {'folga_mm': [round(min(gaps), 3), round(max(gaps), 3)], 'parede_minima_mm': round(thin, 2), 'encaixe_mm': round(max(span)-min(span), 1)}


# ------------------------------------------------------------------ interferência
def clash(which):
    names = [n for n in files() if not n.startswith('cupom')]
    side = lambda n: next((t for t in 'DE' if n.endswith('_'+t) or f'_{t}_' in n), 'centro')
    if which == 'E':
        names = [n for n in names if side(n) != 'D']
    elif which == 'D':
        names = [n for n in names if side(n) != 'E']
    boxes = {}
    for n in names:
        s = load(n)
        boxes[n] = K.bounds(s)
    pairs = [(a, b) for i, a in enumerate(names) for b in names[i+1:]
             if all(max(boxes[a][k][0], boxes[b][k][0]) < min(boxes[a][k][1], boxes[b][k][1])-1e-3 for k in range(3))
             and ((side(a) == 'centro' and side(b) == 'centro') == (which == 'centro'))]
    worst, cache, rng = {}, {}, random.Random(7)

    def get(n):
        if n not in cache:
            while len(cache) > 3:
                cache.pop(next(iter(cache)))
            own = colors_of(n)
            cache[n] = K.merge(*own), Piece(own)
        return cache[n]
    for a, b in sorted(pairs):
        zone = [(max(boxes[a][k][0], boxes[b][k][0]), min(boxes[a][k][1], boxes[b][k][1])) for k in range(3)]
        deepest = 0, None
        for x, y in ((a, b), (b, a)):
            s, tree = get(x)[0], get(y)[1]
            pts = [p for p in s[0] if all(zone[k][0] <= p[k] <= zone[k][1] for k in range(3))]
            pts = rng.sample(pts, 5000) if len(pts) > 5000 else pts
            if len(s[1]) < 20000:                          # faces grandes: pontos também no meio delas
                for t in s[1]:
                    p, q, r = (Vector(s[0][i]) for i in t)
                    for _ in range(min(400, int((q-p).cross(r-p).length/2*2))):
                        i, j = rng.random(), rng.random()
                        i, j = (1-i, 1-j) if i+j > 1 else (i, j)
                        m = p+(q-p)*i+(r-p)*j
                        if all(zone[k][0] <= m[k] <= zone[k][1] for k in range(3)):
                            pts.append(tuple(m))
            for p in pts:
                d = tree.distance(p)
                if d > max(DEEP, deepest[0]) and tree.inside(p):
                    deepest = d, [round(c, 1) for c in p]
        worst[f'{a} × {b}'] = round(deepest[0], 3)
        if deepest[0] > DEEP:
            fail(f'{a} × {b}: entra {deepest[0]:.2f} mm em {deepest[1]}')
    save('interferencia_'+which, {'pares': worst})


# ------------------------------------------------------------------ aparência
ZONES = {'cabeca': ((-60, 60), (-60, 60), (139, 201)), 'tronco_D': ((-1, 60), (-45, 45), (98, 150)), 'tronco_E': ((-60, 1), (-45, 45), (98, 150)),
         'pernas_D': ((-1, 60), (-45, 45), (11.4, 104)), 'pernas_E': ((-60, 1), (-45, 45), (11.4, 104))}


def look(zone):
    """Raios de 14 direções: o que se vê da V9.1 tem de estar no mesmo lugar e com a mesma cor na montagem."""
    box = ZONES[zone]
    color = lambda n: n.split('·')[-1].strip().split()[-1] if n else ''
    trees = {}
    for kind in ('antes', 'depois'):
        verts, faces, paint = [], [], []
        if kind == 'antes':
            items = [(p.stem, None) for p in sorted((B.CACHE/'malhas').glob('*.pkl'))]
        else:
            items = [(n, c) for n, cs in files().items() if not n.startswith(('cupom', 'base', 'pino')) for c in cs]
        for n, c in items:
            if kind == 'antes':
                v, f = pickle.loads((B.CACHE/'malhas'/(n+'.pkl')).read_bytes())
                own = pickle.loads((B.CACHE/'cores'/(n+'.pkl')).read_bytes())
                own = [color(x) for x in own] if isinstance(own, list) else [color(own)]*len(f)
            else:
                v, f = pickle.loads(files()[n][c].read_bytes())
                own = [(n, c)]*len(f)
            s, own = trim((v, f), box, own)
            k = len(verts)
            verts += s[0]
            faces += [tuple(i+k for i in t) for t in s[1]]
            paint += own
        trees[kind] = BVHTree.FromPolygons([Vector(p) for p in verts], faces), paint
    (old, before), (new, after) = trees['antes'], trees['depois']
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]+[(x, y, z) for x in (1, -1) for y in (1, -1) for z in (1, -1)]
    seen, worst, joint, wrong, moved, hidden, view = 0, 0.0, 0, {}, [], 0, {}
    marks = [B.emblem(n, v91) for n in B.CREST['emblems'] for v91 in (True, False)]    # onde a UD-036 muda o short

    def crest_zone(p):
        for m in marks:
            u, v, h = m.local(p)
            if abs(h-m.height(u, v)) < 3 and max(abs(u), abs(v)) < m.size+3 and (m.inside(u, v) or B.emblems.distance((u, v), m.outer) < m.spec['blend_mm']+1):
                return True
        return False
    changed = 0
    mid, traces = Vector([(a+b)/2 for a, b in box]), {}
    for d in dirs:
        w = -Vector(d).normalized()
        u, v, _ = K.frame(w, (1, 0, 0) if abs(w.x) < .9 else (0, 1, 0))
        for i in range(-62, 63):
            for j in range(-62, 63):
                o = mid+u*(i*.9+.013)+v*(j*.9+.017)-w*150
                p, _, n, _ = old.ray_cast(o, w)
                if p is None or not all(lo+1 < p[k] < hi-1 or (k == 2 and hi > 200) or (k < 2 and abs(lo) > 40 and p[k] < 0) or (k < 2 and hi > 40 and p[k] > 0)
                                        for k, (lo, hi) in enumerate(box)):
                    continue
                if zone == 'pernas_E' and crest_zone(p):
                    changed += 1
                    continue
                seen += 1
                q = new.ray_cast(o, w)[0]
                near = new.find_nearest(p)[3]
                spot = [round(c, 3) for c in p-w*.02]
                view[tuple(spot)] = tuple(w)
                around = {after[m] for _, _, m, _ in new.find_nearest_range(p, .3)}
                wide = {after[m][0] for _, _, m, _ in new.find_nearest_range(p, .6)} if near > .003 else ()
                if (q is None or (q-p).length > .003) and near > .003:
                    if (len(wide) > 1 or any(n.startswith('olho') for n in wide)) and near <= B.FIT+.06:
                        joint += 1
                    else:
                        moved.append((round(near, 3), spot, sorted(a for a, _ in around)))
                    continue
                if near > .0005:                           # arredonda para 0,001 ou mais: diz onde é e se está junto de uma junta
                    close = len({after[m][0] for _, _, m, _ in new.find_nearest_range(p, .6)}) > 1
                    traces.setdefault('/'.join(sorted({a for a, _ in around})), []).append((round(near, 4), close))
                else:
                    worst = max(worst, near)
                if before[n] and before[n] not in {c for _, c in around}:
                    key = f'{before[n]} → {"/".join(sorted({f"{a} ({c})" for a, c in around}))}'
                    wrong.setdefault(key, []).append(spot)
    # a região é recortada: por baixo dela dá para ver o que na peça inteira está tapado, e isso não conta
    solids = {}

    def buried(p):
        for f in sorted((B.CACHE/'malhas').glob('*.pkl')):
            if f.stem not in solids:
                v, t = B.raw(f.stem, v91=True)
                near = [(lo-1, hi+1) for lo, hi in K.bounds((v, t))]
                solids[f.stem] = near, K.tree((v, t)) if all(max(a[0], b[0]) < min(a[1], b[1]) for a, b in zip(near, box)) else None
            tree = solids[f.stem][1]
            if tree and tree.ray_cast(Vector(p), -Vector(view[tuple(p)]))[0] is not None:
                return True
        return False
    if moved or wrong:
        count = len(moved)+sum(map(len, wrong.values()))
        moved = [m for m in moved if not buried(m[1])]
        wrong = {k: left for k, v in wrong.items() if (left := [p for p in v if not buried(p)])}
        hidden = count-len(moved)-sum(map(len, wrong.values()))
    moved.sort(reverse=True)
    if moved:
        fail(f'{zone}: {len(moved)} pontos à vista fora do lugar, até {moved[0][0]} mm, p. ex. {moved[:4]}')
    for key, pts in wrong.items():
        if 'garganta' in key:
            continue                                       # D7: o fundo da boca passa a vermelho-escuro
        fail(f'{zone}: cor trocada, {key}: {len(pts)} pontos, p. ex. {pts[:3]}')
    save('aparencia_'+zone, {'pontos': seen, 'na_area_do_escudo_do_short': changed, 'maior_desvio_mm': round(worst, 4), 'pontos_em_folga_de_junta': joint, 'enterrados_ignorados': hidden,
                             'acima_de_0,0005_mm': {k: {'pontos': len(v), 'maior_mm': max(v)[0], 'longe_de_junta': sum(not c for _, c in v)} for k, v in traces.items()},
                             'cor_diferente': {k: len(v) for k, v in wrong.items()}})


# ------------------------------------------------------------------ expressão (medidas da G2-12)
def seen_gap(teeth, rest):
    """Vão entre os dois dentes centrais ÷ largura de um, visto de frente (a raiz escondida não conta)."""
    front, best = Vector((0, -1, 0)), []
    for k in range(9):
        row = []
        for i in range(-300, 301):
            o = Vector((i*.02+.003, 90, 158.6+k*.2))
            a, b = teeth.ray_cast(o, front), rest.ray_cast(o, front)
            row.append(a[0] is not None and (b[0] is None or a[3] <= b[3]+1e-3))
        c = next((i for d in range(150) for i in (300+d, 300-d) if not row[i]), None)
        if c is None:
            best.append(0)
            continue
        lo, hi = c, c
        while lo > 0 and not row[lo-1]:
            lo -= 1
        while hi < 600 and not row[hi+1]:
            hi += 1
        end = hi+1
        while end < 600 and row[end+1]:
            end += 1
        best.append((hi-lo+1)/(end-hi) if end > hi+20 else 0)
    return sum(best)/len(best)


def expression():
    import ast
    import csv
    sys.path[:0] = [str(B.ROOT/'scripts/sculpt_v06')]
    import measure as M
    path = B.ROOT/'scripts/sculpt_v06/validate.py'
    v4 = B.ROOT/'scripts/sculpt_v04/validate.py'
    space = {'M': M, 'math': math, 'Vector': Vector, 'V': {}, 'HEAD': B.HEAD, 'SHIRT': B.SHIRT, 'EYES': ('Olho D', 'Olho E'),
             'TEETH': {'superior': ('Dentes superiores', 14)}}
    from sys import path as _  # noqa: F401
    text = path.read_text(encoding='utf-8')
    wanted = {'level', 'expression', 'tooth_gap', 'TILT'}
    body = [n for n in ast.parse(text).body if getattr(n, 'name', None) in wanted or isinstance(n, ast.Assign) and any(
        isinstance(e, ast.Name) and e.id in wanted for t in n.targets for e in ast.walk(t))]
    catalog = [n for n in ast.parse(text).body if isinstance(n, ast.ImportFrom) and any(a.name == 'Catalog' for a in n.names)]
    exec(compile(ast.Module(catalog, []), str(path), 'exec'), space)
    space['CAT'] = space['Catalog']()
    exec(compile(ast.Module(body, []), str(path), 'exec'), space)
    _islands = [n for n in ast.parse(v4.read_text(encoding='utf-8')).body if getattr(n, 'name', None) == 'islands']
    exec(compile(ast.Module(_islands, []), str(v4), 'exec'), space['V'])
    meta = json.loads((B.CACHE/'meta.json').read_text(encoding='utf-8'))['iris']
    rings = {n: [space['level'](*p) for p in meta[n]] for n in ('Olho D', 'Olho E')}
    shirt, head = B.raw(B.SHIRT), B.raw(B.HEAD)
    # a cabeça de produção acaba na gola; as medidas do pescoço supõem a parte enterrada, igual nas duas
    buried = K.common(head, K.crop(shirt, K.bounds(head)))
    values = {}
    for kind in ('V9.1', 'G3'):
        if kind == 'V9.1':
            skull = K.merge(B.raw(B.HEAD), B.raw('Gengiva superior'), B.raw('Gengiva inferior'))
            eyes, teeth = {n: B.raw(n) for n in rings}, B.raw('Dentes superiores')
        else:
            one = lambda n, c: pickle.loads(files()[n][c].read_bytes())
            skull = K.merge(buried, load('cabeca'), load('garganta'), one('arcada_superior', 'vermelho_escuro'), one('arcada_inferior', 'vermelho_escuro'))
            eyes, teeth = {'Olho '+t: load('olho_'+t) for t in 'DE'}, one('arcada_superior', 'branco')
        flat = M.Scene({B.HEAD: skull, **eyes}, space['level'])
        got = space['expression'](flat, M.Scene({B.HEAD: skull, B.SHIRT: shirt}), rings)
        got['EXP-TOOTH-GAP'] = seen_gap(K.tree(teeth), K.tree(skull)), None
        values[kind] = got
    rows = []
    with open(B.ROOT/'engineering/measurements/expression_measures.csv', newline='', encoding='utf-8') as f:
        for t in csv.DictReader(f):
            a, b = (values[k][t['measure_id']][0] for k in ('V9.1', 'G3'))
            rows.append({'id': t['measure_id'], 'nome': t['name'], 'unidade': t['unit'], 'V9.1': round(a, 3), 'G3': round(b, 3)})
            if abs(a-b) > {'°': 1, 'mm': .15}.get(t['unit'], .03):   # a folga por contorno é de 0,1 mm
                fail(f'{t["name"]}: V9.1 {a:.3f}, G3 {b:.3f}')
    save('expressao', {'medidas': rows})


# ------------------------------------------------------------------ caminho de encaixe das peças da boca e dos olhos
def stability():
    """Centro de massa do conjunto montado (massa estimada) e ângulo de tombamento sobre o contorno da base."""
    from mathutils import geometry  # noqa: F401
    table = json.loads((OUT/'pecas.json').read_text(encoding='utf-8'))['pecas']
    total, center, rows = 0, Vector(), {}
    for name in files():
        if name.startswith('cupom'):
            continue
        v, f = load(name)
        vol, c = 0, Vector()
        for i, j, k in f:
            p, q, r = Vector(v[i]), Vector(v[j]), Vector(v[k])
            w = p.dot(q.cross(r))/6
            vol += w
            c += w*(p+q+r)/4
        m = table[name]['massa_g']
        total += m
        center += m*c/vol
        rows[name] = m
    center /= total
    low = [p for p in load('base_corpo')[0] if p[2] < .01]
    hull = []                                              # contorno de apoio: envoltória dos vértices na mesa
    for sign in (1, -1):
        part = []
        for p in sorted({(round(p[0], 4), round(p[1], 4)) for p in low}, reverse=sign < 0):
            while len(part) > 1 and (part[-1][0]-part[-2][0])*(p[1]-part[-2][1])-(part[-1][1]-part[-2][1])*(p[0]-part[-2][0]) <= 0:
                part.pop()
            part.append(p)
        hull += part[:-1]
    reach = []
    for a, b in zip(hull, hull[1:]+hull[:1]):
        n = math.dist(a, b)
        reach.append((((b[0]-a[0])*(center.y-a[1])-(b[1]-a[1])*(center.x-a[0]))/n, a, b))
    d, a, b = min(reach)
    angle = math.degrees(math.atan2(d, center.z))
    if d <= 0:
        fail('centro de massa fora da base')
    base = sum(m for n, m in rows.items() if n.startswith('base'))
    pins = sum(m for n, m in rows.items() if n.startswith('pino'))
    side = 'trás' if (a[1]+b[1])/2 < center.y-20 else 'frente' if (a[1]+b[1])/2 > center.y+20 else 'lado'
    save('estabilidade', {'massa_total_g': round(total, 1), 'base_g': round(base, 1), 'pinos_g': round(pins, 1), 'mascote_g': round(total-base-pins, 1),
                          'centro_de_massa_mm': [round(c, 1) for c in center], 'menor_distancia_ao_contorno_mm': round(d, 1),
                          'angulo_de_tombamento_graus': round(angle, 1), 'direcao_mais_fraca': side})


MOUTH = .15                                               # mm: o mesmo, para os módulos da boca e dos olhos (ajuste do G3 v02)
TOUCH = .3                                                # mm: encosto local que sai com um passe de lixa (vai no roteiro da montagem)


def insertion(name):
    """Caminho para tirar um módulo da cabeça sem atravessar nada além de MOUTH: olhos em linha reta, na direção do
    olhar; boca por busca em Y, Z e inclinação, com as outras peças da boca ainda fora."""
    import heapq
    skull, s = K.tree(load('cabeca')), load(name)
    rng = random.Random(3)
    pts = [Vector(p) for p in (rng.sample(s[0], 900) if len(s[0]) > 900 else s[0])]
    c = sum(pts, Vector())/len(pts)
    touch = .15
    hit = lambda q: q.y < 40 and skull.find_nearest(q)[3] > touch and inside(skull, q)
    if name.startswith('olho'):
        axis = Vector((-.117 if name[-1] == 'D' else .117, .992, -.051)).normalized()
        while True:
            stuck = [round(k*.25, 2) for k in range(1, 60) if any(hit(p+axis*(k*.25)) for p in pts)]
            if not stuck or touch >= MOUTH:
                break
            touch = round(touch+.05, 2)
        if stuck:
            fail(f'{name}: não sai na direção do olhar; trava a {stuck[0]} mm')
        save('encaixe_'+name, {name: {'sai': not stuck, 'encosto_mm': touch, 'caminho': 'reto, na direção do olhar'}})
        return
    step, turn = .25, 2

    def free(state):
        nonlocal pts
        y, z, a = state[0]*step, state[1]*step, math.radians(state[2]*turn)
        ca, sa = math.cos(a), math.sin(a)
        for n, p in enumerate(pts):
            q = p-c
            if hit(Vector((p.x, c.y+q.y*ca-q.z*sa+y, c.z+q.y*sa+q.z*ca+z))):
                pts = [p]+pts[:n]+pts[n+1:]                # o ponto que travou é o primeiro a testar da próxima vez
                return False
        return True
    moves = [(y, z, 0) for y in (-1, 0, 1) for z in (-1, 0, 1) if y or z]+[(0, 0, 1), (0, 0, -1)]+[(4, 0, 0), (0, 4, 0), (0, -4, 0)]
    start = (0, 0, 0)
    todo, done, came, goal, best = [(0, start)], {start}, {}, None, 0
    front = min(p.y for p in pts)
    while time.time()-START < 150 and goal is None:
        if not todo:                                       # sem saída com este encosto: tenta o próximo, até MOUTH
            if touch >= MOUTH:
                break
            touch = round(touch+.05, 2)
            todo, done, came = [(0, start)], {start}, {}
        _, at = heapq.heappop(todo)
        for m in moves:
            to = tuple(p+q for p, q in zip(at, m))
            if to in done or abs(to[1]) > 60 or abs(to[2]) > 15 or to[0] < -20:
                continue
            done.add(to)
            if 4 in map(abs, m) and not all(free(tuple(p+q*k//4 for p, q in zip(at, m))) for k in (1, 2, 3)) or not free(to):
                continue
            came[to], best = at, max(best, to[0])
            if front+to[0]*step > 33:
                goal = to
                break
            away = math.dist(to[:2], (0, 0))               # longe do encaixe primeiro; depois, para a frente
            heapq.heappush(todo, (-min(away, 12)-1.5*max(0, to[0])+.2*abs(to[2]), to))
    way, at = [], goal
    while at in came:
        way.append(at)
        at = came[at]
    if not way:
        fail(f'{name}: {"tempo esgotado" if todo else "não há"} caminho de encaixe pela frente ({len(done)} posições, avanço máximo {best*step} mm)')
    pick = way[::-1][::max(1, len(way)//8)]
    save('encaixe_'+name, {name: {'sai': bool(way), 'encosto_mm': touch, 'posicoes_testadas': len(done), 'caminho_y_z_graus': [[p[0]*step, p[1]*step, p[2]*turn] for p in pick]}})


def crest():
    """Escudo do short (UD-036): largura, traços ≥ 0,45 mm e tudo acima da costura da bainha (UD-033)."""
    import crest as C
    sys.path[:0] = [str(B.ROOT/'scripts'/n) for n in ('sculpt_v08', 'sculpt_v07', 'sculpt_v06')]+[str(B.ROOT/'scripts')]
    import edges
    m, old = B.emblem('escudo_short'), B.emblem('escudo_short', True)
    seam = B.generator.load()['garment_edges']['bainhas']
    hem = edges.plane('left_shorts_hem')
    clear = lambda e: min(-hem(e.at(u, v, e.height(u, v))) for u, v in B.emblems.dense(e.outer, .2))-seam['from_interface_mm']-seam['width_mm']
    strokes = C.strokes(B.drawing('escudo_short'), m.spec['scale_mm_per_unit'])
    xs = [p[0] for p in B.drawing('escudo_short')['contorno'][0]]
    width = (max(xs)-min(xs))*m.spec['scale_mm_per_unit']
    if abs(width-B.CREST['width_mm']) > .05:
        fail(f'escudo do short com {width:.2f} mm de largura')
    for name in ('filete preto', 'letras'):
        if strokes[name][0] < B.CREST['minimum_stroke_mm']:
            fail(f'escudo do short: {name} com {strokes[name][0]} mm')
    if clear(m) <= 0:
        fail(f'escudo do short entra {-clear(m):.2f} mm na costura da bainha')
    turn = lambda e: e.spec['roll_deg']
    if turn(m) != turn(old):
        fail('escudo do short com outra inclinação')
    # as duas estrelas são um desenho só com o escudo: mesmo plano, mesma inclinação, espelhadas no eixo dele e à mesma altura
    stars, a = {}, math.radians(turn(m))
    for t in 'DE':
        e = B.emblem('estrela_short_'+t)
        c = m.local(e.at(0, 0, 0))
        stars[t] = c[0]*math.cos(a)+c[1]*math.sin(a), c[1]*math.cos(a)-c[0]*math.sin(a)
        if math.degrees(e.n.angle(m.n)) > .1 or math.degrees(e.up.angle(m.up)) > .1 or turn(e) != turn(m):
            fail(f'estrela_short_{t} torta: {math.degrees(e.n.angle(m.n)):.1f}° fora do plano do escudo')
    if abs(stars['D'][0]+stars['E'][0]) > .02 or abs(stars['D'][1]-stars['E'][1]) > .02:
        fail(f'estrelas do short desalinhadas do eixo do escudo: {[tuple(round(c, 2) for c in k) for k in stars.values()]} mm')
    save('escudo', {'estrelas_no_eixo_do_escudo_mm': {t: [round(c, 2) for c in k] for t, k in stars.items()}, 'largura_mm': round(width, 2), 'tracos_mm': {k: v[0] for k, v in strokes.items()}, 'acima_da_costura_mm': round(clear(m), 2),
                    'acima_da_costura_na_V9.1_mm': round(clear(old), 2), 'assento': m.report})


def joining():
    """Cada junta do corpo se monta em linha reta: a peça recua da posição final sem atravessar a vizinha."""
    joints = {p['id']: p for p in B.JOINTS['pins']}
    along = lambda pin, s=1: (Vector(joints[pin]['to_mm'])-Vector(joints[pin]['from_mm'])).normalized()*s
    up, out = Vector((0, 0, 1)), {}
    chest, belly = (Vector(B.emblem(n).n) for n in ('escudo_peito', 'escudo_short'))
    moves = [('tronco_1_barra', 'short', up), ('tronco_2_faixa_preta', 'tronco_1_barra', up), ('tronco_3_meio', 'tronco_2_faixa_preta', up),
             ('tronco_4_faixa_vermelha', 'tronco_3_meio', up), ('tronco_4_faixa_vermelha', 'tronco_2_faixa_preta', up),
             ('tronco_5_peito', 'tronco_4_faixa_vermelha', up), ('cabeca', 'tronco_5_peito', up), ('garganta', 'cabeca', -up), ('garganta', 'tronco_5_peito', up),
             ('plaquinha_peito', 'tronco_4_faixa_vermelha', chest), ('plaquinha_peito', 'tronco_5_peito', chest), ('plaquinha_peito', 'tronco_3_meio', chest),
             ('plaquinha_short', 'short', belly), ('chuteira_D', 'base_topo', up), ('chuteira_E', 'base_topo', up)]
    for t in 'DE':
        moves += [(f'punho_{t}', 'tronco_5_peito', along('pino_ombro_'+t, -1)), (f'braco_{t}', f'punho_{t}', along('pino_ombro_'+t, -1)),
                  (f'perna_{t}', f'meiao_{t}', along('pino_perna_'+t)), ('short', f'perna_{t}', along('pino_perna_'+t)), (f'meiao_{t}', f'chuteira_{t}', up)]
    moves = [m for m in moves if not ONLY or m[0] in ONLY and m[1] in ONLY]
    rng = random.Random(5)
    for a, b, d in moves:
        own, tree = load(a), Piece(colors_of(b))
        lo, hi = zip(*K.bounds(load(b)))
        near = [p for p in own[0] if all(lo[k]-13 < p[k] < hi[k]+13 for k in range(3))]
        pts = [Vector(p) for p in (rng.sample(near, 2500) if len(near) > 2500 else near)]
        worst = 0, 0
        for step in (.3, .8, 1.5, 3, 5, 8, 12):
            for p in pts:
                q = p+d*step
                if not all(lo[k] < q[k] < hi[k] for k in range(3)):
                    continue
                deep = tree.distance(q)
                if deep > max(.05, worst[0]) and tree.inside(q):
                    worst = deep, step
        out[f'{a} em {b}'] = {'encosto_mm': round(worst[0], 2), 'no_recuo_mm': worst[1]}
        if worst[0] > TOUCH:
            fail(f'{a} em {b}: ao recuar {worst[1]} mm atravessa {worst[0]:.2f} mm')
    save('montagem', out)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--')+1:]
    {'pecas': pieces, 'interferencia': clash, 'aparencia': look, 'expressao': expression, 'encaixe': insertion, 'montagem': joining, 'escudo': crest, 'estabilidade': stability}[args[0]](*args[1:])
