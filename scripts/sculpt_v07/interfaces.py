"""Mede as interfaces anatômicas na malha da V7 e grava o contrato.

python3 scripts/sculpt_v07/interfaces.py <v7.pkl> <commit da geometria> [destino.json]

O pickle sai de export.py. Nada aqui é escolhido como folga ou conector: cada interface é um plano,
um sistema de eixos e a seção medida da peça. Grava também engineering/measurements/v07_objects.csv.
"""
import csv
import json
import math
import pickle
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import body  # noqa: E402
import sections as S  # noqa: E402
from protected_blend import git_blob  # noqa: E402
from v02_field import spline  # noqa: E402

ROOT = HERE.parents[1]
BLEND = 'blender/blockout/mascote_sculpt_v07.blend'
CONTRACT = 'engineering/interfaces/body_interfaces_v1_0_0.json'
OBJECTS = 'engineering/measurements/v07_objects.csv'
HEAD, SHIRT, SHORTS = 'Cabeça • focinho e mandíbula', 'Camisa • caixa torácica', 'Shorts • pelve e coxas'
SIDES = {'right': ('D', 1), 'left': ('E', -1)}
FIELDS = {'Meião': body.sock, 'Chuteira': body.shoe, 'Braço': body.arm, 'Cauda': body.tail, SHIRT: body.shirt, SHORTS: body.shorts}
r = lambda v, n=3: [round(c, n)+0.0 for c in v]


def drift(source, points):
    """Maior distância da malha à receita nos pontos medidos: o erro da discretização."""
    key = source[:-2] if source[-2:] in (' D', ' E') else source
    f = FIELDS[key]()
    return max(abs(f(abs(x) if key != 'Cauda' else x, y, z)) for x, y, z in points)


def planar(meshes, spec, source, plane, normal, offset=0.0, residual=0.0, seed=None):
    """Interface plana. `offset` é o recuo da seção medida para dentro da peça, contra a normal."""
    u, v, n = S.frame(normal)
    at = S.along(plane, (-offset, n))
    loop = S.section(*meshes[source], at, n, seed)
    pts = S.flat(loop, at, u, v)
    area, c = S.area_center(pts)
    origin = S.along(plane, (c[0], u), (c[1], v))
    few, around = S.resample([(a-c[0], b-c[1]) for a, b in pts])
    us, vs = [p[0] for p in pts], [p[1] for p in pts]
    error = math.hypot(drift(source, loop), S.chord_error([(a-c[0], b-c[1]) for a, b in pts], few))
    shape = {'kind': 'planar_polygon', 'section_offset_mm': round(offset, 3), 'points_uv_mm': [r(p) for p in few]}
    size = {'width_u': round(max(us)-min(us), 2), 'width_v': round(max(vs)-min(vs), 2), 'area_mm2': round(area, 1), 'perimeter': round(around, 1)}
    return record(spec, source, origin, (u, v, n), shape, size, error, residual)


def record(spec, source, origin, axes, shape, size, error, residual):
    name, owner, needs, method = spec
    u, v, n = axes
    return {'interface_id': name, 'owner_region': owner, 'dependent_components': needs, 'coordinate_frame': 'global',
            'position_mm': r(origin), 'normal_vector': r(n, 6), 'tangent_reference': r(u, 6), 'bitangent_vector': r(v, 6),
            'cross_section': shape, 'nominal_dimensions_mm': size, 'measurement_method': method,
            'measurement_uncertainty_mm': round(max(.05, error), 2), 'plane_fit_residual_mm': round(residual, 2),
            'project_tolerance_status': 'pending', 'manufacturing_clearance_status': 'pending',
            'source_object': source, 'source_geometry_blob': git_blob(ROOT/BLEND), 'approval_status': 'pending_approval'}


def on_rim(meshes, spec, source, direction, where, target=None, flip=False):
    """Interface no plano ajustado à face de borda da peça."""
    c, n, residual = S.fit_plane(S.rim(*meshes[source], S.unit(direction), where), direction)
    if target:
        return planar(meshes, spec, target, c, tuple(-a for a in n) if flip else n, 0, residual)
    return planar(meshes, spec, source, c, n, residual+.4, residual, seed=c)


