"""Valida o kit de engenharia reversa (ES-03). Somente leitura.

python3 scripts/es03/validate_kit.py [--root PASTA]
Sem o pacote opcional `jsonschema`, a validação formal de JSON Schema fica PENDENTE
e é informada assim; as demais verificações usam apenas a biblioteca padrão.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1]/'sculpt_v07')]
import build_docs  # noqa: E402
import derive_expression  # noqa: E402
import derive_proportions  # noqa: E402
import validate_interfaces  # noqa: E402

E = 'engineering/'
SCHEMAS = ['master_spec', 'anatomy_regions', 'reference_priority', 'face_details', 'body_details', 'color_map']
JSONS = ['master_spec', 'anatomy_regions', 'reference_priority', 'region_dependencies',
         'modeling_constraints', 'backlog_g2', 'backlog_g3_g4', 'face_details', 'body_details', 'color_map', 'schema_version']
HEADERS = {
    'measurements/landmarks.csv': 'landmark_id,region_id,coordinate_system,x,y,z,unit,source_type,source_ref,source_commit,method,confidence,evidence',
    'measurements/landmarks_2d.csv': 'landmark_id,region_id,ref_id,view,x_px,y_px,image_width,image_height,source_type,method,confidence,description',
    'measurements/color_boundaries_2d.csv': 'region,boundary,view,x_px,y_px',
    'measurements/color_emblems_2d.csv': 'emblem,point,view,x_px,y_px',
    'measurements/region_boxes_2d.csv': 'region_id,ref_id,view,x0_px,y0_px,x1_px,y1_px,source_type',
    'measurements/reference_proportions.csv': ','.join(derive_proportions.P_HEADER),
    'measurements/expression_measures.csv': ','.join(derive_expression.HEADER),
    'measurements/v02_measurements.csv': 'metric_id,region_id,value,unit,source_type,method,source_commit,blend_blob,tool_version',
    'measurements/v02_deviations.csv': ','.join(derive_proportions.D_HEADER),
    'quality/v02_findings.csv': 'finding_id,region_id,severity,desired,current,difference,requirement_ids,ref_ids,metric_ids,evidence,recommended_action,backlog_task,status',
    'quality/unresolved_conflicts.csv': 'conflict_id,region_id,ref_ids,difference,geometry_impact,alternatives,provisional_solution,needs_human,status',
    'quality/region_status.csv': 'region_id,gate,modeling_state,priority,finding_ids,highest_severity,backlog_task,open_conflicts,status',
    'quality/acceptance_mapping.csv': 'requirement_id,region_id,acceptance_criteria,required_evidence,test_or_inspection,finding_ids,backlog_task,status',
}
SOURCE_TYPES = {'blender_measurement', 'reference_estimate', 'design_target', 'unverified', 'pending'}
IMAGES = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp', '.tif', '.tiff'}


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()


def number(text):
    try:
        return math.isfinite(float(text))
    except (TypeError, ValueError):
        return False


def cycle(edges):
    """Devolve um nó que participa de ciclo, ou None."""
    state = {}

    def visit(node):
        if state.get(node) == 1:
            return node
        if state.get(node) == 2:
            return None
        state[node] = 1
        for nxt in edges.get(node, []):
            hit = visit(nxt)
            if hit:
                return hit
        state[node] = 2
        return None

    return next((hit for n in list(edges) if (hit := visit(n))), None)


def validate(root):
    """Devolve (erros, avisos). Cada erro é (código, mensagem)."""
    root = Path(root).resolve()
    errors, notes = [], []

    def fail(code, message):
        errors.append((code, message))

    docs, tables = {}, {}
    for name in JSONS:
        try:
            docs[name] = json.loads((root/E/f'specifications/{name}.json').read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc:
            fail('E_JSON', f'{name}.json: {exc}')
    for name, header in HEADERS.items():
        try:
            with open(root/E/name, newline='', encoding='utf-8') as f:
                content = list(csv.reader(f))
        except OSError as exc:
            fail('E_CSV', f'{name}: {exc}')
            continue
        if not content or ','.join(content[0]) != header:
            fail('E_CSV_HEADER', f'{name}: cabeçalho inesperado')
            continue
        bad = [i for i, row in enumerate(content[1:], 2) if len(row) != len(content[0])]
        if bad:
            fail('E_CSV', f'{name}: colunas erradas nas linhas {bad}')
            continue
        tables[name.split('/')[1][:-4]] = [dict(zip(content[0], row)) for row in content[1:]]
    if errors:
        return errors, notes

    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        notes.append('PENDENTE: validação formal de JSON Schema (pacote jsonschema ausente)')
    else:
        for name in SCHEMAS:
            schema = json.loads((root/E/f'schemas/{name}.schema.json').read_text(encoding='utf-8'))
            Draft202012Validator.check_schema(schema)
            for err in Draft202012Validator(schema).iter_errors(docs[name]):
                fail('E_SCHEMA', f'{name}.json em {list(err.absolute_path)}: {err.message[:160]}')
        notes.append(f'JSON Schema Draft 2020-12 validado em {len(SCHEMAS)} contratos')
    if errors:
        return errors, notes

    version = docs['schema_version']['schema_version']
    for name, doc in docs.items():
        if doc.get('schema_version') != version:
            fail('E_VERSION', f'{name}.json usa schema_version diferente de {version}')

    spec = docs['master_spec']
    regions = docs['anatomy_regions']['regions']
    tasks = docs['backlog_g2']['tasks']
    g3_g4_tasks = docs['backlog_g3_g4']['tasks']

    def unique(values, what):
        seen = set()
        for v in values:
            if v in seen:
                fail('E_DUP_ID', f'{what} repetido: {v}')
            seen.add(v)
        return seen

    region_ids = unique([r['id'] for r in regions], 'region_id')
    landmark_2d = unique([m['landmark_id'] for m in tables['landmarks_2d']], 'landmark_id 2D')
    unique([m['landmark_id'] for m in tables['landmarks']], 'landmark_id 3D')
    metric_ids = unique([m['metric_id'] for m in tables['v02_measurements']], 'metric_id')
    finding_ids = unique([f['finding_id'] for f in tables['v02_findings']], 'finding_id')
    conflict_ids = unique([c['conflict_id'] for c in tables['unresolved_conflicts']], 'conflict_id')
    task_ids = unique([t['task_id'] for t in tasks], 'task_id')
    g3_g4_ids = unique([t['task_id'] for t in g3_g4_tasks], 'G3/G4 task_id')
    if task_ids.intersection(g3_g4_ids):
        fail('E_DUP_ID', 'task_id duplicado entre backlogs G2 e G3/G4')
    all_task_ids = task_ids | g3_g4_ids
    ref_ids = unique([r['id'] for r in spec['references']], 'ref_id')

    def regions_exist(values, where):
        for v in values:
            if v not in region_ids:
                fail('E_REGION_REF', f'{where}: região inexistente {v}')

    for name in ('landmarks', 'landmarks_2d', 'region_boxes_2d', 'v02_measurements', 'v02_findings', 'unresolved_conflicts'):
        regions_exist([row['region_id'] for row in tables[name]], name)
    regions_exist([x[k] for x in docs['region_dependencies']['dependencies'] for k in ('region_id', 'depends_on')], 'region_dependencies')
    priority = [p['region_id'] for p in docs['reference_priority']['regions']]
    regions_exist(priority, 'reference_priority')
    for missing in sorted(region_ids-set(priority)):
        fail('E_REGION_REF', f'reference_priority não cobre {missing}')
    for t in tasks:
        regions_exist(t['editable_regions']+t['protected_regions'], t['task_id'])
        if set(t['editable_regions']) & set(t['protected_regions']):
            fail('E_BACKLOG', f'{t["task_id"]}: região editável e protegida ao mesmo tempo')
        for dep in t['dependencies']:
            if dep not in task_ids:
                fail('E_BACKLOG', f'{t["task_id"]}: dependência inexistente {dep}')

    for t in g3_g4_tasks:
        if not (t['task_id'].startswith('G3-') or t['task_id'].startswith('G4-')):
            fail('E_BACKLOG', f"task_id inválido em G3/G4: {t['task_id']}")
        regions_exist(t['editable_regions'] + t['protected_regions'], t['task_id'])
        if set(t['editable_regions']) & set(t['protected_regions']):
            fail('E_BACKLOG', f"região editável/protegida conflitante em {t['task_id']}")
        for dep in t['dependencies']:
            if dep not in all_task_ids:
                fail('E_BACKLOG', f"dependência G3/G4 inexistente {t['task_id']} -> {dep}")
        if t['can_start_now'] and t['dependencies']:
            fail('E_BACKLOG', f"tarefa pronta possui dependências {t['task_id']}")
    for t in tasks:
        if t.get('absorbed_by') and t['absorbed_by'] not in task_ids:
            fail('E_BACKLOG', f"absorção para tarefa inexistente {t['task_id']}")
    for tid in ('G3-01', 'G3-02', 'G3-03', 'G3-06a'):
        t = next((x for x in g3_g4_tasks if x['task_id'] == tid), None)
        if not t or not t['can_start_now']:
            fail('E_BACKLOG', f"{tid} não pronta no ROADMAP")
    for tid in ('G2-13', 'G2-14', 'G2-15', 'G2-16'):
        if tid not in task_ids:
            fail('E_BACKLOG', f"{tid} ausente do backlog G2")

    catalog = ''.join(p.read_text(encoding='utf-8') for p in sorted((root/'docs/requirements').glob('*.md')))
    srs = set(re.findall(r'^\| ((?:RNF|RF|RA|RM|RG)-\d{3}) \|', catalog, re.M))
    if len(srs) < 70:
        fail('E_REQUIREMENT', f'catálogo de requisitos incompleto: {len(srs)} IDs')
    used = [(r['id'], q) for r in regions for q in r['requirements']]
    used += [(t['task_id'], q) for t in tasks for q in t['requirements']]
    used += [(t['task_id'], q) for t in g3_g4_tasks for q in t['requirements']]
    used += [(f['finding_id'], q) for f in tables['v02_findings'] for q in f['requirement_ids'].split(';')]
    for where, req in used:
        if req not in srs:
            fail('E_REQUIREMENT', f'{where}: requisito inexistente no catálogo da SRS {req}')
    for i in range(1, 18):
        if f'RA-{i:03d}' not in {q for r in regions for q in r['requirements']}:
            fail('E_REQUIREMENT', f'RA-{i:03d} sem região no atlas')

    edges = {}
    for d in docs['region_dependencies']['dependencies']:
        edges.setdefault(d['region_id'], []).append(d['depends_on'])
    for graph, what in ((edges, 'regiões'), ({t['task_id']: t['dependencies'] for t in tasks + g3_g4_tasks}, 'tarefas')):
        hit = cycle(graph)
        if hit:
            fail('E_CYCLE', f'dependência circular entre {what} envolvendo {hit}')

    for r in regions:
        for ref in r['references']:
            if ref not in ref_ids:
                fail('E_REF_ID', f'{r["id"]}: referência inexistente {ref}')
        for m in r['proportion_metrics']:
            if m not in metric_ids:
                fail('E_REF_ID', f'{r["id"]}: métrica inexistente {m}')
    for p in docs['reference_priority']['regions']:
        for c in p['conflicts']:
            if c not in conflict_ids:
                fail('E_REF_ID', f'{p["region_id"]}: conflito inexistente {c}')
    for f in tables['v02_findings']:
        if f['severity'] not in build_docs.SEVERITY:
            fail('E_REF_ID', f'{f["finding_id"]}: severidade inválida')
        if f['backlog_task'].replace('G2-', '') and f['backlog_task'] not in task_ids:
            fail('E_BACKLOG', f'{f["finding_id"]}: tarefa inexistente {f["backlog_task"]}')
        for m in filter(None, f['metric_ids'].split(';')):
            if m not in metric_ids:
                fail('E_REF_ID', f'{f["finding_id"]}: métrica inexistente {m}')
    if not finding_ids:
        fail('E_REF_ID', 'nenhum achado registrado')

    geometry = spec['geometry']
    for m in tables['v02_measurements']:
        ident = m['metric_id']
        if not number(m['value']):
            fail('E_NUMBER', f'{ident}: valor não numérico {m["value"]!r}')
        if m['unit'] != 'mm':
            fail('E_UNIT', f'{ident}: unidade {m["unit"]!r} em vez de mm')
        if m['source_type'] not in SOURCE_TYPES or not m['method'] or not re.fullmatch('[0-9a-f]{40}', m['source_commit']):
            fail('E_ORIGIN', f'{ident}: origem incompleta')
        if m['blend_blob'] != geometry['git_blob']:
            fail('E_VERSION', f'{ident}: medido em outra geometria')
    for m in tables['landmarks']:
        ident = m['landmark_id']
        for axis in 'xyz':
            if m[axis] and not number(m[axis]):
                fail('E_NUMBER', f'{ident}: {axis} não numérico')
        if m['unit'] != 'mm' or m['coordinate_system'] != 'blender_v02_mm':
            fail('E_UNIT', f'{ident}: unidade ou sistema de coordenadas inesperado')
        if m['source_type'] not in SOURCE_TYPES or not m['method'] or not m['source_commit']:
            fail('E_ORIGIN', f'{ident}: origem incompleta')
        if not (root/m['source_ref']).is_file():
            fail('E_PATH', f'{ident}: source_ref inexistente {m["source_ref"]}')
    sizes = {r['id']: (r['width'], r['height']) for r in spec['references']}
    for m in tables['landmarks_2d']:
        ident, (w, h) = m['landmark_id'], sizes.get(m['ref_id'], (None, None))
        if w is None or (m['image_width'], m['image_height']) != (str(w), str(h)):
            fail('E_REF_ID', f'{ident}: referência ou resolução divergente')
        elif not (number(m['x_px']) and number(m['y_px']) and 0 <= float(m['x_px']) <= w and 0 <= float(m['y_px']) <= h):
            fail('E_NUMBER', f'{ident}: coordenada fora da imagem')
        if m['source_type'] != 'reference_estimate':
            fail('E_ORIGIN', f'{ident}: ponto 2D deve ser reference_estimate')
    for b in tables['region_boxes_2d']:
        w, h = sizes.get(b['ref_id'], (None, None))
        if w is None or not (0 <= int(b['x0_px']) < int(b['x1_px']) <= w and 0 <= int(b['y0_px']) < int(b['y1_px']) <= h):
            fail('E_NUMBER', f'caixa inválida: {b["region_id"]} em {b["ref_id"]}')
    for _, a, b, _ in derive_proportions.PAIRS:
        for name in (a[3:].split('+') if a.startswith('mid') else [a])+(b[3:].split('+') if b.startswith('mid') else [b]):
            if name not in landmark_2d:
                fail('E_REF_ID', f'proporção usa marco inexistente {name}')

    details = docs['face_details']['details']
    detail_ids = unique([d['id'] for d in details], 'detalhe do rosto')
    regions_exist([d['region_id'] for d in details], 'face_details')
    regions_exist([m['region_id'] for m in tables['expression_measures']], 'expression_measures')
    for missing in sorted({f'P{i}' for i in range(1, 31)}-detail_ids):
        fail('E_DETAIL', f'face_details não traz a proposta aprovada {missing}')
    if docs['face_details']['task_id'] not in task_ids:
        fail('E_BACKLOG', f'face_details cita tarefa inexistente {docs["face_details"]["task_id"]}')
    minimum = docs['face_details']['print_limits']
    for d in details:
        if d['layer'] != d['id'][0]:
            fail('E_DETAIL', f'{d["id"]}: camada {d["layer"]}')
        for key, low in (('target_depth_mm', minimum['relief_mm']), ('target_width_mm', minimum['width_mm'])):
            if d[key] is not None and d[key] < low:
                fail('E_DETAIL', f'{d["id"]}: {key} abaixo do mínimo de impressão')

    body = docs['body_details']
    unique([d['id'] for d in body['details']], 'detalhe do corpo')
    regions_exist([d['region_id'] for d in body['details']], 'body_details')
    have = {d['id'] for d in body['details']}
    for missing in sorted({'R-HAND', 'R-ARM', 'R-LEG', 'R-TORSO'} | {f'B{i}' for i in (1, 4, *range(15, 19), *range(20, 24), *range(25, 31))} - have):
        if missing not in have:
            fail('E_DETAIL', f'body_details não traz o detalhe pedido {missing}')
    if body['task_id'] not in task_ids:
        fail('E_BACKLOG', f'body_details cita tarefa inexistente {body["task_id"]}')
    for d in body['details']:
        if d['layer'] != d['id'][0]:
            fail('E_DETAIL', f'{d["id"]}: camada {d["layer"]}')
        for key, low in (('target_depth_mm', body['print_limits']['relief_mm']), ('target_width_mm', body['print_limits']['width_mm'])):
            if d[key] is not None and d[key] < low:
                fail('E_DETAIL', f'{d["id"]}: {key} abaixo do mínimo de impressão')

    colors = docs['color_map']
    cuts = {b['boundary_id'] for b in colors['boundaries']}
    unique([b['boundary_id'] for b in colors['boundaries']], 'divisa de cor')
    unique([r['region_id'] for r in colors['regions']], 'região de cor')
    unique([e['emblem_id'] for e in colors['emblems']], 'escudo')
    if colors['task'] not in task_ids:
        fail('E_BACKLOG', f'color_map cita tarefa inexistente {colors["task"]}')
    for r in colors['regions']:
        if r['material_color'] not in colors['palette']:
            fail('E_COLOR', f'{r["region_id"]}: cor fora da paleta')
        loose = sorted({b for b in {*r['color_boundary'], *r.get('cells', {})} - cuts if not b.startswith('parts_01.json:')})      # os do meião são da PARTS-01
        if loose:
            fail('E_COLOR', f'{r["region_id"]}: divisa inexistente {loose}')
    if colors['parameters']['boundary_groove']['enabled']:
        fail('E_COLOR', 'o sulco de divisa tem de ficar desligado até o usuário decidir')
    seen = {d['decision'] for d in colors['conscious_deviations']}
    if missing := {'UD-008', 'UD-015', 'UD-020', 'UD-027', 'UD-033', 'UD-034', 'UD-035'} - seen:
        fail('E_COLOR', f'divergência consciente sem registro: {sorted(missing)}')

    for code, message in validate_interfaces.check(root):
        fail('E_INTERFACE', f'{code}: {message}')

    protected = docs['modeling_constraints']['protected_files']
    for item in protected+[{'path': geometry['path'], 'git_blob': geometry['git_blob']}]:
        path = root/item['path']
        if not path.is_file():
            fail('E_PATH', f'arquivo protegido ausente: {item["path"]}')
        elif git_blob(path) != item['git_blob']:
            fail('E_PRESERVATION', f'{item["path"]} foi alterado')

    for path in spec['contracts']+[f for t in tasks for f in t['input_files']]:
        if not (root/path).is_file():
            fail('E_PATH', f'arquivo citado inexistente: {path}')

    private = {r['sha256'] for r in spec['references'] if r['sha256'] and not r['published']}
    # Pasta privada, aceita só enquanto o .gitignore a mantiver fora do repositório.
    ignore = root/'.gitignore'
    private_ok = ignore.is_file() and '/references/private/' in ignore.read_text(encoding='utf-8').splitlines()
    for path in root.rglob('*'):
        if path.suffix.lower() not in IMAGES or '.git' in path.parts or not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        if private_ok and relative.startswith('references/private/'):
            continue
        allowed_kit = relative.startswith('inspection/reverse_engineering/v02_analysis/') and relative.endswith('_marcos.png')
        kit_area = relative.startswith((E, 'docs/reverse_engineering/', 'inspection/reverse_engineering/'))
        if hashlib.sha256(path.read_bytes()).hexdigest() in private or (kit_area and not allowed_kit):
            fail('E_RESTRICTED_IMAGE', f'imagem não autorizada no repositório: {relative}')

    if not errors:
        for name, content in {**derive_proportions.outputs(root), **derive_expression.outputs(root),
                              **build_docs.outputs(root)}.items():
            target = root/name
            if not target.is_file() or target.read_text(encoding='utf-8') != content:
                fail('E_DERIVED', f'{name} desatualizado: rode os geradores')

    markdown = [root/E/'README.md', *(root/'docs/reverse_engineering').glob('*.md'),
                *(root/'inspection/reverse_engineering').rglob('*.md')]
    for doc in markdown:
        if not doc.is_file():
            fail('E_PATH', f'documento ausente: {doc.relative_to(root)}')
            continue
        for link in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', doc.read_text(encoding='utf-8')):
            if '://' not in link and not (doc.parent/link).exists():
                fail('E_LINK', f'{doc.relative_to(root)}: link quebrado {link}')
    for name in ('README', 'MASTER_SPEC', 'HANDOFF_G2'):
        if not (root/f'docs/reverse_engineering/{name}.md').is_file():
            fail('E_PATH', f'documento ausente: docs/reverse_engineering/{name}.md')

    notes.append(f'{len(region_ids)} regiões, {len(tables["landmarks"])} marcos 3D, {len(landmark_2d)} marcos 2D, '
                 f'{len(metric_ids)} medidas, {len(finding_ids)} achados, {len(conflict_ids)} conflitos, {len(task_ids)} tarefas')
    return errors, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    errors, notes = validate(ap.parse_args().root)
    for note in notes:
        print(note)
    for code, message in errors:
        print(f'ERRO {code}: {message}')
    print('FALHA' if errors else 'OK', f'({len(errors)} erros)')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
