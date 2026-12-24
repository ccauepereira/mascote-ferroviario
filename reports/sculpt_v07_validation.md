# Validação da V7 (contorno do corpo e interfaces)

Medições em mm, com `mascote_sculpt_v07.blend` salvo e reaberto em Blender 4.0.2; a V6 foi medida na mesma execução. **Aprovação técnica não significa aprovação visual.**

## Dimensões

| Grandeza | V6 | V7 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | -0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 52.97 | 52.97 | +0.00 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 40.01 | 40.01 | +0.00 | 36–43 | Dentro |
| Cabeça, profundidade do focinho à nuca sem a nadadeira | 63.10 | 63.10 | +0.00 | 52–66 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | -0.01 | 86–94 | Dentro |
| Deltoides em Z 143 | 93.07 | 86.49 | -6.58 | — | — |
| Braços com punhos | 106.99 | 106.82 | -0.17 | 104–108 | Dentro |
| Focinho, Y máximo | 39.46 | 39.46 | +0.00 | 35.8–40 | Dentro |
| Cauda, Z da ponta | 71.96 | 88.57 | +16.61 | — | — |
| Cauda, Z do arco inferior | 28.94 | 53.55 | +24.61 | — | — |
| Cauda, Y posterior | -57.31 | -52.31 | +5.00 | — | — |
| Chuteira, extensão em X | 25.80 | 26.47 | +0.68 | — | — |
| Chuteira, extensão em Y | 48.04 | 39.62 | -8.43 | — | — |
| Folga cauda–membro inferior | — | 8.64 | — | ≥ 5 | Dentro |
| Folga mãos–shorts | — | 6.36 | — | ≥ 0.8 | Dentro |

As faixas antigas da ponta (66–73) e do arco (28–39) da cauda não se aplicam: descrevem o gancho lateral da V2 e `modeling_constraints.json` manda revê-las antes de refazer a cauda. A conferência usa a REF-003, abaixo.

| Folga | V7 (mm) | Mínimo | Resultado |
| --- | ---: | ---: | --- |
| Cauda–base | 41.55 | 20 | Sim |
| Coxa–coxa | 15.01 | 5 | Sim |
| Queixo–camisa | 1.75 | 0.5 | Sim |

## Preservação da cabeça e dos demais objetos protegidos

Cada objeto é comparado por SHA-256 de transformação, coordenadas de todos os vértices, faces, materiais, modificadores e, em câmeras e luzes, propriedades.

| Objeto protegido | Vértices | Faces | Idêntico à V6 |
| --- | ---: | ---: | --- |
| Cabeça • focinho e mandíbula | 95970 | 96112 | Sim |
| Olho D | 7490 | 7584 | Sim |
| Olho E | 7490 | 7584 | Sim |
| Gengiva superior | 1650 | 1664 | Sim |
| Gengiva inferior | 1266 | 1280 | Sim |
| Dentes superiores | 2268 | 2464 | Sim |
| Dentes inferiores | 1944 | 2112 | Sim |
| Língua | 2972 | 2970 | Sim |
| Escudo | 184 | 184 | Sim |

