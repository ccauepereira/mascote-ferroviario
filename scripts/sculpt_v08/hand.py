"""Campo da mão direita (punho fechado), a partir dos parâmetros de R-HAND.

Os dedos se juntam por união dura, para o vão entre eles não ser arredondado; cada nó é uma calota
somada ao seu dedo. O pulso repete o campo do braço e entra `stub_mm` no antebraço, um pouco
recuado, para a união dos dois na exportação ser uma malha fechada.
"""
import math

import sdf


def smoothstep(t):
    t = 0 if t < 0 else 1 if t > 1 else t
    return t*t*(3-2*t)


def triangle(a, b, c, radius):
    """Distância a um triângulo no espaço, menos `radius`: uma chapa de cantos redondos."""
    sub = lambda u, v: (u[0]-v[0], u[1]-v[1], u[2]-v[2])
    dot = lambda u, v: u[0]*v[0]+u[1]*v[1]+u[2]*v[2]
    cross = lambda u, v: (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    ab, bc, ca = sub(b, a), sub(c, b), sub(a, c)
    n = cross(ab, ca)
    nn = dot(n, n)
    sides = [(a, ab, cross(ab, n)), (b, bc, cross(bc, n)), (c, ca, cross(ca, n))]

    def f(x, y, z):
        p = (x, y, z)
        if all(dot(m, sub(p, o)) <= 0 for o, _, m in sides):      # sobre a face
            return abs(dot(n, sub(p, a)))/math.sqrt(nn)-radius
        best = 1e18
        for o, e, _ in sides:
            q = sub(p, o)
            t = max(0.0, min(1.0, dot(q, e)/dot(e, e)))
            d = (q[0]-e[0]*t)**2+(q[1]-e[1]*t)**2+(q[2]-e[2]*t)**2
            if d < best:
                best = d
        return math.sqrt(best)-radius
    return f


def joints(p, spec):
    x, rise, y, z = p['x'], p['rise'], spec['y'], spec['z']
    return [(x['knuckle'], y, z), (x['pip'], y, z+rise['pip']), (x['dip'], y, z+rise['dip']), (x['tip'], y, z+rise['tip'])]


def webs(p):
    """Chapas entre os eixos de dois dedos vizinhos: o fundo do vão fica a `groove` mm das cristas."""
    out = []
    for a, b in zip(p['fingers'], p['fingers'][1:]):
        ja, jb = joints(p, a), joints(p, b)
        half = (a['radius'][1]+b['radius'][1])/2-p['groove']
        for i in range(len(ja)-1):
            out += [triangle(ja[i], jb[i], jb[i+1], half), triangle(ja[i], jb[i+1], ja[i+1], half)]
    return out


def finger(p, spec):
    """Falanges de um dedo (união dura) e o nó dele."""
    x, y, z, r = p['x'], spec['y'], spec['z'], spec['radius']
    ends = [(*j, rr) for j, rr in zip(joints(p, spec), r)]
    bones = [sdf.tube([a, b], 1) for a, b in zip(ends, ends[1:])]
    # miolo da volta, só nos dedos com a lateral à mostra e deslocado para fora, para não fechar o vão vizinho
    shift = spec.get('pad_shift')
    core = None if shift is None else sdf.tube([(a, y+shift, z+h, rr) for a, h, rr in p['pad']], 1)
    bump = p['knuckle_bump']
    d = bump['direction']
    n = math.hypot(*d)
    away = r[0]-bump['radius']+spec['knuckle']              # a calota sai `knuckle` mm da superfície do dedo
    c = (x['knuckle']+d[0]/n*away, y+d[1]/n*away, z+d[2]/n*away)
    radius, k = bump['radius'], bump['blend']

    def f(px, py, pz):
        v = min(g(px, py, pz) for g in bones)
        if core:
            v = sdf.soft(v, core(px, py, pz), p['pad_blend'])
        return sdf.soft(v, math.dist((px, py, pz), c)-radius, k)
    return f


class Hand:
    """Mão inteira, com a mesma poda por bloco do motor: em cada bloco só entram as partes que o alcançam."""

    def __init__(self, p, arm, ell):
        """`arm` é o campo do braço, que dá a forma do pulso."""
        self.fingers = [finger(p, s) for s in p['fingers']]
        m = p['metacarpal']
        self.bones = [sdf.tube([(m['x'], s['y']*m['y_scale']+m['y_shift'], m['z'], m['radius']),
                                (p['x']['knuckle'], s['y'], s['z'], s['radius'][0])], 1) for s in p['fingers']]
        self.bone_k = m['blend']
        self.back = ell(p['dorsum']['center'], p['dorsum']['radii'])
        self.palm = ell(p['palm']['center'], p['palm']['radii'])
        self.thumb, self.thumb_k = sdf.tube(p['thumb'], 14), p['thumb_blend']
        self.arm = arm
        self.webs = webs(p)                                  # fundo dos vãos entre os dedos
        self.core = sdf.tube([tuple(q) for q in p['core']], 1)   # miolo do punho: não se vê através dele
        self.cut, self.stub, self.inset = (p['wrist'][k] for k in ('cut_z', 'stub_mm', 'inset_mm'))

    def __call__(self, x, y, z, ops=None):
        fingers, webs_, bones, thumb, arm_ops = ops or (self.fingers, self.webs, self.bones, self.thumb, None)
        d = min(g(x, y, z) for g in fingers)
        for g in webs_:
            d = min(d, g(x, y, z))
        b = self.back(x, y, z)
        for g in bones:
            b = sdf.soft(b, g(x, y, z), self.bone_k)
        d = sdf.soft(d, b, .5)                              # perto dos nós o vão continua aberto
        d = sdf.soft(d, self.palm(x, y, z), .6)
        d = min(d, self.core(x, y, z))
        d = sdf.soft(d, thumb(x, y, z), self.thumb_k)
        cut = self.cut
        d = sdf.cap(d, z-(cut-.8), 1.2)
        if z < cut-9 or z > cut+self.stub+2:
            return d
        # 0,05 mm para fora do braço até pouco acima do corte (tampa o chanfro da tampa dele); depois recua
        inset = -.05+(self.inset+.05)*smoothstep((z-cut-.3)/.6)
        wrist = self.arm(x, y, z, arm_ops)+inset
        wrist = sdf.cap(wrist, max(cut-6-z, z-(cut+self.stub)), .6)
        return sdf.soft(d, wrist, 1.6)

    def near(self, x, y, z, r):
        def keep(parts, k):
            values = [g(x, y, z) for g in parts]
            top = min(values)+3*r+k
            return [g for g, v in zip(parts, values) if v <= top]
        arm_ops = None
        if self.cut-9-r <= z <= self.cut+self.stub+2+r:
            _, arm_ops = self.arm.near(x, y, z, r)
        ops = (keep(self.fingers, .6), keep(self.webs, 0), keep(self.bones, self.bone_k), self.thumb.clip((x, y, z), r*1.5), arm_ops)
        return self(x, y, z, ops), ops
