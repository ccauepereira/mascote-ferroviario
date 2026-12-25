"""Gera o atlas em Markdown e as tabelas de qualidade a partir das fontes canônicas.

python3 scripts/es03/build_docs.py
Fontes: anatomy_regions.json, backlog_g2.json, v02_findings.csv, unresolved_conflicts.csv,
v02_deviations.csv, face_details.json, body_details.json, expression_measures.csv. Não edite as saídas à mão.
"""
import csv
import io
import json
from pathlib import Path

DOCS = 'docs/reverse_engineering/'
NOTE = ('<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->\n\n')
FILES = {
    'HEAD.md': ('Cabeça, focinho, nadadeira dorsal e pescoço', ['HEAD-CRANIUM', 'HEAD-SNOUT', 'HEAD-FIN', 'NECK']),
    'FACE_AND_TEETH.md': ('Olhos, supercílios, mandíbula, boca e dentes', ['HEAD-EYE', 'HEAD-BROW', 'HEAD-JAW', 'HEAD-MOUTH', 'HEAD-TEETH']),
    'ARMS_AND_HANDS.md': ('Ombros, braços, antebraços e mãos', ['ARM-SHOULDER', 'ARM-UPPER', 'ARM-FOREARM', 'HAND']),
    'LEGS.md': ('Coxas, joelhos e panturrilhas', ['LEG-THIGH', 'LEG-KNEE', 'LEG-CALF']),
    'CLOTHING.md': ('Tórax, camisa, short, meiões e emblemas', ['TORSO-CHEST', 'CLOTH-SHIRT', 'CLOTH-SHORTS', 'CLOTH-SOCKS', 'EMBLEM']),
    'CLEATS.md': ('Chuteiras e base', ['CLEAT', 'BASE']),
    'TAIL.md': ('Cauda', ['TAIL']),
}
SEVERITY = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']


