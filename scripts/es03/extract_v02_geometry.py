"""Extrai medidas e marcos 3D da V2 sem salvar o BLEND.

blender -b blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 \
        -P scripts/es03/extract_v02_geometry.py
"""
import csv
import math
import subprocess
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
BLEND = 'blender/blockout/mascote_blockout_v02.blend'
assert Path(bpy.data.filepath).resolve() == ROOT/BLEND, 'Abrir a V2 do repositório'
COMMIT = '812f71ffd2e275344a384452138a84ad244769be'
BLOB = subprocess.run(['git', 'hash-object', BLEND], cwd=ROOT, capture_output=True,
                      text=True, check=True).stdout.strip()
graph = bpy.context.evaluated_depsgraph_get()
V = {}
for o in bpy.context.scene.objects:
    if o.type == 'MESH':
        e = o.evaluated_get(graph)
        me = e.to_mesh()
        V[o.name] = [e.matrix_world @ v.co for v in me.vertices]
        e.to_mesh_clear()
HEAD, SHIRT, SHORTS = 'Cabeça • focinho e mandíbula', 'Camisa • caixa torácica', 'Shorts • pelve e coxas'
H, SH, SO = V[HEAD], V[SHIRT], V[SHORTS]


def pts(*names):
    return [v for n in names for v in V[n]]


def lo(vs, a):
    return min(v[a] for v in vs)


def hi(vs, a):
    return max(v[a] for v in vs)


def size(vs, a):
    return hi(vs, a)-lo(vs, a)


def band(vs, z, half=.8):
    return [v for v in vs if abs(v.z-z) <= half]


def center(vs):
    return Vector((lo(vs, 0)+hi(vs, 0), lo(vs, 1)+hi(vs, 1), lo(vs, 2)+hi(vs, 2)))/2


SOLE, FIGURE = 12.0, hi(pts(*V), 2)-12.0
snout = max(H, key=lambda v: v.y)
chin = min((v for v in H if v.y > 12), key=lambda v: v.z)
skull = max((v for v in H if 0 < v.y < 10 and abs(v.x) < 1.5), key=lambda v: v.z)
fin = max(H, key=lambda v: v.z)
neck = min(band(H, 167, 1.5), key=lambda v: v.y)
eye = center(V['Olho D'])
tail = V['Cauda']
tip = max((v for v in tail if v.x < -43), key=lambda v: v.z)
shoes_d = V['Chuteira D']
fist = V['Punho fechado D']

