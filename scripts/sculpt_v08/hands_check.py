"""Medidas da mão direita na malha pronta (roda dentro do Blender). Nada vem da receita além de onde olhar.

`measure` devolve (linhas da tabela, pendências). Cada linha: (grandeza, valor, exigência, passou).
"""
import math

from mathutils import Vector
from mathutils.bvhtree import BVHTree


def cast(tree, origin, direction):
    hit = tree.ray_cast(Vector(origin), Vector(direction).normalized(), 60)
    return hit[0]


def waves(profile, least):
    """Cristas e vales alternados de `profile` [(posição, altura)] com desnível de pelo menos `least`."""
    out, hi, lo, rising = [], profile[0], profile[0], True
    for p in profile[1:]:
        if p[1] > hi[1]:
            hi = p
        if p[1] < lo[1]:
            lo = p
        if rising and hi[1]-p[1] >= least:
            out.append(('crista', hi))
            rising, lo = False, p
        elif not rising and p[1]-lo[1] >= least:
            out.append(('vale', lo))
            rising, hi = True, p
    if rising and hi[1]-lo[1] >= least and (not out or out[-1][0] == 'vale'):
        out.append(('crista', hi))
    return out


def steps(a, b, step):
    n = int(round((b-a)/step))
    return [a+i*(b-a)/n for i in range(n+1)]


def between(profile, a, b):
    return [p for p in profile if a <= p[0] <= b]


