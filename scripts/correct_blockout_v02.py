"""Corrige o blockout V1 e grava a V2. Nunca escreve no arquivo da V1.

blender -b blender/blockout/mascote_blockout_v01.blend --python-exit-code 1 \
        -P scripts/correct_blockout_v02.py

Testado em Blender 4.0.2 e escrito só com chamadas comuns à série 4.x.
"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
sys.dont_write_bytecode = True
import v02_anatomy as A
from v02_field import Sculpt, chain, ell, polygonize, spline

OUT = Path(os.environ.get('V02_OUT', ROOT/'blender/blockout/mascote_blockout_v02.blend'))
ONLY = set(filter(None, os.environ.get('V02_ONLY', '').split(',')))
COARSE = float(os.environ.get('V02_COARSE', 1))
D = bpy.data


def drop(*names):
    for n in names:
        o = D.objects.get(n)
        if o:
            me = o.data
            D.objects.remove(o)
            if me.users == 0:
                D.meshes.remove(me)


def put(name, verts, faces, like):
    """Troca a malha do objeto de mesmo nome ou cria outro na coleção de `like`."""
    ref = D.objects[like]
    group, mat = ref.users_collection[0], ref.data.materials[0]
    drop(name)
    me = D.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    me.update()
    me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    o = D.objects.new(name, me)
    group.objects.link(o)
    return o


JOBS = []


def sculpt(name, field, lo, hi, h, like, mirror=None, relax=3):
    if not ONLY or any(name.startswith(n) for n in ONLY):
        JOBS.append((name, field, lo, hi, h*COARSE, relax, like, mirror))


def solve(i):
    return polygonize(*JOBS[i][1:6])


def run_jobs():
    """Um processo por região no Linux. Em outros sistemas, em sequência."""
    order = range(len(JOBS))
    if sys.platform.startswith('linux') and len(JOBS) > 1:
        with mp.get_context('fork').Pool(min(6, os.cpu_count() or 1)) as pool:
            results = pool.map(solve, order, chunksize=1)
    else:
        results = [solve(i) for i in order]
    for (name, *_, like, mirror), (v, f) in zip(JOBS, results):
        if name.startswith('Cabeça'):  # crista exatamente na cota de 200 mm
            top = max(p[2] for p in v)
            for p in v:
                if p[2] > 190:
                    p[2] += (200-top)*(p[2]-190)/(top-190)
        put(name, v, f, like)
        if mirror:
            put(mirror, [(-x, y, z) for x, y, z in v], [q[::-1] for q in f], like)
        print(f'{name}: {len(v)} vértices', flush=True)


def signed_mesh(name):
    """Distância com sinal à superfície avaliada de um objeto da V1."""
    o = D.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = o.to_mesh()
    tree = BVHTree.FromPolygons([v.co.copy() for v in me.vertices],
                                [tuple(p.vertices) for p in me.polygons])
    o.to_mesh_clear()

    def f(x, y, z):
        p = Vector((x, y, z))
        co, n, _, dist = tree.find_nearest(p)
        return dist if (p-co).dot(n) >= 0 else -dist
    return f


def tail():
    import math
    rows = spline([(*p, w, h) for p, w, h in A.TAIL], 3)
    rings, u = [], Vector((1, 0, 0))
    n = 24
    for i, r in enumerate(rows):
        t = (Vector(rows[min(i+1, len(rows)-1)][:3])-Vector(rows[max(i-1, 0)][:3])).normalized()
        u = (u-t*u.dot(t)).normalized()
        w = t.cross(u)
        rings.append([tuple(Vector(r[:3])+r[3]*math.cos(a)*u+r[4]*math.sin(a)*w)
                      for a in (2*math.pi*j/n for j in range(n))])
    faces = [tuple(reversed(range(n)))]
    for k in range(len(rings)-1):
        for i in range(n):
            j = (i+1) % n
            faces.append((k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i))
    faces.append(tuple(range((len(rings)-1)*n, len(rings)*n)))
    o = put('Cauda', [v for r in rings for v in r], faces, 'Cauda' if 'Cauda' in D.objects else 'Perna D')
    m = o.modifiers.new('Interpolação da malha-base', 'SUBSURF')
    m.levels = m.render_levels = 2


def shorts():
    """Reaproveita a malha da V1 e ergue o tecido em torno da raiz da cauda."""
    f = Sculpt()
    f.add(signed_mesh('Shorts • pelve e coxas'))
    rows = [(*p, max(w, h)+.9) for p, w, h in A.TAIL[:4]]
    a, b = Vector(A.TAIL[2][0]), Vector(A.TAIL[3][0])
    axis = (b-a).normalized()
    end = a-axis*1.5
    root = Sculpt()
    root.add(chain(rows, 5))
    root.keep(lambda x, y, z: (Vector((x, y, z))-end).dot(axis), .8)
    # Glúteos: a pelve recebe a raiz em vez de terminar num plano.
    for sx in (-1, 1):
        f.add(ell((sx*12, -8.6, 83), (12.5, 11, 11.5)), 5)
    f.add(root, 7)
    # O cós continua onde estava: nada do volume novo passa de Z = 99.
    f.keep(lambda x, y, z: z-99, .6)
    return f


print('Origem:', D.filepath)
assert Path(D.filepath).name == 'mascote_blockout_v01.blend', 'Abra a V1 antes de rodar'
assert OUT.name != 'mascote_blockout_v01.blend'

sculpt('Shorts • pelve e coxas', shorts(), (-32, -40, 60), (32, 22, 101), .9, 'Shorts • pelve e coxas')
sculpt('Cabeça • focinho e mandíbula', A.head(), (-23, -28, 139), (23, 38, 202), .65,
       'Cabeça • focinho e mandíbula', relax=9)
sculpt('Olho D', A.eye(), (4, 9, 172), (17, 22, 185), .4, 'Olho D', 'Olho E')
sculpt('Braço D', A.arm(), (26, -18, 84), (56, 16, 152), .62, 'Braço D', 'Braço E')
sculpt('Punho fechado D', A.fist(), (30, -4, 72), (54, 24, 103), .5, 'Punho fechado D', 'Punho fechado E')
sculpt('Camisa • caixa torácica', A.shirt(), (-50, -28, 92), (50, 26, 172), .9, 'Camisa • caixa torácica')
t0 = time.time()
run_jobs()
print(f'Malhas em {time.time()-t0:.1f} s')
if not ONLY or 'Cauda' in ONLY:
    tail()
# Volumes que eram peças soltas na V1 e agora pertencem às malhas contínuas.
drop('Pescoço', 'Crista', 'Supercílio D', 'Supercílio E', 'Pupila D', 'Pupila E', 'Narina D',
     'Narina E', 'Manga D', 'Manga E', 'Polegar D', 'Polegar E')

bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(OUT), compress=True)
print('Gravado:', OUT)