M = {  # metric_id: (region, valor mm, método, source_type)
    'M-HEAD-HEIGHT': ('HEAD-CRANIUM', fin.z-chin.z, 'topo da crista menos queixo (y>12)', 'blender_measurement'),
    'M-HEAD-WIDTH': ('HEAD-CRANIUM', size([v for v in H if v.z > 163], 0), 'extensão X da cabeça acima de Z=163', 'blender_measurement'),
    'M-FIN-ABOVE-SKULL': ('HEAD-FIN', fin.z-skull.z, 'topo da crista menos topo do crânio no plano médio (0<y<10)', 'blender_measurement'),
    'M-EYE-SPACING': ('HEAD-EYE', 2*abs(eye.x), 'centros das caixas envolventes dos olhos', 'blender_measurement'),
    'M-EYE-HEIGHT': ('HEAD-EYE', eye.z-SOLE, 'centro do olho até o plano das solas', 'blender_measurement'),
    'M-SNOUT-HEIGHT': ('HEAD-SNOUT', snout.z-SOLE, 'vértice de Y máximo até as solas', 'blender_measurement'),
    'M-CHIN-HEIGHT': ('HEAD-JAW', chin.z-SOLE, 'queixo (y>12) até as solas', 'blender_measurement'),
    'M-JAW-SETBACK': ('HEAD-JAW', snout.y-max(v.y for v in H if 148 <= v.z <= 156), 'Y do focinho menos Y máximo da mandíbula entre Z 148 e 156', 'blender_measurement'),
    'M-MOUTH-WIDTH': ('HEAD-JAW', 2*15.8, 'parâmetro das curvas LIP_UPPER/LIP_LOWER em scripts/v02_anatomy.py', 'design_target'),
    'M-HEAD-DEPTH': ('HEAD-CRANIUM', snout.y-neck.y, 'Y do focinho menos Y da nuca em Z=167', 'blender_measurement'),
    'M-SHOULDER-WIDTH': ('ARM-SHOULDER', size(SH, 0), 'extensão X da camisa', 'blender_measurement'),
    'M-ARM-WIDTH': ('ARM-FOREARM', size(pts('Braço D', 'Braço E', 'Punho fechado D', 'Punho fechado E'), 0), 'extensão X de braços e punhos', 'blender_measurement'),
    'M-WAIST-WIDTH': ('CLOTH-SHIRT', size(band(SH, 99), 0), 'extensão X da camisa em Z=99±0,8', 'blender_measurement'),
    'M-WAIST-HEIGHT': ('CLOTH-SHORTS', hi(SO, 2)-SOLE, 'topo do short até as solas', 'blender_measurement'),
    'M-SHORTS-HEM-WIDTH': ('CLOTH-SHORTS', size([v for v in SO if v.z < 72 and v.y > -16], 0), 'extensão X do short abaixo de Z=72, excluída a raiz da cauda', 'blender_measurement'),
    'M-SHORTS-HEM-HEIGHT': ('CLOTH-SHORTS', lo(SO, 2)-SOLE, 'ponto baixo do short até as solas', 'blender_measurement'),
    'M-SOCKTOP-HEIGHT': ('CLOTH-SOCKS', hi(V['Meião D'], 2)-SOLE, 'topo do meião até as solas', 'blender_measurement'),
    'M-SOCKS-WIDTH': ('CLOTH-SOCKS', size(pts('Meião D', 'Meião E'), 0), 'extensão X dos dois meiões', 'blender_measurement'),
    'M-FIST-BOTTOM': ('HAND', lo(fist, 2)-SOLE, 'base do punho até as solas', 'blender_measurement'),
    'M-FIST-WIDTH': ('HAND', size(fist, 0), 'extensão X do punho D', 'blender_measurement'),
    'M-FIST-HEIGHT': ('HAND', size(fist, 2), 'extensão Z do punho D, inclui o trecho de punho sob o antebraço', 'blender_measurement'),
    'M-SHOE-OUTER': ('CLEAT', size(pts('Chuteira D', 'Chuteira E'), 0), 'extensão X das duas chuteiras', 'blender_measurement'),
    'M-SHOE-SPACING': ('CLEAT', 2*center(shoes_d).x, 'distância entre centros das chuteiras', 'blender_measurement'),
    'M-SHOE-WIDTH': ('CLEAT', size(shoes_d, 0), 'extensão X de uma chuteira', 'blender_measurement'),
    'M-SHOE-LENGTH': ('CLEAT', size(shoes_d, 1), 'extensão Y de uma chuteira', 'blender_measurement'),
    'M-CHEST-DEPTH': ('TORSO-CHEST', size(SH, 1), 'extensão Y da camisa', 'blender_measurement'),
    'M-SNOUT-BEYOND-CHEST': ('HEAD-SNOUT', snout.y-hi(SH, 1), 'Y do focinho menos Y máximo da camisa', 'blender_measurement'),
    'M-TAIL-LATERAL': ('TAIL', -lo(tail, 0), 'X máximo da cauda a partir do plano sagital', 'blender_measurement'),
    'M-TAIL-TIP-HEIGHT': ('TAIL', tip.z-SOLE, 'ponta do gancho até as solas', 'blender_measurement'),
    'M-TAIL-LOW-HEIGHT': ('TAIL', lo(tail, 2)-SOLE, 'ponto inferior da cauda até as solas', 'blender_measurement'),
    'M-TAIL-REACH': ('TAIL', snout.y-lo(tail, 1), 'focinho até o extremo posterior da cauda em Y', 'blender_measurement'),
}


