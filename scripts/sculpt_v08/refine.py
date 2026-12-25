"""Detalhe aplicado na malha: subdivisão local e relevo ao longo de curvas (roda dentro do Blender).

1. As curvas do catálogo são assentadas na superfície da peça (`strokes`).
2. As arestas perto delas são divididas ao meio até `limit` mm (`subdivide`, sem abrir a malha).
3. Cada vértice anda pela normal: sulcos pelo mais fundo, relevos pelo mais alto (`displace`).
"""
import math

from mathutils import Vector
from mathutils.bvhtree import BVHTree

import pieces
from v02_field import spline

LIMIT = .25                  # aresta máxima na zona do detalhe, mm
HALF = 1.665                 # largura a meia altura de um perfil gaussiano = 1,665 × sigma


def triangles(verts, faces):
    """Quadriláteros cortados pela diagonal menor."""
    out = []
    for f in faces:
        if len(f) == 3:
            out.append(tuple(f))
            continue
        a, b, c, d = f
        if math.dist(verts[a], verts[c]) <= math.dist(verts[b], verts[d]):
            out += [(a, b, c), (a, c, d)]
        else:
            out += [(a, b, d), (b, c, d)]
    return out


def subdivide(verts, tris, limit, near=None):
    """Divide ao meio as arestas maiores que `limit` (todas, ou só onde `near(ponto)`), até não sobrar."""
    verts = [list(v) for v in verts]
    for _ in range(8):
        mids = {}
        for a, b, c in tris:
            for i, j in ((a, b), (b, c), (c, a)):
                key = (i, j) if i < j else (j, i)
                if key not in mids:
                    p, q = verts[i], verts[j]
                    mids[key] = None
                    if math.dist(p, q) > limit and (near is None or near(((p[0]+q[0])/2, (p[1]+q[1])/2, (p[2]+q[2])/2))):
                        mids[key] = len(verts)
                        verts.append([(p[0]+q[0])/2, (p[1]+q[1])/2, (p[2]+q[2])/2])
        if not any(v is not None for v in mids.values()):
            break
        out = []
        for a, b, c in tris:
            ab, bc, ca = (mids[(i, j) if i < j else (j, i)] for i, j in ((a, b), (b, c), (c, a)))
            count = (ab is not None)+(bc is not None)+(ca is not None)
            if count == 0:
                out.append((a, b, c))
                continue
            if count == 3:
                out += [(a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)]
                continue
            if count == 1:                               # gira até a aresta dividida ser a-b
                if bc is not None:
                    a, b, c, ab = b, c, a, bc
                elif ca is not None:
                    a, b, c, ab = c, a, b, ca
                out += [(a, ab, c), (ab, b, c)]
                continue
            if ca is None:                               # gira até as divididas serem a-b e b-c
                pass
            elif ab is None:
                a, b, c, ab, bc = b, c, a, bc, ca
            else:
                a, b, c, ab, bc = c, a, b, ca, ab
            out.append((ab, b, bc))
            if math.dist(verts[a], verts[bc]) <= math.dist(verts[ab], verts[c]):
                out += [(a, ab, bc), (a, bc, c)]
            else:
                out += [(a, ab, c), (ab, bc, c)]
        tris = out
    return verts, tris


# ------------------------------------------------------------------ curvas sobre a superfície
class Surface:
    def __init__(self, verts, faces):
        self.tree = BVHTree.FromPolygons([Vector(v) for v in verts], [tuple(f) for f in faces])

    def ray(self, origin, direction):
        at, normal, _, _ = self.tree.ray_cast(Vector(origin), Vector(direction).normalized(), 200)
        return None if at is None else (at, normal)

    def nearest(self, p):
        at, normal, _, _ = self.tree.find_nearest(Vector(p))
        return at, normal


def locate(surface, frame, center, u, v):
    """Ponto e normal da superfície na coordenada (u, v) do referencial."""
    if frame == 'front':
        return surface.ray((u, 90, v), (0, -1, 0))
    if frame == 'back':
        return surface.ray((u, -90, v), (0, 1, 0))
    cx, cy = center(u)
    a = math.radians(v)
    return surface.ray((cx, cy, u), (math.cos(a), math.sin(a), 0))


