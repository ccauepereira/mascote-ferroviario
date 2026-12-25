"""Campos das peças que mudam na V8: braço, perna e camisa.

A base são as seções e massas da V7 (sculpt_v07/body.py); na fase de cada peça entram as massas do
body_details.json. Junto dos planos das interfaces congeladas o campo volta a ser o da V7.
"""
import json
import math

from details import ROOT
import sdf

from mesh import Field
import body

CONTRACT = ROOT/'engineering/interfaces/body_interfaces_v1_0_0.json'
# Seções do braço: as da V7 acima do pulso e um pulso mais fino (a mão agora é peça própria).
ARM = [(92, 39.6, 50.6, -6.5, 7), (96, 38.4, 51.8, -8.6, 8.6), (99, 38.6, 51.8, -9.6, 8), (101, 38.6, 52.2, -11.4, 6.6)]+[r for r in body.ARM if r[0] >= 105]


def interface(name):
    for item in json.loads(CONTRACT.read_text(encoding='utf-8'))['interfaces']:
        if item['interface_id'] == name:
            return item
    raise SystemExit(f'Interface ausente no contrato: {name}')


def smoothstep(t):
    t = 0 if t < 0 else 1 if t > 1 else t
    return t*t*(3-2*t)


class Blend:
    """Passa do campo `old` (w = 0) para o campo `new` (w = 1) conforme o peso de cada ponto."""

    def __init__(self, old, new, weight):
        self.old, self.new, self.w = old, new, weight

    def __call__(self, x, y, z, ops=None):
        w = self.w(x, y, z)
        a, b = ops or (None, None)
        if w <= 0:
            return self.old(x, y, z, a)
        if w >= 1:
            return self.new(x, y, z, b)
        v = self.old(x, y, z, a)
        return v+w*(self.new(x, y, z, b)-v)

    def near(self, x, y, z, r):
        d, a = self.old.near(x, y, z, r)
        e, b = self.new.near(x, y, z, r)
        w = self.w(x, y, z)
        return d+w*(e-d), (a, b)


def shape(op):
    if op['shape'] == 'chain':
        return sdf.tube([tuple(p) for p in op['points']], 20)      # passo curto: quinas entre cones invisíveis
    f = body.ell(tuple(op['center']), tuple(op['radii']), tuple(op['rotation']))
    f.bound = (*op['center'], max(op['radii']))
    return f


def masses(s, cat, piece):
    for _, t, op in cat.operations(piece, False):
        (s.add if op['op'] == 'add' else s.cut)(shape(op), op['k'], t)


def plane_weight(*planes):
    """1 longe das interfaces; 0 a menos de `start` mm do plano, do lado de `sign` para o outro."""
    data = []
    for name, sign, start, ramp in planes:
        item = interface(name)
        data.append((item['position_mm'], item['normal_vector'], sign, start, ramp))

    def w(x, y, z):
        out = 1.0
        for p, n, sign, start, ramp in data:
            d = sign*((x-p[0])*n[0]+(y-p[1])*n[1]+(z-p[2])*n[2])
            out = min(out, smoothstep((d-start)/ramp))
        return out
    return w


# ------------------------------------------------------------------ braço
def v7_masses(s):
    """As massas do braço da V7, sem a mão: a base enquanto a fase B não chega."""
    s.add(body.ell((36, -4.4, 125.4), (7.8, 8.4, 8.6), (0, -6, 0)), .9)
    s.add(body.ell((41.6, -16, 122.4), (4.4, 6.2, 7.6), (8, 6, 0)), 1.2)
    s.add(body.ell((35.6, -14.4, 123.6), (6.2, 8.4, 7.8), (6, -4, 0)), 1.2)
    s.add(body.ell((46, -10, 124.4), (3.4, 5.6, 7.4), (0, -8, 0)), 1.2)
    s.add(body.ell((41, -16.6, 113.8), (3.2, 2.6, 4)), 3)
    s.add(sdf.tube([(46.6, -8, 121.4, 3.2), (47.6, -4.2, 116.6, 5.2), (47.4, -1.8, 111.4, 5), (46.8, .2, 106, 3.4), (46.6, .8, 101, 1.9)]), .9)
    s.add(sdf.tube([(37.4, -5.6, 116, 3.6), (36.8, -4.6, 110.6, 4.5), (38.8, -2.6, 105, 3.5), (41.6, -.4, 100.5, 1.9)]), 1.1)
    s.add(sdf.tube([(47, -13.4, 116, 3), (49, -12, 110, 4.3), (48.6, -8.8, 104, 3.8), (48, -5.6, 100, 2.2)]), 1.1)
    s.add(sdf.tube([(37.4, -13.4, 114.6, 3.4), (37.4, -12.4, 108.6, 4.4), (40.8, -8.8, 102.6, 3), (42.4, -6.4, 100, 1.9)]), 1.1)


def fin(p, center):
    """Nadadeira do antebraço: chapa triangular no plano do eixo do braço, mais fina na borda, ponta redonda."""
    a = math.radians(p['angle_deg'])
    ex, ey = math.cos(a), math.sin(a)
    z0, z1 = p['base_z']
    zt, out = p['tip']['z'], p['tip']['out']
    r, t0, t1, rnd = p['sink'], p['thickness']['base']/2, p['thickness']['edge']/2, p['round']

    def surface(z):
        cx, cy = center(z)
        return cx, cy

    # raio aproximado do braço na direção da aba, na base: a aba nasce `sink` mm para dentro
    def build(radius):
        tri = [(radius(z0)-r, z0-2.0), (radius(zt-3)+out, zt), (radius(z1)-r, z1+1.0)]

        def f(x, y, z):
            cx, cy = surface(min(max(z, z0), z1))
            s = (x-cx)*ex+(y-cy)*ey                       # distância radial
            q = -(x-cx)*ey+(y-cy)*ex                      # espessura
            half = t0+(t1-t0)*smoothstep((s-radius(min(max(z, z0), z1)))/out)
            rr = min(rnd, half-.05)                      # arredonda o contorno e a borda
            a_, b_ = polygon(tri, s, z)+rr, abs(q)-(half-rr)
            return math.hypot(max(a_, 0.0), max(b_, 0.0))+min(max(a_, b_), 0.0)-rr
        cx, cy = center((z0+zt)/2)
        rm = radius((z0+z1)/2)
        f.bound = (cx+ex*rm, cy+ey*rm, (z0+zt)/2, 12.0)
        return f
    return build


