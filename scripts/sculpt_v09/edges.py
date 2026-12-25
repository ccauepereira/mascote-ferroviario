"""Bordas da roupa: gola, punhos, barra da camisa, dobras, cós e bainhas (roda dentro do Blender).

Tudo é um passo pela normal do vértice, lido de `garment_edges` em color_map.json. Fora do alcance de cada
borda o passo é zero e a superfície fica como na V8. As faces de borda que definem as interfaces não andam.
"""
import math

import pieces
import refine

FINE = .3


def smooth(t):
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return t*t*(3-2*t)


def table(rows):
    """Altura por ângulo (0 = frente, 180 = costas), simétrica e sem quina."""
    def at(x, y, cy=-2.8):
        g = abs(math.degrees(math.atan2(abs(x), y-cy)))
        for (a, u), (b, v) in zip(rows, rows[1:]):
            if g <= b:
                t = (g-a)/(b-a)
                return u+(v-u)*(1-math.cos(math.pi*t))/2
        return rows[-1][1]
    return at


def neck_curve():
    item = pieces.interface('neck')
    o, u, v, n = (item[k] for k in ('position_mm', 'tangent_reference', 'bitangent_vector', 'normal_vector'))
    return [[o[i]+a*u[i]+b*v[i]+c*n[i] for i in range(3)] for a, b, c in item['cross_section']['points_uvw_mm']]


def collar_line(reach=5.0):
    """A curva do pescoço sem as ondas das pregas da pele: a gola da referência é um cordão liso."""
    raw = neck_curve()
    pts = [[a[i]+(b[i]-a[i])*k/4 for i in range(3)] for a, b in zip(raw, raw[1:]+raw[:1]) for k in range(4)]
    out = []
    for p in pts:
        near = [(max(0.0, 1-math.dist(p, q)/reach), q) for q in pts]
        total = sum(w for w, _ in near)
        out.append([sum(w*q[i] for w, q in near)/total for i in range(3)])
    return out


def plane(name):
    item = pieces.interface(name)
    o, n = item['position_mm'], item['normal_vector']
    return lambda p: sum((p[i]-o[i])*n[i] for i in range(3))


