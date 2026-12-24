"""Mede V1 e V2 com o mesmo procedimento e escreve reports/blockout_v02_validation.md.

blender -b blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 \
        -P scripts/validate_blockout_v02.py
"""
import math
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[1]
V1 = ROOT/'blender/blockout/mascote_blockout_v01.blend'
V2 = ROOT/'blender/blockout/mascote_blockout_v02.blend'
HEAD, SHIRT, SHORTS = 'Cabeça • focinho e mandíbula', 'Camisa • caixa torácica', 'Shorts • pelve e coxas'
KEPT = ['Escudo', 'Perna D', 'Perna E', 'Meião D', 'Meião E', 'Chuteira D', 'Chuteira E']


def topology(verts, faces):
    """Bordas abertas, arestas não-manifold, degeneradas, ilhas e túneis.

    Túneis: (2 - V + E - F) / 2 numa malha fechada de uma ilha. Um vértice
    pinçado também altera o valor, então zero exclui os dois defeitos.
    """
    count, parent = {}, list(range(len(verts)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    flat = 0
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            key = (min(a, b), max(a, b))
            count[key] = count.get(key, 0)+1
            parent[find(a)] = find(b)
        n = sum(((verts[f[i]]-verts[f[0]]).cross(verts[f[i+1]]-verts[f[0]])
                 for i in range(1, len(f)-1)), Vector())
        flat += n.length < 1e-6
    islands = len({find(i) for i in range(len(verts))})
    return (sum(c == 1 for c in count.values()), sum(c > 2 for c in count.values()), flat, islands,
            (2-len(verts)+len(count)-len(faces))/2)


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    graph = bpy.context.evaluated_depsgraph_get()
    rec, ctrl = {}, {}
    for o in bpy.context.scene.objects:
        if o.type != 'MESH':
            continue
        ctrl[o.name] = ([v.co.copy() for v in o.data.vertices],
                        [tuple(p.vertices) for p in o.data.polygons])
        e = o.evaluated_get(graph)
        me = e.to_mesh()
        v = [e.matrix_world @ p.co for p in me.vertices]
        f = [tuple(p.vertices) for p in me.polygons]
        rec[o.name] = (v, f, BVHTree.FromPolygons(v, f))
        e.to_mesh_clear()
    return rec, ctrl


def size(verts, ax):
    return max(v[ax] for v in verts)-min(v[ax] for v in verts)


def gap(rec, a, b):
    va, _, ta = rec[a]
    vb, _, tb = rec[b]
    if ta.overlap(tb):
        return 0.0
    return min(min(tb.find_nearest(v)[3] for v in va), min(ta.find_nearest(v)[3] for v in vb))


def measure(rec):
    pts = lambda *names: [v for n in names if n in rec for v in rec[n][0]]
    model = [v for n in rec if n != 'Escudo' for v in rec[n][0]]
    # Na V2 a malha da cabeça inclui pescoço e crista. O corte y > 12 isola o
    # queixo e z > 163 isola o crânio, para comparar as mesmas grandezas.
    skull = pts(HEAD, 'Crista')
    chin = min(v.z for v in rec[HEAD][0] if v.y > 12)
    upper = [v for v in skull if v.z > 163]
    snout = max(rec[HEAD][0], key=lambda v: v.y)
    tail = rec['Cauda'][0]
    tip = max((v for v in tail if v.x < -43), key=lambda v: v.z)
    legs = [n for n in rec if n.startswith(('Perna ', 'Meião ', 'Chuteira '))]
    hands = [n for n in rec if n.startswith(('Punho', 'Polegar'))]
    return {
        'Altura total': size(pts(*rec), 2),
        'Base': size(rec['Escudo'][0], 2),
        'Personagem': size(model, 2),
        'Cabeça, altura queixo–crista': max(v.z for v in skull)-chin,
        'Cabeça, largura acima de Z 163': size(upper, 0),
        'Cabeça, profundidade acima de Z 163': size(upper, 1),
        'Ombros com mangas': size(pts(SHIRT, 'Manga D', 'Manga E'), 0),
        'Braços com punhos': size(pts('Braço D', 'Braço E', 'Punho fechado D', 'Punho fechado E'), 0),
        'Focinho, Y máximo': snout.y,
        'Focinho, Z da ponta': snout.z,
        'Queixo, Z mínimo': chin,
        'Punho, Z mínimo': min(v.z for v in pts(*hands)),
        'Cauda, Z da ponta': tip.z,
        'Cauda, Z do arco inferior': min(v.z for v in tail),
        'Cauda, Y posterior': min(v.y for v in tail),
        'Folga cauda–membro inferior': min(gap(rec, 'Cauda', n) for n in legs),
        'Folga mãos–shorts': min(gap(rec, n, SHORTS) for n in hands),
    }


rec1, ctrl1 = load(V1)
m1 = measure(rec1)
rec, ctrl = load(V2)
m2 = measure(rec)
RANGE = {'Altura total': (199.5, 200.5), 'Base': (11.9, 12.1), 'Personagem': (187.5, 188.5),
         'Cabeça, altura queixo–crista': (48, 53), 'Cabeça, largura acima de Z 163': (36, 43),
         'Cabeça, profundidade acima de Z 163': (52, 66), 'Ombros com mangas': (86, 94),
         'Braços com punhos': (104, 108), 'Focinho, Y máximo': (35.8, 36.8),
         'Cauda, Z da ponta': (66, 73), 'Cauda, Z do arco inferior': (28, 39),
         'Folga cauda–membro inferior': (5, 99), 'Folga mãos–shorts': (.8, 99)}
out = ['# Validação geométrica do blockout V2', '',
       f'Medições em mm sobre a geometria avaliada, com `mascote_blockout_v02.blend` salvo e reaberto em '
       f'Blender {bpy.app.version_string}. A V1 foi medida pelo mesmo script. '
       '**Aprovação dimensional não significa aprovação visual.** A avaliação visual está em '
       '[claude_g1_review.md](claude_g1_review.md).', '',
       '| Grandeza | V1 | V2 | Diferença | Faixa | Resultado |', '| --- | ---: | ---: | ---: | --- | --- |']
bad = 0
for k in m2:
    r = RANGE.get(k)
    ok = r is None or r[0] <= m2[k] <= r[1]
    bad += not ok
    band = '—' if r is None else f'≥ {r[0]:g}' if r[1] == 99 else f'{r[0]:g}–{r[1]:g}'
    out.append(f'| {k} | {m1[k]:.2f} | {m2[k]:.2f} | {m2[k]-m1[k]:+.2f} | {band} | '
               f'{"—" if r is None else "Dentro" if ok else "**Revisar**"} |')
allv = [v for n in rec for v in rec[n][0]]
lim = [[f(v[i] for v in allv) for i in range(3)] for f in (min, max)]
out += ['', 'Limites XYZ da V2: mínimos (' + ', '.join(f'{c:.2f}' for c in lim[0]) + '), máximos (' +
        ', '.join(f'{c:.2f}' for c in lim[1]) + ').', '',
        'A altura da cabeça é medida do queixo (Y > 12) à crista porque, na V2, pescoço, crânio e crista são uma '
        'única malha. As folgas são distâncias vértice–superfície nos dois sentidos, portanto estimativas '
        'superiores do mínimo contínuo. Zero indica interseção.', '',
        '## Apoios', '']
for s in 'DE':
    v = rec['Chuteira '+s][0]
    low = min(p.z for p in v)
    c = [p for p in v if p.z < low+.02]
    m = sum(c, Vector())/len(c)
    hits = [rec['Escudo'][2].ray_cast(Vector((p.x, p.y, 14)), Vector((0, 0, -1)))[0] for p in c]
    ok = sum(h is not None and abs(h.z-low) <= .03 for h in hits)
    out.append(f'- Sola {s}: Z {low:.3f}, centro ({m.x:.2f}, {m.y:.2f}), {ok}/{len(c)} amostras sobre a base.')
    bad += ok != len(c)
out += ['', '## Simetria prevista', '', '| Região | Desvio máximo ao espelho (mm) |', '| --- | ---: |']
for a, b in [(n+' D', n+' E') for n in ('Braço', 'Punho fechado', 'Olho', 'Perna', 'Meião', 'Chuteira')] + \
        [(HEAD, HEAD), (SHIRT, SHIRT)]:
    err = max(rec[b][2].find_nearest(Vector((-v.x, v.y, v.z)))[3] for v in rec[a][0])
    bad += err > .05
    out.append(f'| {a[:-2] if a != b else a} | {err:.4f} |')
out += ['', 'A cauda é assimétrica por projeto. Os shorts deixam de ser simétricos atrás, onde envolvem a raiz.', '',
        '## Integridade das malhas de controle', '',
        '| Malha | Vértices | Faces | Bordas abertas | Arestas com mais de 2 faces | Faces degeneradas | Ilhas | Túneis ou pinças |',
        '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
for n in sorted(ctrl):
    t = topology(*ctrl[n])
    bad += any(t[:3]) or t[3] != 1 or t[4] != 0
    out.append(f'| {n} | {len(ctrl[n][0])} | {len(ctrl[n][1])} | {t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]:g} |')
out += ['', '## Alterações em relação à V1', '']
same = [n for n in KEPT if ctrl[n][1] == ctrl1[n][1] and
        all((a-b).length < 1e-6 for a, b in zip(ctrl[n][0], ctrl1[n][0]))]
bad += len(same) != len(KEPT)
out += [f'- Malhas de controle idênticas à V1: {", ".join(same)}.',
        f'- Refeitas ou editadas: {", ".join(sorted(n for n in ctrl if n not in same))}.',
        f'- Peças soltas absorvidas por malhas contínuas: {", ".join(sorted(set(ctrl1)-set(ctrl)))}.',
        f'- Malhas: {len(ctrl1)} na V1, {len(ctrl)} na V2. Vértices de controle: '
        f'{sum(len(c[0]) for c in ctrl1.values())} e {sum(len(c[0]) for c in ctrl.values())}.', '',
        '## Alcance', '',
        'As malhas são fechadas individualmente, mas ainda se sobrepõem entre si (braço na manga, cauda no shorts, '
        'pescoço na camisa). União para impressão, espessura mínima, centro de massa, conectores, fatiamento e '
        'ensaio físico não foram verificados. Nenhum STL ou 3MF foi gerado.', '']
(ROOT/'reports/blockout_v02_validation.md').write_text('\n'.join(out), encoding='utf-8')
print('\n'.join(out))
print('PENDÊNCIAS NUMÉRICAS:', bad)
