# Registro de riscos

Probabilidade e impacto são avaliações qualitativas iniciais. Prioridade alta quando impacto alto com probabilidade média ou alta. Responsável técnico primário é GPT, com revisão de Claude; o usuário decide estética.

| ID | Risco e estado | Prob. | Impacto | Prioridade | Prevenção | Detecção | Mitigação | Responsável |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RK-001 | Anatomia artificial, existente | Alta | Alto | Alta | comparar volumes | renders em vistas | revisar volumes | Claude |
| RK-002 | Dentes frágeis, futuro | Média | Alto | Alta | ancorar em gengivas | fatiamento e cupom | engrossar e reorientar | GPT |
| RK-003 | Escala errada, futuro | Média | Alto | Alta | unidade explícita | reimportação | corrigir conversão | GPT |
| RK-004 | Referências divergentes, existente | Alta | Alto | Alta | documentar conflito | comparar vistas | decisão do usuário | GPT |
| RK-005 | Mudança não rastreada, futuro | Média | Alto | Alta | ID e commit | auditoria do diff | reconstituir histórico | GPT |
| RK-006 | Sobrescrita V2, existente | Alta | Alto | Alta | usar cópia e destino separado | hashes | restaurar commit | GPT |
| RK-007 | Versões Blender incompatíveis, hipótese | Média | Alto | Alta | testar cópia nas duas versões | abrir e comparar dados | fixar versão de referência | GPT |
| RK-008 | Malhas sobrepostas, existente | Alta | Alto | Alta | planejar união | teste de interseção | corrigir sólidos | Claude |
| RK-009 | Polígonos excessivos, existente | Média | Médio | Média | medir recursos | tempo e memória | reduzir com regressão | Claude |
| RK-010 | Encaixes falhos, futuro | Média | Alto | Alta | parametrizar | cupom | recalibrar | GPT |
| RK-011 | Suportes excessivos, futuro | Média | Médio | Média | comparar orientação | preview slicer | reorientar ou dividir | GPT |
| RK-012 | Desperdício PLA, futuro | Média | Médio | Média | estimar purga | gramas no slicer | ajustar lote | GPT |
| RK-013 | Dependência de agente, futuro | Média | Médio | Média | documentar decisões | reprodução independente | corrigir lacunas | GPT |
| RK-014 | Documentação desatualizada, existente | Alta | Médio | Média | atualizar handoff | comparar README e HEAD | registrar versão | GPT |
