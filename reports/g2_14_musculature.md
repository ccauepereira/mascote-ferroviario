# Parecer técnico da G2-14, musculatura e mãos (V8)

Malha: `blender/blockout/mascote_sculpt_v08.blend`, a partir da V7.2. Medidas, contorno e prova do que não mudou estão em
[sculpt_v08_validation.md](sculpt_v08_validation.md). A comparação com REF-002 e REF-003 foi feita em particular.
**Aprovação técnica não é aprovação visual: a V8 aguarda a sua.**

![Corpo inteiro, V7.2 e V8](../inspection/sculpt_v08/fase_d_geral.png)

![Mãos, V7.2 e V8](../inspection/sculpt_v08/fase_a_maos.png)

![Braços, V7.2 e V8](../inspection/sculpt_v08/fase_b_bracos.png)

![Pernas, V7.2 e V8](../inspection/sculpt_v08/fase_c_pernas.png)

![Tronco, V7.2 e V8](../inspection/sculpt_v08/fase_d_tronco.png)

## Como funciona

`engineering/specifications/body_details.json` é a fonte da forma; cada detalhe tem `enabled` e `intensity`, e
`scripts/sculpt_v08/build.py` lê o arquivo. As massas entram no campo implícito; veias, tendões, sulcos e dobras são
aplicados depois da malha, ao longo de curvas. Tabela legível: [BODY_DETAILS.md](../docs/reverse_engineering/BODY_DETAILS.md).

## Diagnóstico do pedido

| Problema da V7 | Causa confirmada | O que a V8 faz |
| --- | --- | --- |
| Mão em luva | Dedos sobrepostos, união suave, malha de 0,45 mm | Mãos como peças próprias, malha fina, união dura entre os dedos; a união com o antebraço fecha |
| Listras no braço | **Não era a tabela do loft**: o cone aproximado de `mesh.chain()` ondulava a cada 1 mm | Cone exato nas massas do braço, sem alisamento; o validador reprova ondulação periódica |
| Joelho em esfera | Elipsoide único | Gota do vasto, patela achatada e tendão |
| Costas marcadas demais | Volume de escápula e coluna na camisa | Menos volume e sulcos largos e rasos |

## Situação de cada item

| Item | O quê | Situação | Medido (relevo × largura) | Intensidade |
| --- | --- | --- | --- | ---: |
| R-HAND | Punho fechado, dedos separados, nós, polegar | Feito | 3 vales de 0.74 mm ou mais, 1.1 mm de largura; 4 nós de 1.2, 1.23, 0.97, 0.85 mm | 1 |
| R-ARM | Deltoide, bíceps, braquial, tríceps, antebraço, punho | Feito na parte que aparece | 0.69 × 2.52 mm | 1 |
| R-TORSO | Peito e dorsais sob a camisa, suaves | Feito | 0.60 × 3.72 mm | 1 |
| R-LEG | Joelho, quadríceps e panturrilha | Parcial | volumes; o short e o meião cobrem quase toda a perna | 1 |
| R-SHIRT | Gola, costuras, faixas, escudo | Não feito | G2-15 | — |
| R-SHORTS | Cós, costuras, barra, escudo | Não feito | G2-15 | — |
| R-SOCK | Punho do meião, canelado | Não feito | PARTS-01 | — |
| R-CLEAT | Painéis, cadarço, sola lisa | Não feito | PARTS-01 | — |
| R-TAIL | Caminho e gancho da cauda | Já entregue na V7.2 | protegida | — |
| B1 | Veias de fisiculturista (antebraço e bíceps) | Feito | 0.72 × 1.07 mm | 1 |
| B2 | Dobras nos nós e tendões no dorso | Feito | 0.54 × 1.51 mm | 1 |
| B3 | Palmas mais claras | Descartado | UD-022 | — |
| B4 | Nadadeira do antebraço | Feito | base 2.17 mm, borda 1.93 mm, 6.56 mm para fora | 1 |
| B5 | Quina e parte de baixo da cauda | Não feito | G2-16 | — |
| B6 | Costuras | Não feito | G2-15 | — |
| B7 | Ribana | Não feito | G2-15 | — |
| B8 | Cordão do short | Não feito | G2-15 | — |
| B9 e B10 | Nome e número nas costas | Descartado | UD-015 | — |
| B11 | Meião canelado | Não feito | PARTS-01 | — |
| B12 | Chuteira detalhada | Não feito | PARTS-01 | — |
| B13 | Texto na lateral da base | Descartado | UD-016 | — |
| B14 | Tecido esticado | Não feito | G2-15 | — |
| B15 | Gomos do abdômen | Feito, suave | 0.64 × 2.41 mm | 1 |
| B16 | Trapézio e clavícula | Feito, suave | 0.48 × 4.14 mm | 1 |
| B17 | Escápulas e dorsais | Feito, suave | 1.14 × 7.25 mm | 1 |
| B18 | Dobras no cotovelo | Feito | 0.56 × 1.03 mm | 1 |
| B19 | Bainha do furo da cauda | Não feito | G2-15 | — |
| B20 | Três cabeças do deltoide | Parcial | 0.68 × 4.32 mm; duas cabeças ficam sob a manga e só se leem pelo tecido | 1 |
| B21 | Tendões do punho | Feito | 0.69 × 1.08 mm | 1 |
| B22 | Flexores e extensores separados | Feito | 0.53 × 2.81 mm | 1 |
| B23 | Bíceps com pico e divisão | Feito | 0.56 × 1.87 mm | 1 |
| B25 | Joelho musculoso | Feito | 0.83 × 2.40 mm | 1 |
| B26 | Quadríceps separado abaixo do short | Parcial | só volumes; um sulco cairia na faixa reservada da bainha | 1 |
| B27 | Panturrilha em diamante | Parcial | 1.57 × 2.27 mm; o meião cobre a maior parte | 1 |
| B28 | Faixa lateral da coxa | Parcial | 0.55 × 1.74 mm; curta | 1 |
| B29 | Veia na panturrilha | Feito | 0.68 × 0.97 mm; uma por perna | 1 |
| B30 | Dobras de pele no punho fechado | Feito | 0.83 × 1.14 mm | 1 |

## Onde a entrega fica abaixo do pedido

- **As mãos leem mais abertas e ossudas que o punho cheio da V7.2**, principalmente de frente. É o preço dos sulcos
  fundos entre os dedos. O contorno voltou à tolerância depois de levar dedos, polegar e palma 1,4 mm para dentro e 1,2 mm
  para baixo, mas a média das mãos ainda é pior que a da V7.2.
- **Resta um vinco fino no punho**, onde as superfícies do braço e da mão se cruzam (cerca de 0,2 mm).
- **As veias ainda lembram cordões** em alguns ângulos do antebraço.
- **As pernas mostram pouco:** entre a barra do short e o meião sobram cerca de 13 mm. B26, B27 e B28 ficaram parciais.
- **Não há relevo a 3 mm das interfaces congeladas**, o que limita o alto do braço.
- As mãos entram 3 mm no antebraço como peças separadas; unir ou dividir é decisão do G3.

## Quanto a superfície saiu da V7.2

| Peça | Percentil 95 (mm) | Máximo (mm) |
| --- | ---: | ---: |
| Braço e mão D | 2.63 | 6.71 |
| Perna D | 0.96 | 2.60 |
| Camisa | 0.90 | 1.23 |

A saída maior no braço é a das veias e da nadadeira, relevos intencionais; o contorno continua dentro da tolerância da
G2-13 (tabela no relatório de validação).
