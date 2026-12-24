<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Backlog G3/G4 — multipartes, conectores e fabricação

Fonte: [backlog_g3_g4.json](../../engineering/specifications/backlog_g3_g4.json). ⚡ pode começar antes da escultura G2 completa; não representa aprovação de gate.

## G3-01 — Mapa de cores × peças × máquinas e estimativa de custo

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | sim ⚡ |
| Dependências | nenhuma |
| Requisitos | RM-005, RM-010, RM-012, RM-013 |
| Objetivo | Mapear filamentos por peça/máquina, suportes, purga, trocas, tempo e custo por unidade; alternativas C-MOUTH-001 e zona branca. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-02 — Base em formato de escudo

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | sim ⚡ |
| Dependências | nenhuma |
| Requisitos | RM-001, RM-006, RM-009, RM-011, RM-012 |
| Objetivo | Contorno escudo exato sem estrela e texto lateral, FAC de frente, ponta para trás e topo decorado; duas chuteiras de sola lisa coladas; margem estabilidade alvo 8 mm. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-03 — Plaquinhas de escudo (peito, short e topo da base)

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | sim ⚡ |
| Dependências | nenhuma |
| Requisitos | RM-003, RM-005, RM-006, RM-009, RM-010 |
| Objetivo | Plaquinhas planas multicoloridas deitadas, rebaixos e legibilidade verificáveis; escudo do peito e short com estrela, topo da base sem estrela. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-04 — Linhas de corte

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | não |
| Dependências | G2-10 |
| Requisitos | RM-003, RM-004, RM-005, RM-006 |
| Objetivo | Comparar baseline de 8 peças com cortes naturais em gola, mangas, camisa/cós, meião e entrada da chuteira; custo, suporte e juntas. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-06a — Cupons de calibração de conectores

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | sim ⚡ |
| Dependências | nenhuma |
| Requisitos | RM-003, RM-007, RM-008, RM-009, RM-012 |
| Objetivo | Pinos/furos/chavetas e macho–fêmea nas três impressoras, vários diâmetros e folgas; registrar machine, PLA, orientação e resultado. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-06b — Catálogo de juntas

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | não |
| Dependências | G3-04 |
| Requisitos | RM-006, RM-007, RM-009 |
| Objetivo | Juntas cabeça/corpo, braços, pernas, cauda, chuteiras/base e plaquinhas; anti-rotação, superfícies e alívio de cola. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-06c — Conectores parametrizados

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | não |
| Dependências | G3-06a, G3-06b |
| Requisitos | RM-003, RM-007, RM-008 |
| Objetivo | Gerar conectores por script com folgas medidas nos cupons por máquina/material. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-06d — Teste de montagem a seco

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | não |
| Dependências | G3-06c |
| Requisitos | RM-007, RM-008, RM-009 |
| Objetivo | Montagem sem cola, correção de interferências e ciclo de revalidação. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G3-05 — Montagem virtual

| Campo | Conteúdo |
|---|---|
| Fase | G3 |
| Agente | GPT Work (Claude Code revisor) |
| Pode iniciar | não |
| Dependências | G3-04, G3-06d |
| Requisitos | RM-004, RM-006, RM-007, RM-009, RM-011 |
| Objetivo | Percurso de inserção, interferências e estabilidade do conjunto completo. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G4-01 — Malhas de produção

| Campo | Conteúdo |
|---|---|
| Fase | G4 |
| Agente | GPT Work + operador de impressão |
| Pode iniciar | não |
| Dependências | G3-05 |
| Requisitos | RM-001, RM-003, RM-004, RM-014 |
| Objetivo | Malhas manifold e espessuras verificadas, STL/3MF por peça/máquina e cor. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G4-02 — Fatiamento e custo real

| Campo | Conteúdo |
|---|---|
| Fase | G4 |
| Agente | GPT Work + operador de impressão |
| Pode iniciar | não |
| Dependências | G4-01 |
| Requisitos | RM-005, RM-010, RM-012, RM-013 |
| Objetivo | Tempos, gramas, purga, suportes, trocas e custo real por perfil e máquina. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G4-03 — Impressões de teste

| Campo | Conteúdo |
|---|---|
| Fase | G4 |
| Agente | GPT Work + operador de impressão |
| Pode iniciar | não |
| Dependências | G4-02 |
| Requisitos | RM-003, RM-008, RM-013 |
| Objetivo | Testar dentes, olhos, escudos/letras e conectores sob perfil escolhido. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G4-04 — Primeiro protótipo completo

| Campo | Conteúdo |
|---|---|
| Fase | G4 |
| Agente | GPT Work + operador de impressão |
| Pode iniciar | não |
| Dependências | G4-03 |
| Requisitos | RM-008, RM-009, RM-011, RM-013 |
| Objetivo | Impressão completa e montagem com fotos, ajustes e aceitação. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |

## G4-05 — Pacote de produção

| Campo | Conteúdo |
|---|---|
| Fase | G4 |
| Agente | GPT Work + operador de impressão |
| Pode iniciar | não |
| Dependências | G4-04 |
| Requisitos | RM-010, RM-012, RM-013, RM-014 |
| Objetivo | BOM, perfis, ordem por máquina, manual de montagem e tempo/custo por unidade. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação |
