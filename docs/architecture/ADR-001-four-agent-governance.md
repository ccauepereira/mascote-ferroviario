# ADR-001 — Proposta de governança de quatro ambientes (GPT × Claude)

**Estado:** PROPOSTA REVISADA — decisão humana pendente. **Data:** 2026-12-24. **Base:** `main@1a9e29203ce8643f63e068eed7664fa213a44ba7`.

## Evidência da revisão

- **GPT Chat (consulta ao repositório):** proposta inicial em `docs/gpt-sync-01@88f2c70`, `docs/architecture/FOUR_AGENT_PROTOCOL_PROPOSAL.md`, sem merge.
- **Claude Chat:** resposta **fornecida pelo usuário nesta conversa**, explicitamente identificada como CLAUDE-REVIEW-01, 24/12/2026. O Claude relatou clone somente leitura de `main@1a9e292` e `docs/gpt-sync-01@88f2c70`; **não houve edição nem execução pelo Claude Chat**. A revisão não é independente do desenho original: o próprio Claude declarou que ajudou a criar prompts e ZIP anteriores.
- **GPT Chat (esta réplica):** analisou a resposta do Claude, verificou a `main` e propõe as decisões abaixo. Nenhum endosso adicional do Claude é alegado.
- **Proprietário da decisão final:** usuário. Não atualizar `SKILL.md`, `AGENTS.md`, `CLAUDE.md` ou backlogs normativos com estas mudanças antes de fechar o ADR.

## Resposta a D1–D7

| ID | Posição GPT | Conciliação proposta | Estado |
|---|---|---|---|
| D1 | Concordo | Máximo **um** revisor independente por tarefa normal; no fechamento de Gates revisão ampliada justificada por risco e evidência, sem tornar três revisores obrigatórios. Medir defeitos detectados por revisão. | Aguardando usuário |
| D2 | Concordo | Exatamente um executor/owner de cada tarefa; revisão e especificação em etapas separadas, nunca co-liderança de implementação. | Aguardando usuário |
| D3 | Concordo | `scripts/sculpt_v0X/` (build, measure, validate) tem **Claude Code** como owner por versão; `tests/`, CI, schemas e `validate_kit.py` têm **Codex quando disponível**, senão **GPT Work**, sem modificar internamente validadores da escultura sem handoff/PR explícito. CI executa os testes de sabotagem da versão fornecidos pelo autor. | Aguardando usuário |
| D4 | Concordo | G2-10 = **Claude Code** executa integração anatômica; GPT Work revisa interface e prontidão para G3; aprovação estética do usuário. | Aguardando usuário |
| D5 | Concordo, com requisito de evidência | GPT Work lidera especificação de G3-01/02/03/06; a tarefa de CAD real é atribuída a **um único executor que demonstrar ambiente Blender/CAD funcional**, seja Claude Code ou Codex; não presumir ferramenta instalada. G3-04 planejamento e cortes são subentregas sequenciais com donos separados. | Aguardando piloto |
| D6 | Concordo | Vetor **oficial** do escudo enviado pelo clube (preferencialmente SVG/AI/PDF vetorial), mantido privado, é entrada obrigatória para liberar **geometria final e aceite** de G3-02/03. Planejamento paramétrico pode começar antes, com bloqueio explícito ao finalizar. | Requer fonte do usuário |
| D7 | Concordo | Codex é **opcional por disponibilidade**: se indisponível, GPT Work assume engenharia de software com GitHub Actions executando testes; CI não substitui engenheiro nem aprova arte. | Confirmar acesso do usuário |

## Matriz RACI operacional proposta

R = responsável único pela execução; A = quem aceita; C = revisor consultado; I = informado. **GPT Work** é ambiente operacional e não sinônimo do **GPT Chat normal**.

| Escopo | R | A | C | I |
|---|---|---|---|---|
| G2-13, G2-14, G2-16 | Claude Code | Usuário | GPT Chat normal **ou** Claude Chat normal (um só por tarefa) | GPT Work |
| G2-15 | Claude Code | Usuário | GPT Work (interfaces G3) | Chats |
| G2-10 | Claude Code | Usuário | GPT Work (+ revisão ampliada por exceção no Gate) | Codex/CI |
| G3-01 — cenário de cores e custos | GPT Work | Usuário | Claude Code (viabilidade) | Codex |
| G3-02 / G3-03 — especificação | GPT Work | Usuário | Um revisor CAD | Executor CAD |
| G3-02 / G3-03 — geometria | **Um executor CAD designado por contrato** | Usuário | GPT Work | Demais agentes |
| G3-04 — projeto dos cortes | GPT Work | Usuário | Claude Code | Codex |
| G3-04 — implementação na malha | Claude Code | Usuário | GPT Work | Codex |
| G3-06 — conectores paramétricos | **Um executor CAD designado após prova de ambiente** | Usuário + ensaio físico | GPT Work | Operador |
| CI, schemas, testes de contrato, PR | Codex se disponível, senão GPT Work | Política CI + responsável da tarefa | Autor do módulo afetado | Todos |
| Impressão física | Operador (pai do usuário) | Usuário | Agente técnico responsável | Todos |

## Propriedade de diretórios e artefatos

- `blender/` e `scripts/sculpt_v0X/`: Claude Code nas etapas G2. Exceções exigem task contract e transferência expressa de ownership.
- `engineering/specifications/face_details.json` e futuro `body_details.json`: owner do respectivo build/versão; um único escritor.
- `engineering/specifications/backlog_*.json`, SRS, roadmap e decisões: changes controladas conforme SKILL e aprovação quando normativa.
- `scripts/es03/`, `tests/`, `.github/`: responsável de software (Codex **se estiver disponível**, senão GPT Work). Alterações na validação geométrica acoplada à escultura exigem revisão do autor Claude Code.
- `agents/GPT/` e `agents/CLAUDE/`: registros autorais; não falsificar histórico de outro agente.

