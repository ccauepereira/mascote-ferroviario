"""Cortes planos e planos de borda medidos na malha (Python puro). Vetores são tuplas em mm."""
import math

dot = lambda a, b: a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
sub = lambda a, b: (a[0]-b[0], a[1]-b[1], a[2]-b[2])
cross = lambda a, b: (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
along = lambda p, *terms: tuple(p[i]+sum(k*v[i] for k, v in terms) for i in range(3))


def unit(v):
    n = math.sqrt(dot(v, v))
    return v[0]/n, v[1]/n, v[2]/n


def frame(normal, hint=(1, 0, 0)):
    """(u, v, n) à direita: u é a projeção de `hint` no plano e v = n × u."""
    n = unit(normal)
    u = unit(along(hint, (-dot(hint, n), n)))
    return u, cross(n, u), n


def section(verts, faces, origin, normal, seed=None):
    """Contorno fechado do corte. Havendo vários, o mais próximo de `seed` (padrão: `origin`)."""
    loops = level(verts, faces, [dot(sub(v, origin), normal) or 1e-12 for v in verts])
    seed = origin if seed is None else seed

    def far(loop):
        return math.dist(tuple(sum(p[i] for p in loop)/len(loop) for i in range(3)), seed)
    return min(loops, key=far)


def level(verts, faces, h):
    """Contornos fechados onde o valor `h` dos vértices troca de sinal sobre a malha."""
    links, at = {}, {}
    for f in faces:
        if not (min(h[i] for i in f) < 0 < max(h[i] for i in f)):
            continue
        ends = []
        for a, b in zip(f, f[1:]+f[:1]):
            if (h[a] < 0) != (h[b] < 0):
                key = (min(a, b), max(a, b))
                t = h[key[0]]/(h[key[0]]-h[key[1]])
                at[key] = along(verts[key[0]], (t, sub(verts[key[1]], verts[key[0]])))
                ends.append(key)
        for a, b in zip(ends[::2], ends[1::2]):
            links.setdefault(a, []).append(b)
            links.setdefault(b, []).append(a)
    loops, left = [], set(links)
    while left:
        start = min(left)
        loop, last, here = [start], None, start
        left.discard(start)
        while True:
            step = [k for k in links[here] if k != last and k in left]
            if not step:
                break
            last, here = here, step[0]
            left.discard(here)
            loop.append(here)
        if len(loop) > 3 and start in links[here]:
            loops.append([at[k] for k in loop])
    if not loops:
        raise ValueError('nenhum contorno fechado neste corte')
    return loops


def flat(loop, origin, u, v):
    pts = [(dot(sub(p, origin), u), dot(sub(p, origin), v)) for p in loop]
    turn = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(pts, pts[1:]+pts[:1]))
    return pts if turn > 0 else pts[::-1]


def area_center(pts):
    a = sx = sy = 0.0
    for p, q in zip(pts, pts[1:]+pts[:1]):
        k = p[0]*q[1]-q[0]*p[1]
        a, sx, sy = a+k, sx+(p[0]+q[0])*k, sy+(p[1]+q[1])*k
    return a/2, (sx/(3*a), sy/(3*a))


def resample(pts, count=48):
    """Pontos igualmente espaçados no contorno, no sentido anti-horário, a partir do eixo +u."""
    k = min(range(len(pts)), key=lambda i: (abs(math.atan2(pts[i][1], pts[i][0])), -pts[i][0]))
    ring = pts[k:]+pts[:k+1]
    steps = [math.dist(a, b) for a, b in zip(ring, ring[1:])]
    total, out, i, done = sum(steps), [], 0, 0.0
    for n in range(count):
        want = total*n/count
        while done+steps[i] < want:
            done += steps[i]
            i += 1
        t = (want-done)/(steps[i] or 1)
        out.append((ring[i][0]+t*(ring[i+1][0]-ring[i][0]), ring[i][1]+t*(ring[i+1][1]-ring[i][1])))
    return out, total


def chord_error(pts, few):
    """Maior distância do contorno medido ao polígono reamostrado."""
    def d(p, a, b):
        vx, vy = b[0]-a[0], b[1]-a[1]
        t = max(0, min(1, ((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy or 1e-12)))
        return math.hypot(p[0]-a[0]-t*vx, p[1]-a[1]-t*vy)
    return max(min(d(p, a, b) for a, b in zip(few, few[1:]+few[:1])) for p in pts)


def fit_plane(points, normal):
    """Plano de mínimos quadrados: (centro, normal no sentido de `normal`, maior resíduo)."""
    c = tuple(sum(p[i] for p in points)/len(points) for i in range(3))
    u, v, n = frame(normal, (1, 0, 0) if abs(unit(normal)[0]) < .9 else (0, 1, 0))
    q = [(dot(sub(p, c), u), dot(sub(p, c), v), dot(sub(p, c), n)) for p in points]
    uu, uv, vv = sum(a*a for a, _, _ in q), sum(a*b for a, b, _ in q), sum(b*b for _, b, _ in q)
    uw, vw = sum(a*w for a, _, w in q), sum(b*w for _, b, w in q)
    det = uu*vv-uv*uv
    a, b = (uw*vv-vw*uv)/det, (vw*uu-uw*uv)/det
    n = unit(along(n, (-a, u), (-b, v)))
    return c, n, max(abs(dot(sub(p, c), n)) for p in points)


def rim(verts, faces, direction, where, lean=.75):
    """Vértices da face de borda de uma peça: faces voltadas para `direction` na zona `where`."""
    keep = set()
    for f in faces:
        n = cross(sub(verts[f[2]], verts[f[0]]), sub(verts[f[-1]], verts[f[1]]))
        if dot(n, n) and dot(unit(n), direction) > lean and all(where(*verts[i]) for i in f):
            keep.update(f)
    return [verts[i] for i in sorted(keep)]
