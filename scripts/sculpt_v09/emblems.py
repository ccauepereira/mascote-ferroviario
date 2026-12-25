"""Escudos e estrelas: assento na roupa, rebaixo e plaquinhas (roda dentro do Blender).

O desenho sai do SVG oficial, só girado, escalado e projetado na direção da normal média do lugar.
O assento é um polinômio de grau baixo que acompanha a curva da roupa; o fundo do rebaixo, as costas
e a frente da plaquinha são a mesma curva deslocada nessa direção.
"""
import math
import re
from pathlib import Path

from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt

from cells import even_odd

ROOT = Path(__file__).resolve().parents[2]
SVG = ROOT/'references/private/escudo_limpo.svg'
SVG_SHA256 = '0fb800f0e94007918a639bfac58dbd171a13c9a96101ac16935419caca807143'
AXIS, MIDDLE = 199.5, 141.5575               # centro do contorno, em unidades do SVG
COLOR = {'contorno': 'preto', 'borda_branca': 'branco', 'faixa_preta': 'preto', 'metade_vermelha': 'vermelho',
         'metade_preta': 'preto', 'letras_FAC': 'branco'}


def paths(path=SVG):
    """{id: [contornos]} do SVG (M, V, H, L, Q e Z absolutos, que é o que o arquivo usa)."""
    if not path.is_file():
        raise SystemExit('Falta references/private/escudo_limpo.svg. O escudo não é inventado: peça o arquivo ao usuário.')
    import hashlib
    if hashlib.sha256(path.read_bytes()).hexdigest() != SVG_SHA256:
        raise SystemExit('escudo_limpo.svg não é o arquivo conferido.')
    out = {}
    for name, d in re.findall(r'<path id="(\w+)"[^>]*? d="([^"]+)"', path.read_text(encoding='utf-8')):
        tokens, loops, cur, i, cmd = re.findall(r'[A-Za-z]|-?\d+\.?\d*(?:e-?\d+)?', d), [], [], 0, ''
        while i < len(tokens):
            if tokens[i].isalpha():
                cmd = tokens[i]
                i += 1
                if cmd == 'Z':
                    loops.append(clean(cur))
                    cur = []
                    continue
            take = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Q': 4}[cmd]
            v = [float(t) for t in tokens[i:i+take]]
            i += take
            if cmd == 'M':
                cur, cmd = [tuple(v)], 'L'
            elif cmd == 'L':
                cur.append(tuple(v))
            elif cmd == 'H':
                cur.append((v[0], cur[-1][1]))
            elif cmd == 'V':
                cur.append((cur[-1][0], v[0]))
            else:
                p = cur[-1]
                cur += [tuple((1-k/6)**2*a+2*k/6*(1-k/6)*b+(k/6)**2*c for a, b, c in zip(p, v[:2], v[2:])) for k in range(1, 7)]
        out[name] = loops
    if set(out) != set(COLOR):
        raise SystemExit(f'SVG inesperado: {sorted(out)}')
    return out


def clean(loop):
    out = []
    for p in loop:
        if not out or math.dist(p, out[-1]) > 1e-3:
            out.append(p)
    return out[:-1] if math.dist(out[0], out[-1]) < 1e-3 else out


def star(radius, inner):
    """Estrela de cinco pontas em pé, centro na origem, y para cima."""
    return [((radius if k % 2 == 0 else radius*inner)*math.sin(k*math.pi/5), (radius if k % 2 == 0 else radius*inner)*math.cos(k*math.pi/5))
            for k in range(10)]


