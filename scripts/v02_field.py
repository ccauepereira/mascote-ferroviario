"""Campos implícitos e malha de quads para o blockout V2 (Python puro, sem numpy).

Cada região orgânica é uma lista ordenada de massas (elipsoides, cadeias de raio
variável) combinadas por união/subtração suave. O parâmetro k de cada operação é
a largura em mm da transição: k baixo mantém o sulco entre dois músculos, k alto
funde as massas. O contorno zero vira uma única malha fechada (surface nets).
"""
import math

INF = 1e9


def _rot(deg):
    a, b, c = (math.radians(v) for v in deg)
    ca, sa, cb, sb, cc, sc = (math.cos(a), math.sin(a), math.cos(b),
                              math.sin(b), math.cos(c), math.sin(c))
    # R = Rz Ry Rx. Colunas são os eixos locais.
    return ((cc*cb, cc*sb*sa-sc*ca, cc*sb*ca+sc*sa),
            (sc*cb, sc*sb*sa+cc*ca, sc*sb*ca-cc*sa),
            (-sb, cb*sa, cb*ca))


def ell(c, r, deg=None):
    """Elipsoide de centro c, raios r e rotação XYZ opcional em graus."""
    cx, cy, cz = c
    a, b, d = r
    a1, b1, d1 = 1/a, 1/b, 1/d
    a2, b2, d2 = a1*a1, b1*b1, d1*d1
    small = min(r)
    m = _rot(deg) if deg else None
    sqrt = math.sqrt

    def f(x, y, z):
        x -= cx
        y -= cy
        z -= cz
        if m:
            x, y, z = (m[0][0]*x+m[1][0]*y+m[2][0]*z,
                       m[0][1]*x+m[1][1]*y+m[2][1]*z,
                       m[0][2]*x+m[1][2]*y+m[2][2]*z)
        k0 = sqrt((x*a1)**2+(y*b1)**2+(z*d1)**2)
        k1 = sqrt((x*a2)**2+(y*b2)**2+(z*d2)**2)
        return k0*(k0-1)/k1 if k1 > 1e-9 else -small
    return f


def spline(points, steps=5):
    """Catmull-Rom sobre tuplas de qualquer dimensão."""
    out = []
    n = len(points)
    for i in range(n-1):
        p0, p1, p2, p3 = (points[max(i-1, 0)], points[i], points[i+1],
                          points[min(i+2, n-1)])
        for s in range(steps):
            t = s/steps
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a, b, c, d in zip(p0, p1, p2, p3)))
    out.append(tuple(points[-1]))
    return out


def chain(points, steps=7):
    """Tubo por pontos (x, y, z, raio), interpolado por spline."""
    pts = spline(points, steps) if steps > 1 else points
    segs = []
    for a, b in zip(pts, pts[1:]):
        v = (b[0]-a[0], b[1]-a[1], b[2]-a[2])
        segs.append((a, v, v[0]**2+v[1]**2+v[2]**2 or 1e-9, b[3]-a[3]))
    c = [sum(p[i] for p in pts)/len(pts) for i in range(3)]
    bound = max(math.dist(c, p[:3])+p[3] for p in pts)
    sqrt = math.sqrt

    def f(x, y, z):
        best = INF
        for a, v, vv, dr in segs:
            px, py, pz = x-a[0], y-a[1], z-a[2]
            t = (px*v[0]+py*v[1]+pz*v[2])/vv
            t = 0 if t < 0 else 1 if t > 1 else t
            d = sqrt((px-t*v[0])**2+(py-t*v[1])**2+(pz-t*v[2])**2)-a[3]-t*dr
            if d < best:
                best = d
        return best
    f.bound = (c[0], c[1], c[2], bound)
    return f


