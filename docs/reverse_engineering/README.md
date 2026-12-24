# Kit de engenharia reversa 3D (ES-03)

Descreve o que as referências mostram, o que a V2 tem hoje e o que falta, por região com ID estável.
Não altera geometria e não aprova o G2.

## Ordem de leitura

1. [Especificação mestre](MASTER_SPEC.md): coordenadas, referências, prioridades e limites.
2. [Handoff para o G2](HANDOFF_G2.md) e [backlog G2](BACKLOG_G2.md); [backlog G3/G4](BACKLOG_G3_G4.md) e [ROADMAP](../roadmap/ROADMAP.md) para a fase de produção.
3. Rosto e pescoço: [catálogo de detalhes e medidas de expressão](FACE_DETAILS.md).
4. Atlas da região em que vai trabalhar: [cabeça](HEAD.md), [face e dentes](FACE_AND_TEETH.md),
   [braços e mãos](ARMS_AND_HANDS.md), [pernas](LEGS.md), [roupa](CLOTHING.md),
   [chuteiras e base](CLEATS.md), [cauda](TAIL.md).
5. [Conflitos e decisões](REFERENCE_CONFLICTS.md) e [propostas de mudança](CHANGE_PROPOSALS.md).

## Rastreabilidade

`REF` → característica observada (atlas) → requisito da SRS → região → marco ou métrica →
geometria da V2 → diferença (`F-…`) → teste e evidência → tarefa (`G2-…`).
A tabela [acceptance_mapping.csv](../../engineering/quality/acceptance_mapping.csv) cruza requisito,
região, achado e tarefa; [v02_findings.csv](../../engineering/quality/v02_findings.csv) liga cada
diferença às referências e métricas.

## O que os números valem

| `source_type` | Significado |
|---|---|
| `blender_measurement` | lido da malha V2 |
| `design_target` | parâmetro dos scripts da V2; não é medida |
| `reference_estimate` | leitura em pixels de desenho em perspectiva, sem calibração |

Uma "diferença compatível" quer dizer apenas que está dentro do erro de leitura ou de 5%.
Não é aprovação visual.
