# Validação da V4 (G2-03)

Medições em mm, com `mascote_sculpt_v04.blend` salvo e reaberto em Blender 4.0.2. A V3 aprovada foi medida na mesma execução, com as funções e faixas de `scripts/validate_blockout_v02.py`. **Aprovação dimensional não significa aprovação visual.**

## Dimensões

| Grandeza | V3 | V4 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | +0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 51.09 | 51.16 | +0.07 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 40.14 | 40.55 | +0.41 | 36–43 | Dentro |
| Cabeça, profundidade acima de Z 163 | 64.45 | 64.45 | +0.00 | 52–66 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | +0.00 | 86–94 | Dentro |
| Braços com punhos | 106.99 | 106.99 | +0.00 | 104–108 | Dentro |
| Focinho, Y máximo | 36.29 | 36.29 | +0.00 | 35.8–36.8 | Dentro |
| Focinho, Z da ponta | 171.28 | 171.28 | +0.00 | — | — |
| Queixo, Z mínimo | 148.91 | 148.84 | -0.07 | — | — |
| Punho, Z mínimo | 74.46 | 74.46 | +0.00 | — | — |
| Cauda, Z da ponta | 71.96 | 71.96 | +0.00 | 66–73 | Dentro |
| Cauda, Z do arco inferior | 28.94 | 28.94 | +0.00 | 28–39 | Dentro |
| Cauda, Y posterior | -57.31 | -57.31 | +0.00 | — | — |
| Folga cauda–membro inferior | 6.03 | 6.03 | +0.00 | ≥ 5 | Dentro |
| Folga mãos–shorts | 4.94 | 4.94 | +0.00 | ≥ 0.8 | Dentro |

## Mandíbula

| Medida | V3 | V4 | Alvo | Resultado |
| --- | ---: | ---: | --- | --- |
| Frente da mandíbula, Y máximo entre Z 148 e 156 | 32.89 | 23.51 | 20–24 | Sim |
| Recuo em relação à ponta do focinho | 3.39 | 12.78 | 12–16 | Sim |
| Queixo, Z mínimo | 148.91 | 148.84 | ≈149 | Sim |

## Prova de que o resto não mudou

- Objetos no arquivo: 25 na V3, 30 na V4, câmeras e luzes incluídas. Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.
- Objetos com diferença: Cabeça • focinho e mandíbula, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua.
- Objetos da V3 idênticos: 24, entre eles os olhos, a camisa e a cauda.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v03.blend` igual ao aprovado (hash do git): Sim.

Dentro da malha da cabeça, cada zona aprovada é comparada vértice a vértice. "Superfície" é a maior distância da malha V4 à superfície V3 dentro da zona.

| Zona protegida | Vértices V3 | Na mesma posição na V4 | Superfície (mm) |
| --- | ---: | ---: | ---: |
| Focinho: dorso, ponta e narinas | 7800 | 7800 | 0.0000 |
| Nadadeira | 2622 | 2622 | 0.0000 |
| Crânio (Z ≥ 176) | 11904 | 11904 | 0.0000 |
| Pescoço, nuca e pregas branquiais (Y < −3,7) | 13118 | 13118 | 0.0047 |
| Pescoço junto à gola (Z ≤ 155, Y < 5) | 5838 | 5838 | 0.0000 |
| Olhos e supercílios (G2-02) | 4096 | 4096 | 0.0000 |
| Acima da linha do lábio superior | 17688 | 17688 | 0.0000 |

## Vértices alterados

Vértices da V4 a mais de 0,05 mm da superfície V3, divididos por posição.

| Região | Vértices | Maior deslocamento (mm) |
| --- | ---: | ---: |
| Dobras da comissura | 1222 | 1.24 |
| Mandíbula, lábio inferior e assoalho da boca | 4818 | 2.96 |
| Total | 6040 de 35214 | |

## Topologia

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | Volume (mm³) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cabeça • focinho e mandíbula | 35214 | 1 | 0 | 0 | 0 | 0 | 53164 |
| Língua | 3012 | 1 | 0 | 0 | 0 | 0 | 633 |
| Gengiva superior | 1602 | 1 | 0 | 0 | 0 | 0 | 278 |
| Gengiva inferior | 1330 | 1 | 0 | 0 | 0 | 0 | 264 |
| Dentes superiores | 2336 | 16 | 0 | 0 | 0 | 0 | 125 |
| Dentes inferiores | 2044 | 14 | 0 | 0 | 0 | 0 | 107 |

Desvio máximo da cabeça ao espelho: 0.0000 mm. Cada dente é um sólido fechado próprio, que atravessa a gengiva; a união das malhas fica para o G3.

## Dentes

Largura: menor largura da seção do dente num plano a 1 mm da ponta, perpendicular ao eixo. Exposto: do ápice até a primeira superfície de gengiva ou cabeça, pelo eixo. Raiz: comprimento do eixo depois de entrar na gengiva.

| Arcada | Dentes | Menor largura a 1 mm (mínimo 0,9) | Menor raiz na gengiva | Menor parte exposta | Maior parte exposta | Raízes com a ponta dentro da gengiva |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| superior | 16 | 1.09 | 1.28 | 1.47 | 3.22 | 16 |
| inferior | 14 | 1.19 | 1.27 | 1.43 | 2.42 | 14 |

**Menor largura encontrada: 1.09 mm** (SE3). **Menor penetração da raiz na gengiva: 1.27 mm** (ID7). D é o lado direito anatômico, E o esquerdo; 1 é o dente junto ao meio.

## Contatos entre as peças da boca

| Verificação | Resultado |
| --- | --- |
| Dentes superiores sem cruzar Dentes inferiores | Sim |
| Dentes superiores sem cruzar Gengiva inferior | Sim |
| Dentes inferiores sem cruzar Gengiva superior | Sim |
| Dentes superiores sem cruzar Língua | Sim |
| Dentes inferiores sem cruzar Língua | Sim |
| Gengiva superior sem cruzar Gengiva inferior | Sim |
| Gengiva superior apoiada na cabeça (malhas se cruzam) | Sim |
| Gengiva inferior apoiada na cabeça (malhas se cruzam) | Sim |
| Língua apoiada na cabeça (malhas se cruzam) | Sim |
| Gengiva superior: parte dos vértices dentro da cabeça | 54% |
| Gengiva inferior: parte dos vértices dentro da cabeça | 49% |
| Vértices da frente da cabeça (Y > 5) dentro da camisa, V3 → V4 | 138 → 138 |

## Alcance

Não foram verificados espessura de parede entre a boca e o exterior, união das malhas, centro de massa, conectores, fatiamento ou ensaio físico. A largura de 0,9 mm é geométrica: a imprimibilidade depende do cupom do G3/G4. Nenhum STL ou 3MF foi gerado.

**Pendências numéricas: 0**
