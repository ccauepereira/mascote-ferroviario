# Validação da V6 (expressão e detalhes do rosto e do pescoço)

Fase do catálogo: **C** (completa).

Medições em mm, com `mascote_sculpt_v06.blend` salvo e reaberto em Blender 4.0.2. A V5 foi medida na mesma execução. Faixas de `engineering/specifications/modeling_constraints.json`. **Aprovação dimensional não significa aprovação visual.**

## Dimensões

| Grandeza | V5 | V6 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | +0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 51.36 | 52.97 | +1.61 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 38.03 | 40.01 | +1.98 | 36–43 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | +0.00 | 86–94 | Dentro |
| Braços com punhos | 106.99 | 106.99 | +0.00 | 104–108 | Dentro |
| Focinho, Y máximo | 39.77 | 39.46 | -0.32 | 35.8–40 | Dentro |
| Focinho, Z da ponta | 171.95 | 167.00 | -4.95 | — | — |
| Queixo, Z mínimo | 148.64 | 147.03 | -1.61 | — | — |
| Punho, Z mínimo | 74.46 | 74.46 | +0.00 | — | — |
| Cauda, Z da ponta | 71.96 | 71.96 | +0.00 | 66–73 | Dentro |
| Cauda, Z do arco inferior | 28.94 | 28.94 | +0.00 | 28–39 | Dentro |
| Cauda, Y posterior | -57.31 | -57.31 | +0.00 | — | — |
| Folga cauda–membro inferior | 6.03 | 6.03 | +0.00 | ≥ 5 | Dentro |
| Folga mãos–shorts | 4.94 | 4.94 | +0.00 | ≥ 0.8 | Dentro |
| Cabeça, profundidade do focinho à nuca sem a nadadeira | 63.96 | 63.10 | -0.86 | 52–66 | Dentro |

## Inclinação e nadadeira

- Ângulo medido na calota (melhor encaixe da V5 girada): 8.00°; pedido 8°: Sim.
- Sem ajuste, a ponta da nadadeira da V5 subiria a Z 203.42. A nadadeira foi reduzida de 10.8 para 7.4 mm de altura acima do crânio (3.5 mm a menos), e o topo ficou em Z 200.00. O tamanho da cabeça não mudou.

## Prova de que o corpo não mudou

