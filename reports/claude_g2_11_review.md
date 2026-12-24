# Parecer técnico da G2-11, revisão integrada da cabeça (V5)

Malha: `blender/blockout/mascote_sculpt_v05.blend`, a partir da V4. Absorve a G2-02. Medidas e prova de que o corpo
não mudou: [sculpt_v05_validation.md](sculpt_v05_validation.md). A comparação com REF-002 e REF-003 foi feita em
particular, na mesma escala, porque as referências não podem ser publicadas (RG-009).

![Cabeça, V4 e V5](../inspection/sculpt_v05/comparacao_cabeca.png)

![Boca, V4 e V5](../inspection/sculpt_v05/comparacao_boca.png)

A cabeça é uma forma nova (`scripts/sculpt_v05/shape.py`), sem mistura com as superfícies da V2, V3 ou V4. As
aprovações anteriores de crânio, focinho e pescoço deixam de valer para a forma e precisam ser refeitas na V5. A
nadadeira usa o mesmo campo da V3: acima de Z 194 os vértices coincidem com os da V4.

## Decisão do usuário

Em 24/12/2026 a V5 foi aprovada **como base**: o contorno de frente e de perfil está aprovado. A expressão e os
detalhes do rosto e do pescoço ficam para a tarefa seguinte (V6).

## Situação dos itens do pedido

| Item | O que mudou | Medida | O que ainda difere ou não foi medido |
| --- | --- | --- | --- |
| 1. Silhueta em ovo | Crânio estreito em cima, bochechas na altura da boca | Bochechas 38,1 mm ÷ supercílios 29,9 mm = 1,27 (≥ 1,2). Largura acima de Z 163: 38,0 mm (36–43) | — |
| 2. Supercílios | Dois arcos grossos em V, da têmpora à ponte do nariz | 29,9 mm de ponta a ponta (antes 35,2), 4,1 mm para dentro das bochechas de cada lado | De costas e em três quartos o arco ainda faz um pequeno ressalto além do crânio na mesma altura |
| 3. Olhos | Globo maior, pálpebra em aro, esclera aparente | Área visível 6,8 × 4,8 mm (antes 5,2 × 3,7) | A íris é só um rebaixo: sem cor, lê mais fraca que na referência |
| 4. Focinho | Bulbo redondo fundido ao lábio, narinas pequenas embaixo e nas laterais | Ponta em Y 39,77 (≤ 40). Bulbo construído com 15,4 mm, cerca de 40% do rosto | A largura do bulbo é cota de construção; o validador não a mede |
| 5. Queixo e pescoço | Sem o anel em volta da mandíbula; queixo redondo; pescoço reto até a gola; lábio de baixo em rolo fino | Altura queixo–crista 51,4 mm (48–53). Largura em Z 160: 37,9 mm | Um sulco raso, que o pedido não citava, separa a mandíbula do pescoço. De frente, as laterais de baixo são lisas; a referência tem dobras ali |
| 6. Dentes | 16 e 14, base larga, quase encostados, par central de cima maior | Central: 0,32 (cima) e 0,29 (baixo) da abertura de 10,1 mm. Menor largura 1,09 mm; menor raiz 1,28 mm; folgas 0–0,30 mm | Menos cheios que os da referência |
| 7. Brânquias | Dobras largas e rasas | Amplitude de construção na metade da V3 | Profundidade não medida na malha |
| 8. Canto da boca | Os dois lábios são rolos que terminam no mesmo ponto | — | Sem degrau na inspeção visual; não há medida automática |

## Limites

- Os dois limites novos (PC-002 e PC-003) estão em `docs/reverse_engineering/CHANGE_PROPOSALS.md`. Profundidade do
  focinho à nuca, sem a nadadeira: 63,96 mm (máximo 66). Nenhum limite impediu a forma.
- A mandíbula continua no alvo da G2-03: frente em Y 23,9, 15,9 mm atrás do focinho, queixo em Z 148,6.
- A largura da boca caiu junto com a forma nova (comissuras em X ±15,4).
- O corpo, a camisa e a gola são idênticos aos da V4.
- As peças da boca e os olhos são sólidos separados; a união fica para o G3. Sem fatiamento nem cupom.
- F-005, F-007 e F-008 continuam `open` até a aprovação visual, assim como F-001 e F-002.
- C-MOUTH-001 (cor da boca) continua aberto.
- Só Blender 4.0.2 foi usado. A 4.3.2 continua sem verificação.

## Como refazer

```bash
V05_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v04.blend --python-exit-code 1 -P scripts/sculpt_v05/build.py
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v05/validate.py
blender -b blender/blockout/mascote_sculpt_v05.blend -P scripts/render_blockout_v02.py -- inspection/sculpt_v05 01,02,03,04,05,06,07,08,12,13,14,15,16
blender -b blender/blockout/mascote_sculpt_v04.blend -P scripts/render_blockout_v02.py -- inspection/sculpt_v05/v4 15,16
python3 scripts/sculpt_v05/sheets.py
```
