# Handoff para ES-03

Origem da ES-02: docs/es01-requirements em 930e412f9e568104eaa410f046fe0151a747b464. Para iniciar ES-03, usar o HEAD verificado de docs/es02-agent-architecture que contém este arquivo, registrar SHA e verificar se existem alterações posteriores. O SHA de entrega também consta no recibo da execução ES-02.

O kit de engenharia reversa deve partir de [SRS](../requirements/SRS.md), [anatomia](../requirements/anatomical.md), [rastreabilidade](../requirements/traceability.md), [gates](../requirements/acceptance_criteria.md), [auditoria](repository_audit.md), [política operacional](../../SKILL.md) e handoffs dos agentes. A V2 tem aprovação G1 com ressalvas e a aprovação estética está registrada em c995ce6. G2–G4 estão pendentes.

REF-001 é a prancha original identificada em [references/README.md](../../references/README.md). REF-002 e REF-003 são imagens anexadas à ES-01, com IDs na SRS. Recuperar essas imagens por acesso autorizado. A interpretação da cauda difere entre REF-001 e REF-003 e precisa de decisão do usuário quando afetar a identidade.

O escopo previsto de ES-03 é definir análise por região, documentação Markdown e contratos JSON/CSV de medidas e marcos, com IDs estáveis, origem, unidades, versão, evidências e distinção entre estimativas e medições Blender. Acrescentar schemas e testes de consistência quando autorizados. Sem duplicar a fonte normativa, ligar cada registro aos requisitos e evidências. Conferir previamente as limitações do validador da ES-02.

Proteger ambas as versões BLEND e avaliar o corretor da V2, que sobrescreve sua saída por padrão. Abrir a V2 em Blender 4.3.2 ainda exige verificação em cópia. Não inferir aprovação de uma região apenas por medida numérica.
