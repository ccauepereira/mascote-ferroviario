# Handoff para o primeiro refinamento (G2)

A **G2-01 foi aprovada com ressalvas pelo usuário em 24/12/2026** (V3,
`blender/blockout/mascote_sculpt_v03.blend`). Parecer: `reports/claude_g2_01_review.md`.
A **G2-03 foi aprovada como etapa intermediária em 24/12/2026** (V4,
`blender/blockout/mascote_sculpt_v04.blend`). Parecer: `reports/claude_g2_03_review.md`. A forma geral da cabeça
foi revista na tarefa integrada G2-11, que absorve a G2-02. A **V5 foi aprovada como base em 24/12/2026**
(`blender/blockout/mascote_sculpt_v05.blend`): o contorno de frente e de perfil está aprovado; a expressão e os
detalhes do rosto e do pescoço ficaram para a G2-12. Parecer: `reports/claude_g2_11_review.md`. A **G2-12 foi aprovada
pelo usuário em 24/12/2026** (V6, `blender/blockout/mascote_sculpt_v06.blend`). Parecer: `reports/claude_g2_12_review.md`.
O gate G2 continua aberto.

## Estado de partida

- Geometria: `blender/blockout/mascote_blockout_v02.blend` (commit `812f71f`), G1 aprovado com as
  ressalvas de `reports/claude_g1_review.md`.
- Origem do kit: branch `docs/es02-agent-architecture`, commit `b294e20`.
- Kit criado em `feat/es03-reverse-engineering-kit` e já integrado na `main`.
- Referências necessárias: REF-002 e REF-003 (arquivos privados; identificados por SHA-256 em
  `master_spec.json`) e REF-001 para identidade. Sem elas, não modelar "de memória".

## Ordem sugerida

1. **G2-01** cabeça, focinho, nadadeira e pescoço: aprovada com ressalvas (C-FIN-001 resolvido: REF-003).
2. **G2-03** mandíbula, gengivas e dentes: aprovada como etapa intermediária (V4).
3. **G2-11** revisão integrada da cabeça (absorve a G2-02): aprovada como base (V5), só o contorno.
4. **G2-12** expressão e detalhes do rosto e do pescoço: V6 aprovada.
5. G2-04 e G2-05 braços e mãos; G2-06 pernas.
6. G2-07 roupa, G2-08 meiões e chuteiras, G2-09 cauda (central, conforme REF-003), G2-10 integração.

Regiões, requisitos, objetos, testes, evidências e critérios de cada tarefa: [BACKLOG_G2.md](BACKLOG_G2.md).

## Proteções

- V1, V2, V3, V4 e V5 não são sobrescritas. A próxima geometria parte da última versão aprovada e vai para outro arquivo.
- Cada tarefa mexe só nas regiões dela. Atenção: deltoides estão na malha da camisa; o short é gerado
  usando o eixo da cauda; a cabeça inclui pescoço, nadadeira, supercílios e narinas numa única malha.
- Limites dimensionais: `engineering/specifications/modeling_constraints.json`.

## Limites do procedimento atual

A V2 foi feita por campos implícitos e rede de superfície (`scripts/v02_field.py`). Isso dá volumes
limpos, mas sulcos finos, aros de pálpebra, dentes e costuras tendem a ficar ondulados ou fracos na
resolução atual. Para G2-03 e G2-07, considerar geometria dedicada unida depois.

## Precisa de decisão humana

- **C-CLEAT-001**: travas reais ou sola plana sobre a base (afeta G2-08 e G3).
- **C-MOUTH-001**: cor do interior da boca e das gengivas (afeta o G3).
- Aprovação visual de cada região: nenhum teste automático a substitui.

## Evidência mínima por entrega

Renders de material neutro nas mesmas câmeras (antes e depois), validação dimensional, lista de objetos
alterados, achados `F-…` atendidos e handoff em `agents/CLAUDE/HANDOFF.md`.

## Atualização DOC-01 — rota de escultura após aprovação da V6

O [ROADMAP](../roadmap/ROADMAP.md) e as [decisões UD-001 a UD-021](../decisions/USER_DECISIONS.md) substituem a sequência histórica G2-04 a G2-09 descrita acima, sem apagar seu histórico:

- **G2-13:** contorno do corpo (V6 → V7), com encaixe pescoço/gola e vistas frente/costas/perfis.
- **G2-14:** musculatura de braços, mãos, tronco e pernas; absorve G2-04, G2-05 e G2-06; usar catálogo `body_details.json` parametrizado após aprovação do contorno.
- **G2-15:** uniforme, meiões, chuteiras de **sola lisa** e rebaixos para plaquinhas; absorve G2-07 e G2-08. Sem nome/número nas costas.
- **G2-16:** detalhe da cauda no caminho da UD-021 (raiz central, gancho para o lado esquerdo), incluindo sua raiz no short; absorve G2-09.
- **G2-10:** integração global após G2-13…16 e aprovação estética humana.

A G2-02 está absorvida pela G2-11. A cabeça V6 continua **protegida** e nenhuma nova escultura é autorizada por este adendo. A dúvida `C-CLEAT-001` está **resolvida pela UD-008**; não solicitar a escolha novamente. `C-MOUTH-001` e a extensão da zona branca da garganta/barriga permanecem abertas para o planejamento de cores.

O catálogo das tarefas futuras é [backlog_g2.json](../../engineering/specifications/backlog_g2.json), e a preparação das interfaces G2→G3 deve considerar [backlog_g3_g4.json](../../engineering/specifications/backlog_g3_g4.json).
