# G2-15.2: ajuste do cliente (V9 → V9.1)

**O usuário aprovou a V9.1 em 25/12/2026.** Arquivo: `blender/blockout/mascote_sculpt_v09_1.blend`, na branch `feat/g2-15-cores-v9`, sem merge. A V9 não foi sobrescrita.

## O que mudou

| Item | V9 | V9.1 | Decisão |
| --- | --- | --- | --- |
| Cauda | comprida, com gancho lateral | **retirada**; o short é fechado e liso atrás | UD-034, substitui a UD-021 |
| Escudo do peito | 26,9 × 25,2 mm | 21,5 × 20,2 mm (80%), mesmo centro | UD-035 |
| Estrelas do peito | 5,3 mm | 4,3 mm (80%), reduzidas junto com o escudo | UD-035 |

O pedido inicial era uma cauda de tubarão curta. Ela chegou a ser modelada em rascunho, e o usuário mandou retirar a cauda inteira. O rascunho não foi guardado.

O número UD-033 já era da decisão das estrelas do short; por isso estas são a UD-034 e a UD-035.

## Verificação

- Contra a V9: 0 falhas. 25 objetos idênticos, vértice a vértice; camisa a 0,000 mm fora do escudo e das estrelas do peito.
- O validador da V9, rodado sobre a V9.1: 0 falhas e os mesmos 10 pontos marcados da V9.
- Sabotagens da comparação V9.1 × V9: 4 de 4 reprovadas.
- Sabotagens da V9 aplicadas à V9.1: 8 de 8 reprovadas.
- A V9 original, com o mapa dela, continua com 0 falhas e as mesmas medidas.
- Peso estimado do mascote, sem a base: cerca de 134 g com miolo leve (a V9 dava cerca de 144 g).

Relatório: [sculpt_v09_1_validation.md](sculpt_v09_1_validation.md). Imagens: `inspection/sculpt_v09_1/`.

Os verificadores da V9 receberam ajustes para aceitar só o que as decisões mandam: a cauda listada em `geometry_changes` e o escudo reduzido em torno do próprio centro. O `color_map.json` agora descreve a V9.1; para conferir a V9, use `V09_MAP` com o mapa do commit 38817c0.

## Para o usuário decidir

- **PC-004:** o contrato congelado ainda cita `tail_root` e `tail_segment`, que ficaram sem uso. Não foi alterado; a proposta está em [CHANGE_PROPOSALS.md](../docs/reverse_engineering/CHANGE_PROPOSALS.md).
- Continuam abertos da V9: tamanho do escudo do short (8,8 mm de altura), cor da boca (C-MOUTH-001) e listras do punho vistas de perfil.
