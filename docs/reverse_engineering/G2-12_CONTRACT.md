# Contrato da tarefa G2-12

O pedido do usuário de 24/12/2026 chama esta tarefa de G2-11 e a branch mantém esse nome. No kit ela é a **G2-12**,
porque G2-11 já identifica a revisão integrada que gerou a V5. Derivado de `engineering/specifications/backlog_g2.json`.

```yaml
task_id: G2-12
title: Expressão e detalhes do rosto e do pescoço
agent: Claude Code
source_branch: main
source_commit: 1f52585
requirements: [RA-001, RA-002, RA-003, RA-004, RA-005, RA-006, RA-007]
input_files: [blender/blockout/mascote_sculpt_v05.blend, engineering/specifications/face_details.json, engineering/measurements/expression_measures.csv]
editable_files: [blender/blockout/mascote_sculpt_v06.blend, scripts/sculpt_v06/, inspection/sculpt_v06/, reports/sculpt_v06_validation.md, reports/claude_g2_12_review.md, scripts/render_blockout_v02.py, scripts/es03/, tests/es03/, engineering/, agents/CLAUDE/, docs/reverse_engineering/]
protected_files: [blender/blockout/mascote_blockout_v01.blend, blender/blockout/mascote_blockout_v02.blend, blender/blockout/mascote_sculpt_v03.blend, blender/blockout/mascote_sculpt_v04.blend, blender/blockout/mascote_sculpt_v05.blend]
editable_regions: [HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, HEAD-FIN, NECK]
protected_regions: [tronco, braços, mãos, pernas, roupa com a gola, chuteiras, cauda, escudo, base]
dependencies: [G2-11 aprovada como base]
expected_outputs: [BLEND da V6, renders V5 × V6 por fase, comparação privada com a referência fora do repositório, tabela dos detalhes R e P]
required_tests: [scripts/sculpt_v06/validate.py, scripts/es03/validate_kit.py, tests/es03]
required_evidence: [renders com material neutro nas mesmas câmeras, medidas de expressão da V5, da V6 e da referência, tamanho medido de cada detalhe, prova de que o corpo não mudou]
quality_gate: G2
stop_conditions: [inclinação de 8° fora dos limites, detalhe que só lê bem abaixo do mínimo de impressão, soma dos detalhes poluindo o rosto]
handoff_target: usuário, para aprovação visual
```
