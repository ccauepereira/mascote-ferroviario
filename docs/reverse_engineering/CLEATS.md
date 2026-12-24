<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Chuteiras e base

## CLEAT — Chuteiras

Prioridade P1 · estado na V2: `blockout_v1` · tarefa G2-08 · requisitos RA-016 · referências REF-002, REF-003

Objetos Blender: Chuteira D, Chuteira E

Observado nas referências:

- Biqueira arredondada baixa
- Lingueta e cadarços cruzados
- Solado com travas cilíndricas
- Pontas abertas para fora

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Cabedal com biqueira, lingueta, cadarços em relevo, sola e travas. |
| Volumes primários | cabedal, sola |
| Volumes secundários | lingueta, cadarços, travas, costuras |
| Transições | Sola plana de apoio na base. |
| Superfície | Cadarços por relevo largo; costuras finas opcionais. |
| Restrições | solas coplanares em Z=12 mm; travas não podem eliminar a área de apoio nem o espaço do conector |
| Estado na V2 | Forma lisa da V1, sem detalhes nem travas. |
| Critérios de aceitação | elementos reconhecíveis e apoio estável |
| Evidência exigida | frente, perfil e vista inferior |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SHOE-OUTER | REF-002 | front | 84.66 | 81.74 | -2.92 | compatível |
| M-SHOE-SPACING | REF-002 | front | 59.14 | 55.95 | -3.19 | divergente |
| M-SHOE-WIDTH | REF-002 | front | 25.77 | 25.80 | +0.03 | compatível |
| M-SHOE-LENGTH | REF-003 | side_left | 38.39 | 48.04 | +9.65 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-020 | HIGH | Chuteira com biqueira, lingueta, cadarços e travas | Forma lisa da V1 e mais longa | Remodelar a chuteira preservando o apoio |

## BASE — Base em escudo

Prioridade P3 · estado na V2: `blockout_v1` · tarefa G3 · requisitos RM-011 · referências REF-001

Objetos Blender: Escudo

Observado nas referências:

- Escudo FAC no topo, borda branca, lateral preta, sem estrela

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Base de 12 mm com emblema em relevo e alojamentos sob os pés (G3). |
| Volumes primários | prisma |
| Volumes secundários | emblema |
| Transições | — |
| Superfície | Cores por peça. |
| Restrições | base 11,9–12,1 mm |
| Estado na V2 | Prisma sem emblema. |
| Critérios de aceitação | dimensões preservadas |
| Evidência exigida | medição e render superior |
