# Validação da V7.2 (caminho da cauda, revisão 2 da G2-13)

Medições em mm, com `mascote_sculpt_v07_2.blend` salvo e reaberto em Blender 4.0.2; a V7 foi medida na mesma execução. **Aprovação técnica não significa aprovação visual.**

## Só a cauda mudou

Cada objeto é comparado por SHA-256 de transformação, coordenadas de todos os vértices, faces, materiais, modificadores e, em câmeras e luzes, propriedades.

- Objetos comparados: 28; idênticos à V7: 27; alterados: Cauda.
- Só a cauda difere, sem objeto novo nem ausente: Sim.
- Material e coleção da cauda iguais aos da V7: Sim.
- `blender/blockout/mascote_sculpt_v07.blend` igual ao entregue (hash do git): Sim.
- `blender/blockout/mascote_blockout_v01.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_blockout_v02.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v03.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v04.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v05.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v06.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v07.blend` igual ao aprovado (hash do git): Sim.
- `blender/blockout/mascote_sculpt_v07_2.blend` igual ao aprovado (hash do git): Sim.
- Raiz aprovada: acima do plano de `tail_root` a superfície difere no máximo 0.001 mm da V7: Sim.

## Regras da cauda

Cauda com 30668 vértices. Vistas ortográficas a 4 px/mm (`scripts/sculpt_v07_2/rules.py`).

| Regra | Exigido | V7.2 | Resultado |
| --- | --- | --- | --- |
| Vista de frente: pixels da cauda entre as coxas e as pernas, abaixo do short | 0 | 0 | Sim |
| Vista de frente: ponta por fora da perna esquerda, sem encostar (folga no plano) | > 0 | 11.5 mm, X -44.7 | Sim |
| Ponta entre o topo do meião e a bainha do short | 55.3–66.9 | Z 66.4 | Sim |
| Cauda, Z da ponta (modeling_constraints) | 66–73 | 66.35 | Sim |
| Cauda, Z do arco inferior (modeling_constraints) | 28–39 | 35.50 | Sim |
| Vista de costas: centrada (desvio ≤ 1 mm) da raiz até o desvio | da raiz | Z 107 a 89 | Sim |
| Vista de costas: depois do desvio, sempre do lado esquerdo | < 0 | centro máximo -1.5 mm | Sim |
| Folga cauda–membro inferior (modeling_constraints) | ≥ 5 | 8.23 mm | Sim |
| Folga cauda–base (a mesma da V7; a ponta não toca a base) | ≥ 20 | 23.50 mm | Sim |
| Cauda separada do short abaixo de Z 80 | > 1 | 1.33 mm | Sim |
| Raiz encaixada no short (sobreposta até o G3) | sim | sim | Sim |
| Sem interseção com braços e base | nenhuma | nenhuma | Sim |
| Malha da cauda: um sólido fechado, sem túneis, normais para fora | 1 | 1 sólido, 0 bordas, 0 túneis, 19213 mm³ | Sim |

## Contorno contra as referências

Registro do desvio da cauda nas quatro vistas (`scripts/sculpt_v07_2/compare.py`, `engineering/measurements/v07_2_tail_comparison.csv`). UD-021 escolhe um caminho que concilia duas referências que discordam, então este quadro informa e não reprova.

| Medida | Vista | Referência | Valor da referência | V7 | V7.2 |
| --- | --- | --- | ---: | ---: | ---: |
| contorno, distância média | frente | REF-002 | — | 39.58 | 1.42 |
| contorno, P95 | frente | REF-002 | — | 42.92 | 6.04 |
| contorno, máxima | frente | REF-002 | — | 43.12 | 8.59 |
| ponta, altura sobre a sola | frente | REF-002 | 62.91 | — | 54.38 |
| fundo do arco, altura sobre a sola | frente | REF-002 | 24.03 | 41.62 | 23.38 |
| extremo lateral, |X| | frente | REF-002 | 51.69 | 9.12 | 50.88 |
| contorno, distância média | costas | REF-003 | — | 0.68 | 16.23 |
| contorno, P95 | costas | REF-003 | — | 1.25 | 42.65 |
| contorno, máxima | costas | REF-003 | — | 2.00 | 43.69 |
| fundo do arco, altura sobre a sola | costas | REF-003 | 39.55 | 41.62 | 23.38 |
| extremo lateral, |X| | costas | REF-003 | 8.75 | 9.12 | 50.88 |
| contorno, distância média | perfil esquerdo | REF-003 | — | 0.75 | 5.71 |
| contorno, P95 | perfil esquerdo | REF-003 | — | 1.77 | 16.27 |
| contorno, máxima | perfil esquerdo | REF-003 | — | 4.01 | 19.08 |
| fundo do arco, altura sobre a sola | perfil esquerdo | REF-003 | 41.89 | 41.62 | 23.38 |
| alcance para trás, |Y| | perfil esquerdo | REF-003 | 51.84 | 52.38 | 48.12 |
| contorno, distância média | perfil direito | REF-003 | — | 0.65 | 6.76 |
| contorno, P95 | perfil direito | REF-003 | — | 1.12 | 16.76 |
| contorno, máxima | perfil direito | REF-003 | — | 3.82 | 19.00 |
| fundo do arco, altura sobre a sola | perfil direito | REF-003 | 42.01 | 41.62 | 23.38 |
| alcance para trás, |Y| | perfil direito | REF-003 | 52.21 | 52.38 | 47.88 |

## Contrato de interfaces

- Estrutura e semântica (`scripts/sculpt_v07/validate_interfaces.py`): válidas.
- Todas as 15 interfaces refeitas na malha da V7.2 (0,1 mm e 0,5°): 15 iguais: Sim.
- Interfaces com origem na V7.2: tail_segment: Sim.
- Situação: `frozen`: Sim.

## Pendências

Nenhuma pendência técnica.

Fabricação, espessuras finais, divisão, conectores e folgas não foram aprovados nem avaliados aqui.