def loft(rows):
    """Coluna vertical por seções elípticas (z, cy, rx, ry), interpolada."""
    pts = spline(rows, 6)

    def f(x, y, z):
        if z <= pts[0][0]:
            _, cy, rx, ry = pts[0]
        elif z >= pts[-1][0]:
            _, cy, rx, ry = pts[-1]
        else:
            for a, b in zip(pts, pts[1:]):
                if z <= b[0]:
                    t = (z-a[0])/((b[0]-a[0]) or 1e-9)
                    cy, rx, ry = (a[i]+(b[i]-a[i])*t for i in (1, 2, 3))
                    break
        y -= cy
        k0 = math.hypot(x/rx, y/ry)
        k1 = math.hypot(x/rx**2, y/ry**2)
        d = k0*(k0-1)/k1 if k1 > 1e-9 else -min(rx, ry)
        return max(d, pts[0][0]-z, z-pts[-1][0])
    return f


def plate(poly, half):
    """Lâmina no plano YZ: polígono (y, z) e meia espessura half(y, z)."""
    n = len(poly)

    def f(x, y, z):
        best, inside = INF, False
        for i in range(n):
            (ay, az), (by, bz) = poly[i], poly[(i+1) % n]
            vy, vz, py, pz = by-ay, bz-az, y-ay, z-az
            t = max(0, min(1, (py*vy+pz*vz)/(vy*vy+vz*vz)))
            best = min(best, (py-t*vy)**2+(pz-t*vz)**2)
            if (az > z) != (bz > z) and y < (bz and (by-ay)*(z-az)/(bz-az)+ay):
                inside = not inside
        d2 = math.sqrt(best)*(-1 if inside else 1)
        # Bordo afilado: a espessura cresce a partir do contorno.
        w = half(y, z)*min(1, max(0, -d2)/3.2+.35)
        return smax(d2, abs(x)-w, 1.0)
    return f


def smin(a, b, k):
    if k <= 0:
        return a if a < b else b
    h = k-abs(a-b)
    m = a if a < b else b
    return m-h*h/(4*k) if h > 0 else m


def smax(a, b, k):
    return -smin(-a, -b, k)


class Sculpt:
    """Pilha ordenada de operações, avaliada como um campo escalar."""

    def __init__(self, mirror=False):
        self.ops, self.mirror = [], mirror

    def add(self, f, k=2.0):
        self.ops.append((0, f, k))
        return self

    def cut(self, f, k=1.0):
        self.ops.append((1, f, k))
        return self

    def keep(self, f, k=1.0):
        self.ops.append((2, f, k))
        return self

    def bump(self, f):
        """Deslocamento local: valor positivo empurra a superfície para fora."""
        self.ops.append((3, f, 0))
        return self

    def __call__(self, x, y, z):
        if self.mirror:
            x = abs(x)
        d = INF
        for kind, f, k in self.ops:
            if kind == 3:
                if -3 < d < 3:
                    d -= f(x, y, z)
                continue
            b = getattr(f, 'bound', None)
            if b and kind < 2:
                low = math.sqrt((x-b[0])**2+(y-b[1])**2+(z-b[2])**2)-b[3]
                if (kind == 0 and low > d+k) or (kind == 1 and -low < d-k):
                    continue
            v = f(x, y, z)
            d = smin(d, v, k) if kind == 0 else smax(d, -v if kind == 1 else v, k)
        return d


