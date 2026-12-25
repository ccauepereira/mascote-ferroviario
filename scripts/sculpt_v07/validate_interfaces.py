"""Valida o contrato de interfaces do corpo. Somente leitura, sem Blender.

python3 scripts/sculpt_v07/validate_interfaces.py [--root PASTA] [--contract ARQUIVO]

`check` devolve [(código, mensagem)]. Confere a estrutura pelo JSON Schema, quando o pacote jsonschema
existe, e a semântica sempre: identidade, eixos, medidas, objetos e proveniência. A conferência
contra a malha é do validador da V7 (validate.py), que mede tudo de novo.
"""
import argparse
import csv
import json
import math
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from protected_blend import git_blob  # noqa: E402

CONTRACT = 'engineering/interfaces/body_interfaces.json'
SCHEMA = 'engineering/schemas/body_interfaces.schema.json'
OBJECTS = 'engineering/measurements/v07_objects.csv'
REGIONS = 'engineering/specifications/anatomy_regions.json'
# Interface medida numa revisão posterior da geometria declara o próprio arquivo: aqui está a tabela de objetos dele.
REVISIONS = {'blender/blockout/mascote_sculpt_v07_2.blend': 'engineering/measurements/v07_2_objects.csv'}
REQUIRED = [f'{s}_{n}' for s in ('left', 'right') for n in ('ankle', 'sole', 'sock_top', 'arm', 'shorts_hem')]
REQUIRED += ['neck', 'shirt_hem', 'shorts_waist']
TAIL = ['tail_root', 'tail_segment']      # só no contrato 1.x (arquivado): a UD-034 retirou a cauda, pela PC-004
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
cross = lambda a, b: (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def numbers(value, size):
    return isinstance(value, list) and len(value) == size and all(
        isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in value)


def outline(shape):
    pts = shape.get('points_uv_mm') or shape.get('points_uvw_mm') or []
    size = 3 if shape.get('kind') == 'space_polygon' else 2
    return pts if len(pts) >= 12 and all(numbers(p, size) for p in pts) else None


def sizes(pts):
    ring = list(zip(pts, pts[1:]+pts[:1]))
    return {'width_u': max(p[0] for p in pts)-min(p[0] for p in pts), 'width_v': max(p[1] for p in pts)-min(p[1] for p in pts),
            'area_mm2': sum(a[0]*b[1]-b[0]*a[1] for a, b in ring)/2, 'perimeter': sum(math.dist(a[:2], b[:2]) for a, b in ring)}


def to_global(item, p):
    """Ponto local (a, b[, c]) em coordenadas globais, como diz o contrato."""
    c = (p[2] if len(p) > 2 else 0)-item['cross_section']['section_offset_mm']
    return [o+p[0]*u+p[1]*v+c*n for o, u, v, n in zip(item['position_mm'], item['tangent_reference'], item['bitangent_vector'], item['normal_vector'])]


def check(root, contract=None):
    root, errors = Path(root), []
    fail = lambda code, message: errors.append((code, message))
    try:
        doc = json.loads(Path(contract or root/CONTRACT).read_text(encoding='utf-8'))
        schema = json.loads((root/SCHEMA).read_text(encoding='utf-8'))
        regions = {r['id'] for r in json.loads((root/REGIONS).read_text(encoding='utf-8'))['regions']}
        with open(root/OBJECTS, newline='', encoding='utf-8') as f:
            boxes = {r['object']: r for r in csv.DictReader(f)}
        items = doc['interfaces']
        names = [i['interface_id'] for i in items]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return [('I_READ', f'contrato ilegível: {exc!r}')]
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        pass
    else:
        Draft202012Validator.check_schema(schema)
        for err in Draft202012Validator(schema).iter_errors(doc):
            fail('I_SCHEMA', f'{list(err.absolute_path)}: {err.message[:140]}')

    first = str(doc.get('schema_version', '')).startswith('1.')
    for name in sorted(set(names) & set(TAIL)) if not first else ():
        fail('I_RETIRED', f'interface retirada pela UD-034: {name}')
    if not first and {r.get('interface_id') for r in doc.get('retired_interfaces', [])} != set(TAIL):
        fail('I_RETIRED', 'o contrato precisa declarar as interfaces retiradas')
    for name in sorted({*REQUIRED, *(TAIL if first else ())}-set(names)):
        fail('I_MISSING', f'interface ausente: {name}')
    for name in sorted({n for n in names if names.count(n) > 1}):
        fail('I_DUPLICATE', f'interface repetida: {name}')
    system = doc.get('coordinate_system', {})
    if doc.get('unit') != 'mm' or system.get('unit') != 'mm':
        fail('I_UNIT', 'a unidade do contrato precisa ser mm')
    if system.get('name') != 'global' or system.get('handedness') != 'right' or set(system.get('axes', {})) != {'X+', 'Y+', 'Z+'}:
        fail('I_AXES', 'sistema de coordenadas incompleto')
    blob, commit = doc.get('geometry_git_blob', ''), str(doc.get('geometry_source_commit', ''))
    blend = root/str(doc.get('geometry_file', ''))
    if doc.get('source_version') != 'V7' or not blend.is_file() or git_blob(blend) != blob:
        fail('I_GEOMETRY', 'o contrato não corresponde ao BLEND da V7')
    if not re.fullmatch('[0-9a-f]{40}', commit) or not int(commit, 16):
        fail('I_ORIGIN', f'commit de origem inválido: {commit}')
    elif (root/'.git').exists():
        seen = subprocess.run(['git', '-C', str(root), 'rev-parse', '--verify', '-q', f'{commit}:{doc["geometry_file"]}'], capture_output=True, text=True)
        if seen.stdout.strip() != blob:
            fail('I_ORIGIN', f'o commit {commit[:10]} não contém a geometria medida')
    if any(r['blend_blob'] != blob for r in boxes.values()):
        fail('I_GEOMETRY', f'{OBJECTS} foi medido em outra geometria')
    revisions = {}
    for item in items:
        path = item.get('source_geometry_file')
        if path is None or path in revisions:
            continue
        table = REVISIONS.get(path)
        if table is None or not (root/path).is_file() or not (root/table).is_file():
            fail('I_GEOMETRY', f'{item["interface_id"]}: geometria de revisão desconhecida {path!r}')
            continue
        with open(root/table, newline='', encoding='utf-8') as f:
            revisions[path] = git_blob(root/path), {r['object']: r for r in csv.DictReader(f)}
        if any(r['blend_blob'] != revisions[path][0] for r in revisions[path][1].values()):
            fail('I_GEOMETRY', f'{table} foi medido em outra geometria')

    for item in items:
        name = item['interface_id']
        axes = [item.get(k) for k in ('tangent_reference', 'bitangent_vector', 'normal_vector')]
        if not numbers(item.get('position_mm'), 3) or not all(numbers(a, 3) for a in axes):
            fail('I_COORDINATE', f'{name}: coordenada não numérica')
            continue
        u, v, n = axes
        if any(abs(math.sqrt(dot(a, a))-1) > 1e-3 for a in (n, u, v)):
            fail('I_NORMAL', f'{name}: normal ou eixo sem comprimento 1')
            continue
        if abs(dot(u, n)) > 1e-3 or math.dist(cross(n, u), v) > 1e-3:
            fail('I_AXES', f'{name}: eixos não formam um sistema à direita')
        if item.get('coordinate_frame') != 'global':
            fail('I_AXES', f'{name}: sistema de coordenadas desconhecido')
        x = item['position_mm'][0]
        side = name.split('_')[0]
        own = revisions.get(item.get('source_geometry_file'))
        source_blob, table = own or (blob, boxes)
        if own and (root/'.git').exists():
            seen = subprocess.run(['git', '-C', str(root), 'rev-parse', '--verify', '-q',
                                   f'{item.get("source_geometry_commit")}:{item["source_geometry_file"]}'], capture_output=True, text=True)
            if seen.stdout.strip() != source_blob:
                fail('I_ORIGIN', f'{name}: o commit declarado não contém a geometria medida')
        # O corte candidato da cauda saiu do plano médio para o lado esquerdo (UD-021).
        central = side not in ('left', 'right') and not (name == 'tail_segment' and own and x < 0)
        if (side == 'right' and x <= 0) or (side == 'left' and x >= 0) or (central and abs(x) > .5):
            fail('I_SIDE', f'{name}: lado anatômico trocado (X {x})')
        size, pts = item.get('nominal_dimensions_mm', {}), outline(item.get('cross_section', {}))
        if not size or not all(isinstance(s, (int, float)) and math.isfinite(s) and s > 0 for s in size.values()):
            fail('I_DIMENSION', f'{name}: dimensão nula, negativa ou não numérica')
        elif pts is None:
            fail('I_COORDINATE', f'{name}: seção sem pontos válidos')
        else:
            for key, value in sizes(pts).items():
                if abs(value-size.get(key, math.inf)) > max(.3, .012*value):
                    fail('I_DIMENSION', f'{name}: {key} {size.get(key)} não bate com a seção ({value:.2f})')
        source = item.get('source_object')
        if source not in table:
            fail('I_OBJECT', f'{name}: objeto inexistente {source!r}')
        elif pts:
            low, high = ([float(table[source][f'{m}_{a}']) for a in 'xyz'] for m in ('min', 'max'))
            if any(not (a-.2 <= c <= b+.2) for p in pts for a, c, b in zip(low, to_global(item, p), high)):
                fail('I_POSITION', f'{name}: seção fora do objeto {source}')
        if item.get('source_geometry_blob') != source_blob or not item.get('measurement_method') or not item.get('measurement_uncertainty_mm', 0) > 0:
            fail('I_ORIGIN', f'{name}: origem da medida incompleta')
        for region in [item.get('owner_region'), *item.get('dependent_components', [])]:
            if region not in regions:
                fail('I_REGION', f'{name}: região inexistente {region}')
        if item.get('approval_status') != doc.get('status'):
            fail('I_STATUS', f'{name}: situação diferente da do contrato')
    pairs = {i['interface_id']: i for i in items}
    for name in ('ankle', 'sole', 'sock_top', 'arm', 'shorts_hem'):
        a, b = pairs.get('right_'+name), pairs.get('left_'+name)
        if a and b and numbers(a['position_mm'], 3) and numbers(b['position_mm'], 3):
            p, q = a['position_mm'], b['position_mm']
            if math.dist(p, (-q[0], *q[1:])) > .3:
                fail('I_POSITION', f'{name}: os dois lados não são espelhados')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', default=Path(__file__).resolve().parents[2])
    parser.add_argument('--contract')
    args = parser.parse_args()
    found = check(args.root, args.contract)
    for code, message in found:
        print(f'ERRO {code}: {message}')
    print('Contrato de interfaces:', 'inválido' if found else 'válido')
    raise SystemExit(bool(found))