def measure(meshes):
    out = []
    for side, (tag, s) in SIDES.items():
        sock, shoe, arm = f'Meião {tag}', f'Chuteira {tag}', f'Braço {tag}'
        out.append(planar(meshes, (f'{side}_ankle', 'LEG-CALF', ['CLOTH-SOCKS', 'CLEAT'],
                                   'corte horizontal do meião em Z 27, dentro da boca da chuteira'), sock, (s*24.6, -5.5, 27), (0, 0, -1)))
        out.append(planar(meshes, (f'{side}_sole', 'CLEAT', ['BASE'],
                                   'plano de contato em Z 12; seção 0,6 mm acima, passado o arredondamento da borda'),
                          shoe, (s*29.6, 3.6, body.SOLE), (0, 0, -1), .6))
        out.append(on_rim(meshes, (f'{side}_sock_top', 'CLOTH-SOCKS', ['LEG-CALF', 'LEG-KNEE'],
                                   'plano de mínimos quadrados da borda superior do meião; seção logo abaixo dela'),
                          sock, (0, 0, 1), lambda x, y, z: z > 48))
        out.append(on_rim(meshes, (f'{side}_shorts_hem', 'CLOTH-SHORTS', ['LEG-THIGH'],
                                   'plano de mínimos quadrados da bainha; seção logo acima dela'),
                          SHORTS, (0, 0, -1), lambda x, y, z: z < 72 and s*x > 0))
        out.append(on_rim(meshes, (f'{side}_arm', 'ARM-UPPER', ['CLOTH-SHIRT'],
                                   'plano de mínimos quadrados da barra da manga; seção do braço nesse plano'),
                          SHIRT, (s*.37, 0, -.93), lambda x, y, z: s*x > 30 and z < 136, arm, True))
    out.append(on_rim(meshes, ('shirt_hem', 'CLOTH-SHIRT', ['CLOTH-SHORTS', 'TORSO-CHEST'],
                               'plano de mínimos quadrados da barra da camisa; seção logo acima dela'),
                      SHIRT, (0, 0, -1), lambda x, y, z: z < 108 and abs(x) < 26))
    out.append(on_rim(meshes, ('shorts_waist', 'CLOTH-SHORTS', ['CLOTH-SHIRT', 'TORSO-CHEST'],
                               'plano de mínimos quadrados do topo do cós, coberto pela camisa; seção logo abaixo dele'),
                      SHORTS, (0, 0, 1), lambda x, y, z: z > 103))

    axis, inner = spline([(0, y, z, w) for y, z, w in body.TAIL], 24), body.shorts()
    out_at = next(i for i, p in enumerate(axis) if inner(0, p[1], p[2]) > 0)
    low = min(range(len(axis)), key=lambda i: axis[i][2])
    for name, i, needs, how in (('tail_root', out_at, ['CLOTH-SHORTS'], 'corte perpendicular ao eixo da cauda, onde o eixo sai da superfície do short'),
                                ('tail_segment', low, ['TAIL'], 'corte perpendicular ao eixo da cauda, no ponto mais baixo do eixo; só candidato a divisão')):
        a, b = axis[i-1], axis[i+1]
        out.append(planar(meshes, (name, 'TAIL', needs, how), 'Cauda', (0, axis[i][1], axis[i][2]), (0, a[1]-b[1], a[2]-b[2])))

    # Pescoço: curva real em que a pele aprovada encontra a camisa. Não é plana, por isso leva a coordenada w.
    verts, faces = meshes[HEAD]
    skin = body.shirt()
    near = [S.dot(v, v) and (skin(abs(v[0]), v[1], v[2]) or 1e-9) if v[2] < 170 else 9.0 for v in verts]
    loop = max(S.level(verts, faces, near), key=len)
    c, n, residual = S.fit_plane(loop, (0, 0, -1))
    u, v, n = S.frame(n)
    pts = S.flat(loop, c, u, v)
    area, m = S.area_center(pts)
    origin = S.along(c, (m[0], u), (m[1], v))
    w = {}
    for p in loop:
        q = S.sub(p, origin)
        w[round(S.dot(q, u), 6), round(S.dot(q, v), 6)] = S.dot(q, n)
    few, around = S.resample([(a-m[0], b-m[1]) for a, b in pts])
    lift = lambda p: w[min(w, key=lambda k: math.dist(k, p))]
    us, vs = [p[0]-m[0] for p in pts], [p[1]-m[1] for p in pts]
    collar = [p for p in meshes[SHIRT][0] if min(abs(p[2]-body.collar(abs(p[0]), p[1])), 9) < 2 and abs(p[0]) < 24]
    shape = {'kind': 'space_polygon', 'section_offset_mm': 0.0, 'points_uvw_mm': [r((*p, lift(p))) for p in few]}
    size = {'width_u': round(max(us)-min(us), 2), 'width_v': round(max(vs)-min(vs), 2), 'area_mm2': round(area, 1), 'perimeter': round(around, 1)}
    error = math.hypot(drift(SHIRT, collar[::5]), S.chord_error([(a-m[0], b-m[1]) for a, b in pts], few))
    out.append(record(('neck', 'NECK', ['CLOTH-SHIRT', 'TORSO-CHEST'],
                       'curva em que a malha protegida do pescoço cruza a superfície da camisa; eixos no plano de mínimos quadrados'),
                      HEAD, origin, (u, v, n), shape, size, error, residual))
    return sorted(out, key=lambda i: i['interface_id'])