def rows(root, name):
    with open(root/name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def data(root, name):
    return json.loads((root/name).read_text(encoding='utf-8'))


def table(header, body):
    lines = ['| '+' | '.join(header)+' |', '|'+'---|'*len(header)]
    lines += ['| '+' | '.join(str(c).replace('|', '/') for c in r)+' |' for r in body]
    return '\n'.join(lines)+'\n'


def as_csv(header, body):
    out = io.StringIO()
    w = csv.writer(out, lineterminator='\n')
    w.writerow(header)
    w.writerows(body)
    return out.getvalue()


TIER = {'primary': 'Primário: forte, visto de longe', 'secondary': 'Secundário: médio',
        'tertiary': 'Terciário: leve, só de perto', 'color': 'Zona de cor'}


def face_details(root):
    doc = data(root, 'engineering/specifications/face_details.json')
    size = lambda v: '—' if v is None else f'{v:g}'
    text = NOTE+('# Detalhes do rosto e do pescoço\n\nCatálogo da tarefa '+doc['task_id']+', lido por `scripts/sculpt_v06/`. Fonte: '
                 '[face_details.json](../../engineering/specifications/face_details.json). R vem da referência; P é proposta '
                 f'aprovada ({doc["approved_by"]}).\n\n{doc["rule"]} {doc["coordinate_system"]}\n\n'
                 'Para ajustar sem refazer, mude `enabled` ou `intensity` e rode `scripts/sculpt_v06/build.py`. O tamanho medido na '
                 'malha fica em [reports/sculpt_v06_validation.md](../../reports/sculpt_v06_validation.md).\n\n')
    for tier, title in TIER.items():
        own = [d for d in doc['details'] if d['tier'] == tier]
        text += f'## {title}\n\n'+table(
            ['ID', 'Detalhe', 'Região', 'Fase', 'Descrição', 'Parâmetro', 'Ligado', 'Intensidade', 'Relevo alvo (mm)', 'Largura alvo (mm)', 'Verificação'],
            [[d['id'], d['name'], d['region_id'], d['phase'], d['description'], d['parameter'], 'sim' if d['enabled'] else 'não',
              f'{d["intensity"]:g}', size(d['target_depth_mm']), size(d['target_width_mm']), d['verification']] for d in own])+'\n'
    by_design = ', '.join(d['id'] for d in doc['details'] if d['by_design_asymmetry'])
    text += (f'## Assimetria proposital\n\n{by_design}: só no lado direito anatômico (X+), registrada como `by_design`. '
             'O resto da cabeça é simétrico.\n\n## Medidas de expressão\n\nLeituras da referência, sem calibração. A tolerância é a que o validador cobra.\n\n')
    text += table(['ID', 'Medida', 'Referência', 'Vista', 'Valor', 'Unidade', 'Tolerância', 'Mínimo', 'Eixos'],
                  [[m['measure_id'], m['name'], m['ref_id'], m['view'], m['reference_value'], m['unit'], '±'+m['tolerance'],
                    m['minimum'] or '—', m['frame']] for m in rows(root, 'engineering/measurements/expression_measures.csv')])
    return text.rstrip()+'\n'


def body_details(root):
    doc = data(root, 'engineering/specifications/body_details.json')
    size = lambda v: '—' if v is None else f'{v:g}'
    text = NOTE+('# Detalhes do corpo\n\nCatálogo da tarefa '+doc['task_id']+', lido por `scripts/sculpt_v08/`. Fonte: '
                 '[body_details.json](../../engineering/specifications/body_details.json). R vem da referência; B é do briefing '
                 f'aprovado ({doc["approved_by"]}).\n\n{doc["rule"]} {doc["coordinate_system"]}\n\n'
                 'Para ajustar sem refazer, mude `enabled` ou `intensity` e rode `scripts/sculpt_v08/build.py`. O tamanho medido na '
                 'malha fica em [reports/sculpt_v08_validation.md](../../reports/sculpt_v08_validation.md).\n\n')
    for tier in ('primary', 'secondary', 'tertiary'):
        own = [d for d in doc['details'] if d['tier'] == tier]
        text += f'## {TIER[tier]}\n\n'+table(
            ['ID', 'Detalhe', 'Região', 'Fase', 'Descrição', 'Parâmetro', 'Ligado', 'Intensidade', 'Relevo alvo (mm)', 'Largura alvo (mm)', 'Verificação'],
            [[d['id'], d['name'], d['region_id'], d['phase'], d['description'], d['parameter'], 'sim' if d['enabled'] else 'não',
              f'{d["intensity"]:g}', size(d['target_depth_mm']), size(d['target_width_mm']), d['verification']] for d in own])+'\n'
    return text.rstrip()+'\n'


def outputs(root):
    root = Path(root)
    regions = data(root, 'engineering/specifications/anatomy_regions.json')['regions']
    tasks = data(root, 'engineering/specifications/backlog_g2.json')['tasks']
    findings = rows(root, 'engineering/quality/v02_findings.csv')
    conflicts = rows(root, 'engineering/quality/unresolved_conflicts.csv')
    deviations = rows(root, 'engineering/measurements/v02_deviations.csv')
    by_id = {r['id']: r for r in regions}

    def task_of(region):
        own = [t['task_id'] for t in tasks
               if region in t['editable_regions'] and t['task_id'] != 'G2-10' and not t.get('absorbed_by')]
        return own[0] if own else ('G2-10' if region != 'BASE' else 'G3')

    def found(region):
        return [f for f in findings if f['region_id'] == region]

    out = {}
    for name, (title, ids) in FILES.items():
        text = NOTE+f'# Atlas — {title}\n\n'
        for i in ids:
            r = by_id[i]
            text += (f'## {i} — {r["name"]}\n\n'
                     f'Prioridade {r["priority"]} · estado na V2: `{r["modeling_state"]}` · tarefa {task_of(i)} · '
                     f'requisitos {", ".join(r["requirements"])} · referências {", ".join(r["references"])}\n\n'
                     f'Objetos Blender: {", ".join(r["blender_objects"]) or "nenhum (a criar)"}\n\n')
            text += 'Observado nas referências:\n\n'+''.join(f'- {o}\n' for o in r['observed'])+'\n'
            text += table(['Aspecto', 'Definição'], [
                ['Anatomia 3D esperada', r['expected_anatomy']],
                ['Volumes primários', ', '.join(r['primary_volumes']) or '—'],
                ['Volumes secundários', ', '.join(r['secondary_volumes']) or '—'],
                ['Transições', r['transitions']],
                ['Superfície', r['surface']],
                ['Restrições', '; '.join(r['geometric_constraints'])],
                ['Estado na V2', r['v02_state']],
                ['Critérios de aceitação', '; '.join(r['acceptance'])],
                ['Evidência exigida', '; '.join(r['evidence_required'])]])+'\n'
            if r['structures']:
                text += table(['Estrutura', 'Localização', 'Volume', 'Direção', 'Relação', 'Transição', 'Visibilidade', 'Diferença na V2'],
                              [[s[k] for k in ('name', 'location', 'volume', 'direction', 'relation', 'transition', 'visibility', 'v02_difference')]
                               for s in r['structures']])+'\n'
            numbers = [d for d in deviations if d['metric_id'] in r['proportion_metrics']]
            if numbers:
                text += 'Proporções (mm; referência estimada por perspectiva, sem calibração):\n\n'
                text += table(['Métrica', 'Referência', 'Vista', 'Estimativa', 'V2', 'Diferença', 'Leitura'],
                              [[d['metric_id'], d['ref_id'], d['view'], d['reference_mm'], d['v02_mm'],
                                d['v02_minus_reference_mm'], 'compatível' if d['assessment'] == 'compatible' else 'divergente']
                               for d in numbers])+'\n'
            if found(i):
                text += 'Divergências da V2:\n\n'+table(['ID', 'Severidade', 'Desejado', 'Atual', 'Ação'], [
                    [f['finding_id'], f['severity'], f['desired'], f['current'], f['recommended_action']] for f in found(i)])+'\n'
        out[DOCS+name] = text.rstrip()+'\n'

    text = NOTE+'# Conflitos entre referências\n\nSoluções provisórias são reversíveis e não são configuração final.\n\n'
    for c in conflicts:
        text += (f'## {c["conflict_id"]} — {c["region_id"]}\n\n'+table(['Campo', 'Conteúdo'], [
            ['Referências', c['ref_ids']], ['Diferença', c['difference']], ['Impacto geométrico', c['geometry_impact']],
            ['Alternativas', c['alternatives']], ['Solução provisória', c['provisional_solution']],
            ['Precisa de decisão humana', 'sim' if c['needs_human'] == 'yes' else 'não'],
            ['Estado', 'aberto' if c['status'] == 'open' else 'resolvido']])+'\n')
    out[DOCS+'REFERENCE_CONFLICTS.md'] = text.rstrip()+'\n'

    text = NOTE+('# Backlog do refinamento (G2)\n\nSituação de cada tarefa em [HANDOFF_G2.md](HANDOFF_G2.md). Contrato completo de cada uma em '
                 '[backlog_g2.json](../../engineering/specifications/backlog_g2.json). Na ordem sugerida:\n\n')
    for t in tasks:
        text += (f'## {t["task_id"]} — {t["title"]}\n\n'+table(['Campo', 'Conteúdo'], [
            ['Agente sugerido', t['agent']], *([['Absorvida por', t['absorbed_by']]] if t.get('absorbed_by') else []),
            ['Regiões editáveis', ', '.join(t['editable_regions'])],
            ['Objetos Blender', ', '.join(sorted({o for i in t['editable_regions'] for o in by_id[i]['blender_objects']})) or 'a criar'],
            ['Regiões protegidas', 'todas as demais do atlas' if t['protected_regions'] else '—'],
            ['Requisitos', ', '.join(t['requirements'])], ['Referências', ', '.join(t['references'])],
            ['Entradas', ', '.join(t['input_files'])], ['Dependências', ', '.join(t['dependencies']) or 'nenhuma'],
            ['Objetivo geométrico', t['objective']], ['Testes', '; '.join(t['required_tests'])],
            ['Evidências', '; '.join(t['required_evidence'])], ['Concluída quando', '; '.join(t['completion_criteria'])],
            ['Parar se', '; '.join(t['stop_conditions'])]])+'\n')
    out[DOCS+'BACKLOG_G2.md'] = text.rstrip()+'\n'

    g3g4 = data(root, 'engineering/specifications/backlog_g3_g4.json')['tasks']
    text = NOTE+('# Backlog G3/G4 — multipartes, conectores e fabricação\n\n'
                 'Fonte: [backlog_g3_g4.json](../../engineering/specifications/backlog_g3_g4.json). '
                 '⚡ pode começar antes da escultura G2 completa; não representa aprovação de gate.\n\n')
    for t in g3g4:
        text += (f'## {t["task_id"]} — {t["title"]}\n\n'+table(
            ['Campo', 'Conteúdo'],
            [['Fase', t['quality_gate']], ['Agente', t['agent']],
             ['Pode iniciar', 'sim ⚡' if t['can_start_now'] else 'não'],
             ['Dependências', ', '.join(t['dependencies']) or 'nenhuma'],
             ['Requisitos', ', '.join(t['requirements'])],
             ['Objetivo', t['objective']],
             ['Estado', t['status']],
             ['Parar se', '; '.join(t['stop_conditions'])]])+'\n')
    out[DOCS+'BACKLOG_G3_G4.md'] = text.rstrip()+'\n'

    out[DOCS+'FACE_DETAILS.md'] = face_details(root)
    out[DOCS+'BODY_DETAILS.md'] = body_details(root)

    status, mapping = [], []
    for r in regions:
        fs = found(r['id'])
        worst = min((f['severity'] for f in fs), key=SEVERITY.index, default='')
        cs = [c['conflict_id'] for c in conflicts if c['region_id'] == r['id'] and c['status'] == 'open']
        status.append([r['id'], 'G3' if r['id'] == 'BASE' else 'G2', r['modeling_state'], r['priority'],
                       ';'.join(f['finding_id'] for f in fs), worst, task_of(r['id']), ';'.join(cs), 'pending'])
        for req in r['requirements']:
            mapping.append([req, r['id'], '; '.join(r['acceptance']), '; '.join(r['evidence_required']),
                            'inspeção visual humana + validação dimensional',
                            ';'.join(f['finding_id'] for f in fs if req in f['requirement_ids'].split(';')),
                            task_of(r['id']), 'pending'])
    out['engineering/quality/region_status.csv'] = as_csv(
        ['region_id', 'gate', 'modeling_state', 'priority', 'finding_ids', 'highest_severity', 'backlog_task', 'open_conflicts', 'status'], status)
    out['engineering/quality/acceptance_mapping.csv'] = as_csv(
        ['requirement_id', 'region_id', 'acceptance_criteria', 'required_evidence', 'test_or_inspection', 'finding_ids', 'backlog_task', 'status'],
        sorted(mapping))
    return out


if __name__ == '__main__':
    ROOT = Path(__file__).resolve().parents[2]
    (ROOT/DOCS).mkdir(parents=True, exist_ok=True)
    for name, content in outputs(ROOT).items():
        (ROOT/name).write_text(content, encoding='utf-8')
        print('gerado', name)
