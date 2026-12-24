# Decisões Claude Code

| ID | Problema e alternativas | Decisão e justificativa | Impacto e requisitos | Responsável e aprovação |
| --- | --- | --- | --- | --- |
| DCLAUDE-001 | V1 apresentava anatomia e expressão insuficientes; conservar volumes ou corrigir | A V2 reconstruiu regiões por campos implícitos e preservou V1, conforme docs/handoff_prompt04.md e reports/claude_g1_review.md em 812f71f. A seleção de alternativas adicionais é PENDING. | Cabeça, braços, camisa, mãos e raiz da cauda foram alterados; RA-001, RA-004, RA-008, RA-017 | Claude Code, parecer técnico com ressalvas |
| DCLAUDE-002 | Liberação estética G1 exigia usuário | O registro em c995ce6 informa aprovação estética do usuário; pendências seguem no relatório. | Permite etapa seguinte; RG-008 | Usuário, registrada por Claude Code |
| DCLAUDE-003 | A cabeça é uma malha única com regiões editáveis e protegidas; refazer tudo ou misturar | O campo da V3 é a V2 mais uma diferença com peso zero em olhos, supercílios, mandíbula, boca e gola. Os vértices dessas zonas voltam à posição exata da V2. | Permite provar a regressão vértice a vértice; RA-001, RA-002, RA-007 | Claude Code, validação em reports/sculpt_v03_validation.md |
| DCLAUDE-004 | C-FIN-001: nadadeira grande da REF-003 ou intermediária | Seguida a REF-003, como pediu o usuário. Coube no envelope: topo em Z 200 e 64,45 mm de profundidade. | HEAD-FIN; RA-001 | Usuário pediu no escopo da G2-01; aprovação visual pendente |
| DCLAUDE-005 | Aprovação da G2-01 (branch feat/g2-01-head-fin-neck) | Aprovada com ressalvas; C-FIN-001 resolvido pela REF-003. A entrega paralela em feat/g2-01-cabeca-focinho-dorsal-pescoco não é usada | HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN e NECK; V3 vira arquivo protegido | Usuário, 24/12/2026, registrada por Claude Code |
