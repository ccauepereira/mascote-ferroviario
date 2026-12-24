# Propostas de mudança em requisitos

Requisitos aprovados não são alterados sem autorização. Cada proposta fica aqui até ser aceita.

## PC-001 — cauda conforme a REF-003 (aplicada)

Origem: decisão do usuário em 24/12/2026 (C-TAIL-001). Aplicada na mesma data, a pedido do usuário, também em
`docs/geometry_spec.md` e com nota em `docs/reference_analysis.md`.

| Onde | Texto anterior | Texto novo |
|---|---|---|
| `docs/requirements/anatomical.md`, RA-017 | "Raiz sacral, trajetória curva e retorno lateral, seção com afunilamento e folga das pernas." | "Raiz sacral, trajetória central com gancho voltado para trás (REF-003), seção com afunilamento e folga das pernas." |
| `docs/requirements/SRS.md`, fontes | "A compatibilização [...] depende de decisão visual do usuário." | "Decidido em 24/12/2026: seguir a REF-003." |

## PC-002 — ponta do focinho até Y 40 (aprovada)

Origem: decisão do usuário em 24/12/2026, na revisão integrada da cabeça. Aprovada e aplicada na mesma data.

| Onde | Texto anterior | Texto novo |
|---|---|---|
| `engineering/specifications/modeling_constraints.json` | "Focinho, Y máximo": 35,8–36,8 mm | 35,8–40 mm |
| `engineering/specifications/anatomy_regions.json`, HEAD-SNOUT | "ponta anterior em Y 35,8–36,8 mm" | "ponta anterior em Y 35,8–40 mm" |

Verificada por `scripts/sculpt_v05/validate.py`. O validador e o relatório da V2 não mudam: registram a faixa da época.

## PC-003 — profundidade da cabeça sem a nadadeira (aprovada)

Origem: decisão do usuário em 24/12/2026. Aprovada e aplicada na mesma data.

| Onde | Texto anterior | Texto novo |
|---|---|---|
| `engineering/specifications/modeling_constraints.json` | "Cabeça, profundidade acima de Z 163": 52–66 mm | "Cabeça, profundidade do focinho à nuca sem a nadadeira": 52–66 mm |
| `engineering/specifications/anatomy_regions.json`, HEAD-CRANIUM | "profundidade 52–66 mm" | "profundidade do focinho à nuca, sem a nadadeira, 52–66 mm" |

A lâmina é excluída ignorando os vértices com |X| ≤ 5,5 mm e Z ≥ 170. A tabela de envelopes de
`docs/geometry_spec.md` não foi alterada.
