# Decisões Claude Code

| ID | Problema e alternativas | Decisão e justificativa | Impacto e requisitos | Responsável e aprovação |
| --- | --- | --- | --- | --- |
| DCLAUDE-001 | V1 apresentava anatomia e expressão insuficientes; conservar volumes ou corrigir | A V2 reconstruiu regiões por campos implícitos e preservou V1, conforme docs/handoff_prompt04.md e reports/claude_g1_review.md em 812f71f. A seleção de alternativas adicionais é PENDING. | Cabeça, braços, camisa, mãos e raiz da cauda foram alterados; RA-001, RA-004, RA-008, RA-017 | Claude Code, parecer técnico com ressalvas |
| DCLAUDE-002 | Liberação estética G1 exigia usuário | O registro em c995ce6 informa aprovação estética do usuário; pendências seguem no relatório. | Permite etapa seguinte; RG-008 | Usuário, registrada por Claude Code |
| DCLAUDE-003 | Cabeça numa única malha com regiões protegidas; regenerar tudo, deformar a malha ou misturar campos | Campo V3 = V2 + peso × (novo − V2), peso 0 nas zonas protegidas, mesma rede da V2; vértices protegidos reassentados na posição exata. As zonas 3D são interpretação do atlas (scripts/v03_head.py) | HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN e NECK; RA-001, RA-002, RA-007 | Claude Code, parecer técnico |
| DCLAUDE-004 | Recuo sob o focinho até a arcada (F-003) contra mandíbula protegida (F-005) | Lábio superior alinhado ao queixo em vez de recuado atrás dele, para não criar prognatismo antes da G2-03 | HEAD-SNOUT; revisar o lábio junto com a mandíbula | Claude Code; aprovação visual PENDING |
