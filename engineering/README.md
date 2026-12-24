# Contratos de engenharia reversa

Versão do esquema: 1.0.0 · geometria descrita: V2 (`812f71f`). Comece pelo
[guia de leitura](../docs/reverse_engineering/README.md).

| Pasta | Conteúdo | Fonte |
|---|---|---|
| `specifications/` | especificação mestre, regiões, dependências, prioridade de referências, restrições, backlog | mantidos à mão |
| `measurements/` | marcos 3D, medidas da V2, pontos e caixas 2D | medidos ou lidos (ver `source_type`) |
| `specifications/face_details.json` | catálogo dos detalhes do rosto e do pescoço, lido por `scripts/sculpt_v06/` | mantido à mão |
| `measurements/expression_measures.csv` | medidas de expressão das referências e tolerâncias | `scripts/es03/derive_expression.py` |
| `measurements/reference_proportions.csv`, `v02_deviations.csv` | proporções e desvios | `scripts/es03/derive_proportions.py` |
| `quality/v02_findings.csv`, `unresolved_conflicts.csv` | divergências e conflitos | mantidos à mão |
| `quality/region_status.csv`, `acceptance_mapping.csv` | estado e rastreabilidade | `scripts/es03/build_docs.py` |
| `schemas/` | JSON Schema 2020-12 dos quatro contratos principais | mantidos à mão |

Requisitos não são copiados: apenas os IDs da [SRS](../docs/requirements/SRS.md) são citados.

```
python3 scripts/es03/derive_proportions.py
python3 scripts/es03/derive_expression.py
python3 scripts/es03/build_docs.py
python3 scripts/es03/validate_kit.py
python3 -m unittest discover -s tests/es03
```

`scripts/es03/extract_v02_geometry.py` (dentro do Blender) e `annotate_v02.py` regeneram medidas e
renders anotados sem salvar o BLEND.
