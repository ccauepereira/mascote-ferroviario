"""Base em escudo: calcula a menor largura e monta o mosaico de cores a partir do SVG privado.

blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/base.py -- [--largura mm] [--letras frente|escudo] [--nome base]

Tudo o que sai daqui deriva do escudo do clube e fica em references/private/parts_01/ (fora do git).
Só a conta da largura vai para engineering/specifications/parts_01.json, gravado por validate.py.
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

HEIGHT, INLAY, SEAT, CHAMFER = 12.0, 1.2, .6, .6
FRONT_GAP, SOLE_MARGIN, MASS_MARGIN = 2.0, 3.0, 8.0
AXIS = 199.5                                 # eixo de simetria do escudo, em unidades do SVG
COLOR = {'contorno': 'preto', 'borda_branca': 'branco', 'faixa_preta': 'preto', 'metade_vermelha': 'vermelho', 'metade_preta': 'preto', 'letras_FAC': 'branco'}


def paths():
    """{id: [contornos]} do SVG: só M, V, H, L, Q e Z absolutos, que é o que o arquivo usa."""
    out = {}
    text = C.SVG.read_text(encoding='utf-8')
    for name, d in re.findall(r'<path id="(\w+)"[^>]*? d="([^"]+)"', text):
        tokens = re.findall(r'[A-Za-z]|-?\d+\.?\d*(?:e-?\d+)?', d)
        loops, cur, i, cmd = [], [], 0, ''
        while i < len(tokens):
            if tokens[i].isalpha():
                cmd = tokens[i]
                i += 1
                if cmd == 'Z':
                    loops.append(cur)
                    cur = []
                    continue
            take = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Q': 4}[cmd]
            v = [float(t) for t in tokens[i:i+take]]
            i += take
            if cmd == 'M':
                cur = [tuple(v)]
                cmd = 'L'
            elif cmd == 'L':
                cur.append(tuple(v))
            elif cmd == 'H':
                cur.append((v[0], cur[-1][1]))
            elif cmd == 'V':
                cur.append((cur[-1][0], v[0]))
            else:
                p, q, r = cur[-1], v[:2], v[2:]
                for k in range(1, 9):
                    t = k/8
                    cur.append(tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a, b, c in zip(p, q, r)))
        out[name] = [clean(l) for l in loops]
    if set(out) != set(COLOR):
        raise SystemExit(f'SVG inesperado: {sorted(out)}')
    return out


def clean(loop):
    out = []
    for p in loop:
        if not out or math.dist(p, out[-1]) > 1e-3:
            out.append(p)
    return out[:-1] if math.dist(out[0], out[-1]) < 1e-3 else out


def edge_dist(p, loop):
    return min(C.seg_dist(p, a, b) for a, b in zip(loop, loop[1:]+loop[:1]))


def inside(p, loop):
    odd = False
    for (ax, ay), (bx, by) in zip(loop, loop[1:]+loop[:1]):
        if (ay > p[1]) != (by > p[1]) and p[0] < (bx-ax)*(p[1]-ay)/(by-ay)+ax:
            odd = not odd
    return odd


def soles():
    return {t: C.sole_loop(n) for t, (n, _) in C.SIDES.items()}


def placement(width, toe, svg):
    """Transformação SVG → planta: faixa na frente (+Y), ponta para trás; a faixa termina FRONT_GAP à frente da biqueira."""
    xs, ys = [p[0] for p in svg['contorno'][0]], [p[1] for p in svg['contorno'][0]]
    s = width/(max(xs)-min(xs))
    back = max(p[1] for p in svg['faixa_preta'][0])
    y0 = toe+FRONT_GAP
    # X espelhado: quem olha de frente vê o vermelho à esquerda, como no escudo do peito.
    return s, lambda p: (-(p[0]-AXIS)*s, y0+(back-p[1])*s)


def fits(width, toe, svg, feet, region='borda_branca', margin=SOLE_MARGIN):
    _, to = placement(width, toe, svg)
    loop = [to(p) for p in svg[region][0]]
    return min(edge_dist(p, loop)*(1 if inside(p, loop) else -1) for f in feet.values() for p in f)-margin


def smallest(toe, svg, feet, **kw):
    lo, hi = 60.0, 260.0
    for _ in range(50):
        m = (lo+hi)/2
        lo, hi = (lo, m) if fits(m, toe, svg, feet, **kw) >= 0 else (m, hi)
    return hi


def regions(width, toe, svg, letters='frente'):
    """Contornos em mm, por região. Com letters='frente' o FAC fica legível para quem está na frente."""
    s, to = placement(width, toe, svg)
    out = {k: [[to(p) for p in l] for l in v] for k, v in svg.items()}
    band = out['faixa_preta'][0]
    mid = (min(p[1] for p in band)+max(p[1] for p in band))/2
    if letters == 'frente':                  # gira o FAC sem espelhar: topo das letras para longe de quem olha
        low, high = (f(p[1] for l in svg['letras_FAC'] for p in l) for f in (min, max))
        out['letras_FAC'] = [[(-(x-AXIS)*s, mid+(y-(low+high)/2)*s) for x, y in l] for l in svg['letras_FAC']]
    else:                                    # escudo rígido, girado inteiro: o FAC aparece de cabeça para baixo de frente
        out = {k: [[(-x, y) for x, y in l] for l in v] for k, v in out.items()}
    return out


def mosaic(shape, feet):
    """Triângulos da planta com a cor e se estão num assento: [(ids, cor, assento, chanfro)]."""
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    outer = shape['contorno'][0]
    inset = offset(outer, CHAMFER)
    loops = [outer, inset]+[l for k in COLOR if k != 'contorno' for l in shape[k]]+[list(f) for f in feet.values()]
    pts, edges = [], []
    for l in loops:
        n = len(pts)
        pts += [Vector(p) for p in l]
        edges += [(n+i, n+(i+1) % len(l)) for i in range(len(l))]
    verts, _, tris, *_ = delaunay_2d_cdt(pts, edges, [], 0, 1e-5)
    verts, cells = [(v.x, v.y) for v in verts], []
    for t in tris:
        a, b, c = (verts[i] for i in t)
        m = ((a[0]+b[0]+c[0])/3, (a[1]+b[1]+c[1])/3)
        if not inside(m, outer):
            continue
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            t = t[::-1]
        color = 'preto'
        for k in COLOR:
            if sum(inside(m, l) for l in shape[k]) % 2:
                color = COLOR[k]
        cells.append((tuple(t), color, any(inside(m, f) for f in feet.values()), not inside(m, inset)))
    rim = {i for i, p in enumerate(verts) if edge_dist(p, outer) < 1e-4}
    return verts, cells, rim


def offset(loop, d):
    """Contorno paralelo para dentro (o escudo é convexo)."""
    if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(loop, loop[1:]+loop[:1])) < 0:
        loop = loop[::-1]
    out = []
    for p, q, r in zip(loop[-1:]+loop[:-1], loop, loop[1:]+loop[:1]):
        n = []
        for a, b in ((p, q), (q, r)):
            k = math.dist(a, b)
            n.append((-(b[1]-a[1])/k, (b[0]-a[0])/k))
        w = 1+n[0][0]*n[1][0]+n[0][1]*n[1][1]
        out.append(tuple(q[i]+d*(n[0][i]+n[1][i])/w for i in (0, 1)))
    return out


def solid(verts, cells, rim, color):
    """Malha fechada de um sólido de cor. O preto leva o corpo da base; branco e vermelho são só a camada de cima."""
    floor = HEIGHT-INLAY
    levels = [0, floor, HEIGHT-SEAT, HEIGHT]

    def span(cell):
        """(z de baixo, {vértice: z de cima}) ocupado por este sólido na célula, ou None."""
        ids, c, seat, edge = cell
        top = {i: HEIGHT-CHAMFER if edge and i in rim else HEIGHT-SEAT if seat else HEIGHT for i in ids}
        if color == 'preto':
            return (0, top) if c == 'preto' else (0, dict.fromkeys(ids, floor))
        return (floor, top) if c == color else None
    spans = [span(c) for c in cells]
    index, out, faces = {}, [], []

    def at(i, z):
        key = i, round(z, 6)
        if key not in index:
            index[key] = len(out)
            out.append((*verts[i], z))
        return index[key]
    sides = {}
    for cell, sp in zip(cells, spans):
        if not sp:
            continue
        ids = cell[0]
        faces.append(tuple(at(i, sp[1][i]) for i in ids))
        faces.append(tuple(at(i, sp[0]) for i in ids[::-1]))
        for a, b in zip(ids, ids[1:]+ids[:1]):
            sides[a, b] = sp

    def wall(a, b, lo, hi):
        """Parede entre as alturas lo e hi (pares por vértice), virada para a direita de a→b."""
        def rung(i, k):
            z0, z1 = lo[k], hi[k]
            return [z0, *[z for z in levels if min(z0, z1)+1e-9 < z < max(z0, z1)-1e-9], z1] if abs(z1-z0) > 1e-9 else [z0]
        left, right = [at(a, z) for z in rung(a, 0)], [at(b, z) for z in rung(b, 1)]
        i = j = 0
        while i < len(left)-1 or j < len(right)-1:
            if j < len(right)-1 and (i == len(left)-1 or j <= i):
                faces.append((left[i], right[j], right[j+1]))
                j += 1
            else:
                faces.append((left[i], right[j], left[i+1]))
                i += 1
    for (a, b), sp in sides.items():
        other = sides.get((b, a))
        if not other:
            wall(a, b, (sp[0], sp[0]), (sp[1][a], sp[1][b]))
            continue
        here, there = (sp[1][a], sp[1][b]), (other[1][a], other[1][b])
        if here[0]+here[1] > there[0]+there[1]+1e-9:
            wall(a, b, there, here)
    return out, faces


if __name__ == '__main__':
    import bpy
    args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    get = lambda k, d: args[args.index(k)+1] if k in args else d
    svg, feet = paths(), soles()
    toe = max(p[1] for f in feet.values() for p in f)
    least = smallest(toe, svg, feet)
    width = float(get('--largura', math.ceil(least*10)/10))
    shape = regions(width, toe, svg, get('--letras', 'frente'))
    verts, cells, rim = mosaic(shape, feet)
    print(f'mínima {least:.3f} mm; usada {width:.1f} mm; {len(cells)} células')
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    unit = bpy.context.scene.unit_settings
    unit.system, unit.scale_length, unit.length_unit = 'METRIC', .001, 'MILLIMETERS'
    paint = {'preto': (.012, .012, .013, 1), 'branco': (.82, .82, .82, 1), 'vermelho': (.75, .01, .015, 1)}
    for color, rgba in paint.items():
        v, f = solid(verts, cells, rim, color)
        bad = C.closed(f)
        print(color, len(v), 'vértices', 'arestas sem par:', bad, 'volume', round(C.volume(v, f)[0]))
        if bad:
            raise SystemExit('malha aberta')
        mesh = bpy.data.meshes.new('base_'+color)
        mesh.from_pydata(v, [], f)
        mat = bpy.data.materials.new('PLA '+color)
        mat.diffuse_color = rgba
        mesh.materials.append(mat)
        bpy.context.scene.collection.objects.link(bpy.data.objects.new('base_'+color, mesh))
    C.PRIVATE.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(C.PRIVATE/(get('--nome', 'base')+'.blend')), compress=True)