def write(name, header, rows):
    with open(ROOT/'engineering/measurements'/name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


write('v02_measurements.csv',
      ['metric_id', 'region_id', 'value', 'unit', 'source_type', 'method', 'source_commit', 'blend_blob', 'tool_version'],
      [[k, r, f'{val:.2f}', 'mm', st, m, COMMIT, BLOB, 'Blender '+bpy.app.version_string]
       for k, (r, val, m, st) in M.items()])


def ring(i, n=24):
    d = bpy.data.objects['Cauda'].data.vertices
    return sum((d[j].co for j in range(i*n, (i+1)*n)), Vector())/n


def section(name, z):
    return center(band(V[name], z, 1.0))


rings = len(bpy.data.objects['Cauda'].data.vertices)//24
L = []


def mark(i, region, p, method, st='blender_measurement', conf='high'):
    xyz = ['' if c is None else f'{c:.2f}' for c in p]
    L.append([i, region, 'blender_v02_mm', *xyz, 'mm', st, BLEND, COMMIT, method, conf,
              'inspection/blockout_v02/'])


mark('HEAD-FIN-001', 'HEAD-FIN', fin, 'vértice de Z máximo')
mark('HEAD-CRANIUM-001', 'HEAD-CRANIUM', skull, 'vértice mais alto no plano médio, 0<y<10')
mark('HEAD-SNOUT-001', 'HEAD-SNOUT', snout, 'vértice de Y máximo')
mark('HEAD-CHIN-001', 'HEAD-JAW', chin, 'vértice de Z mínimo com y>12')
mark('NECK-BACK-101', 'NECK', neck, 'vértice de Y mínimo em Z=167')
for n, i in (('D', 1), ('E', 2)):
    mark(f'HEAD-EYE-00{i}', 'HEAD-EYE', center(V['Olho '+n]), 'centro da caixa envolvente do olho')
for s, i in ((1, 1), (-1, 2)):
    mark(f'HEAD-BROW-00{i}', 'HEAD-BROW', (14*s, 7, 184.2), 'extremo da cadeia do supercílio em v02_anatomy.py', 'design_target', 'medium')
    mark(f'HEAD-MOUTH-00{i}', 'HEAD-JAW', (15.8*s, None, 173.5), 'fim das curvas de lábio; Y não determinado', 'design_target', 'medium')
    mark(f'ARM-SHOULDER-00{i}', 'ARM-SHOULDER', (35.6*s, -3, 141), 'centro do elipsoide do deltoide em v02_anatomy.py', 'design_target', 'medium')
for n, i in (('D', 1), ('E', 2)):
    mark(f'ARM-ELBOW-00{i}', 'ARM-UPPER', section('Braço '+n, 112), 'centro da seção do braço em Z=112', conf='medium')
    mark(f'ARM-WRIST-00{i}', 'ARM-FOREARM', section('Braço '+n, 93), 'centro da seção do braço em Z=93', conf='medium')
    mark(f'HAND-CENTER-00{i}', 'HAND', center(V['Punho fechado '+n]), 'centro da caixa envolvente do punho')
    mark(f'LEG-KNEE-00{i}', 'LEG-KNEE', section('Perna '+n, 57), 'centro da seção da perna em Z=57; guia construtivo, sem relevo de joelho', conf='medium')
    mark(f'LEG-ANKLE-00{i}', 'LEG-CALF', section('Meião '+n, 28), 'centro da seção do meião em Z=28', conf='medium')
mark('TAIL-ROOT-001', 'TAIL', ring(0), 'centro do primeiro anel da malha de controle (dentro da pelve)')
mark('TAIL-TIP-001', 'TAIL', ring(rings-1), 'centro do último anel da malha de controle')
mark('TAIL-LOW-001', 'TAIL', min(tail, key=lambda v: v.z), 'vértice de Z mínimo')
write('landmarks.csv', ['landmark_id', 'region_id', 'coordinate_system', 'x', 'y', 'z', 'unit', 'source_type',
                        'source_ref', 'source_commit', 'method', 'confidence', 'evidence'], L)
print(f'ES03: {len(M)} medidas, {len(L)} marcos 3D, blob {BLOB[:10]}, figura {FIGURE:.2f} mm')
