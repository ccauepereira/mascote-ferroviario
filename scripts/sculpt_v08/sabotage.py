"""Estraga a V8 de propósito, uma coisa por vez: cada conferência tem de reprovar o seu caso.

blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v08/sabotage.py

V08_IN troca o BLEND. Nada é salvo no repositório. Sai com erro se alguma sabotagem passar.
"""
import copy
import json
import math
import os
import sys
import tempfile
from pathlib import Path

import bpy
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sculpt_v07'), str(HERE.parent/'sculpt_v06'), str(HERE.parent)]
import checks as C  # noqa: E402
import details  # noqa: E402
import pieces  # noqa: E402

V8 = Path(os.environ.get('V08_IN', C.CANON)).resolve()
cat = details.Catalog()
old, fp_old, _ = C.load(C.V72)
new, fp_new, _ = C.load(V8)
results = []


def expect(name, result, clean=None):
    """A sabotagem vale quando reprova e, sem ela, a mesma conferência passava."""
    ok = bool(result.bad) and not (clean is not None and clean.bad)
    results.append(ok)
    print(f'SABOTAGEM {name}: {"reprovada" if ok else "PASSOU SEM SER VISTA"}'
          f'{" · "+result.bad[0] if result.bad else ""}{" · sem sabotagem já reprovava: "+clean.bad[0] if clean and clean.bad else ""}')


def changed(name, move):
    """Cópia da cena com os vértices de um objeto passados por `move`."""
    verts, faces = new[name]
    return {**new, name: ([move(v) for v in verts], faces)}


def smoothed(name, passes):
    verts, faces = new[name]
    near = [set() for _ in verts]
    for f in faces:
        for a, b in zip(f, f[1:]+f[:1]):
            near[a].add(b)
            near[b].add(a)
    vs = [Vector(v) for v in verts]
    for _ in range(passes):
        vs = [sum((vs[j] for j in near[i]), Vector())/len(near[i]) if near[i] else vs[i] for i in range(len(vs))]
    return {**new, name: (vs, faces)}


# 1. mão em luva: o punho da V7.2, com os dedos fundidos, no lugar da mão
arm, faces = old['Braço D']
keep = [f for f in faces if all(arm[i].z < 101 for i in f)]
index = {i: n for n, i in enumerate(sorted({i for f in keep for i in f}))}
glove = ([arm[i] for i in sorted(index)], [tuple(index[i] for i in f) for f in keep])
expect('mão em luva (punho da V7.2)', C.hands({**new, 'Mão D': glove, 'Mão E': glove}, cat, joined=False))

# 2. mão furada: faltam faces, a união com o braço deixa de fechar
verts, faces = new['Mão D']
holed = {**new, 'Mão D': (verts, faces[60:])}
expect('mão furada', C.hands(holed, cat), C.hands(new, cat))

# 3. listra: ondulação de 0,03 mm a cada 1 mm no braço
center = pieces.axis(pieces.ARM)


def ripple(v):
    cx, cy = center(v.z)
    radial = Vector((v.x-cx, v.y-cy, 0)).normalized()
    return v+radial*(.03*math.sin(2*math.pi*v.z))


expect('listra de 0,03 mm no braço', C.ripple(changed('Braço D', ripple)), C.ripple(new))

# 4. veias e sulcos apagados por alisamento
flat = smoothed('Braço D', 12)
arm_only = details.Catalog(phase='B')
import measures  # noqa: E402


def arm_reliefs(scene):
    return C.judge_reliefs(measures.reliefs(arm_only, 'arm', *scene['Braço D'], center, ['right_arm']), cat)


expect('braço alisado (veias apagadas)', arm_reliefs(flat), arm_reliefs(new))

# 5. nadadeira afinada
p = cat.p('B4')
angle = math.radians(p['angle_deg'])
across = Vector((-math.sin(angle), math.cos(angle), 0))


def thin(v):
    if not p['base_z'][0] <= v.z <= p['tip']['z']+1:
        return v
    cx, cy = center(v.z)
    rel = Vector((v.x-cx, v.y-cy, 0))
    turn = math.atan2(rel.y, rel.x)-angle
    if abs(math.atan2(math.sin(turn), math.cos(turn))) > math.radians(20):
        return v
    return v-across*(rel.dot(across)*.6)


expect('nadadeira afinada', C.fin(changed('Braço D', thin), cat), C.fin(new, cat))

# 6. interface congelada deslocada no contrato, e contrato mexido
doc = json.loads(C.CONTRACT.read_text(encoding='utf-8'))
moved = copy.deepcopy(doc)
item = next(i for i in moved['interfaces'] if i['interface_id'] == 'right_arm')
item['position_mm'][2] += .5
tmp = Path(tempfile.mkdtemp(prefix='v08s_'))/'body_interfaces.json'
tmp.write_text(json.dumps(moved, ensure_ascii=False), encoding='utf-8')
expect('interface do braço 0,5 mm fora', C.contract(new, tmp), C.contract(new))
expect('contrato congelado editado', C.protected(fp_old, fp_new, tmp), C.protected(fp_old, fp_new))

# 7. objeto protegido mexido (o olho)
C.load(V8)
bpy.data.objects['Olho D'].location.x += .2
bpy.context.view_layer.update()
expect('olho deslocado 0,2 mm', C.protected(fp_old, C.V['fingerprint']()), C.protected(fp_old, fp_new))

print(f'SABOTAGENS: {sum(results)} de {len(results)} reprovadas')
sys.exit(not all(results))
