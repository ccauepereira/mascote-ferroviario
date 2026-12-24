# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-12: expressão e detalhes do rosto e do pescoço (V5 → V6). O pedido do usuário a chama de G2-11; no kit esse ID já era da revisão integrada. **Aprovada pelo usuário em 24/12/2026.** Antes dela, a V5 foi aprovada como base e integrada na main (1f52585).

## Branch e commit de entrega
feat/g2-11-face-details, criada da main em 1f52585. Três commits de geometria, um por fase (A, B e C); a entrega é d71c654, seguida deste registro da aprovação. Sem merge na main.

## Versão da malha
blender/blockout/mascote_sculpt_v06.blend, derivada de blender/blockout/mascote_sculpt_v05.blend.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v06.blend, scripts/sculpt_v06/, inspection/sculpt_v06/, engineering/specifications/face_details.json e o schema, engineering/measurements/expression_measures.csv, scripts/es03/derive_expression.py, docs/reverse_engineering/FACE_DETAILS.md e G2-12_CONTRACT.md, reports/sculpt_v06_validation.md e reports/claude_g2_12_review.md. Atualizados: engineering/ (tarefa G2-12, REF-006 e REF-007, marcos 2D, restrições por região), scripts/es03/build_docs.py e validate_kit.py, tests/es03, scripts/render_blockout_v02.py (câmeras 17 a 23), README.md e agents/CLAUDE/.

## Regiões modificadas
HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, HEAD-FIN e NECK, nos oito objetos da cabeça.

## Regiões protegidas
Os outros 22 objetos, incluindo a camisa com a gola, são idênticos aos da V5. V1 a V5 não foram alteradas. A V6 aprovada passa a ser protegida.

## Requisitos envolvidos
RA-001 a RA-007, RG-008, RG-009, RM-003, RM-008 e RM-010.

## Testes executados
scripts/sculpt_v06/validate.py em Blender 4.0.2 sem pendência, com reprovação confirmada numa cópia sabotada; reconstrução com malhas idênticas; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/sculpt_v06_validation.md, reports/claude_g2_12_review.md e inspection/sculpt_v06/ (pranchas V5 × V6 por fase).

## Problemas pendentes
Merge na main, que depende de autorização do usuário. F-001, F-002, F-005, F-007 e F-008 foram resolvidos com a aprovação. Sulcos perto do mínimo de 0,5 mm dependem do cupom do G3/G4. C-MOUTH-001 e a cor da zona branca (P1) para o G3. Malhas da boca e olhos sem união com a cabeça. Blender 4.3.2 sem verificação.

## Próxima tarefa recomendada
G2-04 e G2-05 (braços e mãos), a partir da V6. Ajustes de intensidade do rosto se fazem em engineering/specifications/face_details.json e geram uma versão nova.