def refuse_frozen(path):
    """Contrato congelado só muda por solicitação, nova versão e aprovação do usuário (ver o handoff)."""
    if path.is_file() and json.loads(path.read_text(encoding='utf-8')).get('status') == 'frozen':
        raise SystemExit(f'{path.name} está congelado: não será regravado.')


def contract(meshes, commit):
    return {
        'schema_version': json.loads((ROOT/'engineering/specifications/schema_version.json').read_text(encoding='utf-8'))['schema_version'],
        'source_task': 'G2-13', 'source_version': 'V7', 'geometry_file': BLEND, 'geometry_git_blob': git_blob(ROOT/BLEND),
        'geometry_source_commit': commit, 'interface_commit': None,
        'interface_commit_note': 'Preenchido fora deste arquivo, no relatório da G2-13: o contrato não pode conter o hash do próprio commit.',
        'unit': 'mm', 'status': 'pending_approval', 'author': 'Claude Code',
        'coordinate_system': {
            'name': 'global', 'handedness': 'right', 'unit': 'mm', 'blender_unit_mm': 1.0,
            'axes': {'X+': 'lado direito anatômico do mascote (esquerda da imagem na vista frontal)', 'Y+': 'frente', 'Z+': 'para cima'},
            'origin': 'ponto médio entre os contatos das solas, projetado no fundo da base; solas em Z 12 e topo em Z 200',
            'laterality': 'right_* é o lado direito anatômico (X+, objetos com sufixo D); left_* é o esquerdo (X−, sufixo E)',
            'local_frame': 'origem em position_mm; u = tangent_reference, v = bitangent_vector, n = normal_vector; v = n × u',
            'normal_convention': 'normal_vector sai da peça de source_object para a peça com que ela se encaixa',
            'global_from_local': 'P = position_mm + a·u + b·v + (c − section_offset_mm)·n, com (a, b) de points_uv_mm e c = 0, ou (a, b, c) de points_uvw_mm',
            'export_transform': [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
            'export_note': 'Coordenadas globais do BLEND, sem transformação. A orientação de impressão será definida no G3/G4.'},
        'separation_of_values': {
            'measurement_uncertainty_mm': 'erro da medição: distância da malha à receita somada ao erro da reamostragem',
            'project_tolerance': 'pendente: o quanto a forma ainda pode mudar até a aprovação da V7',
            'manufacturing_clearance': 'pendente: sai dos cupons físicos da CAD-00 e do G3'},
        'reserved_band': {'width_mm': 3.0, 'status': 'proposal',
                          'meaning': 'faixa de cada lado da interface sem detalhe fino da G2-14 à G2-16, até o G3 definir os conectores'},
        'interfaces': measure(meshes)}


def objects(meshes):
    blob = git_blob(ROOT/BLEND)
    rows = [['object', 'vertices', 'faces', 'min_x', 'min_y', 'min_z', 'max_x', 'max_y', 'max_z', 'unit', 'source_type', 'blend_blob']]
    for name, (verts, faces) in sorted(meshes.items()):
        box = [f(v[i] for v in verts) for f in (min, max) for i in range(3)]
        rows.append([name, len(verts), len(faces), *(f'{b:.2f}' for b in box), 'mm', 'blender_measurement', blob])
    return rows


if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as f:
        meshes = pickle.load(f)
    doc = contract(meshes, sys.argv[2])
    target = Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT/CONTRACT
    refuse_frozen(target)
    if target.is_file():                     # interface medida numa revisão posterior não é trocada pela da V7
        later = {i['interface_id']: i for i in json.loads(target.read_text(encoding='utf-8'))['interfaces'] if 'source_geometry_file' in i}
        doc['interfaces'] = [later.get(i['interface_id'], i) for i in doc['interfaces']]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(doc, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
    if len(sys.argv) < 4:
        with open(ROOT/OBJECTS, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f, lineterminator='\n').writerows(objects(meshes))
    for i in doc['interfaces']:
        print(f"{i['interface_id']:18} {i['position_mm']} n {[round(c, 2) for c in i['normal_vector']]} {i['nominal_dimensions_mm']} ±{i['measurement_uncertainty_mm']} plano {i['plane_fit_residual_mm']}")
