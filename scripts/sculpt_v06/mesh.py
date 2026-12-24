"""Campo com camadas de intensidade e rede de superfície em paralelo (Python puro).

Difere de v02_field.Sculpt em três pontos: cada operação tem um peso de 0 a 1,
pode ser avaliada no sistema da cabeça ou no do pescoço, e cada bloco da grade
só avalia as operações que o alcançam. O resultado não depende do número de
processos.
"""
import math
import multiprocessing as mp
import sys

from v02_field import spline

INF = 1e9
ADD, CUT, KEEP, BUMP = range(4)
B = 4                       # lado do bloco, em células
SLOPE = 1.5                 # folga para campos que não são distâncias exatas


def chain(points, steps=7):
    """Tubo por pontos (x, y, z, raio), como v02_field.chain, com poda de segmentos por bloco."""
    pts = spline(points, steps) if steps > 1 else points
    segs = []
    for a, b in zip(pts, pts[1:]):
        v = (b[0]-a[0], b[1]-a[1], b[2]-a[2])
        segs.append((a, v, v[0]**2+v[1]**2+v[2]**2 or 1e-9, b[3]-a[3]))
    c = tuple(sum(p[i] for p in pts)/len(pts) for i in range(3))
    return _tube(segs, (*c, max(math.dist(c, p[:3])+p[3] for p in pts)))


def _tube(segs, bound):
    sqrt = math.sqrt

    def one(seg, x, y, z):
        a, v, vv, dr = seg
        px, py, pz = x-a[0], y-a[1], z-a[2]
        t = (px*v[0]+py*v[1]+pz*v[2])/vv
        t = 0 if t < 0 else 1 if t > 1 else t
        return sqrt((px-t*v[0])**2+(py-t*v[1])**2+(pz-t*v[2])**2)-a[3]-t*dr

    def f(x, y, z):
        best = INF
        for seg in segs:
            d = one(seg, x, y, z)
            if d < best:
                best = d
        return best

    def clip(p, r):
        """O mesmo tubo só com os segmentos que podem ser o mais próximo a até r de p."""
        ds = [one(g, *p) for g in segs]
        top = min(ds)+4*r
        return _tube([g for g, d in zip(segs, ds) if d <= top], bound)
    f.bound, f.clip = bound, clip
    return f


class Field:
    """Pilha ordenada de operações. `pose(x, y, z)` devolve o ponto no sistema da cabeça."""

    def __init__(self, pose=None):
        self.ops, self.pose = [], pose
        self.label, self.tags = None, []          # de que detalhe do catálogo vem cada operação

    def _op(self, kind, f, k, t, neck):
        if t > 0:
            self.ops.append((kind, f, k, t, neck))
            self.tags.append(self.label)
        return self

    def add(self, f, k=2.0, t=1.0, neck=False):
        return self._op(ADD, f, k, t, neck)

    def cut(self, f, k=1.0, t=1.0, neck=False):
        return self._op(CUT, f, k, t, neck)

    def keep(self, f, k=1.0, t=1.0, neck=False):
        return self._op(KEEP, f, k, t, neck)

    def bump(self, f, t=1.0, neck=False):
        """Relevo em mm: positivo empurra a superfície para fora."""
        return self._op(BUMP, f, 0, t, neck)

    def __call__(self, x, y, z, ops=None):
        hx, hy, hz = self.pose(x, y, z) if self.pose else (x, y, z)
        ax, hx = abs(x), abs(hx)
        d = INF
        for kind, f, k, t, neck in (self.ops if ops is None else ops):
            p = (ax, y, z) if neck else (hx, hy, hz)
            if kind == BUMP:
                if -3 < d < 3:
                    d -= t*f(*p)
                continue
            v = f(*p)
            if kind == CUT:
                v = -v
            if kind == ADD:
                h = k-abs(d-v)
                new = min(d, v)-(h*h/(4*k) if h > 0 else 0)
            else:
                h = k-abs(d-v)
                new = max(d, v)+(h*h/(4*k) if h > 0 else 0)
            d = new if t >= 1 else d+t*(new-d)
        return d

    def near(self, x, y, z, r):
        """Valor no ponto e as operações que podem alterar o campo a até r mm dele."""
        hx, hy, hz = self.pose(x, y, z) if self.pose else (x, y, z)
        ax, hx = abs(x), abs(hx)
        d, kept, reach = INF, [], 2*SLOPE*r
        for op in self.ops:
            kind, f, k, t, neck = op
            p = (ax, y, z) if neck else (hx, hy, hz)
            b = getattr(f, 'bound', None)
            far = math.dist(p, b[:3])-b[3] if b else -INF       # distância mínima ao que a operação ocupa
            if kind == BUMP:
                if far < r*1.2:
                    f = f.clip(p, r*1.2) if hasattr(f, 'clip') else f
                    kept.append((kind, f, k, t, neck))
                    if -3 < d < 3:
                        d -= t*f(*p)
                continue
            if (kind == ADD and far-d > reach+k) or (kind == CUT and far+d > reach+k):
                continue
            if hasattr(f, 'clip'):
                f = f.clip(p, r*1.2)
            v = f(*p)
            if kind == ADD:
                if v-d > reach+k:
                    continue
                h = k-abs(d-v)
                new = min(d, v)-(h*h/(4*k) if h > 0 else 0)
            else:
                if kind == CUT:
                    v = -v
                if d-v > reach+k:
                    continue
                h = k-abs(d-v)
                new = max(d, v)+(h*h/(4*k) if h > 0 else 0)
            kept.append((kind, f, k, t, neck))
            d = new if t >= 1 else d+t*(new-d)
        return d, kept


