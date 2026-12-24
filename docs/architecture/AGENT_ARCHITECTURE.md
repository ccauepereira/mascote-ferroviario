# Arquitetura dos agentes

[SKILL.md](../../SKILL.md) é a política operacional compartilhada. [AGENTS.md](../../AGENTS.md) e [CLAUDE.md](../../CLAUDE.md) são pontos de entrada curtos e mandam ler a política, que pode não ser carregada automaticamente. Os diretórios [GPT](../../agents/GPT/README.md) e [Claude](../../agents/CLAUDE/README.md) contêm histórico, decisões e handoff de cada agente. O contrato em [HANDOFF_CONTRACT.md](HANDOFF_CONTRACT.md) é o modelo reutilizável.

| Elemento | Natureza | Verificação ou limite |
| --- | --- | --- |
| Regras de preservação, responsabilidade e aprovação | Política | Revisão de diffs e evidências; autorização humana para decisões estéticas |
| Handoffs Markdown | Implementação documental | Verificador confere seções obrigatórias e referências |
| Exclusão de edição simultânea | Política cooperativa | Responsáveis e reserva no handoff; não há trava distribuída |
| Scripts de verificação | Implementação executável | [check_agent_architecture.py](../../scripts/check_agent_architecture.py), leitura apenas |
| Schemas JSON/CSV e validação semântica dos dados 3D | Planejado para ES-03 | Não implementado nesta etapa |

A hierarquia de autoridade está em SKILL.md. Documentos normativos são a [SRS](../requirements/SRS.md) e [governança](../requirements/agent_governance.md). A aprovação G1 com ressalvas está em [revisão V2](../../reports/claude_g1_review.md). G2–G4 aguardam suas próprias evidências.

## Execução das verificações

Em um clone Git completo que contenha o commit de origem, executar:

```sh
python3 scripts/check_agent_architecture.py --baseline 930e412f9e568104eaa410f046fe0151a747b464 --expected-branch docs/es02-agent-architecture --check-requirements
```

O verificador confere arquivos, links locais dos documentos operacionais, IDs, campos do contrato, seções dos handoffs, branch e blobs de ambos os BLENDs no índice e na cópia de trabalho. A opção de requisitos compara todos os arquivos de `docs/requirements/` com o commit de origem e é apropriada para a ES-02. O baseline deve estar disponível no Git local e ser ancestral do HEAD. Em alterações futuras autorizadas dos requisitos, avaliar o diff e as aprovações antes de escolher o baseline e as opções.

A detecção de contradição cobre apenas três pares de frases explícitas. O programa não interpreta semântica, não garante exclusão de concorrência nem verifica visualmente a malha. Inspeção humana do diff, referência e evidências continua necessária.
