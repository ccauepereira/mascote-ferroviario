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

## PC-004 — interfaces e requisitos da cauda sem uso (aprovada)

Origem: UD-034, de 25/12/2026: o mascote não tem mais cauda. Autorizada pelo usuário e aplicada em
25/12/2026: o contrato passou da versão 1.0.0 para a 2.0.0.

| Onde | Texto anterior | Texto novo |
|---|---|---|
| `engineering/interfaces/body_interfaces.json`, `tail_root` | interface congelada entre cauda e short | retirada na versão 2.0.0 |
| `engineering/interfaces/body_interfaces.json`, `tail_segment` | candidato a divisão da cauda | retirada na versão 2.0.0 |
| `docs/requirements/anatomical.md`, RA-017 | descreve a cauda | "Sem cauda (UD-034)" |
| `engineering/specifications/anatomy_regions.json`, TAIL | caminho da UD-021 | região sem geometria |
| `engineering/specifications/modeling_constraints.json` | três faixas e uma nota sobre a cauda | não se aplicam a partir da V9.1 |

Impacto: a cauda deixa de ser peça do G3, sem conector nem divisão. Componentes afetados: cauda e short (o short já é
fechado atrás). As outras 13 interfaces não mudaram.

O contrato 1.0.0 fica guardado, byte a byte, em `engineering/interfaces/body_interfaces_v1_0_0.json`, e é ele que os
validadores da V7, da V7.2 e da V8 leem. `scripts/sculpt_v07/validate_interfaces.py` aceita os dois e recusa a volta das
interfaces da cauda no 2.x. As faixas de cauda, a tabela de envelopes de `docs/geometry_spec.md` e as notas do short sobre a
raiz da cauda ficam como histórico da V1 à V9.