def polygonize(f, lo, hi, h, relax=3):
    """Surface nets esparso. Retorna vértices e quads orientados para fora.

    A malha usa a rede de pontos i*h, portanto campos espelhados em X geram
    vértices exatamente simétricos.
    """
    B = 4
    vals = {}

    half = getattr(f, 'mirror', False)

    def val(i, j, k):
        if half and i < 0:
            i = -i
        key = (i, j, k)
        v = vals.get(key)
        if v is None:
            v = vals[key] = f(i*h, j*h, k*h) or 1e-9
        return v

    lo_i = [math.floor(v/h/B)-1 for v in lo]
    if half:  # calcula só X >= 0 e reflete no fim
        lo_i[0] = 0
    hi_i = [math.ceil(v/h/B)+1 for v in hi]
    reach = B*h*.87*1.6+.6
    corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    edges = [(p, q) for p in range(8) for q in range(p+1, 8)
             if sum(abs(u-v) for u, v in zip(corners[p], corners[q])) == 1]
    blocks = []
    for bi in range(lo_i[0], hi_i[0]):
        for bj in range(lo_i[1], hi_i[1]):
            for bk in range(lo_i[2], hi_i[2]):
                if abs(f((bi+.5)*B*h, (bj+.5)*B*h, (bk+.5)*B*h)) > reach:
                    continue
                blocks += [(i, j, k) for i in range(bi*B, bi*B+B)
                           for j in range(bj*B, bj*B+B) for k in range(bk*B, bk*B+B)]

    def crossing():
        for i, j, k in blocks:
            c = [val(i+a, j+b, k+e) for a, b, e in corners]
            if min(c) < 0 < max(c):
                yield (i, j, k), c

    # Faces e cubos em xadrez gerariam arestas com quatro quads. Preencher o
    # ponto externo mais próximo da superfície remove a ambiguidade.
    sides = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    for _ in range(12):
        fill = set()
        for (i, j, k), c in crossing():
            for q in sides:
                s = [c[n] < 0 for n in q]
                if s[0] == s[2] != s[1] == s[3]:
                    n = min((n for n in q if c[n] > 0), key=lambda n: c[n])
                    a, b, e = corners[n]
                    fill.add((abs(i+a) if half else i+a, j+b, k+e))
        if not fill:
            break
        for key in fill:
            vals[key] = -1e-3*h
    index, verts = {}, []
    for (i, j, k), c in crossing():
        s, n = [0, 0, 0], 0
        for p, q in edges:
            if (c[p] < 0) != (c[q] < 0):
                t = c[p]/(c[p]-c[q])
                for ax in range(3):
                    s[ax] += corners[p][ax]+t*(corners[q][ax]-corners[p][ax])
                n += 1
        index[(i, j, k)] = len(verts)
        verts.append([(i+s[0]/n)*h, (j+s[1]/n)*h, (k+s[2]/n)*h])
    # Um passo de Newton assenta os vértices no contorno zero.
    e = h*.3
    for v in verts:
        x, y, z = v
        d = f(x, y, z)
        g = ((f(x+e, y, z)-d)/e, (f(x, y+e, z)-d)/e, (f(x, y, z+e)-d)/e)
        gg = g[0]**2+g[1]**2+g[2]**2
        if gg > .3:
            s = max(-.4*h, min(.4*h, d/gg))
            for ax in range(3):
                v[ax] -= s*g[ax]
    if half:
        for (i, j, k), n in list(index.items()):
            index[(-1-i, j, k)] = len(verts)
            x, y, z = verts[n]
            verts.append([-x, y, z])
    faces = []
    for (i, j, k) in index:
        a = val(i, j, k)
        for (di, dj, dk), ring in (
                ((1, 0, 0), ((0, 0, 0), (0, -1, 0), (0, -1, -1), (0, 0, -1))),
                ((0, 1, 0), ((0, 0, 0), (0, 0, -1), (-1, 0, -1), (-1, 0, 0))),
                ((0, 0, 1), ((0, 0, 0), (-1, 0, 0), (-1, -1, 0), (0, -1, 0)))):
            b = val(i+di, j+dj, k+dk)
            if (a < 0) == (b < 0):
                continue
            quad = [index.get((i+p, j+q, k+r)) for p, q, r in ring]
            if None in quad:
                continue
            faces.append(tuple(quad if a < 0 else quad[::-1]))
    # Descarta bolhas: vazios internos fechados ou restos sem ligação ao corpo.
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
    if len(count) > 1:
        new, kept = {}, []
        for i, v in enumerate(verts):
            if find(i) == main:
                new[i] = len(kept)
                kept.append(v)
        faces = [tuple(new[i] for i in q) for q in faces if q[0] in new]
        verts = kept
    # Suavização de Taubin: remove facetas sem encolher o volume.
    near = [set() for _ in verts]
    for q in faces:
        for a, b in zip(q, q[1:]+q[:1]):
            near[a].add(b)
            near[b].add(a)
    near = [sorted(n) for n in near]
    for _ in range(relax):
        for w in (.5, -.52):
            old = [tuple(v) for v in verts]
            for v, o, n in zip(verts, old, near):
                for ax in range(3):
                    v[ax] = o[ax]+w*(math.fsum(old[m][ax] for m in n)/len(n)-o[ax])
    return verts, faces
