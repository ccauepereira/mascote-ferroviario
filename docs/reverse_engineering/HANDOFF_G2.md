# Handoff para o primeiro refinamento (G2)

A **G2-01 foi entregue na V3** (`blender/blockout/mascote_sculpt_v03.blend`) e aguarda a aprovação visual do
usuário. Parecer: `reports/claude_g2_01_review.md`. As demais tarefas do G2 não foram iniciadas.

## Estado de partida

- Geometria: `blender/blockout/mascote_blockout_v02.blend` (commit `812f71f`), G1 aprovado com as
  ressalvas de `reports/claude_g1_review.md`.
- Origem do kit: branch `docs/es02-agent-architecture`, commit `b294e20`.
- Kit criado em `feat/es03-reverse-engineering-kit` e já integrado na `main`.
- Referências necessárias: REF-002 e REF-003 (arquivos privados; identificados por SHA-256 em
  `master_spec.json`) e REF-001 para identidade. Sem elas, não modelar "de memória".

## Ordem sugerida

1. **G2-01** cabeça, focinho, nadadeira e pescoço: entregue, aguarda aprovação visual.
2. **G2-03** mandíbula, gengivas e dentes: requisito obrigatório ausente (F-001).
3. G2-02 olhos e supercílios.
4. G2-04 e G2-05 braços e mãos; G2-06 pernas.
5. G2-07 roupa, G2-08 meiões e chuteiras, G2-09 cauda (central, conforme REF-003), G2-10 integração.

Regiões, requisitos, objetos, testes, evidências e critérios de cada tarefa: [BACKLOG_G2.md](BACKLOG_G2.md).

## Proteções

- V1 e V2 não são sobrescritas. A próxima geometria parte da V3 aprovada e vai para outro arquivo.
- Cada tarefa mexe só nas regiões dela. Atenção: deltoides estão na malha da camisa; o short é gerado
  usando o eixo da cauda; a cabeça inclui pescoço, nadadeira, supercílios e narinas numa única malha.
- Limites dimensionais: `engineering/specifications/modeling_constraints.json`.

## Limites do procedimento atual

A V2 foi feita por campos implícitos e rede de superfície (`scripts/v02_field.py`). Isso dá volumes
limpos, mas sulcos finos, aros de pálpebra, dentes e costuras tendem a ficar ondulados ou fracos na
resolução atual. Para G2-03 e G2-07, considerar geometria dedicada unida depois.

## Precisa de decisão humana

- **C-CLEAT-001**: travas reais ou sola plana sobre a base (afeta G2-08 e G3).
- Aprovação visual de cada região: nenhum teste automático a substitui.

## Evidência mínima por entrega

Renders de material neutro nas mesmas câmeras (antes e depois), validação dimensional, lista de objetos
alterados, achados `F-…` atendidos e handoff em `agents/CLAUDE/HANDOFF.md`.
