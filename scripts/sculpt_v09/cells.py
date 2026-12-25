"""Corta uma malha fechada em células e devolve um sólido fechado por cor (roda dentro do Blender).

Cada triângulo guarda a célula da frente e a de trás (0 = fora da peça). Uma divisa parte os triângulos
no ponto exato em que a superfície passa e fecha a seção com uma tampa única, usada pelos dois lados.
Por isso não existe lacuna nem sobreposição entre cores: a mesma face pertence às duas.
"""
import math

from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

TOL = .004                   # vértice mais perto que isto da divisa conta como sobre ela, mm


class Surface:
    """Divisa f(x, y, z) = 0, positiva para cima (ou para fora, no caso dos separadores)."""

    def __init__(self, geometry):
        g = self.g = geometry
        self.flat = g['type'] == 'plana'
        if self.flat:
            self.o, n = Vector(g['point']), Vector(g['normal']).normalized()
            self.n = n
            self.u = (Vector((0, 1, 0)) if abs(n.y) < .9 else Vector((1, 0, 0))).cross(n).normalized()
            self.v = n.cross(self.u)
            self.c = (n.x, n.y, n.z, -n.dot(self.o))
        elif g['type'] != 'regrada':
            raise SystemExit(f'Tipo de divisa desconhecido: {g["type"]}')

    def z(self, x, y):
        return self.g['z0']+self.g['y1']*y+self.g['x2']*x*x

    def __call__(self, p):
        if self.flat:
            a, b, c, d = self.c
            return a*p[0]+b*p[1]+c*p[2]+d
        return p[2]-self.z(p[0], p[1])

    def to2(self, p):
        if self.flat:
            d = Vector(p)-self.o
            return d.dot(self.u), d.dot(self.v)
        return p[0], p[1]

    def to3(self, a, b):
        return tuple(self.o+a*self.u+b*self.v) if self.flat else (a, b, self.z(a, b))


