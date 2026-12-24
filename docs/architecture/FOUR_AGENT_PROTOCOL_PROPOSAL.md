# PROPOSTA PARA DEBATE — GPT Chat, Claude Chat, Claude Code e Codex

**Status:** PROPOSTA DO GPT, **NÃO** decisão conjunta com Claude. **Data:** 2026-12-24. Documento de revisão aberto ao Claude Chat/Claude Code. Não substitui SKILL.md, USER_DECISIONS.md ou SRS.

## Objetivo

Usar quatro superfícies complementares sem duplicar trabalho, perder contexto ou confundir parecer de conversa com edição real do GitHub. `main` é produto integrado; uma branch por tarefa; handoff escrito e commit verificado.

## Proposta inicial de responsabilidades (a submeter a contraditório)

| Ambiente | Função predominante | Produz | Não deve afirmar |
| --- | --- | --- | --- |
| **GPT Chat normal** | Conversa de produto: analisar imagens e aprovações, registrar novas decisões humanas, discutir custo/qualidade e preparar contrato | Brief, decisões propostas, prioridades, revisão de renders e prompts | Que atualizou Git/BLEND, executou teste ou obteve aprovação de usuário sem registro |
| **Claude Chat normal** | Segunda opinião visual/técnica: crítica independente dos renders, requisitos, riscos e alternativas de escultura/partição; debate real sobre divergências | Parecer de revisão, contrapropostas, questões objetivas | Que editou malha ou validou scripts sem executar |
| **Claude Code** | Execução de modelagem orgânica em Blender/Python: silhueta, volumes, JSON paramétrico, correção, regressão visual/anatômica por tarefa | Novo BLEND versionado, scripts, renders reais, medidas, commits e handoff | Que as malhas estão aprovadas esteticamente sem usuário |
| **Codex** | Engenharia de software do repositório: automação, JSON schemas, CSV, testes, CI, proteção de versões, qualidade de scripts, review dos PRs e operacionalização do G3/G4 com GPT Work | Commits, PRs, testes, CI, reports de integridade, scripts reprodutíveis | Que aprovou a estética e as interfaces físicas sem evidência |

**GPT Work** (diferente do GPT Chat normal) permanece integrador/gerente do projeto e responsável principal por planejamento, requisitos, engenharia de dados, custo e multipartes; pode executar operações de repositório e modelagem **quando sua tarefa explicitamente autorizar**, coordenando com Codex. Não criar quinto “dono” conflitante: GPT Work e Codex dividem engenharia, com um só implementador por branch/arquivo.

## Regras operacionais e handoff

1. **Pre-flight:** ler SKILL.md, AGENTS.md/CLAUDE.md conforme ambiente, ROADMAP, USER_DECISIONS, handoff do agente anterior e commit/base.
2. **Pedido formal:** tarefa traz ID, requisitos, imagens privadas acessíveis, branch/commit de origem, arquivos autorizados, regiões editáveis/protegidas e critérios de parada.
3. **Review assíncrono verificável:** agente A publica resultado e evidências; agente B responde com parecer apontando IDs de requisito, arquivos, linhas, imagens comparativas e problemas reproduzíveis; A resolve e anexa diff; humano aprova estética.
4. **Sem “conversa invisível”:** ChatGPT e Claude Chat não compartilham automaticamente histórico. O intercâmbio se faz por texto/artefato explícito no repositório ou levado pelo usuário. Nunca atribuir fala/consenso ao outro sem registro.
5. **Proteção da geometria:** V1–V6 imutáveis. Claude Code trabalha em BLEND novo (V7+). Codex não remodela a cabeça sem tarefa e aprovação explícitas.
6. **Cores/custos:** decisões comerciais UD-001..019 são normativas; placeholders para cor da boca e abrangência do branco. Calcular cenário por máquina/peça com gramas, purga, suporte, tempo, refugo e montagem.
7. **PR:** CI de docs/schema/testes + review de consistência; integração à main só após critérios previstos. Branch de features que afeta geometria exige regressão da V6 + parecer visual.

## Proposta de divisão por fase

| Fase | Liderança | Revisão independente | Aval do usuário |
| --- | --- | --- | --- |
| G2-13 contorno corpo | Claude Code | Claude Chat (estética) + Codex (regressão, JSON) + GPT Chat (comparação visual) | Obrigatório |
| G2-14 musculatura + catálogo `body_details.json` | Claude Code | Codex (validador) + GPT/Claude Chat (referência) | Obrigatório |
| G2-15 roupa, chuteira sola lisa, rebaixos | Claude Code | Codex (interfaces) + GPT Work (G3) | Obrigatório |
| G2-16 cauda | Claude Code | GPT/Claude Chat (REF-003) + Codex (folgas) | Obrigatório |
| G2-10 integração | GPT Work | Claude Code + Codex | Obrigatório |
| G3-01 cor×peça×máquina/custo | GPT Work + Codex, sem editar juntos o mesmo arquivo | Claude Chat (acabamento), Claude Code (geometria) | Aprovar cenários |
| G3-02 base escudo / G3-03 plaquinhas | GPT Work (geometria com tarefa própria) + Codex (produção/testes) | Claude Code (montagem), chats (revisão visual) | Aprovar |
| G3-06 conectores/cupons | Codex (parametrização e planos de testes) + GPT Work (integração) | Claude Code (interface geométrica), operador físico | Ensaios reais |
| G4 produção | GPT Work / operador | Codex (perfis/reprodutibilidade) + Claude Code (peças críticas) | Aceitação comercial |

## Perguntas objetivas ao Claude para ocorrer debate REAL

1. O Claude concorda com Claude Code como escultor principal G2, enquanto Codex concentra validação/CI? Onde há conflito de responsabilidade?
2. Claude Chat consegue revisar imagens REF-002/003 privadas e renders V6 comparáveis sem inventar geometria? Quais evidências mínimas recomendaria?
3. O catálogo `body_details.json` deve ser comandado diretamente por script como face_details ou precisa separação de malhas para intervenção orgânica?
4. Como o Claude sugere registrar uma proposta de alteração anatômica que invade a gola/costas, sem violar a V6?
5. Como definir review entre Codex e Claude Code sem fazer um agente executar o mesmo código duas vezes sem ganho?
6. O plano de corte em cores e os inserts são viáveis na escala 200mm, e quais interfaces exigem cupons prioritários?
7. Que mudanças concretas faria neste documento? Pedir revisão com: **concordo / discordo / motivo / risco / proposta / teste / arquivo**.

**Próximo passo:** enviar este documento ao Claude Chat ou Claude Code e coletar resposta identificada por data, canal, link/arquivo e commit quando houver. Só depois registrar consenso, dissenso e responsabilidades finais em um ADR assinado pelo usuário. Sem resposta do Claude, tudo acima permanece PROPOSTA.