def least_squares(rows, values):
    n = len(rows[0])
    m = [[sum(r[i]*r[j] for r in rows) for j in range(n)]+[sum(r[i]*y for r, y in zip(rows, values))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                f = m[k][i]/m[i][i]
                m[k] = [a-f*c for a, c in zip(m[k], m[i])]
    return [m[i][n]/m[i][i] for i in range(n)]


def distance(p, loop):
    """Distância de p ao contorno."""
    best = 1e9
    for (ax, ay), (bx, by) in zip(loop, loop[1:]+loop[:1]):
        vx, vy = bx-ax, by-ay
        t = max(0.0, min(1.0, ((p[0]-ax)*vx+(p[1]-ay)*vy)/(vx*vx+vy*vy)))
        best = min(best, math.hypot(p[0]-ax-t*vx, p[1]-ay-t*vy))
    return best


class Emblem:
    """Um rebaixo com a plaquinha dele: {região: [contornos em mm]} no plano local, `outer` é o contorno de fora."""

    def __init__(self, spec, tree, svg):
        self.spec, self.id = spec, spec['emblem_id']
        a = math.radians(spec['roll_deg'])
        turn = lambda x, y: (x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a))
        s = spec['scale_mm_per_unit']
        # no plano local, u aponta para a direita de quem olha; o SVG tem y para baixo
        place = lambda p: turn((p[0]-AXIS)*s, (MIDDLE-p[1])*s)
        if spec['shape'] == 'escudo':
            self.parts = {k: [[place(p) for p in l] for l in v] for k, v in svg.items()}
            self.colors = COLOR
            self.outer = self.parts['contorno'][0]
        else:
            r = spec['star_radius_units']*s
            self.parts = {'estrela': [[turn(*p) for p in star(r, spec['star_inner_ratio'])]]}
            self.colors = {'estrela': 'dourado'}
            self.outer = self.parts['estrela'][0]
        self.inside = even_odd([self.outer])
        if isinstance(tree, dict):                        # assento já construído, lido da plaquinha
            f = tree
            self.o, self.n, self.up, self.right = (Vector(f[k]) for k in ('o', 'n', 'up', 'right'))
            self.k, self.size, self.degree, self.report = f['k'], f['size'], spec['seat_degree'], f['report']
        else:
            self._seat(tree)

    def _seat(self, tree):
        """Referencial na normal média e o polinômio que acompanha a roupa."""
        x, z = self.spec['front_xz_mm']
        hit, normal, *_ = tree.ray_cast(Vector((x, 90, z)), Vector((0, -1, 0)))
        beside = self.spec.get('seat_with')                # só no G3: a estrela usa o plano do escudo, em vez do próprio
        if beside:
            normal = Vector(beside['n'])
            hit = tree.ray_cast(Vector(beside['at'])+30*normal, -normal)[0]
        self.o, self.n = hit, normal
        margin = self.spec['blend_mm']
        xs, ys = [p[0] for p in self.outer], [p[1] for p in self.outer]
        grid = [(min(xs)-margin+(max(xs)-min(xs)+2*margin)*i/28, min(ys)-margin+(max(ys)-min(ys)+2*margin)*j/28) for i in range(29) for j in range(29)]
        grid = [p for p in grid if self.inside(*p) or distance(p, self.outer) < margin]
        for _ in range(6):
            self.up = (Vector((0, 0, 1))-self.n*self.n.z).normalized()
            self.right = self.up.cross(self.n)
            hits = [(p, *tree.ray_cast(self.at(*p, 30), -self.n)[:2]) for p in grid]
            mean = sum((q for *_, q in hits), Vector()).normalized()
            if beside or mean.angle(self.n) < 1e-4:
                break
            self.n = mean
        self.size = max(max(map(abs, xs)), max(map(abs, ys)))
        self.degree = self.spec['seat_degree']
        rows = [self._basis(*p) for p, *_ in hits]
        heights = [(q-self.o).dot(self.n) for _, q, _ in hits]
        self.k = least_squares(rows, heights)
        own = [(p, h, q) for (p, _, q), h in zip(hits, heights) if self.inside(*p)]
        res = [h-self.height(*p) for p, h, _ in own]
        flat = least_squares([(1, *p) for p, *_ in own], [self.height(*p) for p, *_ in own])
        plane = [self.height(*p)-(flat[0]+flat[1]*p[0]+flat[2]*p[1]) for p, *_ in own]
        self.report = {'normal_media': [round(c, 4) for c in self.n],
                       'inclinacao_para_a_frente_graus': round(math.degrees(self.n.angle(Vector((0, 1, 0)))), 1),
                       'roupa_ate_o_assento_mm': [round(min(res), 2), round(max(res), 2)],
                       'assento_ate_um_plano_mm': [round(min(plane), 2), round(max(plane), 2)],
                       'variacao_das_normais_do_assento_graus': round(max(math.degrees(self.normal(*p).angle(self.n)) for p, *_ in own), 1),
                       'largura_mm': round(max(xs)-min(xs), 2), 'altura_mm': round(max(ys)-min(ys), 2)}

    def frame(self):
        return {**{k: list(getattr(self, k)) for k in ('o', 'n', 'up', 'right')}, 'k': self.k, 'size': self.size, 'report': self.report}

    def _basis(self, u, v):
        a, b = u/self.size, v/self.size
        return [a**i*b**j for i in range(self.degree+1) for j in range(self.degree+1-i)]

    def at(self, u, v, h):
        return self.o+u*self.right+v*self.up+h*self.n

    def local(self, p):
        d = Vector(p)-self.o
        return d.dot(self.right), d.dot(self.up), d.dot(self.n)

    def height(self, u, v):
        return sum(a*b for a, b in zip(self.k, self._basis(u, v)))

    def normal(self, u, v, e=.05):
        du = (self.height(u+e, v)-self.height(u-e, v))/(2*e)
        dv = (self.height(u, v+e)-self.height(u, v-e))/(2*e)
        return (self.n-du*self.right-dv*self.up).normalized()

    # ------------------------------------------------------------------ roupa
    def patch(self, verts, tris, reach):
        """Triângulos da roupa virados para o escudo e a até `reach` do contorno."""
        self.reach = reach
        box = [f(p[i] for p in self.outer) for i in (0, 1) for f in (min, max)]
        flat = {}

        def loc(i):
            if i not in flat:
                u, v, h = self.local(verts[i])
                ok = box[0]-reach < u < box[1]+reach and box[2]-reach < v < box[3]+reach and abs(h-self.height(u, v)) < 4
                flat[i] = (u, v, h) if ok and (self.inside(u, v) or distance((u, v), self.outer) < reach) else None
            return flat[i]
        out = []
        for n, (a, b, c) in enumerate(tris):
            p, q, r = loc(a), loc(b), loc(c)
            if p and q and r and (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]) > 0:
                out.append(n)
        return out, flat

    def blend(self, verts, tris):
        """Leva a roupa até o assento dentro do contorno e desfaz a diferença em `blend_mm` para fora. Devolve o maior passo."""
        margin, moved = self.spec['blend_mm'], 0.0
        ids, flat = self.patch(verts, tris, margin)
        for i in {i for n in ids for i in tris[n]}:
            u, v, h = flat[i]
            d = 0.0 if self.inside(u, v) else distance((u, v), self.outer)
            t = max(0.0, min(1.0, (margin-d)/(margin-.15)))
            step = (self.height(u, v)-h)*t*t*(3-2*t)
            verts[i] = tuple(Vector(verts[i])+step*self.n)
            moved = max(moved, abs(step))
        return moved

    def recess(self, verts, tris):
        """Abre o rebaixo: grava o contorno na malha, desce o miolo e fecha as paredes."""
        ids, flat = self.patch(verts, tris, min(.8, self.spec['blend_mm']*.6))
        near = sorted({i for n in ids for i in tris[n]})
        index = {i: k for k, i in enumerate(near)}
        pts = [Vector(flat[i][:2]) for i in near]
        faces = [tuple(index[i] for i in tris[n]) for n in ids]
        ring = len(pts)
        loop = dense(self.outer, .4)
        pts += [Vector(p) for p in loop]
        edges = [(ring+k, ring+(k+1) % len(loop)) for k in range(len(loop))]
        out, _, cells, came, _, own = delaunay_2d_cdt(pts, edges, faces, 0, 2e-4)      # junta ponto do contorno quase em cima de um vértice
        where = [None]*len(out)
        for k, old in enumerate(came):
            mine = [i for i in old if i < ring]
            if mine:
                where[k] = near[mine[0]]
        depth, floor, lift = self.spec['recess_depth_mm'], {}, {}
        rim = {k for k, p in enumerate(out) if distance(p, self.outer) < 5e-4}
        for t, o in zip(cells, own):                       # vértice novo: altura no triângulo de onde veio
            if not o:
                continue
            for k in t:
                if where[k] is None:
                    where[k] = len(verts)
                    p, q, r = (Vector(verts[i]) for i in tris[ids[o[0]]])
                    (au, av, _), (bu, bv, _), (cu, cv, _) = (self.local(x) for x in (p, q, r))
                    det = (bu-au)*(cv-av)-(bv-av)*(cu-au)
                    s = ((out[k].x-au)*(cv-av)-(out[k].y-av)*(cu-au))/det
                    w = ((bu-au)*(out[k].y-av)-(bv-av)*(out[k].x-au))/det
                    verts.append(tuple(p+s*(q-p)+w*(r-p)))
        gone, new, sides = set(ids), [], {}

        def low(k):
            if k not in floor:
                floor[k] = len(verts)
                u, v = out[k]
                verts.append(tuple(self.at(u, v, self.height(u, v)-depth)))
            return floor[k]
        for t, o in zip(cells, own):
            if not o:
                continue
            a, b, c = (out[k] for k in t)
            if (b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x) < 0:
                t = t[::-1]
            if self.inside((a.x+b.x+c.x)/3, (a.y+b.y+c.y)/3):
                new.append(tuple(low(k) for k in t))
                for e in zip(t, (*t[1:], t[0])):
                    sides[e] = True
            else:
                new.append(tuple(where[k] for k in t))
        for a, b in sides:
            if (b, a) not in sides:                        # borda do miolo: parede até a roupa
                if a not in rim or b not in rim:
                    raise SystemExit(f'{self.id}: o miolo do rebaixo não fechou no contorno')
                new += [(where[a], where[b], low(b)), (where[a], low(b), low(a))]
        return verts, [t for n, t in enumerate(tris) if n not in gone]+new

    # -------------------------------------------------------------- plaquinha
    def plaque(self):
        """{cor: (vértices, faces)}: base inteira na primeira cor e a camada de cor por cima, com a frente na curva do assento."""
        s = self.spec
        low, top = -s['recess_depth_mm'], s['proud_mm']
        if abs(top-low-s['thickness_mm']) > 1e-6:
            raise SystemExit(f'{self.id}: espessura diferente de rebaixo + altura acima da roupa')
        levels = [low, top] if len(self.parts) == 1 else [low, top-s['color_layer_mm'], top]
        loops = [dense(l, .4 if k in ('contorno', 'estrela') else .8) for k, v in self.parts.items() for l in v]
        pts, edges = [], []
        for l in loops:
            n = len(pts)
            pts += [Vector(p) for p in l]
            edges += [(n+k, n+(k+1) % len(l)) for k in range(len(l))]
        xs, ys = [p[0] for p in self.outer], [p[1] for p in self.outer]
        taken = {(round(p.x/.35), round(p.y/.35)) for p in pts}
        for i in range(int(min(xs)/.6)-1, int(max(xs)/.6)+2):
            for j in range(int(min(ys)/.6)-1, int(max(ys)/.6)+2):
                p = (.6*i+.013, .6*j+.017)
                if self.inside(*p) and not any((round(p[0]/.35)+a, round(p[1]/.35)+b) in taken for a in (-1, 0, 1) for b in (-1, 0, 1)):
                    pts.append(Vector(p))
        out, _, tris, origin, *_ = delaunay_2d_cdt(pts, edges, [], 0, 1e-6)
        tests = {k: even_odd(v) for k, v in self.parts.items()}
        base, prism = self.colors[next(iter(self.parts))], {}
        # áreas separadas pelas linhas do desenho; a cor de cada uma sai do maior triângulo dela, nunca de uma lasca
        fence = {tuple(sorted(e)) for e in edges}
        link = {i: n for n, came in enumerate(origin) for i in came}
        fence = {tuple(sorted((link[a], link[b]))) for a, b in fence}
        across, area = {}, []
        for n, t in enumerate(tris):
            a, b, c = (out[k] for k in t)
            area.append(abs((b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x)))
            for e in zip(t, (*t[1:], t[0])):
                across.setdefault(tuple(sorted(e)), []).append(n)
        paint = [None]*len(tris)
        for first in range(len(tris)):
            if paint[first] is not None:
                continue
            group, todo = {first}, [first]
            while todo:
                t = tris[todo.pop()]
                for e in zip(t, (*t[1:], t[0])):
                    e = tuple(sorted(e))
                    if e not in fence:
                        for m in across[e]:
                            if m not in group:
                                group.add(m)
                                todo.append(m)
            a, b, c = (out[k] for k in tris[max(group, key=area.__getitem__)])
            m = ((a.x+b.x+c.x)/3, (a.y+b.y+c.y)/3)
            color = ''
            loose = any(len(across[e]) == 1 and e not in fence for n in group for e in map(tuple, map(sorted, zip(tris[n], (*tris[n][1:], tris[n][0])))))
            if self.inside(*m) and not loose:              # `loose`: lasca por fora do contorno
                color = base
                for k, test in tests.items():
                    if test(*m):
                        color = self.colors[k]
            for n in group:
                paint[n] = color
        for t, color in zip(tris, paint):
            if not color:
                continue
            a, b, c = (out[k] for k in t)
            if (b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x) < 0:
                t = t[::-1]
            for layer in range(len(levels)-1):
                prism[tuple(t), layer] = color if layer == len(levels)-2 else base
        side = {(e, layer): c for (t, layer), c in prism.items() for e in zip(t, (*t[1:], t[0]))}
        solids = {}
        for color in dict.fromkeys(prism.values()):
            index, verts, faces = {}, [], []

            def at(k, level):
                if (k, level) not in index:
                    index[k, level] = len(verts)
                    u, v = out[k]
                    verts.append(tuple(self.at(u, v, self.height(u, v)+levels[level])))
                return index[k, level]
            for (t, layer), c in prism.items():
                if c != color:
                    continue
                if prism.get((t, layer+1)) != color:
                    faces.append(tuple(at(k, layer+1) for k in t))
                if prism.get((t, layer-1)) != color:
                    faces.append(tuple(at(k, layer) for k in t[::-1]))
                for a, b in zip(t, (*t[1:], t[0])):
                    if side.get(((b, a), layer)) != color:
                        q = (at(a, layer), at(b, layer), at(b, layer+1), at(a, layer+1))
                        faces += [(q[0], q[1], q[2]), (q[0], q[2], q[3])] if a < b else [(q[0], q[1], q[3]), (q[1], q[2], q[3])]
            solids[color] = verts, faces
        return solids


def dense(loop, step):
    out = []
    for a, b in zip(loop, loop[1:]+loop[:1]):
        n = max(1, math.ceil(math.dist(a, b)/step))
        out += [(a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n) for k in range(n)]
    return out


def tree(verts, faces):
    return BVHTree.FromPolygons([Vector(v) for v in verts], [tuple(f) for f in faces])
