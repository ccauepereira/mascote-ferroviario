# Validação da V3 (G2-01)

Medições em mm, com `mascote_sculpt_v03.blend` salvo e reaberto em Blender 4.0.2. A V2 foi medida na mesma execução, com as funções e faixas de `scripts/validate_blockout_v02.py`. O relatório da V2 não foi alterado. **Aprovação dimensional não significa aprovação visual.**

## Dimensões

| Grandeza | V2 | V3 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | +0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 51.09 | 51.09 | +0.00 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 39.84 | 40.14 | +0.31 | 36–43 | Dentro |
| Cabeça, profundidade acima de Z 163 | 61.13 | 64.45 | +3.31 | 52–66 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | +0.00 | 86–94 | Dentro |
| Braços com punhos | 106.99 | 106.99 | +0.00 | 104–108 | Dentro |
| Focinho, Y máximo | 36.34 | 36.29 | -0.05 | 35.8–36.8 | Dentro |
| Focinho, Z da ponta | 171.27 | 171.28 | +0.01 | — | — |
| Queixo, Z mínimo | 148.91 | 148.91 | +0.00 | — | — |
| Punho, Z mínimo | 74.46 | 74.46 | +0.00 | — | — |
| Cauda, Z da ponta | 71.96 | 71.96 | +0.00 | 66–73 | Dentro |
| Cauda, Z do arco inferior | 28.94 | 28.94 | +0.00 | 28–39 | Dentro |
| Cauda, Y posterior | -57.31 | -57.31 | +0.00 | — | — |
| Folga cauda–membro inferior | 6.03 | 6.03 | +0.00 | ≥ 5 | Dentro |
| Folga mãos–shorts | 4.94 | 4.94 | +0.00 | ≥ 0.8 | Dentro |

## Prova de que o resto não mudou

- Objetos no arquivo: 25 na V2, 25 na V3, câmeras e luzes incluídas. Cada um é comparado por SHA-256 de transformação, vértices, faces, materiais e modificadores.
- Objetos com diferença: Cabeça • focinho e mandíbula.
- Objetos idênticos: 24, entre eles os olhos, a camisa e a cauda.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.

Dentro da malha da cabeça, as zonas protegidas são comparadas vértice a vértice. "Superfície" é a maior distância da malha V3 à superfície V2 dentro da zona.

| Zona protegida | Vértices V2 | Na mesma posição na V3 | Superfície (mm) |
| --- | ---: | ---: | ---: |
| HEAD-EYE (pálpebras e órbitas) | 1738 | 1738 | 0.0000 |
| HEAD-BROW | 2764 | 2764 | 0.0000 |
| HEAD-JAW e HEAD-MOUTH | 12570 | 12570 | 0.0222 |
| Pescoço junto à gola | 9334 | 9334 | 0.0000 |

## Vértices alterados

Vértices da V3 a mais de 0,05 mm da superfície V2. A divisão por região é por posição, porque o atlas não traz máscaras.

| Região | Vértices | Maior deslocamento (mm) |
| --- | ---: | ---: |
| HEAD-CRANIUM | 3100 | 5.91 |
| HEAD-FIN | 2566 | 8.22 |
| HEAD-SNOUT | 2554 | 3.01 |
| NECK | 4379 | 5.76 |
| Total | 12599 de 38192 | |

## Medidas dos achados

| Achado | Medida (mm) | V2 | V3 |
| --- | --- | ---: | ---: |
| F-003 | Dorso do focinho, Z em Y 24 | 180.5 | 180.6 |
| F-003 | Dorso do focinho, Z em Y 28 | 179.3 | 178.9 |
| F-003 | Dorso do focinho, Z em Y 32 | 178.1 | 176.6 |
| F-003 | Dorso do focinho, Z em Y 35 | 175.5 | 173.9 |
| F-003 | Rebordo inferior do focinho, Z em Y 28 | 164.0 | 164.0 |
| F-003 | Rebordo inferior do focinho, Z em Y 32 | 164.1 | 164.8 |
| F-003 | Rebordo inferior do focinho, Z em Y 35 | 166.3 | 167.6 |
| F-004 | Área lateral da nadadeira acima de Z 193 (mm²) | 70 | 126 |
| F-004 | Comprimento da lâmina em Z 193 | 16.5 | 22.0 |
| F-004 | Menor espessura no miolo da lâmina | 3.2 | 3.4 |
| F-004 | Ponta varrida, Y | -19.9 | -28.2 |
| F-006 | Recuo máximo da narina D | 3.57 | 1.99 |
| F-006 | Recuo máximo da narina E | 3.57 | 2.01 |
| F-009 | Dobra 1, profundidade em Z 170 (menor dos lados) | 0.28 | 1.61 |
| F-009 | Dobra 2, profundidade em Z 170 (menor dos lados) | 0.41 | 1.52 |
| F-009 | Dobra 3, profundidade em Z 170 (menor dos lados) | 0.39 | 1.27 |

## Malha da cabeça

- 38192 vértices e 38190 faces (V2: 38394 e 38392).
- Bordas abertas 0, arestas com mais de 2 faces 0, faces degeneradas 0, ilhas 1, túneis ou pinças 0.
- Desvio máximo ao espelho: 0.0000 mm.
- As demais malhas são idênticas às da V2, cuja topologia está em [blockout_v02_validation.md](blockout_v02_validation.md).

## Alcance

Não foram verificados espessura para impressão, união das malhas, centro de massa, conectores ou ensaio físico. Nenhum STL ou 3MF foi gerado.

**Pendências numéricas: 0**
