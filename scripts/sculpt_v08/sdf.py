"""Tubos de raio variável com distância exata (cones arredondados), para os músculos da V8.

`mesh.chain` aproxima cada trecho por "distância ao eixo menos raio interpolado". Isso não é a
distância a um cone, e a superfície ondula no passo dos trechos (cerca de 1 mm): era a causa das
listras horizontais no braço. Aqui cada trecho é o envelope exato das duas esferas das pontas.
"""
import math

from v02_field import spline

INF = 1e9


def _segment(a, b):
    ax, ay, az, r1 = a
    bx, by, bz, r2 = b
    vx, vy, vz = bx-ax, by-ay, bz-az
    l2 = vx*vx+vy*vy+vz*vz
    rr = r1-r2
    a2 = l2-rr*rr
    sqrt = math.sqrt
    if a2 <= 1e-9:                                   # uma esfera contém a outra
        cx, cy, cz, r = a if r1 >= r2 else b
        return lambda x, y, z: sqrt((x-cx)**2+(y-cy)**2+(z-cz)**2)-r
    il2 = 1.0/l2
    srr = (rr > 0)-(rr < 0)

    def f(x, y, z):
        px, py, pz = x-ax, y-ay, z-az
        yy = px*vx+py*vy+pz*vz
        zz = yy-l2
        qx, qy, qz = px*l2-vx*yy, py*l2-vy*yy, pz*l2-vz*yy
        x2 = qx*qx+qy*qy+qz*qz
        y2 = yy*yy*l2
        z2 = zz*zz*l2
        k = srr*rr*rr*x2
        if ((zz > 0)-(zz < 0))*a2*z2 > k:
            return sqrt(x2+z2)*il2-r2
        if ((yy > 0)-(yy < 0))*a2*y2 < k:
            return sqrt(x2+y2)*il2-r1
        return (sqrt(x2*a2*il2)+yy*rr)*il2-r1
    return f


def tube(points, steps=8):
    """Tubo por pontos (x, y, z, raio). Com `steps` > 1 os pontos viram uma spline."""
    pts = spline([tuple(p) for p in points], steps) if steps > 1 and len(points) > 2 else [tuple(p) for p in points]
    parts = []
    for a, b in zip(pts, pts[1:]):
        mid = tuple((a[i]+b[i])/2 for i in range(3))
        parts.append((mid, math.dist(a[:3], b[:3])/2+max(a[3], b[3]), _segment(a, b)))
    c = tuple(sum(p[i] for p in pts)/len(pts) for i in range(3))
    return _join(parts, (*c, max(math.dist(c, p[:3])+p[3] for p in pts)))


def _join(parts, bound):
    fs = [p[2] for p in parts]

    def f(x, y, z):
        best = INF
        for g in fs:
            d = g(x, y, z)
            if d < best:
                best = d
        return best

    def clip(p, r):
        """Só os trechos que podem ser o mais próximo a até r de p."""
        ds = [g(*p) for _, _, g in parts]
        top = min(ds)+3*r
        return _join([s for s, d in zip(parts, ds) if d <= top], bound)
    f.bound, f.clip = bound, clip
    return f


def union(*fs):
    """União dura (mínimo): os sulcos entre as partes ficam inteiros."""
    def f(x, y, z):
        return min(g(x, y, z) for g in fs)
    b = [g.bound for g in fs]
    c = tuple(sum(v[i] for v in b)/len(b) for i in range(3))
    f.bound = (*c, max(math.dist(c, v[:3])+v[3] for v in b))
    return f


def soft(d, v, k):
    """União suave de dois valores, a mesma fórmula do motor."""
    h = k-abs(d-v)
    return min(d, v)-(h*h/(4*k) if h > 0 else 0)


def cap(d, v, k):
    """Interseção suave (corta `d` onde `v` é positivo)."""
    h = k-abs(d-v)
    return max(d, v)+(h*h/(4*k) if h > 0 else 0)
