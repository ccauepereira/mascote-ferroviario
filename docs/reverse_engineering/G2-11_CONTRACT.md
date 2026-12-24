# Contrato da tarefa G2-11

Derivado de `engineering/specifications/backlog_g2.json` e do pedido do usuário de 24/12/2026. Absorve a G2-02.

```yaml
task_id: G2-11
title: Revisão integrada da cabeça
agent: Claude Code
source_branch: main
source_commit: 226a76e
requirements: [RA-001, RA-002, RA-003, RA-004, RA-005, RA-006, RA-007]
input_files: [blender/blockout/mascote_sculpt_v04.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv]
editable_files: [blender/blockout/mascote_sculpt_v05.blend, scripts/sculpt_v05/, inspection/sculpt_v05/, reports/sculpt_v05_validation.md, reports/claude_g2_11_review.md, scripts/render_blockout_v02.py, scripts/es03/build_docs.py, engineering/, agents/CLAUDE/, docs/reverse_engineering/]
protected_files: [blender/blockout/mascote_blockout_v01.blend, blender/blockout/mascote_blockout_v02.blend, blender/blockout/mascote_sculpt_v03.blend, blender/blockout/mascote_sculpt_v04.blend]
editable_regions: [HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, NECK]
protected_regions: [HEAD-FIN (mantém a forma e só acompanha o crânio), tronco, braços, mãos, pernas, roupa com a gola, chuteiras, cauda, escudo, base]
dependencies: [G2-01 aprovada com ressalvas, G2-03 aprovada como etapa intermediária]
expected_outputs: [BLEND da V5, renders V4 × V5, comparação privada com a referência fora do repositório, relatório de regressão]
required_tests: [scripts/sculpt_v05/validate.py, scripts/es03/validate_kit.py, tests/es03]
required_evidence: [renders com material neutro nas mesmas câmeras, validação dimensional, medidas dos dentes e dos olhos, prova de que o corpo não mudou]
quality_gate: G2
stop_conditions: [silhueta oval impossível sem estourar um limite, dimensão fora de modeling_constraints.json, alteração em arquivo protegido]
handoff_target: usuário, para aprovação visual
```

Limites novos autorizados pelo usuário: PC-002 e PC-003 em [CHANGE_PROPOSALS.md](CHANGE_PROPOSALS.md).
