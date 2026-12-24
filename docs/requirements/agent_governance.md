# Requisitos RG

Cada linha é um requisito. Prioridade MUST, fonte ES-01, salvo indicação. Estados descrevem evidência na V2, não a aprovação final. Dependências e método usam as convenções em [SRS](SRS.md).

| ID | Título | Descrição e critério de aceitação | Prioridade | Fonte | Dependência | Verificação e evidência | Estado | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RG-001 | Origem | Identificar branch e commit antes de alterar arquivos. Aceite: resultado registrado e conferido. | MUST | ES-01 | PENDING | auditar commit, handoff e evidências; evidência final PENDING | parcial | G1 |
| RG-002 | Preservação | Preservar versões aprovadas e exigir autorização para sobrescrevê-las. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G1 |
| RG-003 | Escopo | Registrar arquivos, objetos e regiões afetadas por tarefa. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G2 |
| RG-004 | Evidência | Associar alteração relevante ao teste, evidência e resultado reais. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G2 |
| RG-005 | Handoff | Registrar versão, commit, agente, testes, riscos e pendências. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G2 |
| RG-006 | Concorrência | Evitar edições simultâneas conflitantes da mesma malha, estabelecer responsável por região. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | pendente | G2 |
| RG-007 | Testemunho | Declarar execução de teste somente com evidência identificável. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G2 |
| RG-008 | Autoridade estética | Exigir decisão humana explícita para aprovação estética. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G1 |
| RG-009 | Referências | Restringir publicação de imagens até confirmação de autorização de redistribuição. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G1 |
| RG-010 | Mudança de requisitos | Registrar proposta, justificativa, impacto, autor e aprovação antes de mudar requisito aprovado. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | pendente | G2 |
| RG-011 | Papéis | GPT conduz arquitetura e integração; Claude revisa, corrige e valida independentemente. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | auditar commit, handoff e evidências; evidência final PENDING | parcial | G2 |
