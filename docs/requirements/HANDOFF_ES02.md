# Handoff ES-02

Base da ES-01: fix/claude-g1-anatomy em c995ce621ac3b19f973a5f4202636de5152761e7, que também era o HEAD de main na auditoria. Para ES-02 usar o HEAD verificado da branch docs/es01-requirements que contém este arquivo. Identificar o SHA por Git ao iniciar, pois o SHA do próprio commit não pode ser inscrito no seu conteúdo sem alterar esse SHA.

A V2 usa funções de campo e volumes parametrizados, Blender 4.0.2, scripts de correção e validação próprios e arquivos comuns em blender/, scripts/, docs/, reports/ e inspection/. O corretor grava sobre a V2 por padrão. Preservar a V2, trabalhar em cópia e verificar o commit inicial. Compatibilidade de abertura no Blender 4.3.2 permanece PENDING.

Implementar futuramente SKILL.md, AGENTS.md, CLAUDE.md e agents/GPT/ e agents/CLAUDE/, com instruções coerentes com [governança](agent_governance.md). GPT Work conduz arquitetura, requisitos, integração, scripts e fabricação. Claude Code audita, corrige anatomia e valida independentemente. Cada tarefa registra arquivos e regiões, responsável exclusivo por malha em edição, teste com evidência, hashes de regiões protegidas e handoff. Nunca afirmar teste não executado. Usuário aprova estética e alterações de requisito aprovado. Não publicar referências sem autorização.

Cada ID deve apontar para sua definição, teste, evidência e commit. Mudanças aprovadas exigem histórico. Pendências: compatibilidade Blender, conciliação da cauda nas novas imagens, arcadas, fabricação, testes de regressão e definição de folgas por cupom. G1 da V2 aprovado com ressalvas e aprovação estética registrada; G2–G4 pendentes.
