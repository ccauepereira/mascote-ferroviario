# mascote-ferroviario

Projeto de uma miniatura colecionável do mascote do Ferroviário Atlético Clube, com escultura orgânica fiel à prancha enviada e fabricação FDM em PLA.

| Item | Especificação |
| --- | --- |
| Tamanho principal | 200 mm da face inferior da base ao topo da cabeça |
| Tamanho alternativo | 180 mm em etapa futura, com revisão dos detalhes e encaixes |
| Impressoras | Creality Ender-3 V3, Creality SPARKX i7 e Flashforge AD5X. As duas últimas têm configuração multicolorida disponível. |
| Montagem | Multipartes, conectores parametrizados após aprovação da escultura e possibilidade de colagem definitiva |
| Entregáveis finais previstos | BLEND, STL, 3MF e documentação de impressão e montagem |
| Fluxo | GPT Work e Claude Code, com Blender e GitHub ([SKILL.md](SKILL.md)) |

**Roteiro e decisões atuais:** [ROADMAP](docs/roadmap/ROADMAP.md) · [decisões do usuário](docs/decisions/USER_DECISIONS.md). \n\n**Estágio atual.** Gate G1 aprovado com a V2, kit de engenharia reversa (ES-03) concluído e G2-01 (cabeça, focinho, nadadeira e pescoço) aprovada com ressalvas na V3. A G2-03 (mandíbula, gengivas e dentes) foi aprovada como etapa intermediária na V4. A revisão integrada da cabeça (G2-11) foi aprovada como base na V5: o contorno está aprovado; a expressão e os detalhes do rosto e do pescoço (G2-12) foram aprovados na V6. A G2-13 (contorno do corpo e interfaces) foi aprovada na V7.2, com o contrato de interfaces congelado. A G2-14 (musculatura e mãos) foi aprovada na V8; a G2-15 (cores, short e escudos) foi aprovada na V9.1, sem cauda e com o escudo do peito menor; a G2-16 (cauda) ficou sem objeto e a G2-10 conclui a integração. As peças de produção, o 3MF mestre e o manual do operador (G3-02 a G3-08) foram aprovados na g3_v02; faltam o fatiamento e o teste físico. O planejamento G3 inclui G3-01, G3-02, G3-03 e G3-06a como tarefas independentes; os gates G2, G3 e G4 continuam pendentes.

- [Retomar o projeto: handoff do G2](docs/reverse_engineering/HANDOFF_G2.md)
- [Kit de engenharia reversa](docs/reverse_engineering/README.md): atlas por região, conflitos e backlog
- [Malha V2, base aprovada do G1](blender/blockout/mascote_blockout_v02.blend)
- [Malha V3 da G2-01](blender/blockout/mascote_sculpt_v03.blend), [parecer](reports/claude_g2_01_review.md) e [validação](reports/sculpt_v03_validation.md)
- [Malha V9 com as cores](blender/blockout/mascote_sculpt_v09.blend), [relatório](reports/g2_15_colors.md), [validação](reports/sculpt_v09_validation.md) e [mapa de cores](engineering/specifications/color_map.json)
- [Malha V6 com a expressão e os detalhes](blender/blockout/mascote_sculpt_v06.blend), [parecer](reports/claude_g2_12_review.md), [validação](reports/sculpt_v06_validation.md) e [catálogo de detalhes](docs/reverse_engineering/FACE_DETAILS.md)
- [Malha V5 da revisão integrada](blender/blockout/mascote_sculpt_v05.blend), [parecer](reports/claude_g2_11_review.md) e [validação](reports/sculpt_v05_validation.md)
- [Malha V4 da G2-03](blender/blockout/mascote_sculpt_v04.blend), [parecer](reports/claude_g2_03_review.md) e [validação](reports/sculpt_v04_validation.md)
- [Parecer e ressalvas do G1](reports/claude_g1_review.md) e [validação geométrica da V2](reports/blockout_v02_validation.md)

## Documentação

- [reference_analysis.md](docs/reference_analysis.md) — leitura da prancha por vista e por região.
- [geometry_spec.md](docs/geometry_spec.md) — coordenadas, medidas estimadas e marcos de comparação.
- [modeling_strategy.md](docs/modeling_strategy.md) — fluxo de escultura e limites da automação.
- [multipart_plan.md](docs/multipart_plan.md) — cortes candidatos, cores, orientação e montagem.
- [risk_matrix.md](docs/risk_matrix.md) — riscos, prevenção e verificação.
- [SRS](docs/requirements/SRS.md) — requisitos e critérios de aceitação.
- Histórico, já substituído: handoffs [02](docs/handoff_prompt02.md), [03](docs/handoff_prompt03.md) e [04](docs/handoff_prompt04.md).
- [Índice da referência original](references/README.md) — identificação e recuperação da prancha.
