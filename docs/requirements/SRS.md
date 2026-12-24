# SRS · ES-01

O produto é uma miniatura orgânica multipartes de 200 mm, base nominal 12 mm, personagem 188 mm, com variante futura de 180 mm, PLA/FDM, mestre BLEND e futura exportação STL/3MF. A escala nominal, sistema de eixos e intervalos provisórios estão em [geometry_spec](../geometry_spec.md). A execução dos requisitos técnicos e a validação estética são atividades distintas.

## Fontes e interpretação

REF-001 é a prancha original referenciada em [references](../../references/README.md). REF-002 é a imagem frontal limpa anexada ao ES-01, Library ID libfile_464e4e9affa08191a00207bb317a9f17. REF-003 são vistas traseira e laterais anexadas ao ES-01, Library ID libfile_449e83ab157081918731334fbd007df5. REF-002/003 guiam detalhes anatômicos; REF-001 preserva identidade e base. Os desenhos são perspectivas sem calibração ortográfica. Registrar diferenças e confirmar mudanças de identidade com o usuário.

A cauda em REF-001 tem retorno lateral visível na frontal e traseira. Em REF-003, a vista traseira mostra cauda central descendente e perfis mostram gancho para trás. Decisão do usuário em 24/12/2026: a cauda segue a REF-003 (central, gancho voltado para trás). A geometria V2 ainda tem o retorno lateral. REF-002 não mostra a base. Não inferir dimensões a partir dela.

## Catálogo

[Funcionais](functional.md), [não funcionais](non_functional.md), [anatômicos](anatomical.md), [fabricação](manufacturing.md), [governança](agent_governance.md), [gates e testes](acceptance_criteria.md), [rastreabilidade](traceability.md), [riscos](risk_register.md), [auditoria](../architecture/repository_audit.md) e [handoff ES-02](HANDOFF_ES02.md).

MUST é obrigatório para o gate associado. SHOULD é recomendado, COULD é desejável e WON'T NOW fica fora da etapa. Todos os requisitos catalogados são MUST para o gate informado. Estudos de otimização e variantes extras são COULD, a criação de governança executável cabe ao ES-02 e esquemas executáveis ao ES-03.

**Estado:** parcial significa que há implementação ou evidência para parte do critério, pendente significa sem evidência suficiente para o critério completo. Nenhum estado individual é aprovado por um número isolado. PENDING indica ligação inexistente ou desconhecida. Não há requisitos individuais classificados como plenamente atendidos nesta auditoria. Para RA a dependência é RF-003, a justificativa é fidelidade anatômica, a fonte é ES-01 e REF-002/003 com REF-001 para identidade, prioridade MUST, gate G2, salvo testes físicos G3/G4. Para RF, RNF, RM e RG, a justificativa é o resultado do título e o método de verificação acompanha cada linha. Critério completo exige evidência e aprovação aplicável, conforme gates.

## Contratos futuros de dados

Markdown mantém texto normativo e decisões. JSON terá schema_version, commit, unidade, região e regras com valores numéricos e origem. CSV terá requirement_id, region_id, metric, value, unit, source_type (visual_estimate ou blender_measurement), source_ref, commit, tool_version, timestamp e evidence. Resultados de teste e rastreabilidade terão test_id, expected, actual, status, evidence, agent e commit. IDs apontam para uma única definição normativa em Markdown; dados são registros datados. Esquemas, validação e valores por calibrar pertencem ao ES-03.
