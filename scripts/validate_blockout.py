# SUBSTITUÍDO (histórico, só para a V1). Atual: scripts/validate_blockout_v02.py para a V2 e
# scripts/es03/validate_kit.py para o kit. Ver docs/reverse_engineering/HANDOFF_G2.md.
"""Run on the saved BLEND with blender -b <file> -P scripts/validate_blockout.py."""
import math
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

root = Path(__file__).resolve().parents[1]
scene = bpy.context.scene
graph = bpy.context.evaluated_depsgraph_get()
records = {}
for obj in scene.objects:
    if obj.type != 'MESH':
        continue
    evaluated = obj.evaluated_get(graph)
    data = evaluated.to_mesh()
    vertices = [evaluated.matrix_world @ v.co for v in data.vertices]
    faces = [tuple(f.vertices) for f in data.polygons]
    tree = BVHTree.FromPolygons(vertices, faces)
    records[obj.name] = (vertices, len(faces), tree)
    evaluated.to_mesh_clear()


def points(names):
    return [v for name in names for v in records[name][0]]


def bounds(vertices):
    return [(min(v[i] for v in vertices), max(v[i] for v in vertices)) for i in range(3)]


def extent(names, axis):
    lo, hi = bounds(points(names))[axis]
    return hi-lo


def xyz(p):
    return ', '.join(f'{c:.2f}' for c in p)


def mirror_error(left, right):
    vertices, _, _ = records[left]
    other = records[right][2]
    return max(other.find_nearest(Vector((-v.x,v.y,v.z)))[3] for v in vertices)


def closest(a,b):
    va,_,ta = records[a]
    vb,_,tb = records[b]
    if ta.overlap(tb):
        return 0
    return min(min(tb.find_nearest(v)[3] for v in va),
               min(ta.find_nearest(v)[3] for v in vb))


head = ['Cabeça • focinho e mandíbula','Crista']
all_points = points(records)
limits = bounds(all_points)
model = [n for n in records if n!='Escudo']
checks = [
 ('Altura total',extent(records,2),199.5,200.5),
 ('Base',extent(['Escudo'],2),11.9,12.1),
 ('Personagem',extent(model,2),187.5,188.5),
 ('Altura cabeça e crista',extent(head,2),48,53),
 ('Largura cabeça',extent(head,0),36,43),
 ('Profundidade cabeça',extent(head,1),52,66),
 ('Largura ombros com mangas',extent(['Camisa • caixa torácica','Manga D','Manga E'],0),86,94),
 ('Largura braços com punhos',extent(['Braço D','Braço E','Punho fechado D','Punho fechado E'],0),104,108),
]
lines=['# Validação geométrica do blockout V1','',
       'Medições em milímetros sobre a geometria avaliada no arquivo Blender salvo, após modificadores. A faixa de 104–108 mm operacionaliza o marco frontal aproximado de 106 mm.','',
       '| Grandeza | Medida | Faixa de trabalho | Resultado |','| --- | ---: | --- | --- |']
for label,val,lo,hi in checks:
    lines.append(f'| {label} | {val:.2f} | {lo:g}–{hi:g} | {"Dentro" if lo<=val<=hi else "Revisar"} |')
lines += ['', '## Inventário e limites','',
          f'{len(scene.objects)} objetos de cena, incluindo {len(records)} malhas, '
          f'{sum(o.type=="CAMERA" for o in scene.objects)} câmeras e '
          f'{sum(o.type=="LIGHT" for o in scene.objects)} luzes. '
          f'{sum(len(v[0]) for v in records.values())} vértices e '
          f'{sum(v[1] for v in records.values())} faces avaliados. '
          f'Malhas de controle: {sum(len(o.data.vertices) for o in scene.objects if o.type=="MESH")} vértices e '
          f'{sum(len(o.data.polygons) for o in scene.objects if o.type=="MESH")} faces.',
          '',f'Limites XYZ mínimos ({xyz([a for a,b in limits])}) e máximos ({xyz([b for a,b in limits])}).',
          '', '## Marcos na superfície','',
          'Para extremos com empate, consta um dos vértices extremos. A linha central da raiz caudal e os centros articulares são guias construtivos, indicados separadamente.',
          '', '| Marco | XYZ (mm) |', '| --- | --- |']
for label,name,axis,direction in [
    ('Topo','Crista',2,1),('Ponta anterior do focinho','Cabeça • focinho e mandíbula',1,1),
    ('Queixo inferior','Cabeça • focinho e mandíbula',2,-1),('Olho direito, ponto anterior','Olho D',1,1),
    ('Ombro direito externo','Manga D',0,1),('Bainha inferior da camisa','Camisa • caixa torácica',2,-1),
    ('Punho esquerdo inferior','Punho fechado E',2,-1),('Bainha inferior dos shorts','Shorts • pelve e coxas',2,-1),
    ('Ponto inferior do arco caudal','Cauda',2,-1),('Extremo posterior da cauda','Cauda',1,-1)]:
    p=max(records[name][0],key=lambda v:v[axis]*direction)
    lines.append(f'| {label} | {xyz(p)} |')

tip=max((v for v in records['Cauda'][0] if v.x < -43),key=lambda v:v.z)
lines += [f'| Retorno da ponta caudal | {xyz(tip)} |','',
          'Guias de construção aproximados, antes da interpolação: cotovelos (±43, −3, 114), joelhos (±21, 2, 57), tornozelos (±26, 0, 28), raiz da cauda (0, −12, 97). O centro da primeira seção caudal entra na pelve. A porção visível emerge mais atrás.',
          '', '## Apoios, simetria e distância da cauda','']
for side in ['D','E']:
    verts=records['Chuteira '+side][0]
    low=min(v.z for v in verts)
    contact=[v for v in verts if v.z<low+.02]
    center=sum(contact,Vector((0,0,0)))/len(contact)
    missed=0
    for v in contact:
        hit=records['Escudo'][2].ray_cast(Vector((v.x,v.y,14)),Vector((0,0,-1)))[0]
        missed += int(hit is None or abs(hit.z-low)>.03)
    lines.append(f'- Sola {side}: Z mínimo {low:.3f}, centro amostral do apoio ({xyz(center)}), '
                 f'{len(contact)-missed}/{len(contact)} amostras com topo da base sob a sola a até 0,03 mm.')
for part in ['Manga','Braço','Punho fechado','Perna','Chuteira','Olho']:
    error=mirror_error(part+' D',part+' E')
    lines.append(f'- {part}: desvio máximo por vértice espelhado à superfície oposta {error:.4f} mm.')
gaps={n:closest('Cauda',n) for n in records if n.startswith(('Perna ','Meião ','Chuteira '))}
near=min(gaps,key=gaps.get)
lines += [f'- Menor distância cauda–membro inferior: **{gaps[near]:.2f} mm**, junto a {near}. '
          'Teste de interseção entre triângulos seguido de amostragem bidirecional vértice–superfície. '
          'A distância positiva é uma estimativa superior do mínimo contínuo; a pelve e os shorts, onde fica a implantação, são excluídos.',
          '', '## Alcance','',
          'Cotas e contagens são verificações digitais. A tabela registra separadamente as divergências numéricas. '
          'A comparação visual e o Gate G1 constam em [anatomy_issues.md](anatomy_issues.md). '
          'Estanqueidade, resistência, centro de massa com preenchimento real, ajuste mecânico e impressão permanecem sem verificação nesta etapa.']
(root/'reports').mkdir(exist_ok=True)
(root/'reports/blockout_validation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
