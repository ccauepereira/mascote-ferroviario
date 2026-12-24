# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-01: cabeça, focinho, nadadeira e pescoço, precedida de uma arrumação do repositório sem geometria. **Aprovada com ressalvas pelo usuário em 24/12/2026.** C-FIN-001 resolvido: nadadeira conforme REF-003.

## Branch e commit de entrega
feat/g2-01-head-fin-neck, criada da main em 592005a. Arrumação em 3a8d2e6; a V3 entrou em 9830b89. Integrada na main por fast-forward em 24/12/2026, com autorização do usuário.

## Versão da malha
blender/blockout/mascote_sculpt_v03.blend, derivada de blender/blockout/mascote_blockout_v02.blend.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v03.blend, scripts/sculpt_v03/, scripts/protected_blend.py, inspection/sculpt_v03/, reports/sculpt_v03_validation.md, reports/claude_g2_01_review.md, docs/reverse_engineering/G2-01_CONTRACT.md e tests/es03/test_protected_blend.py. Atualizados: README.md, .gitignore, scripts/generate_blockout.py, scripts/es03/validate_kit.py, tests/es03/test_kit.py, avisos nos handoffs antigos e em scripts/validate_blockout.py, docs/reverse_engineering/HANDOFF_G2.md e agents/CLAUDE/.

## Regiões modificadas
HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN e NECK, todas na malha "Cabeça • focinho e mandíbula".

## Regiões protegidas
Olhos, supercílios, mandíbula, boca e pescoço junto à gola têm os vértices da V2. Os outros 24 objetos do arquivo são idênticos aos da V2. V1 e V2 não foram alteradas.

## Requisitos envolvidos
RA-001, RA-002, RA-007, RG-008 e RG-009.

## Testes executados
scripts/sculpt_v03/validate.py em Blender 4.0.2 sem pendência numérica, e reprovação confirmada com a V2 no lugar da V3; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/sculpt_v03_validation.md, reports/claude_g2_01_review.md e inspection/sculpt_v03/.

## Problemas pendentes
A mandíbula ainda é longa (F-005) e não há dentes, gengivas ou língua (F-001, F-002): tudo isso é da G2-03. Espessura para impressão e Blender 4.3.2 sem verificação. O corretor da V2 ainda grava sobre a V2 por padrão e não deve ser executado.

## Próxima tarefa recomendada
G2-03: mandíbula, gengivas e dentes, a partir da V3, em feat/g2-03-jaw-gums-teeth.
