# Contrato de tarefa e handoff

O modelo abaixo é preenchido pelo agente antes de iniciar. `null` significa não informado ou não aplicável e exige explicação no plano, conforme o contexto. IDs de requisito devem existir na SRS. Arquivos e regiões protegidos devem receber uma referência verificável de versão ou hash. A reserva da região deve identificar o agente e permanecer válida até a liberação registrada no handoff. Este YAML é um modelo documental; o parser e schema completos são futuros.

```yaml
task_id: null
title: null
agent: null
source_branch: null
source_commit: null
requirements: []
input_files: []
editable_files: []
protected_files: []
editable_regions: []
protected_regions: []
dependencies: []
expected_outputs: []
required_tests: []
required_evidence: []
quality_gate: null
stop_conditions: []
handoff_target: null
```

O handoff do agente usa as seções abaixo, na mesma grafia. Escrever PENDING quando não houver informação verificável. Para uma entrega ainda em preparação, identificar branch de trabalho e indicar que o commit será o HEAD que contém o handoff. Depois da publicação, registrar o SHA de entrega no recibo ao usuário ou num registro posterior. Nunca prever o próprio SHA.

## Campos obrigatórios

- Agente responsável
- Tarefa concluída
- Branch e commit de entrega
- Versão da malha
- Arquivos alterados
- Regiões modificadas
- Regiões protegidas
- Requisitos envolvidos
- Testes executados
- Evidências disponíveis
- Problemas pendentes
- Próxima tarefa recomendada

O último handoff válido é o mais recente no histórico da branch cuja origem e commit possam ser verificados. Uma cópia não commitada deve ser identificada como tal. Se o histórico do outro agente ou a origem da evidência não estiver disponível, registrar PENDING e localizar a informação antes de depender dela.
