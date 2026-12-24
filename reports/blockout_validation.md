# Validação geométrica do blockout V1

Medições em milímetros sobre a geometria avaliada no arquivo Blender salvo, após modificadores. A faixa de 104–108 mm operacionaliza o marco frontal aproximado de 106 mm.

| Grandeza | Medida | Faixa de trabalho | Resultado |
| --- | ---: | --- | --- |
| Altura total | 200.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 187.5–188.5 | Dentro |
| Altura cabeça e crista | 49.98 | 48–53 | Dentro |
| Largura cabeça | 38.75 | 36–43 | Dentro |
| Profundidade cabeça | 62.05 | 52–66 | Dentro |
| Largura ombros com mangas | 93.40 | 86–94 | Dentro |
| Largura braços com punhos | 107.14 | 104–108 | Dentro |

## Inventário e limites

37 objetos de cena, incluindo 29 malhas, 5 câmeras e 3 luzes. 101232 vértices e 101176 faces avaliados. Malhas de controle: 6785 vértices e 5924 faces.

Limites XYZ mínimos (-54.00, -58.77, 0.00) e máximos (54.00, 53.55, 200.00).

## Marcos na superfície

Para extremos com empate, consta um dos vértices extremos. A linha central da raiz caudal e os centros articulares são guias construtivos, indicados separadamente.

| Marco | XYZ (mm) |
| --- | --- |
| Topo | 0.54, -13.84, 200.00 |
| Ponta anterior do focinho | 0.00, 36.30, 171.44 |
| Queixo inferior | 0.00, 0.79, 150.02 |
| Olho direito, ponto anterior | 12.40, 22.39, 179.60 |
| Ombro direito externo | 46.70, -1.25, 134.13 |
| Bainha inferior da camisa | 0.00, 0.00, 95.01 |
| Punho esquerdo inferior | -41.00, 10.00, 75.02 |
| Bainha inferior dos shorts | 16.00, -1.00, 63.02 |
| Ponto inferior do arco caudal | -31.23, -47.02, 26.46 |
| Extremo posterior da cauda | -45.57, -58.77, 43.01 |
| Retorno da ponta caudal | -47.04, -47.04, 71.86 |

Guias de construção aproximados, antes da interpolação: cotovelos (±43, −3, 114), joelhos (±21, 2, 57), tornozelos (±26, 0, 28), raiz da cauda (0, −12, 97). O centro da primeira seção caudal entra na pelve. A porção visível emerge mais atrás.

## Apoios, simetria e distância da cauda

- Sola D: Z mínimo 12.000, centro amostral do apoio (28.00, -0.00, 12.00), 449/449 amostras com topo da base sob a sola a até 0,03 mm.
- Sola E: Z mínimo 12.000, centro amostral do apoio (-28.00, 0.00, 12.00), 449/449 amostras com topo da base sob a sola a até 0,03 mm.
- Manga: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Braço: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Punho fechado: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Perna: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Chuteira: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Olho: desvio máximo por vértice espelhado à superfície oposta 0.0000 mm.
- Menor distância cauda–membro inferior: **8.31 mm**, junto a Perna E. Teste de interseção entre triângulos seguido de amostragem bidirecional vértice–superfície. A distância positiva é uma estimativa superior do mínimo contínuo; a pelve e os shorts, onde fica a implantação, são excluídos.

## Alcance

Cotas e contagens são verificações digitais. A tabela registra separadamente as divergências numéricas. A comparação visual e o Gate G1 constam em [anatomy_issues.md](anatomy_issues.md). Estanqueidade, resistência, centro de massa com preenchimento real, ajuste mecânico e impressão permanecem sem verificação nesta etapa.