def samples(path, frame):
    """Pontos densos da curva no próprio referencial."""
    pts = [list(p) for p in path]
    if frame in ('arm', 'leg'):                          # ângulos contínuos, sem salto em 360
        for i in range(1, len(pts)):
            while pts[i][1]-pts[i-1][1] > 180:
                pts[i][1] -= 360
            while pts[i][1]-pts[i-1][1] < -180:
                pts[i][1] += 360
    scale = (1.0, math.radians(1)*9.0) if frame in ('arm', 'leg') else (1.0, 1.0, 1.0)
    scaled = [tuple(c*s for c, s in zip(p, scale))+((0.0,) if len(p) == 2 else ()) for p in pts]
    dense = spline([(*q[:3], 0.0) for q in scaled], 10) if len(scaled) > 2 else [(*q[:3], 0.0) for q in scaled]
    out = []
    for a, b in zip(dense, dense[1:]):
        n = max(1, int(math.dist(a[:3], b[:3])/.3)+1)
        out += [tuple(a[i]+(b[i]-a[i])*k/n for i in range(3)) for k in range(n)]
    out.append(dense[-1][:3])
    return [tuple(c/s for c, s in zip(p, scale)) if len(scale) == 2 else p for p in out]


def stroke(surface, op, key, gain, center):
    """{key, points, normals, at (comprimento), depth (+ relevo, − sulco), sigma, fade, total}."""
    frame, points, normals = op['frame'], [], []
    for p in samples(op['path'], frame):
        hit = surface.nearest(p) if frame == 'xyz' else locate(surface, frame, center, p[0], p[1])
        if hit is None:
            raise SystemExit(f'{key}: curva fora da malha em {[round(c, 1) for c in p]} ({frame})')
        points.append(tuple(hit[0]))
        normals.append(tuple(hit[1]))
    at = [0.0]
    for a, b in zip(points, points[1:]):
        at.append(at[-1]+math.dist(a, b))
    sign = 1 if op['op'] == 'ridge' else -1
    return {'key': key, 'points': points, 'normals': normals, 'at': at, 'total': at[-1], 'depth': sign*op['depth']*gain,
            'sigma': op['width']/HALF, 'width': op['width'], 'fade': op['fade']}


