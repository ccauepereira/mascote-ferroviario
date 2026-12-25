"""Constrói chuteiras e meiões da PARTS-01 a partir das interfaces congeladas.

python3 scripts/parts_01/surfaces.py sock <pasta> e shoe <pasta>   (superfícies, podem rodar em paralelo)
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/build.py -- <pasta> [--out arquivo.blend]

Só cria objetos novos: nenhum .blend do corpo é aberto. O meião é cortado por planos exatos e a boca da
chuteira é a diferença com a malha do próprio meião, por isso as duas peças se encostam sem sobreposição.
"""
import pickle
import sys
import time
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C
import shapes as F

ARGS = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
CACHE = Path(ARGS[0]).resolve()
OUT = Path(ARGS[ARGS.index('--out')+1]).resolve() if '--out' in ARGS else C.BLEND
COLORS = {'preto': (.012, .012, .013, 1), 'branco': (.82, .82, .82, 1), 'vermelho': (.75, .01, .015, 1)}
START = time.time()
load = lambda name: pickle.loads((CACHE/f'{name}.pkl').read_bytes())
say = lambda *a: print(f'{time.time()-START:6.1f} s', *a, flush=True)


def to_bm(verts, faces):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bm.normal_update()
    return bm


def slice_at(bm, point, normal, keep=None, dist=1e-5):
    """Corta no plano. keep=1 guarda o lado da normal, −1 o oposto, None só marca a linha; fecha a face aberta."""
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=dist, plane_co=point, plane_no=normal,
                           clear_inner=keep == 1, clear_outer=keep == -1)
    if keep:
        rim = [e for e in bm.edges if len(e.link_faces) == 1]
        new = bmesh.ops.holes_fill(bm, edges=rim, sides=0)['faces']
        if not new:
            raise SystemExit('corte sem tampa')
        bmesh.ops.triangulate(bm, faces=new)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])


def finish(name, bm, color):
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges[:])
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    mat = bpy.data.materials.get('PLA '+color)
    if not mat:
        mat = bpy.data.materials.new('PLA '+color)
        mat.diffuse_color = COLORS[color]
        mat.use_nodes = True
        node = mat.node_tree.nodes['Principled BSDF']
        node.inputs['Base Color'].default_value = COLORS[color]
        node.inputs['Roughness'].default_value = .5
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    say(name, len(mesh.vertices), 'vértices')
    return obj


def make_sock():
    verts, faces = load('sock')
    top, n = Vector(F.TOP['position_mm']), Vector(F.TOP['normal_vector']).normalized()
    for v in verts:                          # a face de cima fica exatamente no plano do contrato
        d = (Vector(v)-top).dot(n)
        if abs(d) < .06:
            v[:] = Vector(v)-d*n
    bm = to_bm(verts, faces)
    slice_at(bm, (0, 0, F.ANKLE['position_mm'][2]), (0, 0, 1), 1)
    planes = [s+e for s in F.STRIPES for e in (-F.GROOVE/2, 0, F.GROOVE/2)]
    for v in bm.verts:                       # vértice quase no plano passa para o plano, senão o corte o ignora
        d = -(v.co-top).dot(n)
        for s in planes:
            if abs(d-s) < .004:
                v.co += (d-s)*n
    for s in F.STRIPES:                      # sulco de divisa em V, 0,3 × 0,3 mm
        for e in (-F.GROOVE/2, F.GROOVE/2):
            slice_at(bm, top-(s+e)*n, n)
        slice_at(bm, top-s*n, n)
        bm.normal_update()
        move = {}
        for v in bm.verts:                   # todo vértice da faixa desce conforme a distância ao fundo do V
            off = -(v.co-top).dot(n)-s
            if abs(off) < F.GROOVE/2-1e-4:
                deep = F.GROOVE*(1-abs(off)/(F.GROOVE/2)) if abs(off) > 1e-4 else F.GROOVE
                move[v] = (v.normal-v.normal.dot(n)*n).normalized()*deep, off if abs(off) > 1e-4 else 0
        for v, (d, off) in move.items():
            v.co -= d
            v.co -= ((v.co-top).dot(n)+s+off)*n
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.normal_update()
    return bm, top, n


def bands(bm, top, n):
    """Sólidos de cor: fatias inteiras entre os planos de divisa."""
    cuts = [0, *F.STRIPES, None]
    out = {'branco': [], 'preto': [], 'vermelho': []}
    for color, a, b in zip(('branco', 'preto', 'branco', 'vermelho', 'branco'), cuts, cuts[1:]):
        part = bm.copy()
        if a:
            slice_at(part, top-a*n, n, -1, 3e-4)
        if b:
            slice_at(part, top-b*n, n, 1, 3e-4)
        out[color].append(part)
    for color, parts in out.items():
        joined = bmesh.new()
        for p in parts:
            tmp = bpy.data.meshes.new('tmp')
            p.to_mesh(tmp)
            joined.from_mesh(tmp)
            bpy.data.meshes.remove(tmp)
            p.free()
        out[color] = joined
    return out


def make_shoe(sock):
    verts, faces = load('shoe')
    say('chuteira: campo', len(verts))
    bm = to_bm(verts, faces)
    slice_at(bm, (0, 0, F.SOLE-F.SEAT), (0, 0, 1), 1)
    a, b = finish('tmp_chuteira', bm, 'preto'), finish('tmp_meiao', sock.copy(), 'branco')
    m = a.modifiers.new('boca', 'BOOLEAN')
    m.object, m.operation, m.solver = b, 'DIFFERENCE', 'EXACT'
    mesh = a.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    # restos soltos do corte (ficam fora da casca principal)
    seen, islands = set(), []
    for v in bm.verts:
        if v in seen:
            continue
        stack, isle = [v], []
        seen.add(v)
        while stack:
            q = stack.pop()
            isle.append(q)
            for e in q.link_edges:
                o = e.other_vert(q)
                if o not in seen:
                    seen.add(o)
                    stack.append(o)
        islands.append(isle)
    islands.sort(key=len)
    if len(islands) > 1:
        say('ilhas descartadas:', [len(i) for i in islands[:-1]])
        bmesh.ops.delete(bm, geom=[v for i in islands[:-1] for v in i], context='VERTS')
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    for o in (a, b):
        data = o.data
        bpy.data.objects.remove(o)
        bpy.data.meshes.remove(data)
    return bm


def both_sides(name, bm, color):
    for tag, (_, s) in C.SIDES.items():
        copy = bm.copy()
        if s < 0:
            for v in copy.verts:
                v.co.x = -v.co.x
            bmesh.ops.reverse_faces(copy, faces=copy.faces[:])
        finish(name.format(tag), copy, color)
        copy.free()


if __name__ == '__main__':
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
        for item in list(block):
            block.remove(item)
    unit = bpy.context.scene.unit_settings
    unit.system, unit.scale_length, unit.length_unit = 'METRIC', .001, 'MILLIMETERS'
    sock, top, n = make_sock()
    say('meião pronto')
    both_sides('chuteira_{}_preto', make_shoe(sock), 'preto')
    for color, bm in bands(sock, top, n).items():
        both_sides('meiao_{}_'+color, bm, color)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT), compress=True)
    say('gravado', OUT.name)
