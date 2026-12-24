"""G2-03: gengivas, língua e dentes da V4, como objetos próprios.

As gengivas seguem o teto e o assoalho da boca medidos na própria malha da cabeça.
Cada dente nasce no eixo da gengiva, atravessa o cordão e sai como cone achatado
de ponta redonda. Unidade: mm, eixos da V2.
"""
import math

import v02_anatomy as A
from mathutils import Vector
from v02_field import Sculpt, chain, ell, polygonize, spline

# ------------------------------------------------------------ arcadas
# Metade direita de cada arco em (x, y), do meio para a comissura.
ARCH = {'superior': [(0, 26.2), (3, 25.6), (6, 24), (8.5, 21.2), (10.3, 17.4), (11.6, 13.2), (12.4, 8.8)],
        'inferior': [(0, 19.5), (3, 19), (5.7, 17.5), (7.8, 14.9), (9.2, 11.8), (10.1, 8.6), (10.7, 5.8)]}
GUM_R, GUM_RZ = 1.45, 1.3           # meia seção do cordão: radial e vertical
SINK = {'superior': .2, 'inferior': -.05}      # eixo da gengiva em relação à parede da boca
CLIMB = .25          # atrás de |x| 7 o assoalho sobe de lado: a gengiva inferior sobe junto
OUTWARD = 10                        # inclinação dos dentes para fora, em graus
# Meia base (A ao longo do arco, B radial), altura fora da gengiva e raio da ponta,
# do meio para a comissura. 16 superiores e 14 inferiores.
TEETH = {
    'superior': [(1.45, .90, 2.5, .45), (1.45, .90, 2.6, .45), (1.55, .95, 3.2, .45), (1.35, .85, 2.5, .45),
                 (1.25, .80, 2.2, .45), (1.15, .78, 1.95, .45), (1.05, .72, 1.7, .45), (.90, .68, 1.45, .45)],
    'inferior': [(1.45, .90, 2.2, .65), (1.45, .90, 2.3, .65), (1.45, .90, 2.4, .65), (1.35, .85, 2.1, .60),
                 (1.20, .80, 1.85, .55), (1.05, .72, 1.6, .50), (.95, .68, 1.4, .50)],
}
RING = 16                           # lados de cada seção


def dense(points, step=.25):
    """Polilinha por spline reamostrada a passo constante."""
    raw = spline(points, 20)
    out, rest = [Vector(raw[0])], step
    for a, b in zip(raw, raw[1:]):
        a, b = Vector(a), Vector(b)
        length = (b-a).length
        while length >= rest:
            a = a.lerp(b, rest/length)
            out.append(a.copy())
            length = (b-a).length
            rest = step
        rest -= length
    return out


def wall(tree, x, y, up):
    """Z do teto (up) ou do assoalho da boca na vertical de (x, y)."""
    lo, hi = A.LIP_LOWER(abs(x))[0], A.LIP_UPPER(abs(x))[0]
    mid = (lo+hi)/2
    hit = tree.ray_cast(Vector((x+.011, y, mid)), Vector((0, 0, 1 if up else -1)), 12)[0]
    if hit is None:
        raise SystemExit(f'Sem parede da boca em x={x:.1f} y={y:.1f}')
    return hit.z


def arch(tree, which):
    """Eixo do cordão gengival, meia arcada: lista de pontos 3D do meio à comissura."""
    plan = dense(ARCH[which])
    z = [wall(tree, p.x, p.y, which == 'superior') for p in plan]
    for _ in range(3):              # média móvel: a gengiva não copia cada faceta
        z = [sum(z[abs(i+k) if i+k < len(z) else len(z)-1] for k in range(-5, 6))/11 for i in range(len(z))]
    climb = CLIMB if which == 'inferior' else 0
    return [Vector((p.x, p.y, h+SINK[which]+climb*max(0, p.x-7))) for p, h in zip(plan, z)]


# ------------------------------------------------------------ primitivas fechadas
def sweep(centres, frames, radii):
    """Tubo fechado: um anel por centro, fechado nas duas pontas por um vértice."""
    verts, faces = [], []
    for c, (u, v), (a, b) in zip(centres, frames, radii):
        for k in range(RING):
            t = 2*math.pi*k/RING
            verts.append(c+u*(a*math.cos(t))+v*(b*math.sin(t)))
    n = len(centres)
    for i in range(n-1):
        for k in range(RING):
            p, q = i*RING+k, i*RING+(k+1) % RING
            faces.append((p, q, q+RING, p+RING))
    first, last = len(verts), len(verts)+1
    verts += [centres[0].copy(), centres[-1].copy()]
    for k in range(RING):
        faces.append((first, (k+1) % RING, k))
        faces.append((last, (n-1)*RING+k, (n-1)*RING+(k+1) % RING))
    # orientação para fora: volume assinado positivo
    vol = sum(verts[f[0]].dot(verts[f[i]].cross(verts[f[i+1]])) for f in faces for i in range(1, len(f)-1))
    if vol < 0:
        faces = [f[::-1] for f in faces]
    return verts, faces


