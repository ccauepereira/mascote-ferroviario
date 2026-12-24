# CLAUDE-REVIEW-01 — Debate de governança entre quatro ambientes

**Status:** pedido formal de revisão; **nenhuma resposta do Claude recebida até a criação deste documento**.
**Integração DOC-01:** `main` em `1a9e29203ce8643f63e068eed7664fa213a44ba7` (PR #1, CI verde).
**Proposta que deverá ser contestada:** [FOUR_AGENT_PROTOCOL_PROPOSAL.md](FOUR_AGENT_PROTOCOL_PROPOSAL.md).

## Instrução para o Claude Chat (ou Claude Code em revisão somente documental)

Atue como revisor independente da divisão de trabalho entre **GPT Chat comum, Claude Chat comum, Claude Code e Codex**, considerando GPT Work como o ambiente operacional de integração.

1. Leia SKILL.md, AGENTS.md, CLAUDE.md, docs/roadmap/ROADMAP.md, docs/decisions/USER_DECISIONS.md, agentes/hand-offs e proposta FOUR_AGENT_PROTOCOL_PROPOSAL.md, sempre na main integrada.
2. Confirme a distinção entre chat normal (parecer/conversa), GPT Work (operações reais), Claude Code (geometria 3D via Blender/Python) e Codex (software, testes e CI). Identifique invasões de escopo e dependências.
3. Examine o fluxo G2-13…16 / G2-10, G3-01/02/03/06a e G4. Recomende autor principal, revisor independente, evidências obrigatórias e responsabilidades físicas do operador.
4. Proponha um mecanismo prático para colaboração sem duplicar custo: quem cria branch, quem mantém JSON canônico, quem produz renders e quem aprova.
5. Aponte **no mínimo três riscos** ou contradições potenciais, mesmo que concorde com o desenho geral.
6. Identifique pontos em que chats não têm acesso a arquivos privados ou histórico de outro modelo; dê um protocolo de transferência de evidências.
7. Escreva uma contraproposta concreta, não só elogios. Responda em português em formato: (a) consenso, (b) divergência, (c) tabela RACI corrigida, (d) mudanças propostas no SKILL.md/AGENTS.md/CLAUDE.md, (e) dúvidas exigindo o usuário, (f) critérios de experimento piloto.
8. **Não altere geometria, não execute G2/G3/G4, não faça merge.** Ao publicar resposta, indique canal real usado, data, branch/commit e evidências. Não atribua concordância a GPT sem registro.

## Próximo ciclo de debate

A resposta efetiva do Claude deverá ser incorporada ao relatório de divergências pelo GPT e discutida com o usuário antes de emitir um ADR final. Enquanto não houver resposta, a proposta de responsabilidades permanece provisória.