_job = {}


def _center(b, h):
    return tuple((v+.5)*B*h for v in b)


def _scan(bi):
    f, h, lo, hi = _job['f'], _job['h'], _job['lo'], _job['hi']
    r = B*h*.87
    return [(bi, bj, bk) for bj in range(lo[1], hi[1]) for bk in range(lo[2], hi[2])
            if abs(f.near(*_center((bi, bj, bk), h), r)[0]) < r*1.35+.4]


def _fill(b):
    """Valores nos pontos i..i+3 do bloco: cada ponto da grade pertence a um só bloco."""
    f, h = _job['f'], _job['h']
    _, ops = f.near(*_center(b, h), B*h*.87)
    return [((i, j, k), f(i*h, j*h, k*h, ops) or 1e-9)
            for i in range(b[0]*B, b[0]*B+B) for j in range(b[1]*B, b[1]*B+B) for k in range(b[2]*B, b[2]*B+B)]


def _settle(part):
    """Um passo de Newton assenta os vértices de um bloco no contorno zero."""
    f, h = _job['f'], _job['h']
    b, points = part
    _, ops = f.near(*_center(b, h), B*h*.87+h)
    out, e = [], h*.3
    for n, (x, y, z) in points:
        d = f(x, y, z, ops)
        g = ((f(x+e, y, z, ops)-d)/e, (f(x, y+e, z, ops)-d)/e, (f(x, y, z+e, ops)-d)/e)
        gg = g[0]**2+g[1]**2+g[2]**2
        s = max(-.4*h, min(.4*h, d/gg)) if gg > .3 else 0
        out.append((n, [x-s*g[0], y-s*g[1], z-s*g[2]]))
    return out


def _run(fn, items, workers, chunk):
    """imap em processos fork; a ordem dos resultados é a de `items`."""
    items = list(items)
    if workers < 2 or not sys.platform.startswith('linux'):
        return [fn(i) for i in items]
    with mp.get_context('fork').Pool(workers) as pool:
        return list(pool.imap(fn, items, chunk))


CORNERS = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
EDGES = [(p, q) for p in range(8) for q in range(p+1, 8)
         if sum(abs(u-v) for u, v in zip(CORNERS[p], CORNERS[q])) == 1]
SIDES = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
RINGS = (((1, 0, 0), ((0, 0, 0), (0, -1, 0), (0, -1, -1), (0, 0, -1))),
         ((0, 1, 0), ((0, 0, 0), (0, 0, -1), (-1, 0, -1), (-1, 0, 0))),
         ((0, 0, 1), ((0, 0, 0), (-1, 0, 0), (-1, -1, 0), (0, -1, 0))))


