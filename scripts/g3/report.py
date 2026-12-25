"""Escreve reports/g3_geometria.md a partir dos laudos de checks.py e sabotage_check.py. Python puro: G3_CACHE aponta a pasta de trabalho."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKS = Path(os.environ['G3_CACHE'])/'checks'
if (ROOT/'blender/production/g3_v02.blend').exists():
    raise SystemExit('reports/g3_geometria.md é o registro da g3_v01; o da g3_v02 sai de report_07_08.py')
JOINTS = json.loads((ROOT/'engineering/specifications/g3_joints.json').read_text(encoding='utf-8'))
data = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in sorted(CHECKS.glob('*.json'))}
need = ['pecas', 'montagem', 'estabilidade', 'expressao', 'sabotagem', *['interferencia_'+k for k in ('D', 'E', 'centro')],
        *['aparencia_'+k for k in ('cabeca', 'tronco_D', 'tronco_E', 'pernas_D', 'pernas_E')],
        *['encaixe_'+k for k in ('arcada_superior', 'arcada_inferior', 'lingua', 'olho_D', 'olho_E')]]
missing = [k for k in need if k not in data]
if missing:
    raise SystemExit(f'faltam laudos: {missing}')
fails = {k: data[k]['falhas'] for k in need if data[k]['falhas']}
n = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
table, st = data['pecas']['pecas'], data['estabilidade']
look = [data[k] for k in need if k.startswith('aparencia')]
pairs = sum(len(data['interferencia_'+k]['pares']) for k in ('D', 'E', 'centro'))
walls = {k: v for k, v in data['pecas']['furos'].items() if v}
odd = [v['maior_mm'] for d in look for v in d['acima_de_0,0005_mm'].values() for _ in range(v['pontos'])] or [0]
low = min(walls, key=lambda k: walls[k]['parede_minima_mm'])
main = {k: v for k, v in table.items() if not k.startswith(('pino', 'cupom'))}
out = ['# G3 · Geometria de produção (G3-02 a G3-06)', '',
       f'**Situação:** {"todas as verificações passaram; aguarda aprovação do usuário" if not fails else "COM FALHAS, ver o fim"}. '
       'Feita da V9.1 e da PARTS-01, que não mudaram. Especificação: [G3-01](../docs/g3/G3-01_LISTA_DE_PECAS.md).', '',
       f'- **Peças:** {len(main)} mais {sum(k.startswith("pino") for k in table)} pinos soltos e 3 cupons. Todas fechadas, até {max(len(v["cores"]) for v in main.values())} cores, '
       f'maior lado {n(max(max(v["caixa_mm"]) for v in main.values()))} mm.',
       f'- **Aparência:** {sum(d["pontos"] for d in look)} pontos à vista comparados com a V9.1 em 14 direções. Desvio de 0,000 mm (até 0,0005) em todos, menos '
       f'{len(odd)}, que ficam entre 0,001 e {n(max(odd), 3)} mm. {sum(d["pontos_em_folga_de_junta"] for d in look)} pontos caem na folga de 0,1 mm das juntas.',
       f'- **Montagem virtual:** nenhuma interferência em {pairs} pares de peças vizinhas.',
       f'- **Furos:** folga medida igual à pedida ({n(JOINTS["pin_clearance_mm"])} mm); menor parede {n(walls[low]["parede_minima_mm"], 2)} mm ({low}).',
       f'- **Massa estimada:** {n(st["massa_total_g"])} g (mascote {n(st["mascote_g"])}, pinos {n(st["pinos_g"])}, base {n(st["base_g"])}), sem suporte nem purga. '
       'É **estimativa** (parede de 1,2 mm, miolo de 15 %, PLA 1,24 g/cm³), não fatiamento nem pesagem.',
       f'- **Tombamento:** {n(st["angulo_de_tombamento_graus"])}° para {st["direcao_mais_fraca"]}, o lado mais fraco. Centro de massa a {n(st["centro_de_massa_mm"][2])} mm da mesa e a '
       f'{n(st["menor_distancia_ao_contorno_mm"])} mm da borda de apoio.', '',
       '![Vista explodida](../inspection/g3_v01/explodida.jpg)', '', '![V9.1 e G3 montado](../inspection/g3_v01/montada_frente_e_costas.jpg)', '',
       'Mais: [três quartos](../inspection/g3_v01/montada_tres_quartos.jpg) · [boca e escudo de perto](../inspection/g3_v01/montada_boca_e_escudo.jpg).', '',
       '## Peças', '', '| Peça | Cores | Volume (mm³) | Massa estimada (g) | Caixa (mm) |', '| --- | --- | ---: | ---: | --- |']
for k, v in table.items():
    if not k.startswith('pino'):
        out.append(f'| {k} | {", ".join(c.replace("_", "-") for c in v["cores"])} | {v["volume_mm3"]} | {n(v["massa_g"], 2)} | {" × ".join(n(c) for c in v["caixa_mm"])} |')
out += ['', '## Catálogo de juntas', '', f'Folga dos pinos: parâmetro único em `scripts/g3/joints.py` ({n(JOINTS["pin_clearance_mm"])} mm no diâmetro). **Hipótese até o teste dos cupons.**', '',
        '| Pino | Lado × comprimento (mm) | Une | Menor parede (mm) |', '| --- | --- | --- | ---: |']
for p in JOINTS['pins']:
    mine = [walls[k]['parede_minima_mm'] for k in walls if k.startswith(p['id']+' em ')]
    out.append(f'| {p["id"]} | {p["size_mm"]} × {n(p["pin_length_mm"])} | {", ".join(p["parts"])} | {n(min(mine), 2)} |')
fit = n(JOINTS['contour_clearance_per_side_mm'])
out += ['', f'| Junta por contorno (folga {fit} mm por lado) | Tipo |', '| --- | --- |']
out += [f'| {g["parts"][1]} → {g["parts"][0]} | {g["type"]} |' for g in JOINTS['glued']]
out += [f'| solas → base_topo | assento de 0,6 mm com a folga por contorno |', '| tornozelo do meião → boca da chuteira | encaixe, só na parte escondida |', '',
        JOINTS['contact']+' Ordem e conferência: [roteiro da montagem a seco](../docs/g3/ROTEIRO_MONTAGEM_A_SECO.md).', '',
        '## Encaixe', '', 'Cada junta do corpo recua em linha reta sem atravessar a vizinha. Na boca, uma busca de movimentos achou a saída de cada módulo pela frente:', '',
        '| Módulo | Encosto local a vencer |', '| --- | --- |']
for k in ('arcada_superior', 'arcada_inferior', 'lingua', 'olho_D', 'olho_E'):
    out.append(f'| {k} | até {n(data["encaixe_"+k][k]["encosto_mm"], 2)} mm |')
worst = max(data['montagem'].items(), key=lambda i: i[1]['encosto_mm'] if isinstance(i[1], dict) else -1)
out += ['', f'No corpo, o maior encosto é {n(worst[1]["encosto_mm"], 2)} mm ({worst[0]}).', '', '## Expressão (medidas da G2-12)', '', '| Medida | V9.1 | G3 montado |', '| --- | ---: | ---: |']
out += [f'| {r["nome"]} ({r["unidade"]}) | {n(r["V9.1"], 2)} | {n(r["G3"], 2)} |' for r in data['expressao']['medidas']]
out += ['', 'As duas colunas usam o mesmo método, com a gengiva somada à cabeça e só o dente visível. Por isso podem diferir das tabelas da V6.', '',
        '## Sabotagem', '', '| Erro plantado | Recusado | Motivo dado |', '| --- | --- | --- |']
out += [f'| {r["caso"]} | {"sim" if r["recusada"] else "**não**"} | {r["motivo"][0] if r["motivo"] else "—"} |' for r in data['sabotagem']['casos']]
out += ['', 'As mesmas peças, sem o erro, passam na mesma verificação.', '',
        '## Diferenças em relação à G3-01', '',
        '1. **Boca (D7):** um módulo único não passa pela abertura de cerca de 9 mm. Ficou em quatro peças: garganta (por baixo), arcada de cima e de baixo (gengiva vermelho-escura com os dentes brancos, duas cores) e língua. '
        'Só o fundo da boca passa a vermelho-escuro; céu, assoalho e bochechas continuam cinza, como na V9.1.',
        '2. **Assento das solas:** o topo da base tem 1,2 mm, e 0,6 mm só embaixo das solas, onde fica colado ao teto do corpo e atravessado pelos pinos.',
        '3. **Teto do corpo da base:** tem 1,2 mm e janelas de 8 mm longe das solas e das nervuras, para caber nos 45 g. A placa vence cada vão; a rigidez só se confirma apertando a peça impressa.', '',
        '## Avisos', '',
        '- **Escudo do short:** as letras têm traço de 0,30 mm, abaixo do bico de 0,4 mm. Devem sair ilegíveis; o tamanho não mudou, como pede a G3-01.',
        '- **Dentes e gengivas:** peças de 2 mm em duas cores, frágeis e com muita troca. Vale testar cedo na AD5X.',
        '- **Escudo do clube:** os STLs da base e das plaquinhas e o BLEND da base ficam só neste computador, fora do git. As plaquinhas estão no BLEND do G3, como já estavam na V9.1.',
        '- **Não feito aqui:** fatiamento, suporte, purga (G3-07) e teste físico (G4).', '',
        '## Refazer', '', '`scripts/g3/run.sh construir`, `conferir`, `sabotar`, `gravar` e depois `scripts/g3/report.py`. Cada Blender roda com limite de 2 GB.', '']
if fails:
    out += ['## Falhas', '']+[f'- {k}: {t}' for k, v in fails.items() for t in v]
(ROOT/'reports/g3_geometria.md').write_text('\n'.join(out), encoding='utf-8')
print('falhas:', fails or 'nenhuma')
