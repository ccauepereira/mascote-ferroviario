# Requisitos RF

Cada linha é um requisito. Prioridade MUST, fonte ES-01, salvo indicação. Estados descrevem evidência na V2, não a aprovação final. Dependências e método usam as convenções em [SRS](SRS.md).

| ID | Título | Descrição e critério de aceitação | Prioridade | Fonte | Dependência | Verificação e evidência | Estado | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RF-001 | Geometria | Gerar e editar geometria 3D em unidades de cena documentadas. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-002 | Versionamento | Criar uma nova versão de trabalho identificada por commit e preservar a versão aprovada. Aceite: resultado registrado e conferido. | MUST | ES-01 | PENDING | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-003 | Refino regional | Alterar uma região identificada e registrar o escopo e alterações adjacentes. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G2 |
| RF-004 | Renderização | Gerar frontal, traseira, laterais e três quartos a partir do BLEND identificado. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-005 | Medições | Extrair dimensão, marcos, apoios e folgas, indicando método e unidade. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-006 | Comparação | Comparar versões em imagens coerentes e registrar desvios relevantes. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-007 | Referências | Identificar origem, função e acesso autorizado de cada referência. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-008 | Multipartes | Definir sólidos e interfaces acessíveis com sequência de montagem verificável. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | pendente | G3 |
| RF-009 | Conectores | Construir interfaces parametrizadas e reproduzíveis para cada junção. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | pendente | G3 |
| RF-010 | Validação | Detectar malha aberta, degenerações, interseções e escala nas peças exportáveis. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G3 |
| RF-011 | Exportação | Exportar peças identificadas em STL e conjunto 3MF com escala conferida. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | pendente | G4 |
| RF-012 | Handoff | Registrar origem, responsáveis, alterações, testes, evidências e pendências. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G1 |
| RF-013 | Contratos estruturados | Validar configurações e registros de medidas e rastreabilidade por esquema versionado. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | pendente | G2 |
| RF-014 | Revisão multiagente | Registrar revisão independente e resolução rastreável de achados. Aceite: resultado registrado e conferido. | MUST | ES-01 | RG-001 | executar fluxo e conferir artefato e registro; evidência final PENDING | parcial | G2 |