def gum(half):
    """Cordão em U, com as pontas arredondadas, a partir da meia arcada."""
    path = [Vector((-p.x, p.y, p.z)) for p in half[:0:-1]]+half
    path = path[::2]+([path[-1]] if (len(path)-1) % 2 else [])
    z = Vector((0, 0, 1))
    frames, radii = [], []
    for i, p in enumerate(path):
        t = (path[min(i+1, len(path)-1)]-path[max(i-1, 0)]).normalized()
        u = z.cross(t).normalized()
        frames.append((u, t.cross(u).normalized()))
        radii.append((GUM_R, GUM_RZ))
    for end, i, sign in ((0, 0, -1), (-1, len(path)-1, 1)):      # calotas
        t = (path[min(i+1, len(path)-1)]-path[max(i-1, 0)]).normalized()*sign
        caps = [(path[i]+t*(GUM_R*math.sin(a)), frames[i], (GUM_R*math.cos(a), GUM_RZ*math.cos(a)))
                for a in (math.radians(d) for d in (30, 55, 75))]
        for c, f, r in (caps if sign > 0 else caps[::-1]):
            at = len(frames) if sign > 0 else 0
            path.insert(at, c)
            frames.insert(at, f)
            radii.insert(at, r)
    return sweep(path, frames, radii)


def section(d, a, height, tip):
    """Meia largura a d mm da ponta: calota de raio `tip` e depois cone até a base."""
    if d < tip:
        return math.sqrt(max(0, tip*tip-(tip-d)**2))
    return tip+(a-tip)*min(1, (d-tip)/(height-tip))


def tooth(root, axis, along, a, b, height, tip_r):
    """Um dente: eixo de `root` (no eixo da gengiva) até a ponta."""
    u = (along-axis*along.dot(axis)).normalized()
    v = axis.cross(u).normalized()
    length = GUM_RZ+height
    tip = root+axis*length
    ds = [tip_r*(1-math.cos(math.radians(t))) for t in (22, 45, 68, 90)]
    ds += [tip_r+(height-tip_r)*i/4 for i in range(1, 5)]+[length]
    centres = [tip-axis*d for d in ds]
    radii = [(section(d, a, height, tip_r), section(d, b, height, tip_r)) for d in ds]
    verts, faces = sweep(centres, [(u, v)]*len(ds), radii)
    verts[-2] = tip.copy()                      # o vértice da ponta fica no ápice
    return verts, faces, tip


def teeth(half, which):
    """Todos os dentes de uma arcada numa malha, um sólido fechado por dente."""
    steps = [0.0]
    for p, q in zip(half, half[1:]):
        steps.append(steps[-1]+(q-p).length)

    def at(s):
        i = next((i for i in range(1, len(steps)) if steps[i] >= s), len(steps)-1)
        t = (s-steps[i-1])/(steps[i]-steps[i-1])
        return half[i-1].lerp(half[i], t), (half[i]-half[i-1]).normalized()

    sizes = TEETH[which]
    widths = 2*sum(s[0] for s in sizes)
    gap = (steps[-1]-.6-widths)/(len(sizes)-.5)          # folga igual entre vizinhos
    down = Vector((0, 0, -1 if which == 'superior' else 1))
    verts, faces, info, s = [], [], [], gap/2
    for n, (a, b, height, tip_r) in enumerate(sizes, 1):
        p, t = at(s+a)
        s += 2*a+gap
        for side, name in ((1, 'D'), (-1, 'E')):
            root = Vector((side*p.x, p.y, p.z))
            along = Vector((side*t.x, t.y, t.z))
            out = Vector((along.y, -along.x, 0)).normalized()*side
            if out.dot(Vector((root.x, root.y-6, 0))) < 0:
                out = -out
            angle = math.radians(OUTWARD)
            up = (down-along*down.dot(along)).normalized()      # perpendicular ao cordão, que sobe atrás
            axis = (up*math.cos(angle)+out*math.sin(angle)).normalized()
            vs, fs, tip = tooth(root, axis, along, a, b, height, tip_r)
            base = len(verts)
            info.append({'dente': f'{which[0].upper()}{name}{n}', 'primeiro': base, 'vertices': len(vs),
                         'ponta': list(tip), 'raiz': list(root), 'altura': height})
            verts += vs
            faces += [tuple(i+base for i in f) for f in fs]
    return verts, faces, info, gap


# ------------------------------------------------------------ língua
def tongue():
    s = Sculpt(mirror=True)
    s.add(ell((0, 8, 155.1), (6.2, 8.4, 2.6)))
    s.add(ell((0, 12.6, 155.2), (4.6, 4.2, 2.1)), 2)
    s.cut(chain([(0, 2, 158.6, .7), (0, 8, 158.3, .7), (0, 14.5, 157.8, .5)]), 1)
    verts, faces = polygonize(s, (-8, -2, 151), (8, 19, 160), .45, 4)
    return [Vector(v) for v in verts], faces
