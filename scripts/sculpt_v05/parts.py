"""Olhos, gengivas, língua e dentes da V5, como objetos próprios fechados.

Reaproveita as primitivas da V4 (cordão, dente cônico) com arcadas e tamanhos
novos: dentes maiores, de base larga, quase encostando. Unidade: mm.
"""
import importlib.util
import math
from pathlib import Path

from mathutils import Vector

import shape as S
from v02_field import Sculpt, chain, ell, polygonize


def _v4():
    spec = importlib.util.spec_from_file_location('sculpt_v04_mouth', Path(__file__).resolve().parents[1]/'sculpt_v04/mouth.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


M4 = _v4()
GUM_RZ = M4.GUM_RZ


def section(d, a, height, tip):
    """Meia largura a d mm da ponta: flanco convexo, ponta redonda, mais cheio que o cone da V4."""
    return a*min(1, max(0, d)/height)**.6


M4.section = section

# Metade direita de cada arco em (x, y), do meio para a comissura.
ARCH = {'superior': [(0, 30.7), (3.5, 30), (7, 27.4), (9.8, 23), (11.6, 18.4), (12.7, 14.2), (13.1, 11.8)],
        'inferior': [(0, 21.3), (3.4, 20.8), (6.6, 19), (9.1, 16.2), (11, 12.9), (12.4, 9.6)]}
SINK = {'superior': .25, 'inferior': -.1}
OUTWARD = 9
# Meia base (A ao longo do arco, B radial), altura fora da gengiva e raio da ponta.
TEETH = {
    'superior': [(2.07, 1.12, 3.22, .60), (1.81, 1.07, 2.9, .56), (1.77, 1.04, 2.85, .56), (1.66, 1.00, 2.6, .54),
                 (1.55, .96, 2.35, .52), (1.42, .90, 2.1, .50), (1.27, .84, 1.8, .48), (1.10, .78, 1.5, .45)],
    'inferior': [(1.54, 1.05, 2.9, .66), (1.49, 1.05, 2.9, .66), (1.45, 1.02, 2.75, .64), (1.39, .98, 2.5, .62),
                 (1.27, .92, 2.2, .58), (1.14, .84, 1.9, .55), (1.01, .76, 1.6, .50)],
}


def wall(tree, x, y, up):
    """Z do teto (up) ou do assoalho da boca na vertical de (x, y)."""
    mid = (S.LIP_LOWER(min(abs(x), 15.8))[0]+S.LIP_UPPER(min(abs(x), 15.8))[0])/2
    hit = tree.ray_cast(Vector((x+.011, y, mid)), Vector((0, 0, 1 if up else -1)), 12)[0]
    if hit is None:
        raise SystemExit(f'Sem parede da boca em x={x:.1f} y={y:.1f}')
    return hit.z


def arch(tree, which):
    """Eixo do cordão gengival, meia arcada: do meio à comissura."""
    plan = M4.dense(ARCH[which])
    z = [wall(tree, p.x, p.y, which == 'superior') for p in plan]
    for _ in range(4):
        z = [sum(z[abs(i+k) if i+k < len(z) else len(z)-1] for k in range(-6, 7))/13 for i in range(len(z))]
    return [Vector((p.x, p.y, h+SINK[which])) for p, h in zip(plan, z)]


gum = M4.gum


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
    gap = (steps[-1]-.4-2*sum(s[0] for s in sizes))/(len(sizes)-.5)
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
            up = (down-along*down.dot(along)).normalized()
            axis = (up*math.cos(angle)+out*math.sin(angle)).normalized()
            vs, fs, tip = M4.tooth(root, axis, along, a, b, height, tip_r)
            base = len(verts)
            info.append({'dente': f'{which[0].upper()}{name}{n}', 'primeiro': base, 'vertices': len(vs),
                         'ponta': list(tip), 'raiz': list(root), 'altura': height})
            verts += vs
            faces += [tuple(i+base for i in f) for f in fs]
    return verts, faces, info, gap


def tongue():
    s = Sculpt(mirror=True)
    s.add(ell((0, 9, 155), (7.2, 9, 2.7)))
    s.add(ell((0, 14, 155.1), (5.4, 4.6, 2.2)), 2)
    s.cut(chain([(0, 2, 158.7, .7), (0, 9, 158.4, .75), (0, 16, 157.8, .5)]), 1)
    verts, faces = polygonize(s, (-9, -2, 151), (9, 21, 160), .45, 4)
    return [Vector(v) for v in verts], faces


def eye():
    """Globo direito: íris rebaixada e pupila funda, para o olhar ler sem cor."""
    c = Vector(S.EYE)
    gaze = Vector((-.14, 1, -.06)).normalized()
    s = Sculpt()
    s.add(ell(S.EYE, (S.EYE_R,)*3))
    s.cut(ell(tuple(c+gaze*(S.EYE_R+2.1-1.0)), (2.1, 2.1, 2.1)), .15)
    lo = [v-S.EYE_R-1 for v in S.EYE]
    hi = [v+S.EYE_R+1 for v in S.EYE]
    return polygonize(s, lo, hi, .3, 3)
