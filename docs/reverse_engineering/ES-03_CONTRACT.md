# Contrato da tarefa ES-03

A especificação nomeia o GPT Work como responsável. A pedido do usuário ("o GPT já fez boa parte,
apenas complete"), a execução foi concluída pelo Claude Code. Na data não havia nenhum arquivo da ES-03
publicado no repositório nem acessível nesta máquina, então o kit partiu do estado publicado da ES-02.

```yaml
task_id: ES-03
title: Kit de engenharia reversa 3D
agent: Claude Code (em nome da trilha GPT Work)
source_branch: docs/es02-agent-architecture
source_commit: b294e202d9f15db1ecf0a2d96d8a2f1a42cbcccb
requirements: [RG-001, RG-002, RG-003, RG-005, RG-009, RA-001, RA-002, RA-003, RA-004, RA-005, RA-006, RA-007, RA-008, RA-009, RA-010, RA-011, RA-012, RA-013, RA-014, RA-015, RA-016, RA-017]
input_files: [SKILL.md, docs/requirements/SRS.md, docs/architecture/HANDOFF_ES03.md, blender/blockout/mascote_blockout_v02.blend, inspection/blockout_v02/, reports/blockout_v02_validation.md]
editable_files: [engineering/, docs/reverse_engineering/, inspection/reverse_engineering/, scripts/es03/, tests/es03/, agents/]
protected_files: [blender/blockout/mascote_blockout_v01.blend, blender/blockout/mascote_blockout_v02.blend, docs/requirements/, scripts/correct_blockout_v02.py]
editable_regions: []
protected_regions: [todas]
dependencies: [ES-02]
expected_outputs: [atlas, contratos JSON e CSV, schemas, testes, mapas privados, backlog, handoff]
required_tests: [scripts/es03/validate_kit.py, tests/es03, scripts/check_agent_architecture.py]
required_evidence: [blobs dos BLEND antes e depois, saída dos testes]
quality_gate: null
stop_conditions: [alteração em BLEND, publicação de referência, início do G2]
handoff_target: Claude Code (G2-01), após revisão do usuário
```
