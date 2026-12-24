# Fluxo compartilhado do mascote

Este projeto cria uma miniatura orgânica para PLA/FDM, com mestre Blender e exportações futuras. O produto, as referências e os requisitos estão na [SRS](docs/requirements/SRS.md). Os gates e as autoridades estão em [critérios de aceitação](docs/requirements/acceptance_criteria.md). Blender e Python são ferramentas do projeto. Git identifica estados e preserva histórico.

Este arquivo é uma fonte operacional do repositório. Nem todo ambiente carrega SKILL.md automaticamente. O agente deve abri-lo explicitamente, inclusive quando usar outra ferramenta ou outro modelo.

## Autoridade e contexto

1. Instruções e decisões explícitas atuais do usuário.
   - Ler [USER_DECISIONS.md](docs/decisions/USER_DECISIONS.md) para decisões vigentes de produto, cores e fabricação.
   - Ler [ROADMAP.md](docs/roadmap/ROADMAP.md) para dependências e sequência de tarefas antes de planejar.
2. Requisitos aprovados da SRS.
3. Especificações centrais de engenharia.
4. Decisões técnicas vigentes com evidência.
5. Handoff mais recente verificável pelo commit.
6. Documentação histórica.

Arquivos BLEND, código e relatórios são evidência do estado implementado. Sua existência não demonstra conformidade. Registrar a divergência entre fontes, seus commits e o impacto, e solicitar decisão quando necessária. Requisitos aprovados não são alterados silenciosamente.

## Ciclo de trabalho

O procedimento detalhado e os responsáveis estão em [protocolo](docs/architecture/AGENT_PROTOCOL.md). Executar PRE-FLIGHT → LEITURA → PLANEJAMENTO → EXECUÇÃO → VALIDAÇÃO → COMMIT → HANDOFF. Identificar branch, commit, estado de arquivos, tarefa, requisitos, dependências, regiões e responsável antes de editar. Ler seletivamente a SRS, os requisitos e o último handoff relevantes. Preservar mudanças preexistentes. Em conflito ou risco de sobrescrita, suspender a operação afetada e registrar evidências; continuar tarefas independentes autorizadas.

Usar o [contrato de tarefa](docs/architecture/HANDOFF_CONTRACT.md). Registrar solicitação, requisito, impacto e decisão antes de mudar um requisito aprovado. Para alterações geométricas, registrar objeto, região, script, versão e regressão das regiões protegidas. GPT Work conduz arquitetura, requisitos, integração, scripts e fabricação. Claude Code revisa, valida e corrige geometria quando a tarefa o autoriza.

## Preservação

V1 e V2 são checkpoints. Criar uma nova versão para revisão geométrica e manter os BLEND aprovados. Registrar e conferir hashes ou blobs antes e após a alteração. Não editar simultaneamente a mesma versão da malha: designar um responsável e registrar a reserva no contrato e no handoff. A reserva é um acordo operacional, sem bloqueio automático distribuído.

**Alerta:** executar `scripts/correct_blockout_v02.py` com configuração padrão pode sobrescrever `blender/blockout/mascote_blockout_v02.blend`. Revisar caminho de entrada e saída e trabalhar em cópia antes de qualquer execução autorizada. Não publicar referências sem permissão de redistribuição.

## Evidência e gates

Identificar comando, ambiente, entrada, resultado, commit e evidência de cada teste realmente executado. Diferenciar medição, inspeção visual, parecer técnico e decisão humana. Em caso de falha, registrar saída e causa observada, evitar declarar sucesso e repetir somente após correção pertinente.

- G1 verifica silhueta, volumes, proporções e apoios. A V2 tem parecer técnico com ressalvas e aprovação estética registrada no commit c995ce6.
- G2 verifica escultura, incluindo anatomia, expressão, duas arcadas dentárias, roupas e cauda. G2 está pendente.
- G3 verifica divisão, conectores, montagem e folgas. G3 está pendente.
- G4 verifica exportações, fatiamento, PLA, cupons e montagem física. G4 está pendente.

Os agentes podem emitir pareceres técnicos com evidências. O usuário decide a aprovação estética. Um bloqueador crítico impede avançar no gate correspondente. Não atribuir aprovação humana sem registro verificável.

## Git, handoff e economia

Confirmar branch e SHA de origem e revisar o diff antes do commit. Seguir a autorização explícita para branch, commit, push e merge. Na entrega, atualizar histórico, decisões relevantes e handoff de seu agente. O commit da própria entrega é identificado pelo HEAD ou por recibo posterior, evitando colocar um hash autorreferente no conteúdo que o determina. Registrar alterações não commitadas se não houver commit.

Reaproveitar evidência existente e rodar verificações proporcionais ao risco e à alteração. Evitar novas renderizações, reconstruções, instalações e testes dispendiosos sem ganho concreto. Escolher ferramenta ou modelo adequado à complexidade e preservar evidências mesmo quando o orçamento for limitado.