def polygon(pts, x, y):
    """Distância assinada a um polígono em 2D."""
    d, inside = 1e18, False
    for (ax, ay), (bx, by) in zip(pts, pts[1:]+pts[:1]):
        ex, ey, wx, wy = bx-ax, by-ay, x-ax, y-ay
        t = max(0.0, min(1.0, (wx*ex+wy*ey)/(ex*ex+ey*ey)))
        d = min(d, (wx-ex*t)**2+(wy-ey*t)**2)
        if (ay > y) != (by > y) and x < ax+(y-ay)/(by-ay)*ex:
            inside = not inside
    return -math.sqrt(d) if inside else math.sqrt(d)


def axis(rows):
    """Centro (x, y) do membro na altura z, pelas seções da tabela."""
    rows = sorted(rows)

    def center(z):
        z = min(max(z, rows[0][0]), rows[-1][0])
        for a, b in zip(rows, rows[1:]):
            if z <= b[0]:
                t = (z-a[0])/(b[0]-a[0])
                return tuple((a[i]+a[i+1]+t*(b[i]+b[i+1]-a[i]-a[i+1]))/2 for i in (1, 3))
    return center


def radius_at(f, center, angle, z):
    """Distância do eixo à superfície de um campo, na direção `angle`."""
    cx, cy = center(z)
    ex, ey = math.cos(angle), math.sin(angle)
    lo, hi = 0.0, 24.0
    for _ in range(24):
        m = (lo+hi)/2
        lo, hi = (m, hi) if f(cx+ex*m, cy+ey*m, z) < 0 else (lo, m)
    return lo


def arm(cat):
    new = Field()
    new.add(body.loft(ARM, 2.2, grow=-.8))
    old = Field()
    old.add(body.loft(ARM, 2.2, grow=-.8))
    v7_masses(old)
    if not cat.reached('B'):
        return old
    masses(new, cat, 'arm')
    if cat.t('B4'):
        p = cat.p('B4')
        center = axis(ARM)
        angle = math.radians(p['angle_deg'])
        table = {}

        def radius(z):
            key = round(z*4)/4
            if key not in table:
                table[key] = radius_at(new_base, center, angle, key)
            return table[key]
        new_base = Field()
        new_base.ops = list(new.ops)
        new.add(fin(p, center)(radius), p['blend'], cat.t('B4'))
    # acima de 1 mm abaixo do plano da interface do braço, a forma é a da V7
    return Blend(old, new, plane_weight(('right_arm', -1, 1.0, 2.5)))


# ------------------------------------------------------------------ perna
def leg(cat):
    old = body.leg()
    if not cat.reached('C'):
        return old
    new = Field()
    new.add(body.loft(body.LEG, 2.2, grow=-.6))
    masses(new, cat, 'leg')
    for z, side in ((52, -1), (52.8, 1)):               # cabeças da panturrilha sob o meião, como na V7
        new.add(body.ell((16.4 if side < 0 else 26, -8.8, z), (5.4, 8, 9.4) if side < 0 else (5.2, 7.8, 9)), 1.6)
    return Blend(old, new, plane_weight(('right_sock_top', 1, .6, 2.4), ('right_shorts_hem', 1, .6, 2.4)))


# ------------------------------------------------------------------ camisa
def shirt(cat):
    """A camisa da V7 com menos músculo nas costas (R-TORSO)."""
    if not cat.t('R-TORSO'):
        return body.shirt()
    p = cat.p('R-TORSO')
    s = Field()
    s.add(body.loft(body.TORSO, 2.4, cy=-6))
    s.add(body.ell((11.6, 8.8, 131.8), (13, 12, 11), (14, 0, -8)), 4)                        # peitoral
    a, b = p['scapula'], p['lat']
    s.add(body.ell(tuple(a['center']), tuple(a['radii']), (8, 0, 0)), a['blend'])
    s.add(body.ell(tuple(b['center']), tuple(b['radii']), (0, 14, 0)), b['blend'])
    s.add(sdf.tube([(12, -15.5, 158.4, 5), (20, -13.6, 155.6, 5), (27, -11.4, 151.8, 4.6), (33, -9.8, 147.8, 4.6)]), 4)
    s.add(body.both(body.loft(body.SLEEVE, 2.2, cy=-9.8), lambda x, y, z: (body.cuff(x, y)-z)/1.08, k=.8), 4.5)
    s.cut(sdf.tube([(0, 23.6, 143, 2.2), (0, 23.4, 132, 3.4), (0, 23.6, 120, 2)]), 4)
    r = p['spine']['radius']
    s.cut(sdf.tube([(0, -34.4, 154, r[0]), (0, -35, 140, r[1]), (0, -31.6, 126, r[2]), (0, -26.2, 112, r[3])]), p['spine']['blend'])
    s.keep(lambda x, y, z: (z-body.collar(x, y)-.4)/1.15, 3)
    s.keep(lambda x, y, z: (body.shirt_hem(x, y)-z)/1.05, .8)
    return s
