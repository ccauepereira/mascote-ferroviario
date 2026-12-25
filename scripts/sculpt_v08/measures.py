"""Medidas na malha pronta: relevos, listras e nadadeira (roda dentro do Blender)."""
import math

from mathutils import Vector

import hands_check
import pieces
import refine


def fit(points):
    """Parábola por mínimos quadrados: devolve a função."""
    n = len(points)
    s = [sum(x**k for x, _ in points) for k in range(5)]
    t = [sum(y*x**k for x, y in points) for k in range(3)]
    m = [[n, s[1], s[2], t[0]], [s[1], s[2], s[3], t[1]], [s[2], s[3], s[4], t[2]]]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(3):
            if r != i and m[i][i]:
                f = m[r][i]/m[i][i]
                m[r] = [a-f*b for a, b in zip(m[r], m[i])]
    c = [m[i][3]/m[i][i] if m[i][i] else 0.0 for i in range(3)]
    return lambda x: c[0]+c[1]*x+c[2]*x*x


def relief(surface, stroke, ridge, gain):
    """(altura ou fundura, largura a meia altura) medianas de cortes atravessados na curva; None se não der."""
    pts, ns, at, total, w = stroke['points'], stroke['normals'], stroke['at'], stroke['total'], stroke['width']
    out = []
    for fraction in (.28, .39, .5, .61, .72):
        i = next((k for k in range(1, len(pts)-1) if at[k] >= fraction*total), None)
        if i is None or gain(pts[i]) < 1:
            continue
        p, n = Vector(pts[i]), Vector(ns[i]).normalized()
        along = Vector(pts[min(i+2, len(pts)-1)])-Vector(pts[max(i-2, 0)])
        side = n.cross(along).normalized()
        profile = []
        for s in hands_check.steps(-1.7*w, 1.7*w, .06):
            start = p+side*s+n*3
            hit = surface.ray(start, -n)
            if hit and (hit[0]-start).length < 7:
                profile.append((s, 3-(hit[0]-start).length))
        # base: parábola pelos dois lados, fora da curva (acompanha o músculo redondo por baixo)
        flanks = [q for q in profile if abs(q[0]) >= 1.2*w]
        if min(sum(q[0]*k > 0 for q in flanks) for k in (-1, 1)) < 4:
            continue
        base = fit(flanks)
        res = [(s, (h-base(s))*(1 if ridge else -1)) for s, h in profile]
        middle = [k for k, (s, _) in enumerate(res) if abs(s) <= .55*w]
        if not middle:
            continue
        top = max(middle, key=lambda k: res[k][1])
        size = res[top][1]
        if size <= .05:
            out.append((max(size, 0.0), 0.0))
            continue
        a = b = top
        while a > 0 and res[a-1][1] > size/2:
            a -= 1
        while b < len(res)-1 and res[b+1][1] > size/2:
            b += 1
        out.append((size, res[b][0]-res[a][0]))
    if not out:
        return None
    median = lambda v: sorted(v)[len(v)//2]
    return median([o[0] for o in out]), median([o[1] for o in out])


def reliefs(cat, piece, verts, faces, center, names):
    """[(detalhe, índice, tipo, pedido, medido, largura pedida, largura medida)] dos relevos de uma peça."""
    surface = refine.Surface(verts, faces)
    gain = refine.interface_gain(names)
    out, count = [], {}
    for key, t, op in cat.operations(piece, True):
        count[key] = count.get(key, 0)+1
        s = refine.stroke(surface, op, key, t, center)
        got = relief(surface, s, op['op'] == 'ridge', gain)
        out.append((key, count[key], op['op'], round(op['depth']*t, 2), None if got is None else round(got[0], 2),
                    op['width'], None if got is None else round(got[1], 2)))
    return out


# ------------------------------------------------------------------ listras
RIPPLE_MM = .01          # amplitude periódica que já marca a luz
RIPPLE_SHARE = .04       # parcela das janelas que pode passar disso (a V7.2 listrada tem 8 %)


def stripes(verts, faces, center, z0, z1, skip=lambda p: False):
    """Parcela das janelas com ondulação periódica ao longo do membro (período de 0,8 a 1,5 mm).

    Em 72 direções em torno do eixo, o raio é lido a cada 0,2 mm e tira-se a parábola local (±1,4 mm).
    Cada janela de 6 mm só conta como listra se um seno explica a maior parte do que sobra (um vinco
    isolado entre dois músculos não passa nesse filtro). `skip(ponto)` exclui os relevos intencionais.
    """
    surface = refine.Surface(verts, faces)
    step, half, n = .2, 7, 30
    zs = hands_check.steps(z0, z1, step)
    windows = []
    for k in range(72):
        a = math.radians(k*5)
        radius, keep = [], []
        for z in zs:
            cx, cy = center(z)
            hit = surface.ray((cx, cy, z), (math.cos(a), math.sin(a), 0))
            radius.append(math.hypot(hit[0].x-cx, hit[0].y-cy) if hit else None)
            keep.append(bool(hit) and not skip(hit[0]))
        res = []
        for i in range(len(zs)):
            span = [(j-i, radius[j]) for j in range(i-half, i+half+1) if 0 <= j < len(zs) and radius[j] is not None]
            if len(span) < 2*half+1 or not keep[i] or max(r for _, r in span)-min(r for _, r in span) > 4:
                res.append(None)
                continue
            res.append(radius[i]-fit(span)(0))
        for start in range(0, len(res)-n, n//2):
            part = res[start:start+n]
            if any(v is None for v in part):
                continue
            rms = math.sqrt(sum(v*v for v in part)/n)
            best = 0.0
            for period in (.8, 1.0, 1.2, 1.5):
                w = 2*math.pi*step/period
                c = sum(v*math.cos(w*i) for i, v in enumerate(part))
                s = sum(v*math.sin(w*i) for i, v in enumerate(part))
                best = max(best, 2*math.hypot(c, s)/n)
            windows.append(best if rms and best > .7*math.sqrt(2)*rms else 0.0)
    share = sum(v > RIPPLE_MM for v in windows)/len(windows) if windows else 1.0
    return share, len(windows)


def zones(cat, piece, verts, faces, center, margin=.6):
    """Teste de vizinhança das curvas de relevo, para excluí-las da medida de listra."""
    surface = refine.Surface(verts, faces)
    strokes = [refine.stroke(surface, op, key, t, center) for key, t, op in cat.operations(piece, True)]
    index = refine.Field(strokes, lambda s: 1.2*s['width']+margin)

    def skip(p):
        return any(d < 1.2*strokes[n]['width']+margin for n, (d, _, _) in index.at(p).items())
    return skip


# ------------------------------------------------------------------ nadadeira
def fin(cat, verts, faces):
    """Espessura na base e perto da borda e saliência além do braço, em mm."""
    p = cat.p('B4')
    surface = refine.Surface(verts, faces)
    center = pieces.axis(pieces.ARM)
    a = math.radians(p['angle_deg'])
    out_dir, across = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    z0, z1 = p['base_z']
    zt, reach = p['tip']['z'], p['tip']['out']

    def origin(z):
        cx, cy = center(min(max(z, z0), z1))
        return Vector((cx, cy, z))

    def arm_radius(z):
        """Raio do braço sem a aba: média das direções a ±35° dela."""
        got = []
        for turn in (-35, 35):
            d = Vector((math.cos(a+math.radians(turn)), math.sin(a+math.radians(turn)), 0))
            hit = surface.ray(origin(z), d)
            if hit:
                got.append((hit[0]-origin(z)).length)
        return sum(got)/len(got)

    def thick(s, z):
        """Espessura atravessando a aba no ponto (distância radial s, altura z)."""
        mid = origin(z)+out_dir*s
        one, two = surface.ray(mid-across*6, across), surface.ray(mid+across*6, -across)
        if not one or not two:
            return None
        t = (two[0]-one[0]).dot(across)
        return t if 0 < t < 6 else None

    def extent(z):
        """Distância radial máxima da superfície na direção da aba."""
        hit = surface.ray(origin(z)+out_dir*25, -out_dir)
        return 25-(hit[0]-(origin(z)+out_dir*25)).length if hit else 0.0

    zm = (z0+z1)/2
    stick = max(extent(z)-arm_radius(z) for z in hands_check.steps(zm-1, zt, .25))
    base = [thick(arm_radius(z)+1.0, z) for z in hands_check.steps(zm-2, z1, .5)]
    edge = [thick(extent(z)-.9, z) for z in hands_check.steps(zm+1, zt-1.2, .4)]
    base, edge = sorted(v for v in base if v), sorted(v for v in edge if v)
    return (base[len(base)//2] if base else 0.0), (edge[len(edge)//2] if edge else 0.0), stick
