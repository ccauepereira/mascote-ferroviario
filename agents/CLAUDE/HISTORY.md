# Histórico Claude Code

| Tarefa | Origem | Entrega | Arquivos e evidências | Resultado e pendências |
| --- | --- | --- | --- | --- |
| Correção G1 V2 | bb7c612 | 812f71f | blender/blockout/mascote_blockout_v02.blend, scripts/*v02*.py, scripts/compare_v01_v02.py, inspection/blockout_v02/, reports/claude_g1_review.md, reports/blockout_v02_validation.md, docs/handoff_prompt04.md | Parecer técnico aprovado com ressalvas; dentes, escultura e fabricação pendentes |
| Registro G1 | 812f71f | c995ce6 | docs/handoff_prompt04.md, reports/claude_g1_review.md | Registra aprovação estética do usuário em 24/12/2026; G2 pendente |
| Conclusão da ES-03 (tarefa da trilha GPT, a pedido do usuário) | b294e20 | HEAD que contém este registro | Registro completo em agents/GPT/HANDOFF.md | Nenhuma geometria alterada |
| Arrumação antes do G2 | 592005a | 3a8d2e6 | scripts/protected_blend.py, scripts/generate_blockout.py, README.md, avisos nos handoffs antigos, .gitignore, tests/es03 | Nenhuma geometria alterada; o gerador da V1 agora recusa destinos protegidos |
| G2-01 cabeça, focinho, nadadeira e pescoço (V3) | 3a8d2e6 | HEAD que contém este registro | blender/blockout/mascote_sculpt_v03.blend, scripts/sculpt_v03/, inspection/sculpt_v03/, reports/sculpt_v03_validation.md, reports/claude_g2_01_review.md | F-003, F-004, F-006 e F-009 tratados, sem pendência numérica; aprovação visual pendente |
| Aprovação da G2-01 | 921368c | HEAD que contém este registro | engineering/, docs/reverse_engineering/, agents/CLAUDE/ | Aprovada com ressalvas; merge na main; F-003, F-004, F-006, F-009 e C-FIN-001 resolvidos; nenhuma geometria alterada |
| G2-03 mandíbula, gengivas e dentes (V4) | 42f7007 | HEAD que contém este registro | blender/blockout/mascote_sculpt_v04.blend, scripts/sculpt_v04/, inspection/sculpt_v04/, reports/sculpt_v04_validation.md, reports/claude_g2_03_review.md | F-001, F-002 e F-005 tratados sem pendência numérica; C-MOUTH-001 aberto; aprovação visual pendente |
| Aprovação da G2-03 | 06f6518 | HEAD que contém este registro | agents/CLAUDE/, docs/reverse_engineering/HANDOFF_G2.md, engineering/specifications/modeling_constraints.json, .gitignore | Aprovada como etapa intermediária; merge na main; V4 protegida; nenhuma geometria alterada |