## Política de economia e evidência

1. Uma tarefa/branch → um executor → até um revisor. Os Gates admitem revisão ampliada **sob justificativa e orçamento**, não automaticamente.
2. Chats normais analisam, criticam e preparam decisões; **não** alegam ter feito edição/teste sem ferramenta e evidência. Cada parecer cita imagens/versão e commit.
3. Resultado vira relatório de revisão com IDs de requisitos, defeitos, evidências, mérito da correção e custo aproximado de sessões.
4. Após duas tarefas consecutivas em que revisão não detectar defeitos relevantes, torná-la opcional fora dos Gates; se detectar, manter.
5. A aprovação estética e comercial permanece exclusiva do usuário. Código/CI podem reprovar objetivamente, nunca aprovar arte por si só.

## Pré-condições e bloqueadores

- `main` integrada em `1a9e292`; `docs/gpt-sync-01` é branch divergente da base antiga `5fbcfef`. **Não fazer merge direto** sem reconciliar com main; este ADR começa da main correta.
- Escudo oficial em vetor (privado) é obrigatório antes de finalizar G3-02/G3-03, mas **não** impede estudo inicial.
- Definir cores da boca/gengiva e extensão da zona branca da garganta/barriga para fechar o mapa de cores. Permitir cenários provisórios.
- Custos comerciais reais (filamentos, energia, purga, refugo, cola, montagem) ainda requerem dados.
- Confirmar acesso ao Codex e orçamento de revisão antes de torná-lo executor.
- V1–V6 protegidos. Próxima escultura: G2-13; `body_details.json` comandará forma e intensidade após contorno e liberação da G2-14.

## Modelo de revisão cruzada e troca de contexto

**Claude Chat ↔ GPT Chat:** troca *explícita* de relatório com data, canal, imagens que foram fornecidas, branch/SHA e limites de acesso. Cada autor responde ao parecer real do outro, sem “conversa invisível”.

**Claude Code ↔ Codex/GPT Work:** tarefa com branch e arquivos autorizados, versão protegida, JSON canônico, teste de regressão, renders reais, diff e handoff; integração com CI. Nunca dois executores escrevendo o mesmo BLEND simultaneamente.

## Próximas ações após aprovação humana deste ADR

1. Atualizar SKILL.md, AGENTS.md e CLAUDE.md por adendo curto; usar caminhos e IDs já existentes.
2. Atualizar `backlog_g2.json` para registrar owner G2-10 (já **Claude Code** na main; verificar antes de alterar) e G3/G4 para nomear executor efetivo antes de cada tarefa, mantendo tarefas iniciais como **planejamento** quando CAD indisponível.
3. Criar `docs/architecture/CHANGE_PROPOSALS.md` ou contrato existente equivalente para alterações PC-xxx que afetem áreas protegidas; registrar conflito sem editar V6.
4. Piloto G2-13 com Claude Code + um chat revisor, métricas de idas e voltas/defeitos/custo. Fechar Gate com usuário.
5. Reavaliar propriedade real de CAD e Codex após piloto executável de um cupom.

**Até a aprovação do usuário, esta é uma proposta discutida pelos dois modelos, não uma decisão operacional ativa.**

## Decisão explícita do usuário — sem Codex (24/12/2026)

**CONFIRMADO PELO USUÁRIO:** o projeto **não utilizará Codex**. **GPT Work** é o responsável único pela infraestrutura geral de engenharia de software: `.github/`, `scripts/es03/`, `tests/`, schemas, CI, automação Python do kit, versionamento e revisões de PR. A alternativa “Codex se disponível” neste ADR fica **substituída** por esta decisão. O GitHub Actions executa as verificações; não é agente autoral nem substitui a responsabilidade de GPT Work.

**Claude Code** continua proprietário, por tarefa e versão, de `blender/` e `scripts/sculpt_v0X/` (build, measure, validate e testes geométricos acoplados). **Claude Chat** e **GPT Chat comum** produzem pareceres/revisões, não commits por padrão. **GPT Work** executa e integra software/automação, com um único implementador por arquivo/branch. Revisão normal: até um revisor independente; Gate: revisão ampliada somente quando justificada.

Nenhuma decisão nova do usuário exige reesculpir a cabeça V6. Os demais pontos do ADR ainda precisam ser aprovados como política geral antes de modificar `SKILL.md`/backlogs.

## Referência visual de escudo recebida (24/12/2026)

O usuário anexou `simbolo-1-2.webp`: imagem **raster** do escudo FAC, com letras FAC em branco em faixa superior preta, campos inferiores vermelho e preto separados em branco, contorno preto e **duas estrelas amarelas acima do escudo**. A imagem serve para orientação visual e não é prova de que existe um arquivo oficial vetorial.

Aplicar UD-010, UD-016, UD-017 e UD-019: a **base** reproduzirá o **contorno do escudo sem estrelas e sem texto lateral**, com FAC voltado à frente e topo com desenho e cores do escudo, também **sem estrelas**. Não confundir as estrelas mostradas na imagem de identidade com autorização para acrescentá-las à base. Confirmar vetor oficial SVG/AI/PDF antes de finalizar G3-02/G3-03; não publicar a imagem raster privada no repositório público sem autorização expressa.
