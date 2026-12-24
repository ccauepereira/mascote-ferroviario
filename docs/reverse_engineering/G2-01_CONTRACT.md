# Contrato da tarefa G2-01

Derivado de `engineering/specifications/backlog_g2.json` e do pedido do usuário de 24/12/2026.

```yaml
task_id: G2-01
title: Cabeça, focinho, nadadeira e pescoço
agent: Claude Code
source_branch: main
source_commit: 592005a
requirements: [RA-001, RA-002, RA-007]
input_files: [blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv]
editable_files: [blender/blockout/mascote_sculpt_v03.blend, scripts/sculpt_v03/, inspection/sculpt_v03/, reports/sculpt_v03_validation.md, reports/claude_g2_01_review.md, agents/CLAUDE/, docs/reverse_engineering/]
protected_files: [blender/blockout/mascote_blockout_v01.blend, blender/blockout/mascote_blockout_v02.blend, reports/blockout_v02_validation.md]
editable_regions: [HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN, NECK]
protected_regions: [HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, tronco, braços, pernas, roupa, chuteiras, cauda, escudo, base]
dependencies: []
expected_outputs: [BLEND da V3, renders V2 × V3, relatório de regressão]
required_tests: [scripts/sculpt_v03/validate.py, scripts/es03/validate_kit.py, tests/es03]
required_evidence: [renders com material neutro nas mesmas câmeras, validação dimensional, lista de objetos e vértices alterados]
quality_gate: G2
stop_conditions: [conflito sem decisão que afete a região, dimensão fora de modeling_constraints.json, alteração em arquivo protegido]
handoff_target: usuário, para aprovação visual
```

A mandíbula fica para a G2-03. A camisa só poderia mudar na gola, e isso não foi necessário.
