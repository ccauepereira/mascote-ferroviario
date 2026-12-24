"""Medidas de expressão e de contorno, tiradas das malhas salvas.

Cada medida usa raios paralelos, como um render ortográfico: a vista frontal olha em
-Y e o perfil em -X, os dois na mesma escala (1 mm = 1 mm). As medidas do rosto são
feitas nos eixos da própria cabeça, porque a referência está de cabeça reta; as que
ligam mandíbula e pescoço são feitas na pose final. Não usa o código que constrói a malha.
"""
import math

from mathutils import Vector
from mathutils.bvhtree import BVHTree

HEAD = 'Cabeça • focinho e mandíbula'
FRONT, LEFT = Vector((0, -1, 0)), Vector((-1, 0, 0))
STEP = .1


class Scene:
    """Árvores de raio de uma versão, já nos eixos pedidos."""

    def __init__(self, meshes, turn=None):
        self.verts = {n: [Vector(turn(*v)) if turn else Vector(v) for v in vs] for n, (vs, _) in meshes.items()}
        self.faces = {n: fs for n, (_, fs) in meshes.items()}
        self.tree = {n: BVHTree.FromPolygons(self.verts[n], self.faces[n]) for n in meshes}

    def hit(self, name, origin, direction):
        return self.tree[name].ray_cast(Vector(origin), direction)[0]

    def front(self, name, x, z):
        return self.hit(name, (x+.0011, 90, z+.0007), FRONT)


def iris_cover(scene, eye, ring):
    """Fração da íris coberta pela pálpebra, medida na perpendicular à borda dela."""
    c = sum((Vector(p) for p in ring), Vector())/len(ring)
    pts = []
    n = len(ring)
    for k in range(0, 21):
        for i in range(n):
            p = c.lerp(Vector(ring[i]), k/20)
            head = scene.front(HEAD, p.x, p.z)
            pts.append((p.x-c.x, p.z-c.z, head is None or head.y < p.y))
    best = (0, 90)
    for a in range(20, 161, 2):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        full = [x*u+z*v for x, z, _ in pts]
        seen = [x*u+z*v for x, z, ok in pts if ok]
        if seen:
            best = max(best, ((max(full)-max(seen))/(max(full)-min(full)), a))
    return best[0]


def eye_opening(scene, eye, sign):
    """Pontos (|x|, z, y) do globo visíveis de frente."""
    seen = []
    for i in range(130):
        for k in range(100):
            x, z = sign*(3.5+i*STEP), 172.5+k*STEP
            e = scene.front(eye, x, z)
            if e is None:
                continue
            h = scene.front(HEAD, x, z)
            if h is None or e.y > h.y:
                seen.append((abs(x), z, e.y))
    return seen


def brow_angle(seen):
    """Inclinação da borda de baixo do supercílio sobre o olho, contra a horizontal."""
    top = {}
    for x, z, _ in seen:
        top[round(x, 2)] = max(z, top.get(round(x, 2), 0))
    xs = sorted(top)
    peak = max(xs, key=lambda x: top[x])
    pts = [(x, top[x]) for x in xs if x <= peak]
    mx, mz = (sum(p[i] for p in pts)/len(pts) for i in (0, 1))
    return math.degrees(math.atan2(sum((x-mx)*(z-mz) for x, z in pts), sum((x-mx)**2 for x, _ in pts)))


def brow_lead(scene, eye, sign, seen):
    """(perfil, corte): quanto o supercílio passa à frente do olho visto de lado e no corte da íris."""
    top = max(z for _, z, _ in seen)
    brow = [v for v in scene.verts[HEAD] if 3 < sign*v.x < 14.5 and top-2 < v.z < top+7]
    lateral = max(v.y for v in brow)-max(v.y for v in scene.verts[eye])
    # Corte: no plano vertical do meio do olho visível, a frente do supercílio contra a do globo.
    x = sign*sum(p[0] for p in seen)/len(seen)
    front = [scene.front(HEAD, x, top+k*STEP) for k in range(0, 60)]
    return lateral, max(h.y for h in front if h)-max(p[2] for p in seen)


def mouth_corner(scene, sign):
    """(y, z) da comissura: o ponto mais alto do degrau de 2 mm que a boca abre na lateral do rosto."""
    side = Vector((-sign, 0, 0))

    def depth(y, z):
        h = scene.hit(HEAD, (sign*60, y+.0011, z+.0007), side)
        return -99 if h is None else sign*h.x
    for k in range(200):
        z = 175-k*.05
        for j in range(60):
            y = 7+j*.1
            if depth(y, z) < depth(y, z+1)-2:
                return y, z
    raise ValueError('comissura não encontrada')


