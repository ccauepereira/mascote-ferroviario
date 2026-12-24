# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-11: revisão integrada da cabeça, que absorve a G2-02. Entrega técnica sem pendência numérica; **a aprovação visual do usuário está pendente.** Antes dela, a G2-03 foi aprovada como etapa intermediária e integrada na main (226a76e).

## Branch e commit de entrega
feat/g2-head-integrated, criada da main em 226a76e. O commit de entrega é o que contém este registro. Sem merge.

## Versão da malha
blender/blockout/mascote_sculpt_v05.blend, derivada de blender/blockout/mascote_sculpt_v04.blend.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v05.blend, scripts/sculpt_v05/, inspection/sculpt_v05/, reports/sculpt_v05_validation.md, reports/claude_g2_11_review.md e docs/reverse_engineering/G2-11_CONTRACT.md. Atualizados: engineering/ (tarefa G2-11, G2-02 absorvida, limites PC-002 e PC-003, restrições da cabeça), docs/reverse_engineering/ gerados, CHANGE_PROPOSALS.md e HANDOFF_G2.md, scripts/es03/build_docs.py (tarefa absorvida), scripts/render_blockout_v02.py (câmeras 15 e 16), README.md e agents/CLAUDE/.

## Regiões modificadas
Cabeça inteira: HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH e NECK, nos objetos "Cabeça • focinho e mandíbula", Olho D, Olho E, Gengiva superior, Gengiva inferior, Língua, Dentes superiores e Dentes inferiores.

## Regiões protegidas
Os outros 22 objetos, incluindo a camisa com a gola, são idênticos aos da V4. A nadadeira mantém a forma. V1, V2, V3 e V4 não foram alteradas.

## Requisitos envolvidos
RA-001 a RA-007, RG-008, RG-009, RM-003, RM-008 e RM-010.

## Testes executados
scripts/sculpt_v05/validate.py em Blender 4.0.2 sem pendência, com reprovação confirmada numa cópia com um vértice da camisa movido e um dente afinado; reconstrução com malhas idênticas; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/sculpt_v05_validation.md, reports/claude_g2_11_review.md e inspection/sculpt_v05/.

## Problemas pendentes
Aprovação visual da V5, que refaz também a de crânio, focinho e pescoço. F-001, F-002, F-005, F-007 e F-008 continuam open até ela. C-MOUTH-001 para o G3. Malhas da boca e olhos sem união com a cabeça, sem fatiamento nem cupom. Blender 4.3.2 sem verificação.

## Próxima tarefa recomendada
Aprovação visual da V5. Depois, G2-04 (tronco e braços superiores).
