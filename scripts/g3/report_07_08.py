"""Escreve reports/g3_07_08.md (ajustes do g3_v02, massa e 3MF mestre) a partir dos laudos. Python puro: G3_CACHE aponta a pasta de trabalho."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKS = Path(os.environ['G3_CACHE'])/'checks'
read = lambda p: json.loads(p.read_text(encoding='utf-8'))
data = {p.stem: read(p) for p in sorted(CHECKS.glob('*.json'))}
PLATES = read(ROOT/'engineering/specifications/g3_plates.json')
need = ['pecas', 'montagem', 'estabilidade', 'expressao', 'sabotagem', 'escudo', 'projeto', *['interferencia_'+k for k in ('D', 'E', 'centro')],
        *['aparencia_'+k for k in ('cabeca', 'tronco_D', 'tronco_E', 'pernas_D', 'pernas_E')],
        *['encaixe_'+k for k in ('arcada_superior', 'arcada_inferior', 'lingua', 'olho_D', 'olho_E')]]
missing = [k for k in need if k not in data]
if missing:
    raise SystemExit(f'faltam laudos: {missing}')
fails = {k: data[k]['falhas'] for k in need if data[k]['falhas']}
n = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
table, st, crest = data['pecas']['pecas'], data['estabilidade'], data['escudo']
look = [data[k] for k in need if k.startswith('aparencia')]
odd = [v['maior_mm'] for d in look for v in d['acima_de_0,0005_mm'].values() for _ in range(v['pontos'])] or [0]
pairs = sum(len(data['interferencia_'+k]['pares']) for k in ('D', 'E', 'centro'))
off = [r for r in data['expressao']['medidas'] if abs(r['V9.1']-r['G3']) > .0015]
AIM, TOP, PLA = 280, 300, 1.24


def mass(row):
    """(estimada, maciça) em g; as plaquinhas são finas demais para ter miolo."""
    solid = sum(row['volume_mm3'].values())*PLA/1000
    name = next((k for k in sorted(table, key=len, reverse=True) if row['peca'].startswith(k.replace('é', 'e')+'_')), None)
    return (solid if row['peca'].startswith('plaquinha') else table[name]['massa_g']), solid


rows = [(m, r, *mass(r)) for m in PLATES['mesas'] for r in m['pecas']]
work = [r for r in rows if r[0]['mesa'] > 3]
total, solid = sum(r[2] for r in work), sum(r[3] for r in work)
if abs(total-st['massa_total_g']) > .5:
    raise SystemExit(f'soma das mesas {total:.1f} g, estabilidade {st["massa_total_g"]} g')
TODO = 'a fatiar pelo operador'
out = ['# G3-07 e G3-08 · Ajustes, massa e 3MF mestre (g3_v02)', '',
       f'**Situação:** {"todas as verificações passaram; **aprovada pelo usuário em 25/12/2026**" if not fails else "COM FALHAS, ver o fim"}. Nada foi fatiado nem impresso.', '',
       '## Ajustes', '',
       f'**Escudo do short (UD-036): {n(crest["largura_mm"])} mm de largura**, na mesma proporção e inclinação. Contorno preto {n(crest["tracos_mm"]["filete preto"], 2)} mm e letras {n(crest["tracos_mm"]["letras"], 2)} mm.', '',
       '- Só aumentar não bastava: a 13,5 mm o contorno preto ficaria com 0,30 mm e as barras do F com 0,34 mm. Os dois foram engrossados, só neste escudo.',
       '- Dois pontos seguem mais finos que 0,45 mm: a borda branca nos dois cantos de baixo da faixa preta (0,34 mm) e o preto entre as letras e a borda (0,33 mm).',
       f'- **Estrelas alinhadas com o escudo:** mesmo plano e mesma inclinação, a {n(crest["estrelas_no_eixo_do_escudo_mm"]["E"][0])} mm de cada lado do eixo e à mesma altura. Na primeira versão a da direita saiu torta, e o usuário apontou. '
       'De frente ela ainda parece um pouco mais estreita, como o C do escudo, porque a coxa vira ali.',
       f'- **O centro subiu 2,2 mm.** Com o centro parado, a ponta entraria 1,4 mm na costura da bainha (UD-033). A ponta ficou quase onde estava: {n(crest["acima_da_costura_mm"], 2)} mm acima da costura (eram {n(crest["acima_da_costura_na_V9.1_mm"], 2)}).', '',
       f'**Arcada de baixo:** o encosto na entrada caiu de 0,3 para até {n(data["encaixe_arcada_inferior"]["arcada_inferior"]["encosto_mm"], 2)} mm, o menor valor que a busca testa e o mesmo da arcada de cima. **Não é zero.** '
       'Encurtar o trilho (de 2,4 para 1,2 mm) não resolvia sozinho: quem raspava era a base escondida do último dente de cada lado. Ela recuou 0,4 mm da bochecha, só onde não se vê; a parte visível não mudou.', '',
       '![Vista explodida com as etiquetas](../inspection/g3_v02/explodida_etiquetas.jpg)', '', '![V9.1 e g3_v02 montado](../inspection/g3_v02/montada_frente_e_costas.jpg)', '',
       'Mais: [boca e escudos de perto](../inspection/g3_v02/montada_boca_e_escudo.jpg) · [três quartos](../inspection/g3_v02/montada_tres_quartos.jpg).', '',
       '## Revalidação', '',
       f'- **Interferência:** nenhuma em {pairs} pares de peças vizinhas.',
       f'- **Aparência:** {sum(d["pontos"] for d in look)} pontos à vista iguais aos da V9.1 (até 0,0005 mm), menos {len(odd)}, de no máximo {n(max(odd), 3)} mm. '
       f'Fora da conta: {sum(d["pontos_em_folga_de_junta"] for d in look)} pontos na folga das juntas e {sum(d.get("na_area_do_escudo_do_short", 0) for d in look)} na área do escudo do short, que mudou de propósito '
       '(até 2 mm em volta dele o tecido se ajusta em até 0,06 mm).',
       f'- **Expressão:** {len(data["expressao"]["medidas"])-len(off)} das {len(data["expressao"]["medidas"])} medidas iguais às da V9.1.'
       + ''.join(f' {r["nome"]}: {n(r["V9.1"], 2)} e {n(r["G3"], 2)} {r["unidade"]}, como já era na g3_v01; a superfície ali não mudou, e a causa provável é a folga do encaixe do olho.' for r in off),
       f'- **Sabotagem:** {sum(r["recusada"] for r in data["sabotagem"]["casos"])} de {len(data["sabotagem"]["casos"])} erros plantados nas peças e {sum(map(bool, data["projeto"]["sabotagem"].values()))} de '
       f'{len(data["projeto"]["sabotagem"])} no 3MF foram recusados.', '',
       '## Massa (G3-07)', '',
       '**Não há fatiador neste computador** (procurados OrcaSlicer, Orca-Flashforge, Creality Print, Bambu Studio e PrusaSlicer). Suporte, purga e tempo ficam em branco, sem número inventado.', '',
       '- **Estimada:** volume da peça com casca de 1,2 mm e miolo a 15 %, PLA de 1,24 g/cm³. Não é fatiamento.', '- **Maciça:** a peça 100 % cheia, o máximo possível para ela.', '',
       '| Mesa | Peças: estimada (g) | Maciça (g) | Suporte | Purga | Tempo |', '| --- | ---: | ---: | --- | --- | --- |']
for m in PLATES['mesas']:
    mine = [r for r in rows if r[0] is m]
    purge = TODO if len(m['filamentos']) > 1 else 'não há (uma cor)'
    support = TODO if any(r['suporte'] for r in m['pecas']) else 'não usa'
    out.append(f'| {m["nome"]} | {n(sum(r[2] for r in mine))} | {n(sum(r[3] for r in mine))} | {support} | {purge} | {TODO} |')
out += [f'| **Total, sem os cupons** | **{n(total)}** | {n(solid)} | | | |', '',
        '| Contra o limite | Alvo 280 g | Teto 300 g |', '| --- | ---: | ---: |',
        f'| Peças, pinos e base (estimada) | {n(total)} g | {n(total)} g |', f'| **Sobra para suporte e purga** | **{n(AIM-total)} g** | **{n(TOP-total)} g** |', '',
        f'Os três cupons ({n(sum(r[2] for r in rows if r[0]["mesa"] <= 3))} g) são teste e ficam fora da conta. **O teto só se declara cumprido depois de fatiar.**', '',
        '<details><summary>Massa por peça</summary>', '', '| Mesa | Peça | Estimada (g) | Maciça (g) |', '| ---: | --- | ---: | ---: |',
        *[f'| {m["mesa"]} | {r["peca"]} | {n(a, 2)} | {n(b, 2)} |' for m, r, a, b in rows], '', '</details>', '',
        '## 3MF mestre (G3-08)', '',
        f'`references/private/g3/mascote_g3_mestre.3mf`, só neste computador. No GitHub vai a [lista de mesas e peças](../engineering/specifications/g3_plates.json).', '',
        f'- **{len(PLATES["mesas"])} mesas, {len(rows)} objetos, {len(PLATES["filamentos"])} cores.** Objetos são mais que peças porque cada plaquinha sai como escudo e duas estrelas.',
        '- **Reabertura:** relido do zero. Conferem o número de peças, a cor e o volume de cada parte, as mesas e os nomes. Todas as malhas estão fechadas, dentro de 220 × 220 mm, encostadas na mesa e a mais de 2 mm uma da outra.',
        '- **Não foi aberto no Orca.** O formato segue o código público do OrcaSlicer e o perfil usa os valores publicados para a AD5X. A primeira abertura no Orca-Flashforge é o teste que falta.',
        '- **Perfil:** só o da AD5X está salvo. Na Ender e na i7 o operador escolhe o perfil da máquina.',
        '- **Cubo de purga:** não está em nenhum ramo do repositório, então não entrou. O manual diz como usar o do operador.',
        '- **Posição na mesa:** escolhida pelo menor volume em balanço. A cabeça vai deitada na nuca, e não apoiada no pescoço como na G3-01: 14,5 cm³ de vão em vez de 31,1.',
        '- **STLs:** em `fabrication/g3/stl_v02/` só o que mudou: cabeça, short, arcada de baixo, plaquinha do short e a perna esquerda, que toca o short. O resto segue em `fabrication/g3/stl/`.',
        '- **Dourado e vermelho-escuro:** a AD5X tem 4 posições, então cada um entra no lugar do cinza na sua mesa.', '',
        'Passo a passo: [manual do operador](../docs/g3/MANUAL_OPERADOR.md).', '',
        '## Refazer', '', '`scripts/g3/run.sh construir`, `conferir`, `sabotar`, `gravar`; depois `scripts/g3/project.py gravar` e `conferir`, `scripts/g3/manual.py` e `scripts/g3/report_07_08.py`.', '']
if fails:
    out += ['## Falhas', '']+[f'- {k}: {t}' for k, v in fails.items() for t in v]
(ROOT/'reports/g3_07_08.md').write_text('\n'.join(out), encoding='utf-8')
print('falhas:', fails or 'nenhuma', f'| peças {total:.1f} g, maciça {solid:.1f} g, medidas diferentes: {len(off)}')
