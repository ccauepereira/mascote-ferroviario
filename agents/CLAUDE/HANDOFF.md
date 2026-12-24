# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-03: mandíbula, gengivas, língua e dentes. Entrega técnica sem pendência numérica; **aprovada pelo usuário como etapa intermediária em 24/12/2026** e integrada na main. Antes dela, a aprovação com ressalvas da G2-01 foi registrada e integrada na main (42f7007).

## Branch e commit de entrega
feat/g2-03-jaw-gums-teeth, criada da main em 42f7007. Entrega em 06f6518; integrada na main por fast-forward, com autorização do usuário.

## Versão da malha
blender/blockout/mascote_sculpt_v04.blend, derivada de blender/blockout/mascote_sculpt_v03.blend.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v04.blend, scripts/sculpt_v04/, inspection/sculpt_v04/, reports/sculpt_v04_validation.md, reports/claude_g2_03_review.md e docs/reverse_engineering/G2-03_CONTRACT.md. Atualizados: engineering/ (medida M-JAW-SETBACK, objetos da boca, tarefa G2-03, conflito C-MOUTH-001), docs/reverse_engineering/ gerados e HANDOFF_G2.md, scripts/es03/derive_proportions.py e extract_v02_geometry.py, scripts/render_blockout_v02.py (três câmeras de close da boca), README.md e agents/CLAUDE/.

## Regiões modificadas
HEAD-JAW na malha "Cabeça • focinho e mandíbula". HEAD-MOUTH e HEAD-TEETH em objetos novos: Gengiva superior, Gengiva inferior, Língua, Dentes superiores e Dentes inferiores.

## Regiões protegidas
Focinho, nadadeira, crânio, pescoço, olhos e supercílios têm os vértices da V3, inclusive tudo acima da linha do lábio superior; a maxila não mudou. Os outros 24 objetos são idênticos aos da V3. V1, V2 e V3 não foram alteradas.

## Requisitos envolvidos
RA-004, RA-005, RA-006, RG-008, RG-009, RM-003, RM-008 e RM-010.

## Testes executados
scripts/sculpt_v04/validate.py em Blender 4.0.2 sem pendência, e reprovação confirmada numa cópia com um vértice do crânio movido e um dente afinado; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/sculpt_v04_validation.md, reports/claude_g2_03_review.md e inspection/sculpt_v04/.

## Problemas pendentes
A aprovação é de etapa intermediária: F-001, F-002 e F-005 continuam open até a revisão integrada da cabeça. C-MOUTH-001 (cor da boca) para o G3. Malhas da boca sem união com a cabeça, sem fatiamento nem cupom. Blender 4.3.2 sem verificação.

## Próxima tarefa recomendada
Revisão integrada da cabeça (V4 → V5), que absorve a G2-02.