class Shirt:
    """Passo de cada ponto da camisa."""

    def __init__(self, spec, sleeve):
        self.s, self.sleeve = spec, sleeve
        pts = collar_line()
        steps = [(a, b) for a, b in zip(pts, pts[1:]+pts[:1])]
        self.neck = {}
        for a, b in steps:
            for k in range(4):
                q = [a[i]+(b[i]-a[i])*k/4 for i in range(3)]
                for x in (-1, 0, 1):
                    for y in (-1, 0, 1):
                        for z in (-1, 0, 1):
                            self.neck.setdefault((int(q[0]//3)+x, int(q[1]//3)+y, int(q[2]//3)+z), []).append(q)
        self.arm = {1: plane('right_arm'), -1: plane('left_arm')}
        self.crest = table(spec['barra_da_camisa']['crest_deg_z'])

    def zone(self, p):
        """Recorte folgado de tudo o que esta classe e as dobras alcançam."""
        if p[2] > 143:
            return (int(p[0]//3), int(p[1]//3), int(p[2]//3)) in self.neck
        return p[2] < 116 or abs(p[0]) > 28 and p[2] < 137

    def fine(self, p):
        """Só a gola e os degraus do punho pedem malha mais fina; o rolinho da barra é suave."""
        if p[2] > 143:
            return self(p) != 0
        side = 1 if p[0] > 0 else -1
        if abs(p[0]) < 28 or p[2] > 137:
            return False
        (lo, hi), w = self.s['punhos']['from_interface_mm'], self.arm[side](p)
        return self.sleeve[side](p) > 0 and (hi-.5 < w < hi+.5)

    def collar(self, p):
        """Distância ao pescoço, ou None longe dele."""
        near = self.neck.get((int(p[0]//3), int(p[1]//3), int(p[2]//3)))
        return min(math.dist(p, q) for q in near) if near else None

    def __call__(self, p):
        h = 0.0
        if p[2] > 143:
            d = self.collar(p)
            c = self.s['gola']
            if d is not None and abs(d-c['center_mm']) < c['width_mm']*.6:
                t = (d-c['center_mm'])/(c['width_mm']*.6)      # do lado de dentro o cordão fica escondido no pescoço
                h = c['height_mm']*math.sqrt(max(0.0, 1-t*t))*smooth((1-abs(t))/.45)
            return h
        side = 1 if p[0] > 0 else -1
        if self.sleeve[side](p) > 0 and p[2] < 140:
            c = self.s['punhos']
            w, (lo, hi), (up, down) = self.arm[side](p), c['from_interface_mm'], c['ramp_mm']
            return c['height_mm']*smooth((w-lo+.3)/up)*smooth((hi+down/2-w)/down)*smooth(self.sleeve[side](p)/.8)
        if self.s['barra_da_camisa']['height_mm'] and p[2] < 110 and abs(p[0]) < 28:
            c = self.s['barra_da_camisa']
            return c['height_mm']*math.exp(-((p[2]-self.crest(p[0], p[1]))/(c['width_mm']/1.665))**2)*smooth((p[2]-self.crest(p[0], p[1])+3.2)/1.2)*smooth((self.crest(p[0], p[1])+3.4-p[2])/1.2)
        return 0.0


class Shorts:
    def __init__(self, spec, keep_out):
        self.s, self.keep_out = spec, keep_out
        self.low = table(spec['cos']['lower_deg_z'])
        self.hem = {1: plane('right_shorts_hem'), -1: plane('left_shorts_hem')}

    def zone(self, p):
        return p[2] > 96 or p[2] < 74

    def fine(self, p):
        if p[2] > 95:
            w = p[2]-self.low(p[0], p[1])
            return -.4 < w < .8 or 0 < self.s['cos']['top_z']-p[2] < 1
        return self(p) != 0

    def __call__(self, p):
        if p[2] > 95:
            c = self.s['cos']
            return c['height_mm']*smooth((p[2]-self.low(p[0], p[1])-.05)/c['ramp_mm'][0])*smooth((c['top_z']-p[2])/c['ramp_mm'][1])
        if p[2] < 76:
            c = self.s['bainhas']
            w = -self.hem[1 if p[0] > 0 else -1](p)-c['from_interface_mm']
            if abs(w) < c['width_mm']:
                return -c['depth_mm']*math.exp(-(w/(c['width_mm']/1.665))**2)*smooth((c['width_mm']-abs(w))/.25)*self.keep_out(p)
        return 0.0


def local(verts, tris, zone):
    """Recorte dos triângulos com algum vértice na zona: (vértices, triângulos, índices de origem, resto)."""
    inside = [zone(v) for v in verts]
    mine = [t for t in tris if inside[t[0]] or inside[t[1]] or inside[t[2]]]
    rest = [t for t in tris if not (inside[t[0]] or inside[t[1]] or inside[t[2]])]
    index = {}
    mine = [tuple(index.setdefault(i, len(index)) for i in t) for t in mine]
    return [list(verts[i]) for i in index], mine, list(index), rest


def merge(verts, rest, part, tris, origin):
    """Devolve o recorte à malha. Os primeiros vértices do recorte são os de `origin`; os demais são novos."""
    verts = [tuple(v) for v in verts]
    where = list(origin)+list(range(len(verts), len(verts)+len(part)-len(origin)))
    for i, v in zip(origin, part):
        verts[i] = tuple(v)
    verts += [tuple(v) for v in part[len(origin):]]
    return verts, rest+[tuple(where[i] for i in t) for t in tris]


def apply(verts, faces, step, strokes=()):
    """Refina só onde o passo existe e move os vértices. Devolve malha triangulada e o maior passo."""
    whole = refine.triangles(verts, faces)
    field = refine.Field(strokes, lambda s: 1.3*s['width']+.3) if strokes else None
    part, tris, origin, rest = local(verts, whole, step.zone)

    def near(p):
        if step.fine(p):
            return True
        return bool(field) and any(d < 1.3*strokes[n]['width']+.3 for n, (d, _, _) in field.at(p).items())
    part, tris = refine.subdivide(part, tris, FINE, near)
    ns = refine.normals(part, tris)
    steps = [step(v) for v in part]
    if strokes:                                            # sulcos que descem até zero no alcance da curva
        refine.displace(part, tris, strokes, refine.interface_gain(['shirt_hem'], band=1.2, ramp=1.2))
    for v, n, h in zip(part, ns, steps):
        if h:
            for k in range(3):
                v[k] += h*n[k]
    return *merge(verts, rest, part, tris, origin), max(map(abs, steps))
