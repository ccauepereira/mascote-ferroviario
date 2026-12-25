"""Operações com sólidos do G3: booleano exato, reparo de arestas tocadas, prismas e medidas (roda dentro do Blender).

Um sólido é (vértices, triângulos), em mm, com as normais para fora. O booleano só refaz os triângulos cruzados:
o resto da superfície aprovada fica no lugar, vértice a vértice (em precisão simples, a do próprio BLEND).
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT/'scripts/sculpt_v09')]
from cells import shells, volume  # noqa: E402,F401


def triangles(faces):
    return [(f[0], f[i], f[i+1]) for f in faces for i in range(1, len(f)-1)]


def unbalanced(tris):
    """Arestas sem o mesmo número de faces nos dois sentidos: zero numa malha fechada."""
    count = {}
    for f in tris:
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            count[a, b] = count.get((a, b), 0)+1
    return sum(1 for (a, b), n in count.items() if count.get((b, a), 0) != n)


def crossed(tris):
    """Arestas com mais de duas faces, ou sem par: zero numa malha pronta para o fatiador."""
    count = {}
    for f in tris:
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            count[a, b] = count.get((a, b), 0)+1
    return sum(1 for (a, b), n in count.items() if n != 1 or count.get((b, a)) != 1)


def stitch(verts, tris, tolerance=2e-3):
    """Junção em T: um vértice em cima da aresta do vizinho. Divide o triângulo da aresta comprida nesse vértice."""
    for _ in range(50):
        tris = [t for t in tris if len(set(t)) == 3]
        count = {}
        for f in tris:
            for e in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
                count[e] = count.get(e, 0)+1
        alone = {e for e, n in count.items() if n > count.get((e[1], e[0]), 0)}
        if not alone:
            break
        ends, same = sorted({i for e in alone for i in e}), {}
        for n, i in enumerate(ends):                       # vértices repetidos em cima um do outro viram um só
            if i not in same:
                same.update({j: i for j in ends[n+1:] if j not in same and math.dist(verts[i], verts[j]) < 1e-4})
        if same:
            tris = [t for t in (tuple(same.get(i, i) for i in f) for f in tris) if len(set(t)) == 3]
            continue
        points, cuts, used = {i for e in alone for i in e}, {}, set()
        for a, b in sorted(alone, key=lambda e: -math.dist(verts[e[0]], verts[e[1]])):
            p, q = Vector(verts[a]), Vector(verts[b])
            size = (q-p).length_squared
            if a in used or b in used or not size:
                continue
            on = []
            for m in points-{a, b}:
                r = Vector(verts[m])
                t = (r-p).dot(q-p)/size
                if 0 < t < 1 and (p+(q-p)*t-r).length < tolerance:
                    on.append((t, m))
            if on:
                cuts[a, b] = min(on)[1]
                used |= {a, b}
        if not cuts:
            break
        out = []
        for f in tris:
            e = next((e for e in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])) if e in cuts), None)
            if e:
                m, z = cuts.pop(e), next(i for i in f if i not in e)
                out += [(e[0], m, z), (m, e[1], z)]
            else:
                out.append(f)
        tris = out
    return tris


def repair(verts, tris):
    """Separa as folhas que só se tocam numa aresta ou num vértice: cada aresta volta a ter exatamente duas faces."""
    tris = [t for t in tris if len(set(t)) == 3]
    edge = {}
    for n, t in enumerate(tris):
        for k in range(3):
            edge.setdefault((t[k], t[(k+1) % 3]), []).append((n, k))
    parent = list(range(3*len(tris)))                     # um nó por canto de triângulo

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    pairs = []

    def join(m, i, n, j):
        """Aresta i do triângulo m contra a aresta j do n: a→b de um é b→a do outro."""
        pairs.append(((m, i), (n, j)))
        parent[find(3*m+i)] = find(3*n+(j+1) % 3)
        parent[find(3*m+(i+1) % 3)] = find(3*n+j)
    for (a, b), here in edge.items():
        there = edge.get((b, a), [])
        if a > b and there:
            continue
        if len(here) == len(there) == 1:
            join(*here[0], *there[0])
        elif len(here) == len(there) and here:
            # em torno da aresta, cada face casa com a vizinha que fecha o material entre as duas
            p, axis = Vector(verts[a]), (Vector(verts[b])-Vector(verts[a])).normalized()
            u = axis.orthogonal()
            w = axis.cross(u)

            def angle(n, k):
                d = Vector(verts[tris[n][(k+2) % 3]])-p
                return math.atan2(d.dot(w), d.dot(u))
            free = [(angle(*t), t) for t in there]
            for h in here:
                g = angle(*h)
                best = min(free, key=lambda f: (f[0]-g) % math.tau)
                free.remove(best)
                join(*h, *best[1])
    index, out, back = {}, [], []
    for n, t in enumerate(tris):
        ids = []
        for k in range(3):
            key = find(3*n+k)
            if key not in index:
                index[key] = len(out)
                out.append(verts[t[k]])
            ids.append(index[key])
        back.append(tuple(ids))
    # folhas que dividem a aresta inteira, com as duas pontas em comum: cada par ganha o seu ponto médio
    count, middle = {}, {}
    for f in back:
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            count[a, b] = count.get((a, b), 0)+1
    for h, t in pairs:
        a, b = back[h[0]][h[1]], back[h[0]][(h[1]+1) % 3]
        if count[a, b] > 1 or count.get((b, a), 0) > 1:
            middle[h] = middle[t] = len(out)
            out.append(tuple((p+q)/2 for p, q in zip(out[a], out[b])))
    if middle:
        split = []
        for n, f in enumerate(back):
            ring = []
            for k in range(3):
                ring.append(f[k])
                if (n, k) in middle:
                    ring.append(middle[n, k])
            if len(ring) == 3:
                split.append(f)
                continue
            first = next(k for k in range(3) if (n, k) in middle)       # leque a partir do primeiro ponto médio
            k = ring.index(middle[n, first])
            ring = ring[k:]+ring[:k]
            split += [(ring[0], ring[i], ring[i+1]) for i in range(1, len(ring)-1)]
        back = split
    return out, back


def make(name, solid):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(solid[0], [], solid[1])
    return bpy.data.objects.new(name, mesh)


NUDGES = ((0, 0, 0), (.0011, .0007, .0013), (-.0009, .0014, -.0008), (.0017, -.0012, .0006), (-.0021, -.0016, .0019))


def boolean(a, b, how, itself=False):
    """a menos, mais ou com b. `itself` junta as autointerseções (só para malhas pequenas: é lento).

    Num caso degenerado (faces quase coplanares) repete com b deslocado em milésimos de milímetro; a nunca se move."""
    for dx, dy, dz in NUDGES:
        out = _boolean(a, ([(x+dx, y+dy, z+dz) for x, y, z in b[0]], b[1]), how, itself)
        bad = unbalanced(out[1])
        if bad:
            out = out[0], stitch(*out)
            bad = unbalanced(out[1])
        if not bad:
            out = repair(*out) if crossed(out[1]) or any(len(set(t)) < 3 for t in out[1]) else out
            va, vb, v = volume(*a), volume(*b), volume(*out)
            low, high = {'DIFFERENCE': (max(0, va-vb), va), 'UNION': (max(va, vb), va+vb), 'INTERSECT': (0, min(va, vb))}[how]
            if not crossed(out[1]) and (itself or low-.05 <= v <= high+.05):      # um resultado absurdo também é falha
                return out
        print(f'  booleano {how}: {bad} arestas abertas, tentando com deslocamento', flush=True)
    raise SystemExit(f'booleano {how} não fechou em {len(NUDGES)} tentativas')


def _boolean(a, b, how, itself=False):
    # perto da origem a precisão simples do Blender é dez vezes melhor
    small = min((a, b), key=lambda s: len(s[0]))
    at = [round((lo+hi)/2) for lo, hi in bounds(a if itself else small)]
    near = lambda s: ([(x-at[0], y-at[1], z-at[2]) for x, y, z in s[0]], s[1])
    A, B = make('a', near(a)), make('b', near(b))
    for o in (A, B):
        bpy.context.scene.collection.objects.link(o)
    m = A.modifiers.new('b', 'BOOLEAN')
    m.object, m.operation, m.solver, m.use_self = B, how, 'EXACT', itself
    mesh = bpy.data.meshes.new_from_object(A.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    mesh.calc_loop_triangles()
    out = [tuple(v.co[k]+at[k] for k in range(3)) for v in mesh.vertices], [tuple(t.vertices) for t in mesh.loop_triangles]
    for o in (A, B):
        data = o.data
        bpy.data.objects.remove(o)
        bpy.data.meshes.remove(data)
    bpy.data.meshes.remove(mesh)
    return out


def minus(a, *cutters):
    for c in cutters:
        a = boolean(a, c, 'DIFFERENCE')
    return a


def plus(a, *others):
    for c in others:
        a = boolean(a, c, 'UNION')
    return a


def common(a, b):
    return boolean(a, b, 'INTERSECT')


def tidy(solid):
    """Sólido sem autointerseção, a partir de uma malha pequena que se dobra sobre si mesma."""
    away = box((500, 0, 0), (1, 1, 1))
    return boolean((solid[0], triangles(solid[1])), away, 'DIFFERENCE', True)


def extrude(loop, low, high, to=None):
    """Prisma do contorno (a, b) entre as alturas low e high; `to(a, b, c)` leva ao espaço (padrão: X, Y, Z)."""
    from mathutils.geometry import tessellate_polygon
    n = len(loop)
    if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(loop, loop[1:]+loop[:1])) < 0:
        loop = loop[::-1]
    to = to or (lambda a, b, c: (a, b, c))
    lo, hi = (v if callable(v) else (lambda a, b, v=v: v) for v in (low, high))
    verts = [to(a, b, lo(a, b)) for a, b in loop]+[to(a, b, hi(a, b)) for a, b in loop]
    tris = []
    for t in tessellate_polygon([[Vector((a, b, 0)) for a, b in loop]]):
        (ax, ay), (bx, by), (cx, cy) = (loop[i] for i in t)
        if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) < 0:
            t = t[::-1]
        tris += [tuple(i+n for i in t), tuple(t[::-1])]
    for i in range(n):
        j = (i+1) % n
        tris += [(i, j, j+n), (i, j+n, i+n)]
    out = [tuple(v) for v in verts], tris
    return out if volume(*out) > 0 else (out[0], [t[::-1] for t in tris])


def box(center, size, axes=None):
    """Bloco centrado; `axes` são três vetores ortonormais (padrão: X, Y, Z)."""
    u, v, w = [Vector(a) for a in axes] if axes else (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))
    c = Vector(center)
    a, b, d = (s/2 for s in size)
    return extrude([(-a, -b), (a, -b), (a, b), (-a, b)], -d, d, lambda p, q, r: tuple(c+u*p+v*q+w*r))


def crop(solid, box, margin=1.0):
    """Só o pedaço do sólido perto da caixa: o booleano fica rápido e leve. As tampas caem fora da caixa."""
    from cells import Complex, Surface
    cx, here = Complex(*solid), bounds(solid)
    for k in range(3):
        for side, at in ((1, box[k][0]-margin), (-1, box[k][1]+margin)):
            if here[k][0] < at < here[k][1]:
                p, n = [0, 0, 0], [0, 0, 0]
                p[k], n[k] = at, side
                cx.cut(f'{k}{side}', Surface({'type': 'plana', 'point': p, 'normal': n}), lambda g: all(v == 1 for v in g.values()))
    return cx.solid({c for c, g in cx.cells.items() if all(v == 1 for v in g.values())})


def frame(axis, hint=(1, 0, 0)):
    """Eixos (u, v, w) com w ao longo de `axis` e u o mais perto possível de `hint`."""
    w = Vector(axis).normalized()
    h = Vector(hint)
    u = (h-w*h.dot(w)).normalized()
    return u, w.cross(u), w


def tree(solid):
    return BVHTree.FromPolygons([Vector(v) for v in solid[0]], solid[1])


def bounds(solid):
    return [(min(v[k] for v in solid[0]), max(v[k] for v in solid[0])) for k in range(3)]


def pieces(solid):
    """Os corpos soltos de um sólido, do maior para o menor."""
    verts, tris = solid
    parent = list(range(len(verts)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b, c in tris:
        parent[find(b)] = find(a)
        parent[find(c)] = find(a)
    groups = {}
    for t in tris:
        groups.setdefault(find(t[0]), []).append(t)
    out = []
    for g in groups.values():
        index = {}
        f = [tuple(index.setdefault(i, len(index)) for i in t) for t in g]
        out.append(([verts[i] for i in index], f))
    return sorted(out, key=lambda s: -abs(volume(*s)))


def merge(*solids):
    """Vários corpos no mesmo arquivo, sem booleano."""
    verts, tris = [], []
    for v, t in solids:
        n = len(verts)
        verts += v
        tris += [tuple(i+n for i in f) for f in t]
    return verts, tris
