# Contrato da tarefa G2-03

Derivado de `engineering/specifications/backlog_g2.json` e do pedido do usuário de 24/12/2026.

```yaml
task_id: G2-03
title: Mandíbula, gengivas e dentes
agent: Claude Code
source_branch: main
source_commit: 42f7007
requirements: [RA-004, RA-005, RA-006]
input_files: [blender/blockout/mascote_sculpt_v03.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv]
editable_files: [blender/blockout/mascote_sculpt_v04.blend, scripts/sculpt_v04/, inspection/sculpt_v04/, reports/sculpt_v04_validation.md, reports/claude_g2_03_review.md, engineering/, agents/CLAUDE/, docs/reverse_engineering/]
protected_files: [blender/blockout/mascote_blockout_v01.blend, blender/blockout/mascote_blockout_v02.blend, blender/blockout/mascote_sculpt_v03.blend]
editable_regions: [HEAD-JAW, HEAD-MOUTH, HEAD-TEETH]
protected_regions: [HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN, NECK, HEAD-EYE, HEAD-BROW, tronco, braços, pernas, roupa, chuteiras, cauda, escudo, base]
dependencies: [G2-01 aprovada com ressalvas]
expected_outputs: [BLEND da V4, renders V3 × V4 e closes da boca, relatório de regressão]
required_tests: [scripts/sculpt_v04/validate.py, scripts/es03/validate_kit.py, tests/es03]
required_evidence: [renders com material neutro nas mesmas câmeras, validação dimensional, largura mínima dos dentes e penetração das raízes, lista de objetos e vértices alterados]
quality_gate: G2
stop_conditions: [conflito sem decisão que afete a região, dimensão fora de modeling_constraints.json, alteração em arquivo protegido]
handoff_target: usuário, para aprovação visual
```

Decisões do pedido que os documentos não fechavam: mandíbula 12–16 mm atrás do focinho com o queixo em Z≈149;
gengivas, língua e dentes como objetos separados; largura mínima dos dentes de 0,9 mm a 1 mm da ponta;
na maxila só o contorno interno pode mudar; cor da boca fica para o G3 (C-MOUTH-001).
