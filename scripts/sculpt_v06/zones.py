"""P1: queixo e garganta brancos, como zona de material da malha da cabeça.

A divisa vem de shape.belly. Os vértices vizinhos deslizam até ela, para a borda
da zona seguir uma linha limpa em vez dos degraus da malha.
"""
import math

import bpy

import shape as S

NAME = 'Argila · barriga branca'
WHITE = (.62, .62, .6, 1)


def split(verts, faces):
    """(vértices, faces, faces brancas), com a divisa passando por arestas da malha."""
    if not S.CAT.t('P1'):
        return verts, faces, set()
    g = [S.belly(*S.to_head(*v)) for v in verts]
    move = {}
    for q in faces:
        for a, b in zip(q, q[1:]+q[:1]):
            if g[a]*g[b] < 0:
                n, m = (a, b) if abs(g[a]) < abs(g[b]) else (b, a)
                t = g[n]/(g[n]-g[m])
                if n not in move or t < move[n][0]:
                    move[n] = t, m
    verts = [tuple(v) for v in verts]
    moved = {n: tuple(a+t*(b-a) for a, b in zip(verts[n], verts[m])) for n, (t, m) in move.items()}
    for n, p in moved.items():
        verts[n], g[n] = p, 0.0
    beside = {n: set() for n in moved}             # a linha da divisa, sem o vaivém da grade
    for q in faces:
        for i, a in enumerate(q):
            if a in moved:
                beside[a] |= {b for j, b in enumerate(q) if j != i and b in moved}
    for _ in range(6):
        old = {n: verts[n] for n in moved}
        for n, near in beside.items():
            if len(near) >= 2:
                verts[n] = tuple(.5*old[n][k]+.5*math.fsum(old[m][k] for m in sorted(near))/len(near) for k in range(3))
    out, white = [], set()
    for q in faces:
        signs = [g[i] for i in q]
        parts = [q]
        if min(signs) < 0 < max(signs) and len(q) == 4:
            k = 0 if signs[0] == 0 == signs[2] else 1 if signs[1] == 0 == signs[3] else None
            if k is not None:                      # a divisa cruza o quad na diagonal
                parts = [(q[k], q[(k+1) % 4], q[(k+2) % 4]), (q[k], q[(k+2) % 4], q[(k+3) % 4])]
        for p in parts:
            if sum(g[i] for i in p) > 0:
                white.add(len(out))
            out.append(p)
    return verts, out, white


def paint(head, white):
    if not white:
        return
    base = head.data.materials[0]
    material = bpy.data.materials.get(NAME) or base.copy()
    material.name = NAME
    material.diffuse_color = WHITE
    if material.use_nodes:
        for node in material.node_tree.nodes:
            if node.type == 'BSDF_PRINCIPLED':
                node.inputs['Base Color'].default_value = WHITE
    head.data.materials.append(material)
    slot = len(head.data.materials)-1
    for i in white:
        head.data.polygons[i].material_index = slot
    print(f'Barriga branca: {len(white)} faces')
