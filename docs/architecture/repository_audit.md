# Auditoria do repositório

Origem fix/claude-g1-anatomy e main em c995ce621ac3b19f973a5f4202636de5152761e7. A V2 foi criada em 812f71f e o commit seguinte registrou aprovação estética. O README ainda descreve o G1 como em revisão e é histórico desatualizado; handoff 04 e revisão V2 registram o estado posterior. A cópia local antiga não tinha commits e possuía arquivos staged da V1; permaneceu intacta. A auditoria consultou a árvore remota e não executou Blender.

As malhas V2 incluem cabeça, camisa, braços, punhos, olhos, shorts e cauda alterados; pernas, meiões, chuteiras e base vêm da V1. Os campos implícitos usam união e subtração suavizadas, surface nets, refinamento Newton e suavização Taubin. V02_ONLY limita regiões mas operações de campo e raiz/shorts podem afetar vizinhos. O corretor substitui malhas na cena e sobrescreve V2 por padrão. São necessárias cópias e regressão. Python padrão + bpy/mathutils no Blender; Pillow somente nas comparações. Modificadores incluem Subdivision Surface. V2 tem 138424 vértices de controle; sete malhas preservadas da V1 foram comparadas pelo relatório, sem auditoria nova nesta execução. A topologia individual informada não prova fechamento da montagem. Compatibilidade 4.0.2→4.3.2 sem teste.

| Arquivo | Responsabilidade e versão | Dependências | Validação e manutenção |
| --- | --- | --- | --- |
| .gitignore | Configuração ou visão geral, blob a5234a4 | Git / documentação | Manter |
| README.md | Configuração ou visão geral, blob 68e2144 | Git / documentação | README não reflete G1 mais recente |
| blender/blockout/mascote_blockout_v01.blend | BLEND V1, blob cb8b4f7 | Blender | Relatórios da respectiva versão; preservar, verificar compatibilidade |
| blender/blockout/mascote_blockout_v02.blend | BLEND V2, blob 00e2401 | Blender | Relatórios da respectiva versão; preservar, verificar compatibilidade |
| docs/geometry_spec.md | Especificação/handoff, blob 688f357 | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/handoff_prompt02.md | Especificação/handoff, blob 7440e2d | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/handoff_prompt03.md | Especificação/handoff, blob 09a1286 | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/handoff_prompt04.md | Especificação/handoff, blob 60e40cf | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/modeling_strategy.md | Especificação/handoff, blob 204d425 | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/multipart_plan.md | Especificação/handoff, blob 87469e7 | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/reference_analysis.md | Especificação/handoff, blob 668e59d | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| docs/risk_matrix.md | Especificação/handoff, blob b2d412c | Prancha, relatórios | Conferir contra decisão mais recente; preservar histórico |
| inspection/blockout_v01/01_frontal.png | Render/comparação V1, blob cee8151 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v01/02_traseira.png | Render/comparação V1, blob 4174673 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v01/03_lateral_esquerda.png | Render/comparação V1, blob 1c1a543 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v01/04_lateral_direita.png | Render/comparação V1, blob 63b4603 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v01/05_tres_quartos.png | Render/comparação V1, blob 7cbce6c | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/01_frontal.png | Render/comparação V2, blob 150c631 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/02_traseira.png | Render/comparação V2, blob 6d941d6 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/03_lateral_esquerda.png | Render/comparação V2, blob b388ac0 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/04_lateral_direita.png | Render/comparação V2, blob ecb07c3 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/05_tres_quartos.png | Render/comparação V2, blob 2f0bd65 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/06_cabeca_frontal.png | Render/comparação V2, blob 84b8498 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/07_cabeca_lateral.png | Render/comparação V2, blob 5106f36 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/08_cabeca_tres_quartos.png | Render/comparação V2, blob b3e0147 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/09_ombro_biceps.png | Render/comparação V2, blob 52b7e21 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/10_antebraco_punho.png | Render/comparação V2, blob ba542bb | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/11_raiz_cauda.png | Render/comparação V2, blob d30f88c | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/comparacao_anatomia.png | Render/comparação V2, blob a8c5b09 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/comparacao_cabeca.png | Render/comparação V2, blob 68c77b2 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| inspection/blockout_v02/comparacao_geral.png | Render/comparação V2, blob 6b17184 | BLEND e render | Evidência visual existente; manter vinculada ao commit |
| references/README.md | Índice da prancha, blob 25b72ac | Anexo privado | Original não publicado; manter hash |
| reports/anatomy_issues.md | Relatório V1, blob f48af6c | Scripts e imagens | Evidência histórica, sem reexecução nesta auditoria |
| reports/blockout_v02_validation.md | Relatório V2, blob 116cecd | Scripts e imagens | Evidência histórica, sem reexecução nesta auditoria |
| reports/blockout_validation.md | Relatório V1, blob 781855a | Scripts e imagens | Evidência histórica, sem reexecução nesta auditoria |
| reports/claude_g1_review.md | Relatório V2, blob 6a9deb8 | Scripts e imagens | Evidência histórica, sem reexecução nesta auditoria |
| scripts/compare_v01_v02.py | Comparação V1/V2, blob f35c737 | Python; Pillow | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/correct_blockout_v02.py | Corretor V2, blob 9b9e926 | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/generate_blockout.py | Gerador V1, blob 31e5b9d | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/render_blockout_v02.py | Renders V2, blob 2e4869a | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/v02_anatomy.py | Massas e regiões V2, blob c4ec40d | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/v02_field.py | Campos e polygonização V2, blob 8abc9c7 | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/validate_blockout.py | Validador V1, blob 7aaa62a | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
| scripts/validate_blockout_v02.py | Validador V1/V2, blob 7219bb8 | Python; Blender bpy | Revisar efeito destrutivo e testar em cópia; compatibilidade 4.3.2 pendente |
