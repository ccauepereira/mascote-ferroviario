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
| Objetivo | Mapear cores/estratégias por peça e máquina; estudar garganta branca modular UD-022, face inferior da cauda clara B5 UD-023, módulos de dentes/olhos UD-025 e ~20 peças como cenário não obrigatório UD-024. Comparar custo total de alternativas com menos/cerca de/mais de 20 peças e orientação real de fatiamento. C-MOUTH-001 permanece pendente apenas no que não tenha decisão humana expressa. |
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
| Objetivo | Comparar cortes a partir da escultura aprovada e das interfaces congeladas V7.2, incluindo garganta, olhos, módulos dentários, face inferior clara da cauda, bainhas de roupa e base. ~20 peças é cenário, não limite; nenhum corte na V6 sem proposta de alteração e aprovação em versão nova. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação; proposta de alteração à cabeça V6 ou interface V7.2 frozen sem autorização formal |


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
| Objetivo | Catalogar juntas existentes e candidatas para braços, pernas, cabeça, cauda, chuteira/base, plaquinhas e módulos de garganta, olhos e dentes, mantendo interfaces de V6/V7.2 protegidas; não interpretar propostas como geometria já executada. |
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
| Objetivo | Gerar conectores por script a partir de folgas efetivamente medidas nos cupons, em geometrias autorizadas e versões novas; incluir opções modulares de garganta, olhos e dentes somente após aprovação da alteração geométrica, sem editar V6 nem descongelar V7.2. |
| Estado | planned |
| Parar se | alteração indevida de V1–V6; decisão humana bloqueadora; ausência de medição essencial para afirmar aprovação; alteração de geometria V6 ou interfaces frozen V7.2 sem revisão e aprovação |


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
| Objetivo | Validar montagem virtual, interferências, acessibilidade da cola, visibilidade das emendas, direção de inserção e estabilidade para os cenários de quantidade de peças, incluindo garganta branca, olhos/dentes modulares e face inferior clara da cauda. |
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
| Objetivo | Fatiar os cenários autorizados por máquina, aferir massa útil, suportes, purga, tempo, custo e trabalho de montagem; selecionar a menor solução de custo total que mantenha identidade e montagem aceitáveis, sem presumir vinte peças fixas. |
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
