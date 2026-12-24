# Validação geométrica do blockout V2

Medições em mm sobre a geometria avaliada, com `mascote_blockout_v02.blend` salvo e reaberto em Blender 4.0.2. A V1 foi medida pelo mesmo script. **Aprovação dimensional não significa aprovação visual.** A avaliação visual está em [claude_g1_review.md](claude_g1_review.md).

| Grandeza | V1 | V2 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | -0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | -0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 49.65 | 51.09 | +1.44 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 38.75 | 39.84 | +1.09 | 36–43 | Dentro |
| Cabeça, profundidade acima de Z 163 | 62.05 | 61.13 | -0.91 | 52–66 | Dentro |
| Ombros com mangas | 93.40 | 93.13 | -0.27 | 86–94 | Dentro |
| Braços com punhos | 107.14 | 106.99 | -0.15 | 104–108 | Dentro |
| Focinho, Y máximo | 36.30 | 36.34 | +0.04 | 35.8–36.8 | Dentro |
| Focinho, Z da ponta | 171.44 | 171.27 | -0.17 | — | — |
| Queixo, Z mínimo | 150.35 | 148.91 | -1.44 | — | — |
| Punho, Z mínimo | 75.02 | 74.46 | -0.56 | — | — |
| Cauda, Z da ponta | 71.86 | 71.96 | +0.10 | 66–73 | Dentro |
| Cauda, Z do arco inferior | 26.46 | 28.94 | +2.48 | 28–39 | Dentro |
| Cauda, Y posterior | -58.77 | -57.31 | +1.46 | — | — |
| Folga cauda–membro inferior | 8.31 | 6.03 | -2.28 | ≥ 5 | Dentro |
| Folga mãos–shorts | 6.53 | 4.94 | -1.59 | ≥ 0.8 | Dentro |

Limites XYZ da V2: mínimos (-54.00, -57.31, 0.00), máximos (54.00, 53.55, 200.00).

A altura da cabeça é medida do queixo (Y > 12) à crista porque, na V2, pescoço, crânio e crista são uma única malha. As folgas são distâncias vértice–superfície nos dois sentidos, portanto estimativas superiores do mínimo contínuo. Zero indica interseção.

## Apoios

- Sola D: Z 12.000, centro (28.00, -0.00), 449/449 amostras sobre a base.
- Sola E: Z 12.000, centro (-28.00, 0.00), 449/449 amostras sobre a base.

## Simetria prevista

| Região | Desvio máximo ao espelho (mm) |
| --- | ---: |
| Braço | 0.0000 |
| Punho fechado | 0.0000 |
| Olho | 0.0000 |
| Perna | 0.0000 |
| Meião | 0.0000 |
| Chuteira | 0.0000 |
| Cabeça • focinho e mandíbula | 0.0000 |
| Camisa • caixa torácica | 0.0000 |

A cauda é assimétrica por projeto. Os shorts deixam de ser simétricos atrás, onde envolvem a raiz.

## Integridade das malhas de controle

| Malha | Vértices | Faces | Bordas abertas | Arestas com mais de 2 faces | Faces degeneradas | Ilhas | Túneis ou pinças |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Braço D | 15662 | 15660 | 0 | 0 | 0 | 1 | 0 |
| Braço E | 15662 | 15660 | 0 | 0 | 0 | 1 | 0 |
| Cabeça • focinho e mandíbula | 38394 | 38392 | 0 | 0 | 0 | 1 | 0 |
| Camisa • caixa torácica | 25828 | 25826 | 0 | 0 | 0 | 1 | 0 |
| Cauda | 888 | 866 | 0 | 0 | 0 | 1 | 0 |
| Chuteira D | 288 | 258 | 0 | 0 | 0 | 1 | 0 |
| Chuteira E | 288 | 258 | 0 | 0 | 0 | 1 | 0 |
| Escudo | 18 | 11 | 0 | 0 | 0 | 1 | 0 |
| Meião D | 224 | 194 | 0 | 0 | 0 | 1 | 0 |
| Meião E | 224 | 194 | 0 | 0 | 0 | 1 | 0 |
| Olho D | 2552 | 2550 | 0 | 0 | 0 | 1 | 0 |
| Olho E | 2552 | 2550 | 0 | 0 | 0 | 1 | 0 |
| Perna D | 320 | 290 | 0 | 0 | 0 | 1 | 0 |
| Perna E | 320 | 290 | 0 | 0 | 0 | 1 | 0 |
| Punho fechado D | 10668 | 10666 | 0 | 0 | 0 | 1 | 0 |
| Punho fechado E | 10668 | 10666 | 0 | 0 | 0 | 1 | 0 |
| Shorts • pelve e coxas | 13868 | 13866 | 0 | 0 | 0 | 1 | 0 |

## Alterações em relação à V1

- Malhas de controle idênticas à V1: Escudo, Perna D, Perna E, Meião D, Meião E, Chuteira D, Chuteira E.
- Refeitas ou editadas: Braço D, Braço E, Cabeça • focinho e mandíbula, Camisa • caixa torácica, Cauda, Olho D, Olho E, Punho fechado D, Punho fechado E, Shorts • pelve e coxas.
- Peças soltas absorvidas por malhas contínuas: Crista, Manga D, Manga E, Narina D, Narina E, Pescoço, Polegar D, Polegar E, Pupila D, Pupila E, Supercílio D, Supercílio E.
- Malhas: 29 na V1, 17 na V2. Vértices de controle: 6785 e 138424.

## Alcance

As malhas são fechadas individualmente, mas ainda se sobrepõem entre si (braço na manga, cauda no shorts, pescoço na camisa). União para impressão, espessura mínima, centro de massa, conectores, fatiamento e ensaio físico não foram verificados. Nenhum STL ou 3MF foi gerado.
