# DOC-01 — Integração do ROADMAP e decisões (validação parcial)

Data: 24/12/2026. Branch de origem: `main` em `5fbcfef07e0de97dbe6f6b9db9a25bcd0170c643`. Branch de trabalho: `docs/doc-01-roadmap`. Geometria **não** alterada.

## Origem e integridade dos quatro documentos
O ZIP `atualizacao_repositorio.zip` foi recebido do usuário e inspecionado. Os quatro arquivos Markdown foram publicados sem alteração dos bytes originais (SHA Git blob):
- `docs/roadmap/ROADMAP.md`: `32a343ed42bcc97c4b3a3876d68f048237b08e71`.
- `docs/decisions/USER_DECISIONS.md`: `e3e9674621e67ccb49dca865167e235b61e16145`.
- `docs/decisions/briefing_face_details.md`: `cffeb71087bdc2c77976dd0dc4766cc8a8c1febe`.
- `docs/decisions/briefing_body_details.md`: `9b6f5645073bd53d8d7c6ded62f72240b1490408`.

## Implementação
- `backlog_g2.json`: acrescentadas G2-13…16, absorções históricas e dependências de G2-10.
- `backlog_g3_g4.json`: 14 tarefas; G3-01/02/03/06a prontas para início independente do G2.
- C-CLEAT-001 resolvido por UD-008; sola lisa e sem travas.
- README, SKILL e adendo de multipartes com referências a UD-010…UD-019.
- `build_docs.py` ampliado para publicar índice G3/G4; documentação derivada atualizada mediante reprodução da lógica do gerador; validador `validate_kit.py` estendido para backlogs novos e casos de dependências inválidas; novos testes de injeção de falha em `tests/es03/test_roadmap_sync.py`.
- Handoff G2 aditado para usar V6 protegida como base e a rota G2-13…16.

## Verificações realizadas
- Auditoria de blobs Git dos 4 documentos do ZIP: idênticos.
- Verificação estrutural em JavaScript sobre os JSON/CSV remotos: **PASS** (16 tarefas G2 + 14 G3/G4, 19 UDs, IDs sem duplicidade, dependências existentes e acíclicas, quatro prontidões corretas).
- Comparação Git `main...docs/doc-01-roadmap`: apenas documentação, especificações, scripts e testes; nenhum arquivo `.blend`, STL ou 3MF modificado. V1–V6 preservadas pelo diff Git.

## Verificações obrigatórias ainda pendentes
**NÃO EXECUTADAS** nesta sessão, devido à indisponibilidade de uma cópia Git local completa: tentativa de `git ls-remote` falhou porque o ambiente container não conseguiu resolver o domínio github.com. Consequentemente, não foi possível certificar por execução real:
```bash
python3 scripts/es03/build_docs.py
python3 scripts/es03/validate_kit.py
python3 -m unittest discover -s tests/es03 -v
python3 scripts/check_agent_architecture.py
git diff --exit-code # após build_docs, conferir saídas geradas
```
Não declarar `PASS` nos testes Python, não declarar o G2/G3/G4 aprovado. O conteúdo do script de geração foi replicado no processo de atualização dos artefatos derivados, mas isso **não equivale** a executar o gerador Python. Corrigir diferenças encontradas após execução, se existirem.

## Critério para merge
Integração à `main` **expressamente condicionada ao PASS de todos os validadores Python**, à revisão das diferenças de `build_docs.py` e à proteção confirmada dos BLENDs. Por isso a branch DOC-01 está publicada mas **não foi integrada à main** nesta sessão.

## Decisões ainda abertas
`C-MOUTH-001` (cor da boca/gengivas) e alcance exato da zona branca de garganta/barriga. Não presumir solução visual sem confirmação humana. Estimativas comerciais G3-01 dependem de filamentos, perfis de fatiamento, purga e custos reais.
