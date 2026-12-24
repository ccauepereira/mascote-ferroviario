# Decisões GPT Work

| ID | Problema e alternativas | Decisão e justificativa | Impacto e requisitos | Responsável e aprovação |
| --- | --- | --- | --- | --- |
| DGPT-001 | Gate V1 não atendia à referência; aprovar ou revisar | Registrar V1 experimental, com medidas e renders. Referência: reports/anatomy_issues.md em bb7c612. | Impediu aprovação da V1; RNF-001, RG-008 | GPT Work, parecer técnico |
| DGPT-002 | Requisitos dispersos; manter notas ou criar catálogo | ES-01 cria catálogo único e rastreabilidade com PENDING. | Alterações futuras referenciam IDs; RNF-005, RG-010 | GPT Work, catálogo em 930e412; aprovação individual PENDING |
| DGPT-003 | Dois agentes podem alterar a mesma malha; trava automática ou reserva cooperativa | Reserva por tarefa e handoff, verificada antes de edição; evita dependência externa nesta etapa. | Sem bloqueio distribuído; RG-006 | GPT Work, decisão operacional ES-02 |
| DGPT-004 | Referências sem autorização em repositório público; publicar mapas, omitir ou gerar localmente | Versionar apenas coordenadas e gerador; mapas e comparações ficam fora do repositório. | Mapas exigem os arquivos originais; RG-009 | Claude Code na ES-03; segue a regra da especificação |
| DGPT-005 | Atlas em texto e JSON poderiam divergir | JSON e CSV são a fonte; atlas, backlog e tabelas de qualidade são gerados e o validador confere. | Editar a fonte e regenerar; RG-010 | Claude Code na ES-03; aprovação do usuário PENDING |