- Objetos no arquivo: 30 na V5, 30 na V6, câmeras e luzes incluídas. Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.
- Objetos com diferença, todos da cabeça: Cabeça • focinho e mandíbula, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua, Olho D, Olho E.
- Objetos idênticos aos da V5: 22, entre eles a camisa com a gola.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v03.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v04.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v05.blend` igual ao aprovado (hash do git): Sim.

## Topologia

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | Volume (mm³) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cabeça • focinho e mandíbula | 95970 | 1 | 0 | 0 | 0 | 0 | 53158 |
| Língua | 2972 | 1 | 0 | 0 | 0 | 0 | 827 |
| Olho D | 7490 | 1 | 0 | 0 | 0 | 0 | 302 |
| Olho E | 7490 | 1 | 0 | 0 | 0 | 0 | 302 |
| Gengiva superior | 1650 | 1 | 0 | 0 | 0 | 0 | 266 |
| Gengiva inferior | 1266 | 1 | 0 | 0 | 0 | 0 | 220 |
| Dentes superiores | 2268 | 14 | 0 | 0 | 0 | 0 | 224 |
| Dentes inferiores | 1944 | 12 | 0 | 0 | 0 | 0 | 176 |

## Paredes finas da cabeça

Menor espessura entre faces opostas da malha, só onde fica abaixo de 1,8 mm. O mínimo aqui, 0.8 mm, é provisório (duas linhas de um bico de 0,4 mm); o valor do projeto sai do G3.

| Onde | Espessura (mm) | Ponto | Resultado |
| --- | ---: | --- | --- |
| narinas e poros | 0.92 | X 5.0, Y 35.3, Z 164.5 | Sim |
| mandíbula e piso da boca | 1.75 | X 7.6, Y 17.6, Z 152.9 | Sim |

## Assimetria proposital (P6 e P7, `by_design`)

- Desvio ao espelho nas zonas de P6 e P7: até 1.19 mm, proposital.
- Desvio no resto da cabeça: até 0.068 mm. Simétrica fora das duas zonas: Sim.

## Medidas de expressão

Vista frontal e perfil por raios paralelos, em escala 1:1. As do rosto são feitas nos eixos da cabeça, porque a referência está de cabeça reta; as do pescoço, na pose final. D é o lado direito anatômico (X+). Referência: `engineering/measurements/expression_measures.csv` (`reference_estimate`).

| Medida | V5 | V6 | Referência | Desvio da V6 | Tolerância | Resultado |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Íris coberta pela pálpebra de cima (fração) | 0.00 | 0.35 (D 0.44 · E 0.26) | 0.28 | +0.07 | ±0.10 | Sim |
| Supercílio à frente do olho, de perfil (mm) | 6.2 | 7.1 | 7.6 | -0.5 | ±3; mínimo 2 | Sim |
| Inclinação da borda do supercílio (°) | 23.0 | 32.1 (D 31.7 · E 32.6) | 40.5 | -8.4 | ±10 | Sim |
| Canto da boca abaixo do centro da íris (mm) | 6.3 | 5.8 (D 5.2 · E 6.4) | 6.1 | -0.3 | ±1.5 | Sim |
| Canto da boca abaixo do centro da ponta do focinho (mm) | 0.6 | -0.6 (D -1.2 · E -0.0) | 0.7 | -1.2 | ±1.5 | Sim |
| Largura do focinho ÷ largura do rosto (razão) | 0.45 | 0.45 | 0.39 | +0.06 | ±0.06 | Sim |
| Abertura da boca, altura ÷ largura (razão) | 0.32 | 0.30 | 0.35 | -0.05 | ±0.06 | Sim |
| Espaço entre dentes ÷ largura do dente (razão) | 0.01 | 0.01 | 0.09 | -0.08 | ±0.10 | Sim |
| Ângulo entre a mandíbula, por baixo, e o pescoço (°) | 131.2 | 83.6 | 98.1 | -14.5 | ±25 | Sim |
| Pescoço visível de cada lado da mandíbula (mm) | 0.7 | 4.0 | 4.9 | -0.8 | ±2 | Sim |

- No corte pelo meio do olho visível, o supercílio fica 4.9 mm à frente do globo (V5: 2.3; mínimo pedido: 2): Sim.
- Olho visível de frente, largura × altura: Olho D 7.2 × 4.2 (V5: 6.8 × 4.8); Olho E 7.2 × 3.9 (V5: 6.8 × 4.8).
- Ponto mais fundo da curva sob o queixo: Y 6.3, Z 150.7.

## Mandíbula, nos eixos da cabeça

- Frente entre Z 148 e 156: Y 23.90 (alvo 20–24): Sim.
- Recuo em relação à ponta do focinho: 15.89 (alvo 12–16): Sim.
- Queixo: Z 149.13 antes da inclinação (alvo ≈149; aceito 148,4–150,2): Sim.
- Folga entre o queixo e a camisa, na pose final: 1.71 mm, sem vértice dentro dela: Sim.

## Contorno: V6 contra a V5 inclinada

Maior distância entre os dois contornos em cada região.

| Vista | Região | Maior desvio (mm) | Onde |
| --- | --- | ---: | --- |
| frente | nadadeira | 1.97 | X 0.0, Z 200.0 |
| frente | crânio | 0.34 | X -3.6, Z 192.0 |
| frente | supercílios | 1.08 | X 13.9, Z 184.2 |
| frente | rosto | 0.33 | X -16.6, Z 178.0 |
| frente | mandíbula e pescoço (mudança pedida) | 1.74 | X -20.6, Z 157.8 |
| perfil | nadadeira | 3.48 | Y -17.8, Z 199.5 |
| perfil | testa e supercílios | 1.28 | Y 21.2, Z 184.1 |
| perfil | crânio | 1.38 | Y 1.0, Z 191.5 |
| perfil | focinho | 1.53 | Y 29.2, Z 173.9 |
| perfil | lábio e queixo | 0.81 | Y 19.4, Z 148.8 |
| perfil | nuca | 2.06 | Y -21.6, Z 162.6 |
| perfil | sob o queixo e pescoço (mudança pedida) | 4.13 | Y -20.3, Z 148.2 |

## Nadadeira

- Menor espessura a 1 mm da borda: 3.62 mm em Y -23.4, Z 199.0 (mínimo 2.6): Sim.

## Dentes

| Arcada | Dentes | Menor largura a 1 mm da ponta (mínimo 0,9) | Menor raiz na gengiva | Parte exposta, do meio ao canto | Raízes dentro da gengiva |
| --- | ---: | ---: | ---: | --- | ---: |
| superior | 14 | 1.28 | 0.87 | 4.7, 3.9, 3.7, 3.5, 3.1, 2.6, 2.1 | 14 |
| inferior | 12 | 1.35 | 0.89 | 3.6, 3.6, 3.4, 3.0, 2.7, 2.3 | 12 |

## Tabela dos detalhes R e P

Relevo: o menor entre as operações do detalhe, medido na malha salva contra a mesma cabeça sem ele, já com a perda da suavização. Largura à meia altura. **Feito** = atinge 0,5 mm de relevo e 0,8 mm de largura, ou a medida própria da linha. **Parcial** = existe, mas abaixo disso.

| ID | Detalhe | Nível | Intensidade | Relevo (mm) | Largura (mm) | Medida | Estado |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| R-EYE | Olho fundo sob a pálpebra | primário | 1 | — | — | íris 35% coberta; supercílio 4.9 mm à frente do globo | feito |
| R-BROW | Marquise do supercílio | primário | 1 | 0.52 | 1.37 | — | feito |
| R-SNOUT | Bulbo, asas e sulco do focinho | primário | 1 | 0.57 | 2.42 | — | feito |
| R-SMILE | Dobras do sorriso | primário | 1 | 0.55 | 1.66 | — | feito |
| R-TEETH | Dentes densos | primário | 1 | — | — | 14 em cima e 12 embaixo; espaço de 0.01 da largura; menor largura 1.28 mm | feito |
| R-NECK | Pescoço separado da cabeça | primário | 1 | 0.53 | 1.95 | — | feito |
| P1 | Barriga branca | cor | 0.8 | 0.54 | — | 14192 faces; 805 mm² à direita e 791 à esquerda; 1 área contínua | feito |
| P2 | Poros sensoriais | terciário | 0.8 | 0.50 | 1.35 | — | feito |
| P3 | Cinco fendas branquiais | terciário | 0.75 | 0.51 | 1.48 | — | feito |
| P4 | Pálpebra de baixo grossa | primário | 1 | 0.51 | — | — | feito |
| P5 | Sulcos labiais | secundário | 0.8 | 0.52 | 1.72 | — | feito |
| P6 | Sorriso de canto | primário | 1 | 1.15 | — | canto direito 1.15 mm mais alto | feito |
| P7 | Supercílio direito mais baixo | primário | 1 | 0.59 | — | borda do supercílio direito 0.59 mm mais baixa sobre o olho | feito |
| P8 | Rugas de rosnado | secundário | 0.8 | 0.52 | 1.61 | — | feito |
| P9 | Covinha no queixo | terciário | 0.7 | 0.53 | 2.27 | — | feito |
| P10 | Masseter saltado | secundário | 0.8 | 0.63 | — | — | feito |
| P11 | Pescoço de touro | secundário | 0.8 | 0.70 | — | — | feito |
| P12 | Ponta da língua | secundário | 0.8 | — | — | 4.6 mm de língua à vista entre os dentes, de frente | feito |
| P13 | Linha lateral | terciário | 0.7 | 0.51 | 1.49 | — | feito |
| P14 | Espiráculo | terciário | 0.7 | 0.53 | 1.80 | — | feito |
| P15 | Ponte com plano superior | secundário | 0.8 | 1.12 | — | — | feito |
| P16 | Nadadeira com nervuras | terciário | 0.7 | 0.55 | 2.64 | — | feito |
| P17 | Ângulo da mandíbula | secundário | 0.8 | 0.77 | — | — | feito |
| P18 | Pés de galinha | secundário | 0.8 | 0.51 | 1.39 | — | feito |
| P19 | Rugas entre os supercílios | primário | 0.9 | 0.51 | 1.79 | — | feito |
| P20 | Brilho do olho | terciário | 0.8 | 0.87 | — | ponto de 0.94 mm de diâmetro | feito |
| P21 | Onda no lábio de cima | secundário | 0.8 | 0.54 | — | — | feito |
| P22 | Gengiva recortada | secundário | 0.8 | 0.51 | — | gengiva 0.51 mm mais curta no meio do dente que entre os vizinhos | feito |
| P23 | Presas | primário | 1 | 0.86 | — | par central 0.86 mm mais longo que o vizinho; 5° para dentro | feito |
| P24 | Maçãs do rosto | primário | 1 | 0.55 | — | — | feito |
| P25 | Dobras da garganta | terciário | 0.7 | 0.51 | 1.09 | — | feito |
| P26 | Trapézio | secundário | 0.8 | 0.88 | — | — | feito |
| P27 | Pele sobre a gola | terciário | 0.8 | 0.56 | — | — | feito |
| P28 | Narinas dilatadas | secundário | 0.8 | 0.51 | — | — | feito |
| P29 | Cabeça inclinada | primário | 1 | — | — | 8.00° medidos na calota | feito |
| P30 | Bochecha sob o olho | primário | 1 | 0.54 | — | — | feito |

- Maior distância entre a malha salva e a receita do catálogo: 0.15 mm, em X 8.9, Y 29.4, Z 165.8 (até 0,3): Sim.

Por operação (relevo × largura, mm): P1 0.54; P10#0 0.63; P11#0 0.70; P11#1 0.82; P13#0 0.51 × 1.49; P14#0 0.53 × 1.80; P15 1.12; P16 0.74; P16#0 0.55 × 2.64; P16#1 0.55 × 2.78; P16#2 0.55 × 2.72; P17#0 0.77; P18#0 0.51 × 2.67; P18#1 0.53 × 1.39; P19#0 0.51 × 1.79; P2#0 0.50 × 1.35; P21 0.54; P24#0 0.55; P25#0 0.51 × 1.09; P26#0 0.88; P27 0.56; P28 0.51; P3#0 0.54 × 1.48; P3#1 0.52 × 1.56; P3#2 0.51 × 1.55; P3#3 0.51 × 1.56; P3#4 0.51 × 1.59; P30 0.54; P4 0.51; P5#0 0.53 × 1.72; P5#1 0.52 × 2.04; P8#0 0.52 × 1.62; P8#1 0.53 × 1.61; P9#0 0.53 × 2.27; R-BROW#0 0.60 × 1.37; R-BROW#1 0.52 × 1.73; R-NECK#0 0.90; R-NECK#1 0.67; R-NECK#2 0.56 × 1.95; R-NECK#3 0.53 × 1.96; R-SMILE#0 0.84 × 2.70; R-SMILE#1 0.78 × 2.60; R-SMILE#2 0.55 × 1.66; R-SNOUT#0 0.57; R-SNOUT#1 0.63 × 2.42.

## Contatos

| Verificação | Resultado |
| --- | --- |
| Dentes superiores sem cruzar Dentes inferiores | Sim |
| Dentes superiores sem cruzar Gengiva inferior | Sim |
| Dentes inferiores sem cruzar Gengiva superior | Sim |
| Dentes superiores sem cruzar Língua | Sim |
| Dentes inferiores sem cruzar Língua | Sim |
| Gengiva superior sem cruzar Gengiva inferior | Sim |
| Gengiva superior apoiado na cabeça (malhas se cruzam) | Sim |
| Gengiva inferior apoiado na cabeça (malhas se cruzam) | Sim |
| Língua apoiado na cabeça (malhas se cruzam) | Sim |
| Olho D apoiado na cabeça (malhas se cruzam) | Sim |
| Olho E apoiado na cabeça (malhas se cruzam) | Sim |
| Vértices do pescoço (Z < 148, Y < 0) para fora da camisa, V5 → V6 | 0 → 0 |

## Alcance

Não foram verificados união das malhas, centro de massa, conectores, fatiamento ou ensaio físico. Os mínimos são geométricos: a imprimibilidade depende do cupom do G3/G4. Semelhança com a referência é julgamento visual. Nenhum STL ou 3MF foi gerado.

**Pendências numéricas: 0**