class Field:
    """Consulta rápida de qual curva alcança um ponto (grade de 2 mm)."""

    def __init__(self, strokes, reach=lambda s: 2.2*s['sigma']+.2):
        self.strokes, self.cell, self.grid = strokes, 2.0, {}
        for n, s in enumerate(strokes):
            r = reach(s)
            for i, (a, b) in enumerate(zip(s['points'], s['points'][1:])):
                lo = [int((min(a[k], b[k])-r)//self.cell) for k in range(3)]
                hi = [int((max(a[k], b[k])+r)//self.cell) for k in range(3)]
                for x in range(lo[0], hi[0]+1):
                    for y in range(lo[1], hi[1]+1):
                        for z in range(lo[2], hi[2]+1):
                            self.grid.setdefault((x, y, z), []).append((n, i))

    def at(self, p):
        """{curva: (distância, trecho, t)} das curvas perto de p."""
        best = {}
        for n, i in self.grid.get((int(p[0]//self.cell), int(p[1]//self.cell), int(p[2]//self.cell)), ()):
            s = self.strokes[n]
            a, b = s['points'][i], s['points'][i+1]
            vx, vy, vz = b[0]-a[0], b[1]-a[1], b[2]-a[2]
            l2 = vx*vx+vy*vy+vz*vz
            t = ((p[0]-a[0])*vx+(p[1]-a[1])*vy+(p[2]-a[2])*vz)/l2 if l2 > 0 else 0
            t = 0 if t < 0 else 1 if t > 1 else t
            d = math.sqrt((p[0]-a[0]-t*vx)**2+(p[1]-a[1]-t*vy)**2+(p[2]-a[2]-t*vz)**2)
            if n not in best or d < best[n][0]:
                best[n] = d, i, t
        return best


def normals(verts, tris, passes=3):
    acc = [[0.0, 0.0, 0.0] for _ in verts]
    near = [set() for _ in verts]
    for a, b, c in tris:
        p, q, r = verts[a], verts[b], verts[c]
        u, v = [q[i]-p[i] for i in range(3)], [r[i]-p[i] for i in range(3)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        for i in (a, b, c):
            for k in range(3):
                acc[i][k] += n[k]
        near[a].update((b, c))
        near[b].update((a, c))
        near[c].update((a, b))
    unit = lambda n: [c/(math.sqrt(n[0]**2+n[1]**2+n[2]**2) or 1.0) for c in n]
    acc = [unit(n) for n in acc]
    for _ in range(passes):
        acc = [unit([acc[i][k]+sum(acc[j][k] for j in near[i])/max(1, len(near[i])) for k in range(3)]) for i in range(len(acc))]
    return acc


def displace(verts, tris, strokes, gain):
    """Move os vértices pela normal. `gain(p)` zera o detalhe junto das interfaces."""
    index, ns = Field(strokes), normals(verts, tris)
    moved = 0
    for v, n in zip(verts, ns):
        near = index.at(v)
        if not near:
            continue
        up, down, vein = 0.0, 0.0, 0.0
        for key, (d, i, t) in near.items():
            s = strokes[key]
            sn = s['normals'][i]
            if n[0]*sn[0]+n[1]*sn[1]+n[2]*sn[2] < .25:      # outra face da peça (dedo ou aba fina)
                continue
            along = s['at'][i]+t*(s['at'][i+1]-s['at'][i])
            e = min(1.0, min(along, s['total']-along)/s['fade']+.15) if s['fade'] > 0 else 1.0
            e = e*e*(3-2*e)
            h = s['depth']*e*math.exp(-(d/(s['sigma']*(.55+.45*e)))**2)    # afina nas pontas
            up, down = max(up, h), min(down, h)
            if s['key'] in ('B1', 'B29'):
                vein = max(vein, h)
        h = (up+down*max(0.0, 1.0-vein/.35))*gain(v)      # a veia passa por cima do sulco, sem se partir
        if h:
            for k in range(3):
                v[k] += n[k]*h
            moved += 1
    return moved


def interface_gain(names, band=3.0, ramp=1.0):
    """1 longe das interfaces dadas; 0 a até `band` mm do plano (ou da curva do pescoço)."""
    planes, curves = [], []
    for name in names:
        item = pieces.interface(name)
        sec = item['cross_section']
        if sec['kind'] == 'space_polygon':
            o, u, v, n = (item[k] for k in ('position_mm', 'tangent_reference', 'bitangent_vector', 'normal_vector'))
            pts = [[o[i]+a*u[i]+b*v[i]+(c-sec['section_offset_mm'])*n[i] for i in range(3)] for a, b, c in sec['points_uvw_mm']]
            curves.append(pts+pts[:1])
        else:
            reach = max(item['nominal_dimensions_mm'][k] for k in ('width_u', 'width_v'))/2+4
            planes.append((item['position_mm'], item['normal_vector'], reach))

    def segment(p, a, b):
        v = [b[i]-a[i] for i in range(3)]
        t = max(0.0, min(1.0, sum((p[i]-a[i])*v[i] for i in range(3))/(sum(c*c for c in v) or 1.0)))
        return math.dist(p, [a[i]+t*v[i] for i in range(3)])

    def gain(p):
        out = 1.0
        for o, n, reach in planes:
            q = (abs(p[0])*(1 if o[0] >= 0 else -1), p[1], p[2])
            d = abs(sum((q[i]-o[i])*n[i] for i in range(3)))
            if d < band+ramp and math.dist(q, o) < reach+band:
                out = min(out, pieces.smoothstep((d-band)/ramp))
        for pts in curves:
            d = min(segment(p, a, b) for a, b in zip(pts, pts[1:]))
            out = min(out, pieces.smoothstep((d-band)/ramp))
        return out
    return gain


def mirrored(s):
    flip = lambda pts: [(-p[0], p[1], p[2]) for p in pts]
    return {**s, 'points': flip(s['points']), 'normals': flip(s['normals'])}


def apply(verts, faces, ops, center, names, everywhere=None, both=False):
    """Malha (quads) da peça + operações de relevo → triângulos detalhados e as curvas assentadas."""
    surface = Surface(verts, faces)
    strokes = [stroke(surface, op, key, t, center) for key, t, op in ops]
    if both:                                             # peça única com os dois lados (camisa)
        strokes += [mirrored(s) for s in strokes]
    tris = triangles(verts, faces)
    if everywhere:
        verts, tris = subdivide(verts, tris, everywhere)
    if strokes:
        near = Field(strokes, lambda s: 1.3*s['width']+.3)
        verts, tris = subdivide(verts, tris, LIMIT, lambda p: any(d < 1.3*strokes[n]['width']+.3 for n, (d, _, _) in near.at(p).items()))
    verts = [list(v) for v in verts]
    displace(verts, tris, strokes, interface_gain(names))
    if everywhere:                                       # o relevo estica arestas: divide de novo
        verts, tris = subdivide(verts, tris, everywhere)
    return verts, tris, strokes