- Também idênticos: 01_frontal, 02_traseira, 03_lateral_esquerda, 04_lateral_direita, 05_tres_quartos, Preenchimento, Principal, Recorte.
- Alterados, todos do corpo: Braço D, Braço E, Camisa • caixa torácica, Cauda, Chuteira D, Chuteira E, Meião D, Meião E, Perna D, Perna E, Shorts • pelve e coxas.
- Absorvidos: Punho fechado D → Braço D; Punho fechado E → Braço E. A mão passou a fazer parte da malha do braço (F-013). Nenhum outro nome mudou.
- Materiais e coleções dos objetos alterados iguais aos da V6: Sim.
- Olhos, supercílios, boca, focinho e inclinação de 8° (PC-002 e PC-003) não mudam, porque malha e transformação são as mesmas. Só duas medidas de expressão dependem da camisa, e foram refeitas:
  - pescoço visível de lado: 4.0 → 4.0 mm: Sim;
  - ângulo entre mandíbula e pescoço: 83.6° → 83.6°: Sim.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v03.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v04.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v05.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v06.blend` igual ao aprovado (hash do git): Sim.

## Topologia

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | Volume (mm³) | Parede mínima (mm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Camisa • caixa torácica | 68468 | 1 | 0 | 0 | 0 | 0 | 131960 | 22.54 |
| Shorts • pelve e coxas | 40620 | 1 | 0 | 0 | 0 | 0 | 62431 | 21.01 |
| Cauda | 20918 | 1 | 0 | 0 | 0 | 0 | 13230 | 3.81 |
| Braço D | 32098 | 1 | 0 | 0 | 0 | 0 | 18303 | 6.53 |
| Braço E | 32098 | 1 | 0 | 0 | 0 | 0 | 18303 | 6.63 |
| Perna D | 25280 | 1 | 0 | 0 | 0 | 0 | 14773 | 8.86 |
| Perna E | 25280 | 1 | 0 | 0 | 0 | 0 | 14773 | 8.86 |
| Meião D | 15576 | 1 | 0 | 0 | 0 | 0 | 8290 | 11.70 |
| Meião E | 15576 | 1 | 0 | 0 | 0 | 0 | 8290 | 10.68 |
| Chuteira D | 16224 | 1 | 0 | 0 | 0 | 0 | 7785 | 9.68 |
| Chuteira E | 16224 | 1 | 0 | 0 | 0 | 0 | 7785 | 9.68 |

As normais apontam para fora (volume positivo). A parede é medida entre faces opostas; as peças são sólidas, então o menor valor aparece em bordas e pontas. Paredes ocas, divisão e encaixes ficam para o G3.

## Simetria, roupas e apoio

- Braço: desvio ao espelho 0.000 mm: Sim.
- Perna: desvio ao espelho 0.000 mm: Sim.
- Meião: desvio ao espelho 0.000 mm: Sim.
- Chuteira: desvio ao espelho 0.000 mm: Sim.
- Camisa • caixa torácica: desvio ao espelho 0.018 mm: Sim.
- Shorts • pelve e coxas: desvio ao espelho 0.031 mm: Sim.
- Cauda: desvio ao espelho 0.004 mm: Sim.
- perna dentro do short acima de Z 69,5: 0 pontos para fora: Sim.
- perna dentro do meião abaixo de Z 51: 0 pontos para fora: Sim.
- meião dentro da chuteira abaixo de Z 24,8: 0 pontos para fora: Sim.
- braço dentro da manga acima de Z 133: 0 pontos para fora: Sim.
- Sola D: Z 12.000, plana e sem travas (UD-008), 2661/2661 pontos sobre a base: Sim.
- Sola E: Z 12.000, plana e sem travas (UD-008), 2661/2661 pontos sobre a base: Sim.

| Par de peças | Situação esperada | V7 | Resultado |
| --- | --- | --- | --- |
| 14 pares que não podem se tocar | separados | todos separados | Sim |
| 8 pares de encaixe | sobrepostos até o G3 | todos sobrepostos | Sim |
| Camisa • caixa torácica × Cauda | a raiz da cauda nasce sob a camisa, dentro do short | sobrepostas dentro do short | informativo |

## Contorno contra as referências

Distância simétrica entre o contorno visível da malha e o da referência, nas quatro vistas ortográficas. Referências são estimativas em perspectiva (`reference_estimate`). Tolerância da média: erro de leitura da ES-03 (1,00 mm na REF-002; 1,97 mm na REF-003), ponderado pelos pontos; P95: o dobro. Por vista em `engineering/measurements/v07_contour_comparison.csv`.

| Região | V6 média / P95 / máx. | V7 média / P95 / máx. | Tolerância média / P95 | Dentro | Avaliação |
| --- | ---: | ---: | ---: | --- | --- |
| Ombros e mangas | 2.31 / 5.40 / 6.0 | 1.04 / 2.50 / 3.1 | 1.46 / 2.93 | Sim | melhorou |
| Tronco | 3.58 / 9.18 / 13.4 | 0.98 / 2.85 / 3.5 | 1.74 / 3.48 | Sim | melhorou |
| Braços | 2.62 / 7.89 / 10.5 | 0.86 / 2.50 / 3.6 | 1.66 / 3.32 | Sim | melhorou |
| Antebraços | 2.72 / 5.84 / 6.6 | 0.78 / 2.00 / 2.5 | 1.65 / 3.30 | Sim | melhorou |
| Mãos | 3.50 / 7.77 / 9.1 | 0.68 / 2.06 / 2.6 | 1.64 / 3.28 | Sim | melhorou |
| Short | 3.61 / 7.60 / 13.5 | 0.74 / 1.75 / 3.2 | 1.65 / 3.30 | Sim | melhorou |
| Coxas e joelhos | 5.55 / 27.00 / 29.3 | 0.74 / 1.58 / 5.3 | 1.65 / 3.30 | Sim | melhorou |
| Panturrilhas (meião) | 3.93 / 8.05 / 17.6 | 0.43 / 1.25 / 1.9 | 1.65 / 3.29 | Sim | melhorou |
| Tornozelos (meião) | 2.68 / 6.75 / 8.5 | 0.55 / 1.50 / 2.7 | 1.66 / 3.31 | Sim | melhorou |
| Chuteiras | 2.11 / 6.33 / 9.1 | 0.59 / 1.41 / 2.7 | 1.66 / 3.32 | Sim | melhorou |
| Cauda | 10.92 / 38.30 / 45.9 | 0.69 / 1.50 / 4.0 | 1.97 / 3.94 | Sim | melhorou |

Por vista: 41 de 41 combinações dentro da tolerância; 40 melhoraram, 1 ficaram iguais e 0 pioraram.

## Marcos e proporções

Tolerância: o dobro do erro de leitura, porque cada medida combina dois pontos.

| Medida | Referência | V6 | V7 | Desvio da V7 | Tolerância | Dentro |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Largura dos deltoides em Z 143 | 87.53 | 93.50 | 86.50 | -1.03 | ±2.00 | Sim |
| Largura total com os braços | 107.20 | 107.50 | 107.00 | -0.20 | ±2.00 | Sim |
| Largura da cintura em Z 102,5 | 45.69 | 51.00 | 44.00 | -1.69 | ±2.00 | Sim |
| Altura da barra da camisa sobre o cós, no eixo | 88.40 | 82.88 | 88.62 | +0.22 | ±2.00 | Sim |
| Largura do short na bainha, em Z 69,5 | 62.87 | 60.00 | 62.50 | -0.37 | ±2.00 | Sim |
| Altura do ponto baixo da bainha | 54.41 | 51.12 | 53.88 | -0.53 | ±2.00 | Sim |
| Altura do ponto alto da borda do meião | 42.58 | 35.62 | 43.12 | +0.55 | ±2.00 | Sim |
| Largura externa dos meiões | 65.74 | 70.00 | 66.00 | +0.26 | ±2.00 | Sim |
| Altura da base do punho | 66.24 | 62.38 | 65.88 | -0.36 | ±2.00 | Sim |
| Largura do punho em Z 89,4 | 19.17 | 16.50 | 19.50 | +0.33 | ±2.00 | Sim |
| Largura externa das chuteiras | 84.66 | 82.50 | 86.00 | +1.34 | ±2.00 | Sim |
| Largura de uma chuteira | 25.77 | 26.50 | 26.75 | +0.98 | ±2.00 | Sim |
| Comprimento da chuteira no perfil | 38.39 | 48.50 | 40.00 | +1.61 | ±3.94 | Sim |
| Profundidade do peito | 52.17 | 45.25 | 53.25 | +1.08 | ±3.94 | Sim |
| Altura da ponta da cauda | 76.04 | 59.88 | 76.62 | +0.58 | ±3.94 | Sim |
| Altura do arco inferior da cauda | 42.32 | 16.88 | 41.62 | -0.70 | ±3.94 | Sim |

## Contrato de interfaces

- Estrutura e semântica (`scripts/sculpt_v07/validate_interfaces.py`): válidas.
- Medidas refeitas na malha: 15 de 15 interfaces iguais ao contrato (0,1 mm e 0,5°): Sim.
- Situação: `pending_approval`. Folgas de fabricação e tolerâncias de projeto seguem pendentes.

## Pendências

Nenhuma pendência técnica.

Fabricação, espessuras finais, divisão, conectores e folgas não foram aprovados nem avaliados aqui.