def measure(verts, faces, p):
    tree = BVHTree.FromPolygons([Vector(v) for v in verts], [tuple(f) for f in faces])
    rows, bad = [], []

    def check(name, value, need, ok):
        rows.append((name, value, need, ok))
        if not ok:
            bad.append(f'mão: {name}: {value} (exigido {need})')

    fingers = p['fingers']
    ys = [f['y'] for f in fingers]
    top, bottom = max(ys)+2.6, min(ys)-2.6

    # 1. corte pelos dedos: falange de baixo, vista por baixo (altura = quanto a superfície desce)
    x = (p['x']['knuckle']+p['x']['pip'])/2
    section = []
    for y in steps(bottom, top, .05):
        hit = cast(tree, (x, y, 60), (0, 0, 1))
        section.append((y, -hit.z if hit else -999.0))
    found = waves([s for s in section if s[1] > -999], .5)
    crests = [w[1] for w in found if w[0] == 'crista']
    depths, widths = [], []
    for kind, (y, h) in found:
        if kind != 'vale':
            continue
        left = [c for c in crests if c[0] < y]
        right = [c for c in crests if c[0] > y]
        if not left or not right:
            continue
        depth = min(left[-1][1], right[0][1])-h
        floor = h+depth/2
        span = [q for q in section if left[-1][0] < q[0] < right[0][0] and q[1] < floor]
        depths.append(round(depth, 2))
        widths.append(round(len(span)*(top-bottom)/(len(section)-1), 2))
    check('vales no corte pelos dedos (≥ 0,5 mm)', len(depths), '3', len(depths) == 3)
    check('menor profundidade do sulco entre dedos, mm', min(depths, default=0), '≥ 0,6', min(depths, default=0) >= .6)
    check('menor largura do sulco a meia profundidade, mm', min(widths, default=0), '≥ 0,8', min(widths, default=0) >= .8)
    pitch = [round(b[0]-a[0], 2) for a, b in zip(crests, crests[1:])]
    check('distância entre os eixos dos dedos, mm', pitch, f'{p["spacing"]} ± 0,6', len(pitch) == 3 and all(abs(v-p['spacing']) <= .6 for v in pitch))

    # 2. linha dos nós: distância ao eixo do nó na diagonal para fora e para baixo
    d = p['knuckle_bump']['direction']
    n = math.hypot(*d)
    d = [c/n for c in d]
    order = sorted(fingers, key=lambda f: f['y'])
    line = []
    for y in steps(bottom, top, .05):
        a, b = order[0], order[-1]
        for a, b in zip(order, order[1:]):
            if y <= b['y']:
                break
        t = max(0.0, min(1.0, (y-a['y'])/(b['y']-a['y'])))
        base = (p['x']['knuckle'], y, a['z']+t*(b['z']-a['z']))
        hit = cast(tree, [base[i]+12*d[i] for i in range(3)], [-c for c in d])
        line.append((y, 12-(hit-Vector([base[i]+12*d[i] for i in range(3)])).length if hit else -999.0))
    peaks = [w[1] for w in waves([s for s in line if s[1] > -999], .6) if w[0] == 'crista']
    check('picos na linha dos nós (≥ 0,6 mm)', len(peaks), '4', len(peaks) == 4)
    out = []
    for f in fingers:
        near = [h for y, h in line if abs(y-f['y']) < .8]
        out.append(round(max(near)-f['radius'][0], 2))
    check('saliência de cada nó (indicador → mínimo), mm', out, '0,8 a 1,2 (±0,15), indicador e médio maiores',
          all(.65 <= v <= 1.35 for v in out) and min(out[:2]) > max(out[2:]))

    # 3. polegar por cima do indicador e do médio, com sulco por baixo: olhado em diagonal, de dentro e de baixo
    look, side_up = Vector((1, 0, .75)).normalized(), Vector((-.75, 0, 1)).normalized()
    for f in fingers[:2]:
        profile = []
        for s in steps(-3.5, 3.5, .05):
            start = Vector((p['x']['pip']-3.1, f['y'], fingers[0]['z']+2.0))-look*25+side_up*s
            hit = cast(tree, start, look)
            if hit and (hit-start).length < 31:              # além disso o raio passou ao lado da mão
                profile.append((s, -(hit-start).length))
        found = waves(profile, .25)
        grooves = [min(found[i-1][1][1], found[i+1][1][1])-v[1][1] for i, v in enumerate(found) if v[0] == 'vale' and 0 < i < len(found)-1]
        depth = round(max(grooves, default=0), 2)
        check(f'sulco sob o polegar sobre o {f["name"]}, mm', depth, '≥ 0,5', depth >= .5)

    # 4. pulso mais fino que a mão
    def widths_at(z):
        s = [v for v in verts if abs(v[2]-z) < .15]
        return tuple(max(v[i] for v in s)-min(v[i] for v in s) for i in (0, 1)) if s else (0.0, 0.0)
    wrist = widths_at(p['wrist']['cut_z']-.5)
    fist = tuple(max(widths_at(z)[i] for z in steps(84, 94, .5)) for i in (0, 1))
    check('largura do pulso em X e Y, mm', [round(v, 1) for v in wrist], f'menor que a da mão {[round(v, 1) for v in fist]}',
          wrist[0] < .9*fist[0] and wrist[1] < .9*fist[1])

    # 5. malha
    edges = sorted(math.dist(verts[a], verts[b]) for f in faces for a, b in zip(f, tuple(f[1:])+(f[0],)) if a < b)
    check('aresta máxima da malha, mm', round(edges[-1], 3), '≤ 0,25', edges[-1] <= .25)
    share = sum(e > .2 for e in edges)/len(edges)
    check('arestas acima de 0,2 mm, %', round(100*share, 2), '≤ 1', share <= .01)
    return rows, bad


def union_closed(arm, hand):
    """União booleana exata das duas peças: deve dar um só sólido, sem borda aberta."""
    import bmesh
    import bpy
    made = []
    for name, obj in (('_braco', arm), ('_mao', hand)):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([tuple(v) for v in obj[0]], [], [tuple(f) for f in obj[1]])
        o = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(o)
        made.append(o)
    mod = made[0].modifiers.new('união', 'BOOLEAN')
    mod.operation, mod.object, mod.solver = 'UNION', made[1], 'EXACT'
    mesh = made[0].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    open_edges = sum(len(e.link_faces) != 2 for e in bm.edges)
    seen, parts = set(), 0
    for v in bm.verts:
        if v.index in seen:
            continue
        parts += 1
        stack = [v]
        seen.add(v.index)
        while stack:
            a = stack.pop()
            for e in a.link_edges:
                b = e.other_vert(a)
                if b.index not in seen:
                    seen.add(b.index)
                    stack.append(b)
    bm.free()
    for o in made:
        data = o.data
        bpy.data.objects.remove(o)
        bpy.data.meshes.remove(data)
    return open_edges, parts