def polygonize(field, lo, hi, h, relax=3, workers=7):
    """Vértices e quads voltados para fora, uma única casca fechada."""
    _job.update(f=field, h=h, lo=[math.floor(v/h/B)-1 for v in lo], hi=[math.ceil(v/h/B)+1 for v in hi])
    blocks = [b for part in _run(_scan, range(_job['lo'][0], _job['hi'][0]), workers, 1) for b in part]
    owners = sorted({(a+i, b+j, c+k) for a, b, c in blocks for i, j, k in CORNERS})
    vals = {}
    for part in _run(_fill, owners, workers, 16):
        vals.update(part)
    inside = {b for b in blocks}

    def corners(i, j, k):
        return [vals[i+a, j+b, k+e] for a, b, e in CORNERS]
    cut = {}
    for a, b, c in blocks:
        for i in range(a*B, a*B+B):
            for j in range(b*B, b*B+B):
                for k in range(c*B, c*B+B):
                    v = corners(i, j, k)
                    if min(v) < 0 < max(v):
                        cut[i, j, k] = v

    # Faces e cubos em xadrez gerariam arestas com quatro quads: preenche o ponto externo mais próximo
    # e revê só as células vizinhas.
    todo = list(cut)
    for _ in range(20):
        fill = set()
        for i, j, k in todo:
            c = cut.get((i, j, k))
            for q in SIDES if c else ():
                s = [c[n] < 0 for n in q]
                if s[0] == s[2] != s[1] == s[3]:
                    n = min((n for n in q if c[n] > 0), key=lambda n: c[n])
                    a, b, e = CORNERS[n]
                    fill.add((i+a, j+b, k+e))
        if not fill:
            break
        for key in fill:
            vals[key] = -1e-3*h
        todo = sorted({(i-a, j-b, k-e) for i, j, k in fill for a, b, e in CORNERS})
        for i, j, k in todo:
            if (i//B, j//B, k//B) in inside:
                v = corners(i, j, k)
                cut.pop((i, j, k), None)
                if min(v) < 0 < max(v):
                    cut[i, j, k] = v
    index, verts, groups = {}, [], {}
    for (i, j, k), c in sorted(cut.items()):
        s, n = [0, 0, 0], 0
        for p, q in EDGES:
            if (c[p] < 0) != (c[q] < 0):
                t = c[p]/(c[p]-c[q])
                for ax in range(3):
                    s[ax] += CORNERS[p][ax]+t*(CORNERS[q][ax]-CORNERS[p][ax])
                n += 1
        index[i, j, k] = len(verts)
        groups.setdefault((i//B, j//B, k//B), []).append((len(verts), None))
        verts.append([(i+s[0]/n)*h, (j+s[1]/n)*h, (k+s[2]/n)*h])
    parts = [(b, [(n, verts[n]) for n, _ in g]) for b, g in groups.items()]
    for part in _run(_settle, parts, workers, 16):
        for n, p in part:
            verts[n] = p
    faces = []
    for (i, j, k) in index:
        a = vals[i, j, k]
        for (di, dj, dk), ring in RINGS:
            b = vals.get((i+di, j+dj, k+dk), a)
            if (a < 0) == (b < 0):
                continue
            quad = [index.get((i+p, j+q, k+r)) for p, q, r in ring]
            if None not in quad:
                faces.append(tuple(quad if a < 0 else quad[::-1]))
    return smooth(*largest(verts, faces), relax)


def largest(verts, faces):
    """Só a maior casca: descarta vazios internos e restos soltos."""
    parent = list(range(len(verts)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for q in faces:
        for a in q[1:]:
            parent[find(a)] = find(q[0])
    count = {}
    for i in range(len(verts)):
        count[find(i)] = count.get(find(i), 0)+1
    main = max(count, key=count.get)
    new, kept = {}, []
    for i, v in enumerate(verts):
        if find(i) == main:
            new[i] = len(kept)
            kept.append(v)
    return kept, [tuple(new[i] for i in q) for q in faces if q[0] in new]


def smooth(verts, faces, steps, where=None):
    """Taubin: tira as facetas da grade sem encolher o volume. `where` limita a uma região."""
    free = [where is None or where(*v) for v in verts]
    near = [set() for _ in verts]
    for q in faces:
        for a, b in zip(q, q[1:]+q[:1]):
            near[a].add(b)
            near[b].add(a)
    near = [sorted(n) for n in near]
    for _ in range(steps):
        for w in (.5, -.52):
            old = [tuple(v) for v in verts]
            for v, o, n, move in zip(verts, old, near, free):
                for ax in range(3) if move else ():
                    v[ax] = o[ax]+w*(math.fsum(old[m][ax] for m in n)/len(n)-o[ax])
    return verts, faces
