# mascote-ferroviario

Projeto de uma miniatura colecionável do mascote do Ferroviário Atlético Clube, com escultura orgânica fiel à prancha enviada e fabricação FDM em PLA.

| Item | Especificação |
| --- | --- |
| Tamanho principal | 200 mm da face inferior da base ao topo da cabeça |
| Tamanho alternativo | 180 mm em etapa futura, com revisão dos detalhes e encaixes |
| Impressoras | Creality Ender-3 V3, Creality SPARKX i7 e Flashforge AD5X. As duas últimas têm configuração multicolorida disponível. |
| Montagem | Multipartes, conectores parametrizados após aprovação da escultura e possibilidade de colagem definitiva |
| Entregáveis finais previstos | BLEND, STL, 3MF e documentação de impressão e montagem |
| Fluxo | ChatGPT Work, com Blender e GitHub |

**Estágio atual — Prompt 02/08.** Blockout anatômico V1 construído e medido em Blender. Gate G1 em revisão por fidelidade da cabeça e das transições musculares.

- [Abrir a malha do blockout](blender/blockout/mascote_blockout_v01.blend)
- [Comparar os cinco renders e consultar a decisão de G1](reports/anatomy_issues.md)
- [Ver a validação geométrica](reports/blockout_validation.md)
- [Retomar o projeto ou reproduzir a geração](docs/handoff_prompt03.md)

## Documentação

- [reference_analysis.md](docs/reference_analysis.md) — leitura da prancha por vista e por região.
- [geometry_spec.md](docs/geometry_spec.md) — coordenadas, medidas estimadas e marcos de comparação.
- [modeling_strategy.md](docs/modeling_strategy.md) — fluxo de escultura e limites da automação.
- [multipart_plan.md](docs/multipart_plan.md) — cortes candidatos, cores, orientação e montagem.
- [risk_matrix.md](docs/risk_matrix.md) — riscos, prevenção e verificação.
- [handoff_prompt02.md](docs/handoff_prompt02.md) — ponto de partida da próxima etapa.
- [Índice da referência original](references/README.md) — identificação e recuperação da prancha.