def even_odd(loops):
    """Teste de ponto dentro dos contornos, com as arestas separadas por faixa de y."""
    edges = [(a, b) for l in loops for a, b in zip(l, l[1:]+l[:1])]
    rows = {}
    for a, b in edges:
        for k in range(int(min(a[1], b[1])//.5), int(max(a[1], b[1])//.5)+1):
            rows.setdefault(k, []).append((a, b))

    def test(x, y):
        odd = False
        for (ax, ay), (bx, by) in rows.get(int(y//.5), ()):
            if (ay > y) != (by > y) and x < (bx-ax)*(y-ay)/(by-ay)+ax:
                odd = not odd
        return odd
    return test


class Complex:
    def __init__(self, verts, faces):
        self.verts = [tuple(v) for v in verts]
        self.tris = []                                    # (a, b, c, célula da frente, célula de trás)
        for f in faces:
            for i in range(1, len(f)-1):
                self.tris.append((f[0], f[i], f[i+1], 0, 1))
        self.cells = {1: {}}                              # célula: {divisa: +1 ou −1}
        self.own = {1: list(range(len(self.tris)))}       # célula: triângulos da borda dela

    def cut(self, name, surface, where=lambda signs: True):
        """Parte as células escolhidas por `where` pela superfície. Células de um lado só ganham o sinal."""
        scope = {c for c, signs in self.cells.items() if where(signs)}
        verts, tris, value = self.verts, self.tris, {}

        def f(i):
            w = value.get(i)
            if w is None:
                w = surface(verts[i])
                w = value[i] = 0.0 if -TOL < w < TOL else w
            return w
        mids = {}
        for cell in scope:
            for n in self.own[cell]:
                a, b, c = tris[n][:3]
                p, q, r = f(a), f(b), f(c)
                if (p > 0 or q > 0 or r > 0) and (p < 0 or q < 0 or r < 0):
                    for i, j in ((a, b), (b, c), (c, a)):
                        key = (i, j) if i < j else (j, i)
                        if value[i]*value[j] < 0 and key not in mids:
                            mids[key] = self._cross(surface, *key, value)
        if mids:
            split = {}
            for n, t in enumerate(tris):
                a, b, c = t[:3]
                if ((a, b) if a < b else (b, a)) in mids or ((b, c) if b < c else (c, b)) in mids or ((a, c) if a < c else (c, a)) in mids:
                    first, *others = self._split(t, mids)
                    split[n] = (first, others)
            for n, (first, others) in split.items():
                tris[n] = first
                for t in others:
                    for c in t[3:]:
                        if c:
                            self.own[c].append(len(tris))
                    tris.append(t)
        nxt = max(self.cells)+1
        for cell in sorted(scope):
            sides = [], []
            for n in self.own[cell]:
                a, b, c = tris[n][:3]
                p, q, r = f(a), f(b), f(c)
                s = (p > 0)-(p < 0)+(q > 0)-(q < 0)+(r > 0)-(r < 0)
                if s == 0:
                    s = surface([(verts[a][k]+verts[b][k]+verts[c][k])/3 for k in range(3)])
                sides[0 if s > 0 else 1].append(n)
            if not sides[0] or not sides[1]:
                self.cells[cell][name] = 1 if sides[0] else -1
                continue
            up, down, nxt = nxt, nxt+1, nxt+2
            signs = self.cells.pop(cell)
            self.cells[up], self.cells[down] = {**signs, name: 1}, {**signs, name: -1}
            cap = self._cap(surface, [(n, tris[n][3] == cell) for n in sides[0]])
            for new, mine in ((up, sides[0]), (down, sides[1])):
                for n in mine:
                    a, b, c, front, back = tris[n]
                    tris[n] = a, b, c, new if front == cell else front, new if back == cell else back
                self.own[new] = mine+list(range(len(tris), len(tris)+len(cap)))
            tris += [(*t, up, down) for t in cap]
            del self.own[cell]

    def _cross(self, surface, i, j, value):
        """Vértice novo onde a aresta cruza a divisa."""
        p, q = self.verts[i], self.verts[j]
        lo, hi, above = 0.0, 1.0, value[i] > 0
        t = abs(value[i])/(abs(value[i])+abs(value[j]))
        if not surface.flat:
            for _ in range(24):
                if (surface([p[k]+t*(q[k]-p[k]) for k in range(3)]) > 0) == above:
                    lo = t
                else:
                    hi = t
                t = (lo+hi)/2
        self.verts.append(tuple(p[k]+t*(q[k]-p[k]) for k in range(3)))
        value[len(self.verts)-1] = 0.0
        return len(self.verts)-1

    def _split(self, t, mids):
        a, b, c, front, back = t
        ab, bc, ca = (mids.get((i, j) if i < j else (j, i)) for i, j in ((a, b), (b, c), (c, a)))
        count = sum(m is not None for m in (ab, bc, ca))
        if count == 0:
            return [t]
        if count == 3:
            return [(*x, front, back) for x in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))]
        if count == 1:
            if bc is not None:
                a, b, c, ab = b, c, a, bc
            elif ca is not None:
                a, b, c, ab = c, a, b, ca
            return [(a, ab, c, front, back), (ab, b, c, front, back)]
        if ab is None:
            a, b, c, ab, bc = b, c, a, bc, ca
        elif bc is None:
            a, b, c, ab, bc = c, a, b, ca, ab
        return [(ab, b, bc, front, back), (a, ab, bc, front, back), (a, bc, c, front, back)]

    def _cap(self, surface, upper):
        """Triângulos da seção, com a normal para o lado positivo. A borda são as arestas soltas do lado de cima."""
        edges = set()
        for n, turn in upper:
            a, b, c = self.tris[n][:3]
            for e in ((a, c), (c, b), (b, a)) if turn else ((a, b), (b, c), (c, a)):
                if e[::-1] in edges:
                    edges.remove(e[::-1])
                else:
                    edges.add(e)
        after = {}
        for a, b in edges:
            after.setdefault(a, []).append(b)
        loops = []
        while after:
            start = next(iter(after))
            loop, at = [], start
            while at in after:
                loop.append(at)
                at = after[at].pop() if len(after[at]) > 1 else after.pop(at)[0]
            if at != start:
                raise SystemExit(f'Divisa com contorno aberto perto de {self.verts[at]}')
            loops.append(loop)
        flat = {i: surface.to2(self.verts[i]) for l in loops for i in l}
        inside = even_odd([[flat[i] for i in l] for l in loops])
        ids = list(flat)
        index = {i: n for n, i in enumerate(ids)}
        pts = [Vector(flat[i]) for i in ids]
        border = [(index[a], index[b]) for l in loops for a, b in zip(l, l[1:]+l[:1])]
        if not surface.flat:                              # pontos por dentro, para a tampa seguir a curva
            near = {(round(p.x), round(p.y)) for p in pts}
            xs, ys = [p.x for p in pts], [p.y for p in pts]
            for i in range(int(min(xs)//2), int(max(xs)//2)+1):
                for j in range(int(min(ys)//4), int(max(ys)//4)+1):
                    x, y = 2*i+.5, 4*j+.5
                    if inside(x, y) and not any((round(x)+a, round(y)+b) in near for a in (-1, 0, 1) for b in (-1, 0, 1)):
                        pts.append(Vector((x, y)))
        out, _, tris, origin, *_ = delaunay_2d_cdt(pts, border, [], 0, 1e-7)
        back = []
        for p, came in zip(out, origin):
            old = [i for i in came if i < len(ids)]
            if len(old) > 1:
                raise SystemExit('Tampa: dois vértices da borda no mesmo lugar')
            if old:
                back.append(ids[old[0]])
            else:
                back.append(len(self.verts))
                self.verts.append(surface.to3(p.x, p.y))
        # dentro ou fora por vizinhança: só atravessar uma aresta da borda troca de lado (exato até em lascas)
        fence = set()
        spot = {i: n for n, i in enumerate(back)}
        for l in loops:
            fence.update(tuple(sorted((spot[a], spot[b]))) for a, b in zip(l, l[1:]+l[:1]))
        owner = {}
        for n, t in enumerate(tris):
            for a, b in zip(t, (*t[1:], t[0])):
                owner.setdefault((min(a, b), max(a, b)), []).append(n)
        state = {}
        todo = [(own[0], e in fence) for e, own in owner.items() if len(own) == 1]
        while todo:
            n, within = todo.pop()
            if n in state:
                if state[n] != within:
                    raise SystemExit('Tampa: uma aresta da borda se perdeu na triangulação')
                continue
            state[n] = within
            t = tris[n]
            for a, b in zip(t, (*t[1:], t[0])):
                e = (min(a, b), max(a, b))
                todo += [(m, within != (e in fence)) for m in owner[e] if m != n and m not in state]
        cap = []
        for n, t in enumerate(tris):
            if state[n]:
                a, b, c = (out[i] for i in t)
                if (b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x) < 0:
                    t = t[::-1]
                cap.append(tuple(back[i] for i in t))
        return cap

    def solid(self, chosen):
        """Malha fechada da união das células escolhidas; as faces entre duas delas somem."""
        index, faces = {}, []
        for a, b, c, front, back in self.tris:
            if (front in chosen) != (back in chosen):
                f = (a, b, c) if back in chosen else (a, c, b)
                faces.append(tuple(index.setdefault(i, len(index)) for i in f))
        return [self.verts[i] for i in index], faces

    def skin(self):
        """A peça inteira de novo, com a célula de cada face."""
        index, faces, cells = {}, [], []
        for a, b, c, front, back in self.tris:
            if front == 0 or back == 0:
                f = (a, b, c) if front == 0 else (a, c, b)
                faces.append(tuple(index.setdefault(i, len(index)) for i in f))
                cells.append(back or front)
        return [self.verts[i] for i in index], faces, cells


def open_edges(faces):
    """Arestas sem par orientado: zero numa malha fechada."""
    count = {}
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            count[a, b] = count.get((a, b), 0)+1
    return sum(1 for (a, b), n in count.items() if n != 1 or count.get((b, a)) != 1)


def volume(verts, faces):
    total = 0.0
    for a, b, c in faces:
        p, q, r = verts[a], verts[b], verts[c]
        total += p[0]*(q[1]*r[2]-q[2]*r[1])+p[1]*(q[2]*r[0]-q[0]*r[2])+p[2]*(q[0]*r[1]-q[1]*r[0])
    return total/6


def shells(faces):
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b, c in faces:
        parent[find(b)] = find(a)
        parent[find(c)] = find(a)
    return len({find(a) for f in faces for a in f})


assert math.isclose(volume([(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (0, 3, 2)]), 1/6)
