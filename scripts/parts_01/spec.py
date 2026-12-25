"""Reúne medidas, exportação e decisões da PARTS-01 em engineering/specifications/parts_01.json.

python3 scripts/parts_01/spec.py <pecas.json> <base.json> <exportação das peças.json> <exportação da base.json>
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common as C
import shapes as F

pieces, base, out, out_base = (json.loads(Path(a).read_text(encoding='utf-8')) for a in sys.argv[1:5])
if pieces['pendencias'] or base['pendencias']:
    raise SystemExit(f"Há pendências: {pieces['pendencias']+base['pendencias']}")
doc = json.loads(C.CONTRACT.read_text(encoding='utf-8'))
pins = base['medidas'].pop('pinos_sugeridos')
spec = {
    'schema_version': '1.0.0', 'task': 'PARTS-01', 'author': 'Claude Code', 'status': 'pending_user_approval', 'unit': 'mm',
    'coordinate_system': 'global do projeto (docs/geometry_spec.md): X+ direita anatômica, Y+ frente, Z+ para cima; exportação sem transformação',
    'body_reference': {'geometry_file': str(C.V72.relative_to(C.ROOT)), 'contract': str(C.CONTRACT.relative_to(C.ROOT)), 'contract_status': doc['status'],
                       'interfaces': [f'{s}_{k}' for s in ('right', 'left') for k in ('ankle', 'sole', 'sock_top')]},
    'parameters': {
        'rebaixo_do_assento': F.SEAT, 'folga_do_assento': 0, 'folga_chuteira_meiao': 0,
        'folgas_status': 'nominais zero; os valores de fabricação saem do G3',
        'listras_do_meiao_abaixo_da_borda': {'preta': list(F.STRIPES[:2]), 'vermelha': list(F.STRIPES[2:])},
        'planos_das_listras': 'perpendiculares à normal de sock_top, como na REF-002/003', 'altura_do_punho': F.CUFF, 'ressalto_do_punho': F.CUFF_UP,
        'superficie_do_meiao': 'lisa, sem canelado e sem rugas (pedido do usuário em 25/12/2026)', 'sulco_de_divisa': F.GROOVE, 'cruzamentos_do_cadarco': len(F.ROWS)-1,
        'camada_de_cor_da_base': 1.2, 'chanfro_da_base': .6},
    'base': base['medidas'],
    'pinos_sugeridos': {'status': 'sugestão para o G3; nenhum conector foi modelado', 'por_pe': pins},
    'pecas': {**out, **out_base},
    'densidade_pla_g_cm3': 1.24,
    'massa_total_g': round(sum(p['massa_pla_g'] for p in {**out, **out_base}.values()), 1),
    'arquivos_privados': 'base (BLEND, STL, 3MF) e montagem ficam em references/private/parts_01/, fora do git, até autorização',
    'verificacoes': {'pecas': pieces['verificacoes'], 'base': base['verificacoes']},
    'pendencias': ['letras FAC do escudo aguardam aprovação do clube', 'UD-017 (faixa na frente) foi substituída pelo usuário em 25/12/2026: mascote de costas para o FAC; registrar em USER_DECISIONS na integração (G2-10)',
                   'conectores, folgas e pinos: G3', 'fatiamento e impressão não ensaiados']}
C.SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')
print('gravado', C.SPEC.relative_to(C.ROOT), 'massa total', spec['massa_total_g'], 'g')
