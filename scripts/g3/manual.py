"""Escreve docs/g3/MANUAL_OPERADOR.md e a explodida com as etiquetas. As tabelas saem de g3_plates.json. Python puro + Pillow.

    python3 scripts/g3/manual.py <explodida.png> <centros.json>
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
PLATES = json.loads((ROOT/'engineering/specifications/g3_plates.json').read_text(encoding='utf-8'))
JOINTS = json.loads((ROOT/'engineering/specifications/g3_joints.json').read_text(encoding='utf-8'))
TAGS = {1: ('cabeca', 'Cabeça com a nadadeira'), 2: ('garganta', 'Garganta'), 3: ('arcada_superior', 'Arcada de cima'), 4: ('arcada_inferior', 'Arcada de baixo'),
        5: ('lingua', 'Língua'), 6: ('olho_D', 'Olho direito'), 7: ('olho_E', 'Olho esquerdo'), 8: ('tronco_5_peito', 'Peito, ombros e mangas'),
        9: ('tronco_4_faixa_vermelha', 'Faixa vermelha'), 10: ('tronco_3_meio', 'Faixa branca do meio'), 11: ('tronco_2_faixa_preta', 'Faixa preta'),
        12: ('tronco_1_barra', 'Barra da camisa'), 13: ('punho_D', 'Punho direito'), 14: ('punho_E', 'Punho esquerdo'), 15: ('braco_D', 'Braço direito'),
        16: ('braco_E', 'Braço esquerdo'), 17: ('short', 'Short'), 18: ('perna_D', 'Perna direita'), 19: ('perna_E', 'Perna esquerda'), 20: ('meiao_D', 'Meião direito'),
        21: ('meiao_E', 'Meião esquerdo'), 22: ('chuteira_D', 'Chuteira direita'), 23: ('chuteira_E', 'Chuteira esquerda'), 24: ('plaquinha_peito', 'Escudo e estrelas do peito'),
        25: ('plaquinha_short', 'Escudo e estrelas do short'), 26: ('base_topo', 'Topo da base'), 27: ('base_corpo', 'Corpo da base')}
PIN = {'pino_central': 'P1', 'pino_pescoco': 'P2', 'pino_ombro': 'P3', 'pino_perna': 'P4', 'pino_tornozelo': 'P5', 'pino_base': 'P6'}
n = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
word = {'branco': 'branco', 'preto': 'preto', 'vermelho': 'vermelho', 'cinza': 'cinza', 'dourado': 'dourado', 'vermelho_escuro': 'vermelho-escuro', 'qualquer': 'qualquer'}


def tag(name):
    if name.startswith('pino'):
        return next(v for k, v in PIN.items() if name.startswith(k))
    return next((str(k) for k, (p, _) in TAGS.items() if name.startswith(p)), '—')


def exploded(image, centers, out):
    """Etiquetas sobre a explodida: a mesma projeção ortogonal da câmera 90 de render.py."""
    im = Image.open(image).convert('RGB')
    pos, target, span, ratio = (-330, 420, 250), (0, 4, 137), 372, 1.25
    d = [t-p for p, t in zip(pos, target)]
    k = math.sqrt(sum(c*c for c in d))
    d = [c/k for c in d]
    right = [d[1], -d[0], 0]
    k = math.hypot(*right[:2])
    right = [c/k for c in right]
    up = [right[1]*d[2]-right[2]*d[1], right[2]*d[0]-right[0]*d[2], right[0]*d[1]-right[1]*d[0]]
    scale = im.height/(span*ratio)
    spots = {}
    for name, c in json.loads(Path(centers).read_text(encoding='utf-8')).items():
        q = [a-b for a, b in zip(c, target)]
        spots.setdefault(tag(name)+('' if not name.startswith('pino') else '|'+name), []).append(
            (im.width/2+sum(a*b for a, b in zip(q, right))*scale, im.height/2-sum(a*b for a, b in zip(q, up))*scale))
    pen, font = ImageDraw.Draw(im), ImageFont.truetype('DejaVuSans-Bold.ttf', 21)
    dots = {k: tuple(sum(p[i] for p in v)/len(v) for i in (0, 1)) for k, v in spots.items()}
    sides = {'e': sorted((k for k in dots if dots[k][0] < im.width/2), key=lambda k: dots[k][1]), 'd': sorted((k for k in dots if dots[k][0] >= im.width/2), key=lambda k: dots[k][1])}
    for side, keys in sides.items():                       # etiquetas nas margens, na altura da peça e sem se cobrir
        step, y = min(44, (im.height-60)/max(1, len(keys))), []
        for k in keys:
            y.append(max(dots[k][1], (y[-1] if y else 0)+step))
        over = max(0, y[-1]-(im.height-30))
        for i in range(len(y)-1, -1, -1):
            y[i] = min(y[i], im.height-30-step*(len(y)-1-i))
        for k, h in zip(keys, y):
            x = 46 if side == 'e' else im.width-46
            pen.line([(x, h), dots[k]], (255, 214, 64), 2)
            pen.ellipse([dots[k][0]-4, dots[k][1]-4, dots[k][0]+4, dots[k][1]+4], (255, 214, 64))
            text = k.split('|')[0]
            pen.rounded_rectangle([x-27, h-16, x+27, h+16], 9, (255, 255, 255), (30, 30, 30), 2)
            pen.text((x, h), text, (20, 20, 20), font, 'mm')
    im.save(out, quality=90)


def plate_table(m):
    out = ['| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |', '| ---: | --- | --- | ---: | --- | --- |']
    for r in m['pecas']:
        out.append(f'| {tag(r["peca"])} | `{r["peca"]}` | {", ".join(word[c] for c in r["cores"])} | {r["paredes"]} | {"sim" if r["suporte"] else "não"} | '
                   f'{" × ".join(n(c) for c in r["tamanho_na_mesa_mm"])} |')
    return out


NOTES = {
    1: 'Qualquer cor.', 2: 'Qualquer cor.', 3: 'Qualquer cor. Imprima o cubo de purga logo depois.',
    4: 'Os braços ficam em pé, com a mão na mesa. A cabeça é a peça com mais suporte: tire o suporte da boca com pinça, sem forçar os lábios.',
    5: 'O short fica de cabeça para baixo, com o cós na mesa.',
    6: 'O corpo da base fica de cabeça para baixo. Não ponha suporte dentro dele. Os 12 pinos vão deitados e podem ser de qualquer cor.',
    7: 'A barra (12) fica virada, com a face lisa na mesa.', 8: 'As chuteiras ficam com a sola na mesa.',
    9: 'Fica de cabeça para baixo, com a aba do escudo para cima. A aba é fina: tire da mesa pela borda, não por ela.',
    10: 'Peça larga e fina (1,2 mm). Mesa bem limpa, e espere esfriar antes de soltar.',
    11: 'Meiões com o cano na mesa e punhos deitados: as listras ficam paralelas à mesa, com poucas trocas de cor.',
    12: 'São 4 cores: branco, preto, vermelho e **dourado**. Ponha o dourado no lugar do cinza (posição 4 da AD5X). Peças pequenas: guarde num pote.',
    13: 'São 2 cores: branco e **vermelho-escuro**. Ponha o vermelho-escuro no lugar do cinza (posição 4 da AD5X). Peças minúsculas e frágeis.',
}


def main():
    folder = ROOT/'inspection/g3_v02'
    exploded(sys.argv[1], sys.argv[2], folder/'explodida_etiquetas.jpg')
    out = ['# Manual do operador · Mascote G3 v02', '',
           'Para quem vai imprimir e montar. Direita e esquerda são **do mascote**: a direita dele é a esquerda de quem olha de frente.', '',
           '**Arquivo:** `mascote_g3_mestre.3mf`, um só para tudo. Ele tem o escudo do clube: não publique e não mande para grupos abertos.', '',
           '> **Atenção:** o arquivo foi montado e conferido por programa, mas ainda **não foi aberto num fatiador**. Nada foi impresso. '
           'Se algo abrir diferente do que está aqui, pare e avise.', '',
           '## 1. Abrir o arquivo', '',
           '1. **AD5X:** abra no Orca-Flashforge como **projeto** (não como "só geometria"). O perfil salvo é o da AD5X: bico 0,4 mm, camada de 0,16 mm.',
           f'2. Confira: **{len(PLATES["mesas"])} mesas**, cada uma com a máquina no nome.',
           '3. Confira as 6 cores: 1 branco, 2 preto, 3 vermelho, 4 cinza, 5 dourado, 6 vermelho-escuro.',
           '4. **Ender-3 V3 e SPARKX i7:** abra o mesmo arquivo no Creality Print e troque a impressora. O perfil não passa de uma máquina para a outra: '
           'escolha o perfil da máquina e confira a tabela abaixo antes de fatiar.', '',
           '| Ajuste | Valor em todas as máquinas |', '| --- | --- |', '| Camada | 0,16 mm |', '| Paredes | 2; nas peças com furo de pino, 3 (já marcado peça por peça) |',
           '| Preenchimento | 15% gyroid |', '| Suporte | árvore automática, só nas peças marcadas |', '| Purga | jogar no suporte |', '',
           'Não gire as peças: a posição de cada uma foi escolhida para gastar menos suporte.', '',
           '## 2. Primeiro: cupons e cubo de purga', '',
           '**Não imprima o mascote antes desta parte.**', '',
           '### Cupons de folga (mesas 1, 2 e 3)', '',
           'Um por máquina. Cada cupom é uma régua com 12 furos e três pinos: 5, 8 e 10 mm.', '',
           '1. Espere esfriar e limpe só a rebarba solta.',
           '2. Passe cada pino pelos quatro furos da linha dele. A folga está gravada ao lado: 0,2 · 0,3 · 0,4 · 0,5 mm.',
           '3. Anote o **menor** furo em que o pino entra com a mão e não balança.', '',
           '| Máquina | Pino 5 | Pino 8 | Pino 10 |', '| --- | --- | --- | --- |', '| Ender-3 V3 | | | |', '| SPARKX i7 | | | |', '| AD5X | | | |', '',
           '- **Tudo em 0,4:** pode seguir.',
           '- **Deu outro número:** pare e mande a tabela. O furo é refeito no computador com um número só. Não resolva escalando a peça.', '',
           '### Cubo de purga (AD5X)', '',
           '**O cubo não está no arquivo**, porque não está no repositório do projeto. Use o seu, com pelo menos duas cores (branco e preto mostram melhor a mancha).', '',
           '1. No fatiador, anote as **gramas de purga** e o **número de trocas de cor**.',
           '2. Pese à parte o cubo e tudo que saiu de purga (torre e sobras).',
           '3. Divida o peso da purga pelo número de trocas: são as **gramas por troca**.',
           '4. Olhe o branco logo depois do preto. Se está limpo, repita com o multiplicador de purga menor: 1,0, depois 0,6, depois 0,3.',
           '5. Fique com o **menor multiplicador sem mancha** e use nas mesas 10 a 13.', '',
           '| Multiplicador | Peso do cubo (g) | Purga (g) | Trocas | g por troca | Branco limpo? |', '| ---: | --- | --- | --- | --- | --- |', '| 1,0 | | | | | |', '| 0,6 | | | | | |', '| 0,3 | | | | | |', '',
           '## 3. Mesa por mesa', '',
           '![As mesas do arquivo, vistas de cima](../../inspection/g3_v02/mesas.jpg)', '',
           'Em cada mesa, anote o que o fatiador mostrar e o que a balança der. O teto é 300 g para tudo, com alvo de 280 g.', '',
           '| Mesa | Peça (g) | Suporte (g) | Purga (g) | Tempo | Peso real (g) |', '| --- | --- | --- | --- | --- | --- |',
           *[f'| {m["mesa"]} | | | | | |' for m in PLATES['mesas']], '']
    for m in PLATES['mesas']:
        colors = ', '.join(word[c] for c in m['filamentos']) if m['mesa'] > 3 else 'qualquer uma'
        out += [f'### {m["nome"]}', '', f'**Máquina:** {m["maquina"]} · **Cor:** {colors}', '', NOTES[m['mesa']], '', *plate_table(m), '']
    size = {}
    for p in JOINTS['pins']:
        size.setdefault(tag(p['id']), []).append(p)
    out += ['## 4. Etiquetas', '', 'Quando a peça sair da mesa, cole um pedaço de fita com o número dela, num lugar que fique escondido.', '',
            '![Peças com as etiquetas](../../inspection/g3_v02/explodida_etiquetas.jpg)', '',
            '| Etiqueta | Peça | Etiqueta | Peça |', '| ---: | --- | ---: | --- |']
    keys = list(TAGS)
    for a, b in zip(keys[:14], keys[14:]+[None]):
        out.append(f'| {a} | {TAGS[a][1]} | {b or ""} | {TAGS[b][1] if b else ""} |')
    where = {'P1': 'central, do short ao peito', 'P2': 'pescoço', 'P3': 'ombros', 'P4': 'pernas', 'P5': 'tornozelos', 'P6': 'chuteira na base'}
    out += ['', '**Pinos.** Meça antes de usar: P2 e P3 são quase iguais, e P5 e P6 também.', '', '| Pino | Onde vai | Quantos | Lado (mm) | Comprimento (mm) |', '| --- | --- | ---: | ---: | ---: |']
    out += [f'| {k} | {where[k]} | {len(v)} | {v[0]["size_mm"]} | {n(v[0]["pin_length_mm"])} |' for k, v in sorted(size.items())]
    out += ['', '## 5. Montagem a seco', '', '**Monte tudo sem cola primeiro.** A ordem é a mesma da colagem. O que não encaixar, lixe de leve (lixa 220) onde ficar marcado. Nunca force.', '',
            '| Passo | Junte | Como entra | Confira |', '| ---: | --- | --- | --- |',
            '| 1 | 26 em cima de 27 | de cima para baixo | borda nivelada em toda a volta; os quatro furos alinhados |',
            '| 2 | 4 pinos P6, depois 22 e 23 | pinos na base, chuteiras por cima | sola assentada no rebaixo, sem balançar |',
            '| 3 | P5, depois 20 em 22 e 21 em 23 | de cima | tornozelo dentro da boca da chuteira; listras niveladas |',
            '| 4 | P4, depois 18 e 19, depois 17 | na direção das pernas | as duas pernas entram no short **ao mesmo tempo**: é a junta mais chata |',
            '| 5 | P1 no short | de cima | pino no prumo |', '| 6 | 12, 11, 10 e 9, nesta ordem | de cima, uma por vez | a aba vermelha desce pelo recorte das outras; sem degrau nas divisas |',
            '| 7 | P3, depois 13 e 14 no peito (8) | na direção do braço | vermelho encostado na manga, depois branco, depois preto |',
            '| 8 | 15 no punho 13, 16 no punho 14 | na direção do braço | o braço não gira |', '| 9 | 8 em cima de 9 | de cima | divisa branca e vermelha contínua |',
            '| 10 | 6 e 7 na cabeça (1) | pela frente | borda da pálpebra encostada |', '| 11 | 3 na cabeça | pela boca: recue e suba | encosto leve, até 0,15 mm |',
            '| 12 | 5 na cabeça | pela boca | encostada no assoalho |', '| 13 | 4 na cabeça | pela boca, reta, cerca de 2 mm acima do lugar; recue e desça | encosto leve, até 0,15 mm; não torça |',
            '| 14 | 2 na cabeça | por baixo | rente ao corte do pescoço |', '| 15 | P2, depois a cabeça no peito | de cima | encosta na gola em toda a volta e não gira |',
            '| 16 | 24 no peito e 25 no short | de frente | rente ao rebaixo; as estrelas são peças soltas, lisas atrás |', '',
            '![Mascote montado](../../inspection/g3_v02/montada_frente_e_costas.jpg)', '',
            '## 6. Pintura', '', 'Pinte a **íris e a pupila** de preto (um círculo só), com pincel fino, antes de colar os olhos. O branco do olho já sai na cor.', '',
            '## 7. Colagem', '',
            'Só depois da montagem a seco inteira. As colas abaixo são **sugestão a testar**: cole antes dois pedaços de sobra do mesmo filamento e tente soltar no dia seguinte.', '',
            '| Onde | Cola sugerida (a testar) | Quanto esperar |', '| --- | --- | --- |',
            '| Pinos, base, pernas e fatias da camisa | epóxi de dois componentes, de 5 minutos | segure 10 min; mexa só depois de 1 h; força total em 24 h |',
            '| Boca, olhos, punhos, escudos e estrelas | cianoacrilato em gel (tipo "super bonder" gel) | segure 30 s a 1 min; força total em 24 h |', '',
            '- O tempo que vale é o do rótulo da cola que você comprar.', '- Passe pouca cola, longe da borda, para não vazar na parte à vista.',
            '- Cola nos pinos: só num lado, até a peça seguinte assentar.', '- O cianoacrilato esbranquiça o preto: use gota pequena e lugar ventilado.', '- Use luva e abra a janela.',
            '- Cole em três blocos e deixe cada um curar: **base até o short** (passos 1 a 5), **camisa e braços** (6 a 9) e **cabeça** (10 a 14). Depois junte (15 e 16).', '',
            '## 8. Conferência final', '',
            '- [ ] As 27 peças e os 12 pinos foram usados, e não sobrou nada.', '- [ ] O mascote fica de costas para as letras FAC da base.',
            '- [ ] Nenhuma junta com degrau que a unha pegue.', '- [ ] Escudos e estrelas retos e rentes. Dá para ler FAC no peito; no short, anote se deu.',
            '- [ ] O topo da base não afunda ao apertar com o polegar.', '- [ ] Em pé numa mesa, não balança. Inclinado de leve para a frente, volta sozinho.',
            '- [ ] Peso total anotado, com suporte e purga, contra o teto de 300 g.', '- [ ] Fotos de frente, costas e dos dois lados.', '']
    (ROOT/'docs/g3/MANUAL_OPERADOR.md').write_text('\n'.join(out), encoding='utf-8')


if __name__ == '__main__':
    main()
