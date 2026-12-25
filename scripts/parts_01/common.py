"""Caminhos, contrato de interfaces e contas de malha da PARTS-01 (Python puro, mm)."""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/'scripts/sculpt_v07'), str(ROOT/'scripts/sculpt_v06'), str(ROOT/'scripts')]
import sections as S  # noqa: E402

V72 = ROOT/'blender/blockout/mascote_sculpt_v07_2.blend'
CONTRACT = ROOT/'engineering/interfaces/body_interfaces.json'
SPEC = ROOT/'engineering/specifications/parts_01.json'
BLEND = ROOT/'blender/parts/parts_01/parts_01.blend'
FAB = ROOT/'fabrication/parts_01'
PRIVATE = ROOT/'references/private/parts_01'          # tudo o que deriva do escudo; ignorado pelo git
SVG = ROOT/'references/private/escudo_limpo.svg'
PLA = 1.24e-3                                          # g/mm³, a mesma densidade da CAD-00
SIDES = {'D': ('right', 1), 'E': ('left', -1)}


def interfaces():
    doc = json.loads(CONTRACT.read_text(encoding='utf-8'))
    if doc['status'] != 'frozen':
        raise SystemExit('body_interfaces.json não está congelado.')
    return {i['interface_id']: i for i in doc['interfaces']}


def outline(item):
    """Contorno da interface em coordenadas globais (seção recuada de section_offset_mm)."""
    o, u, v, n = (item[k] for k in ('position_mm', 'tangent_reference', 'bitangent_vector', 'normal_vector'))
    c = -item['cross_section']['section_offset_mm']
    return [tuple(o[i]+a*u[i]+b*v[i]+c*n[i] for i in range(3)) for a, b in item['cross_section']['points_uv_mm']]


def sole_loop(side='right'):
    """Contorno da sola: curva suave pelos 48 pontos de left/right_sole. É o da chuteira e o do assento da base."""
    pts, out = [p[:2] for p in outline(interfaces()[side+'_sole'])], []
    for i in range(len(pts)):
        p, a, b, q = pts[i-1], pts[i], pts[(i+1) % len(pts)], pts[(i+2) % len(pts)]
        for k in range(3):
            t = k/3
            out.append(tuple(.5*(2*v+(w-u)*t+(2*u-5*v+4*w-z)*t*t+(3*v-u-3*w+z)*t**3) for u, v, w, z in zip(p, a, b, q)))
    return out


def seg_dist(p, a, b):
    v = [q-r for q, r in zip(b, a)]
    w = [q-r for q, r in zip(p, a)]
    t = max(0, min(1, sum(i*j for i, j in zip(v, w))/(sum(i*i for i in v) or 1e-12)))
    return math.dist(p, [r+t*i for r, i in zip(a, v)])


def loop_gap(p, loop):
    return min(seg_dist(p, a, b) for a, b in zip(loop, loop[1:]+loop[:1]))


def deviation(item, verts, faces):
    """Maior distância, nos dois sentidos, entre a seção da malha e o contorno do contrato."""
    want, n = outline(item), item['normal_vector']
    at = tuple(sum(p[i] for p in want)/len(want) for i in range(3))
    got = S.section(verts, faces, at, n)
    return max(max(loop_gap(p, got) for p in want), max(loop_gap(p, want) for p in got))


def volume(verts, faces):
    """Volume e centro de massa de uma malha fechada."""
    total, c = 0.0, [0.0]*3
    for f in faces:
        a = verts[f[0]]
        for i in range(1, len(f)-1):
            b, d = verts[f[i]], verts[f[i+1]]
            w = S.dot(a, S.cross(b, d))/6
            total += w
            for k in range(3):
                c[k] += w*(a[k]+b[k]+d[k])/4
    return total, [k/total for k in c]


def closed(faces):
    """Arestas sem par orientado: zero numa malha fechada e bem orientada."""
    count = {}
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            count[a, b] = count.get((a, b), 0)+1
    return sum(1 for (a, b), n in count.items() if n != 1 or count.get((b, a)) != 1)


def shells(count, faces):
    parent = list(range(count))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for f in faces:
        for a in f[1:]:
            parent[find(a)] = find(f[0])
    return len({find(a) for f in faces for a in f})