def mouth_opening(scene):
    """Altura do vão no plano médio, entre a borda do lábio de cima e a do de baixo."""
    front = [(155+k*.05, scene.front(HEAD, .01, 150+k*.05)) for k in range(400)]
    gap = [150+k*.05 for k in range(400) if (h := front[k][1]) is not None and h.y < 17 and 150 < h.z < 168]
    return max(gap)-min(gap)+.05


def slab_width(scene, y, lo, hi):
    """Largura do focinho no corte transversal em y."""
    band = [abs(v.x) for v in scene.verts[HEAD] if abs(v.y-y) < .3 and lo < v.z < hi]
    return 2*max(band)


def face_width(scene, lo=163, hi=178):
    band = [v.x for v in scene.verts[HEAD] if lo < v.z < hi]
    return max(band)-min(band)


def jaw_neck_angle(scene, floor=147.0):
    """Ângulo, no perfil do plano médio, entre a parte de baixo da mandíbula e a frente do pescoço."""
    neck = max((h.y for x in (-.4, .4) if (h := scene.hit(HEAD, (x, 60, floor), FRONT)) is not None and h.y < 16), default=0)
    line = [(neck, floor)]
    for j in range(1, 260):
        y = neck+j*STEP
        h = scene.hit(HEAD, (.011, y, 130), Vector((0, 0, 1)))
        if h is None or h.z > 165:
            break
        line.append((y, h.z))
    chin = min((p for p in line if p[0] > 12), key=lambda p: p[1])
    (ax, az), (bx, bz) = line[0], chin
    length = math.hypot(bx-ax, bz-az)
    part = [p for p in line if p[0] <= chin[0]]
    top = max(part, key=lambda p: ((bx-ax)*(p[1]-az)-(bz-az)*(p[0]-ax))/length)
    u, v = (bx-top[0], bz-top[1]), (ax-top[0], az-top[1])
    c = (u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v) or 1)
    return math.degrees(math.acos(max(-1, min(1, c)))), top


def visible_neck(scene, sign, shirt, above=11.5, height=3):
    """Largura do pescoço à vista ao lado da mandíbula, de frente, média numa faixa acima do queixo.

    Do contorno para dentro, até o degrau em que a mandíbula passa à frente dele. Sem degrau
    de pelo menos 2 mm, cabeça e pescoço são uma massa só e a medida é zero.
    """
    widths, z0 = [], min(v.z for v in scene.verts[HEAD] if v.y > 12)+above
    for k in range(int(height/.25)+1):
        z, n, last, found = z0+k*.25, 0, None, False
        for i in range(260, 60, -1):
            x = sign*i*STEP
            h, s = scene.front(HEAD, x, z), scene.front(shirt, x, z)
            if h is None or (s is not None and s.y > h.y):
                continue
            if last is not None and h.y-last > 2:
                found = True
                break
            last, n = h.y, n+1
        widths.append(n*STEP if found else 0)
    return sum(widths)/len(widths)


# ------------------------------------------------------------ contorno
def outline(verts, faces, view):
    """Pontos do contorno: extremos por linha e topo e base por coluna, a cada 0,2 mm."""
    a = {'front': 0, 'side': 1}[view]
    step, rows, cols = .2, {}, {}
    edges = {tuple(sorted(e)) for f in faces for e in zip(f, f[1:]+f[:1])}

    def sweep(table, i, j):
        for p, q in edges:
            u, v = verts[p], verts[q]
            if u[i] > v[i]:
                u, v = v, u
            for k in range(math.ceil(u[i]/step), math.floor(v[i]/step)+1):
                t = (k*step-u[i])/((v[i]-u[i]) or 1)
                w = u[j]+t*(v[j]-u[j])
                lo, hi = table.get(k, (w, w))
                table[k] = min(lo, w), max(hi, w)
    sweep(rows, 2, a)
    sweep(cols, a, 2)
    return ([(w, k*step, 'linha') for k, pair in rows.items() for w in pair] +
            [(k*step, w, 'coluna') for k, pair in cols.items() for w in pair])


def deviation(new, old, regions):
    """Maior distância do contorno novo ao antigo em cada região: {nome: (mm, ponto)}."""
    grid = {}
    for p in old:
        grid.setdefault((round(p[0]), round(p[1])), []).append(p)
    out = {}
    for x, z, _ in new:
        name = next((n for n, test in regions if test(x, z)), None)
        if name is None:
            continue
        d, r = 99.0, 1
        while d > r-.6 and r < 9:
            d = min((math.hypot(x-p[0], z-p[1]) for i in range(-r, r+1) for j in range(-r, r+1)
                     for p in grid.get((round(x)+i, round(z)+j), ())), default=99.0)
            r += 1
        if name not in out or d > out[name][0]:
            out[name] = d, (x, z)
    return out
