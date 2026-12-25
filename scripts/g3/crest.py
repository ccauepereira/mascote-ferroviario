"""Escudo do short para impressão (UD-036): o desenho oficial, com os traços finos reforçados até caberem no bico.

Só três coisas mudam, e só no escudo do short: o filete preto cresce para fora, as letras engordam por dentro da própria
caixa (altura, largura e centro de cada letra ficam iguais) e o conjunto é escalado. Python puro.
"""
import math

AXIS, MIDDLE = 199.5, 141.5575


def grown(loop, dx, dy=None):
    """Contorno afastado para fora, dx na horizontal e dy na vertical."""
    dy = dx if dy is None else dy
    if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(loop, loop[1:]+loop[:1])) < 0:
        loop = loop[::-1]
    out = []
    for p, q, r in zip(loop[-1:]+loop[:-1], loop, loop[1:]+loop[:1]):
        a, b = math.dist(p, q), math.dist(q, r)
        n = ((q[1]-p[1])/a, -(q[0]-p[0])/a), ((r[1]-q[1])/b, -(r[0]-q[0])/b)
        w = max(.35, 1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((q[0]+dx*(n[0][0]+n[1][0])/w, q[1]+dy*(n[0][1]+n[1][1])/w))
    return out


def reinforced(svg, spec):
    """{região: contornos} com o reforço de `spec` (em unidades do desenho)."""
    out = {k: [list(l) for l in v] for k, v in svg.items()}
    out['contorno'] = [grown(l, spec['outline_out_units']) for l in svg['contorno']]
    dx, dy = spec['letters_units']
    letters = svg['letras_FAC']
    box = lambda l: [f(p[i] for p in l) for i in (0, 1) for f in (min, max)]
    inside = lambda a, b: a[0] > b[0] and a[1] < b[1] and a[2] > b[2] and a[3] < b[3]
    done = []
    for l in letters:
        own = box(l)
        parent = next((m for m in letters if m is not l and inside(own, box(m))), None)      # o miolo do A
        if parent is None:
            thick = grown(l, dx, dy)
        else:                                              # o miolo do A encolhe por igual: sobra traço nas pernas e na travessa
            k, mid, high = spec['a_counter_scale'], (own[0]+own[1])/2, own[2]+.55*(own[3]-own[2])
            thick = [(mid+(x-mid)*k, high+(y-high)*k) for x, y in l]
        a, b = box(parent or l), box(grown(parent or l, dx, dy))
        fit = lambda v, i: a[2*i]+(v-b[2*i])*(a[2*i+1]-a[2*i])/(b[2*i+1]-b[2*i])
        done.append([(fit(p[0], 0), fit(p[1], 1)) for p in thick])
    out['letras_FAC'] = done
    return out


def strokes(svg, scale):
    """Menor traço de cada região em mm: distância entre bordas opostas (quase paralelas), medida pela normal."""
    edges = [(k, n, a, b) for k, v in svg.items() for n, l in enumerate(v) for a, b in zip(l, l[1:]+l[:1]) if math.dist(a, b) > .3]
    pairs = {'filete preto': ('contorno', 'borda_branca'), 'borda branca': ('borda_branca', 'faixa_preta'), 'letras': ('letras_FAC', 'letras_FAC'),
             'preto entre a letra e a borda': ('letras_FAC', 'faixa_preta'), 'branco entre a faixa e as metades': ('faixa_preta', 'metade_preta')}
    from_loop = lambda l: sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(l, l[1:]+l[:1]))
    turn = {(k, n): 1 if from_loop(l) > 0 else -1 for k, v in svg.items() for n, l in enumerate(v)}
    hole = {(k, n) for k, v in svg.items() for n, l in enumerate(v) if k == 'letras_FAC' and any(
        m is not l and min(p[0] for p in m) < min(p[0] for p in l) and max(p[0] for p in m) > max(p[0] for p in l) for m in v)}
    out = {}
    for name, (one, two) in pairs.items():
        best = 1e9, None
        for k, n, a, b in edges:
            if k != one:
                continue
            size = math.dist(a, b)
            s = turn[k, n]*(-1 if (k, n) in hole else 1)
            normal = (b[1]-a[1])/size*s, -(b[0]-a[0])/size*s                  # para fora do material
            for way in ((-1,) if name == 'letras' else (1, -1)):
                d = normal[0]*way, normal[1]*way
                for t in (.1, .3, .5, .7, .9):
                    o = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                    near = 1e9
                    for k2, n2, c, e in edges:
                        if k2 != two and not (name == 'preto entre a letra e a borda' and k2 == 'letras_FAC'):
                            continue
                        ex, ey = e[0]-c[0], e[1]-c[1]
                        det = ex*d[1]-ey*d[0]
                        if abs(det) < .85*math.hypot(ex, ey):                    # só bordas opostas
                            continue
                        wx, wy = c[0]-o[0], c[1]-o[1]
                        run, at = (ex*wy-ey*wx)/det, (d[0]*wy-d[1]*wx)/det
                        if 1e-3 < run < near and 0 <= at <= 1:
                            near = run
                    if near < best[0]:
                        best = near, (round(o[0]), round(o[1]))
        out[name] = round(best[0]*scale, 3), best[1]
    return out
