# Validação da V5 (revisão integrada da cabeça)

Medições em mm, com `mascote_sculpt_v05.blend` salvo e reaberto em Blender 4.0.2. A V4 foi medida na mesma execução. Faixas de `engineering/specifications/modeling_constraints.json`. **Aprovação dimensional não significa aprovação visual.**

## Dimensões

| Grandeza | V4 | V5 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | +0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 51.16 | 51.36 | +0.19 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 40.55 | 38.03 | -2.52 | 36–43 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | +0.00 | 86–94 | Dentro |
| Braços com punhos | 106.99 | 106.99 | +0.00 | 104–108 | Dentro |
| Focinho, Y máximo | 36.29 | 39.77 | +3.49 | 35.8–40 | Dentro |
| Focinho, Z da ponta | 171.28 | 171.95 | +0.67 | — | — |
| Queixo, Z mínimo | 148.84 | 148.64 | -0.19 | — | — |
| Punho, Z mínimo | 74.46 | 74.46 | +0.00 | — | — |
| Cauda, Z da ponta | 71.96 | 71.96 | +0.00 | 66–73 | Dentro |
| Cauda, Z do arco inferior | 28.94 | 28.94 | +0.00 | 28–39 | Dentro |
| Cauda, Y posterior | -57.31 | -57.31 | +0.00 | — | — |
| Folga cauda–membro inferior | 6.03 | 6.03 | +0.00 | ≥ 5 | Dentro |
| Folga mãos–shorts | 4.94 | 4.94 | +0.00 | ≥ 0.8 | Dentro |
| Cabeça, profundidade do focinho à nuca sem a nadadeira | 60.82 | 63.96 | +3.14 | 52–66 | Dentro |

A profundidade sem a nadadeira vai do ponto mais à frente ao mais atrás da cabeça, ignorando os vértices com |X| ≤ 5,5 e Z ≥ 170, onde fica a lâmina.

## Silhueta frontal

| Medida | V4 | V5 | Alvo | Resultado |
| --- | ---: | ---: | --- | --- |
| Largura nas bochechas (Z 154–174) | 42.00 | 38.07 | — | — |
| Largura nos supercílios (Z 181–184) | 35.16 | 29.93 | — | — |
| Bochechas ÷ supercílios | 1.19 | 1.27 | ≥ 1,2 | Sim |

| Z | 188 | 185 | 182 | 178 | 172 | 166 | 160 | 154 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Largura V5 | 16.5 | 27.1 | 29.8 | 35.5 | 37.2 | 37.8 | 37.9 | 37.4 |

## Mandíbula

| Medida | V4 | V5 | Alvo | Resultado |
| --- | ---: | ---: | --- | --- |
| Frente da mandíbula, Y máximo entre Z 148 e 156 | 23.51 | 23.89 | 20–24 | Sim |
| Recuo em relação à ponta do focinho | 12.78 | 15.88 | 12–16 | Sim |
| Queixo, Z mínimo | 148.84 | 148.64 | ≈149 | Sim |

## Prova de que o corpo não mudou

- Objetos no arquivo: 30 na V4, 30 na V5, câmeras e luzes incluídas. Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.
- Objetos com diferença, todos da cabeça: Cabeça • focinho e mandíbula, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua, Olho D, Olho E.
- Objetos idênticos aos da V4: 22, entre eles a camisa com a gola, os braços, as mãos, o short, as pernas, as chuteiras, a cauda e o escudo.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v03.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v04.blend` igual ao aprovado (hash do git): Sim.

## Topologia

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | Volume (mm³) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cabeça • focinho e mandíbula | 35656 | 1 | 0 | 0 | 0 | 0 | 53606 |
| Língua | 3586 | 1 | 0 | 0 | 0 | 0 | 819 |
| Olho D | 3696 | 1 | 0 | 0 | 0 | 0 | 306 |
| Olho E | 3696 | 1 | 0 | 0 | 0 | 0 | 306 |
| Gengiva superior | 1698 | 1 | 0 | 0 | 0 | 0 | 297 |
| Gengiva inferior | 1282 | 1 | 0 | 0 | 0 | 0 | 240 |
| Dentes superiores | 2336 | 16 | 0 | 0 | 0 | 0 | 188 |
| Dentes inferiores | 2044 | 14 | 0 | 0 | 0 | 0 | 133 |

Desvio máximo da cabeça ao espelho: 0.0000 mm.

## Olhos

Área do globo visível de frente (largura × altura do retângulo que a contém).

| Olho | V4 | V5 | Faixa | Resultado |
| --- | ---: | ---: | --- | --- |
| Olho D | 5.2 × 3.7 | 6.8 × 4.8 | 6–7 × 4–5 | Sim |
| Olho E | 5.2 × 3.7 | 6.8 × 4.8 | 6–7 × 4–5 | Sim |

## Dentes

Largura: menor largura da seção num plano a 1 mm da ponta. Exposto: do ápice até a primeira superfície de gengiva ou cabeça, pelo eixo. Raiz: comprimento do eixo depois de entrar na gengiva.

| Arcada | Dentes | Menor largura a 1 mm (mínimo 0,9) | Menor raiz na gengiva | Menor parte exposta | Maior parte exposta | Raízes com a ponta dentro da gengiva |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| superior | 16 | 1.09 | 1.28 | 1.52 | 3.24 | 16 |
| inferior | 14 | 1.09 | 1.28 | 1.62 | 2.92 | 14 |

**Menor largura encontrada: 1.09 mm** (IE2). **Menor penetração da raiz na gengiva: 1.28 mm** (ID7).

Abertura da boca no meio, de frente: 10.10 mm.

| Dente da frente | Parte exposta | ÷ abertura | Faixa | Resultado |
| --- | ---: | ---: | --- | --- |
| superior central | 3.24 | 0.32 | 0,25–0,33 | Sim |
| inferior central | 2.92 | 0.29 | 0,25–0,33 | Sim |

- Par central de cima é o maior, e os de cima diminuem até o canto: Sim. Parte exposta, do meio ao canto: 3.24, 2.92, 2.87, 2.62, 2.37, 2.12, 1.82, 1.52 mm.
- Os de baixo diminuem até o canto: Sim.
- Folga entre dentes vizinhos (superior): de 0.00 a 0.15 mm; 0 significa bases encostadas.
- Folga entre dentes vizinhos (inferior): de 0.07 a 0.31 mm; 0 significa bases encostadas.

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
| Vértices do pescoço (Z < 148, Y < 0) para fora da camisa, V4 → V5 | 0 → 0 |

## Alcance

Não foram verificados espessura de parede entre a boca e o exterior, união das malhas, centro de massa, conectores, fatiamento ou ensaio físico. A largura de 0,9 mm é geométrica: a imprimibilidade depende do cupom do G3/G4. Semelhança com a referência é julgamento visual. Nenhum STL ou 3MF foi gerado.

**Pendências numéricas: 0**
