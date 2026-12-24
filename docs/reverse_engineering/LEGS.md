<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Coxas, joelhos e panturrilhas

## LEG-THIGH — Coxas

Prioridade P1 · estado na V2: `blockout_v1` · tarefa G2-06 · requisitos RA-011 · referências REF-002, REF-003

Objetos Blender: Shorts • pelve e coxas, Perna D, Perna E

Observado nas referências:

- Coxa exposta acima do joelho com vasto medial em gota

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Quadríceps visível sob a bainha, com separação entre vastos. |
| Volumes primários | quadríceps |
| Volumes secundários | vasto medial, vasto lateral |
| Transições | Desce até a patela. |
| Superfície | Relevo geométrico. |
| Restrições | preservar apoios e plano das solas |
| Estado na V2 | Cilindro liso herdado da V1. |
| Critérios de aceitação | quadríceps visível de frente e perfil |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Quadríceps | face anterior | três ventres | quadril→patela | short | afina no joelho | alta na REF-002 | ausente |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SHORTS-HEM-HEIGHT | REF-002 | front | 54.41 | 51.02 | -3.39 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-014 | HIGH | Quadríceps visível | Cilindro liso da V1 | Modelar vastos |

## LEG-KNEE — Joelhos

Prioridade P1 · estado na V2: `blockout_v1` · tarefa G2-06 · requisitos RA-011 · referências REF-002, REF-003

Objetos Blender: Perna D, Perna E

Observado nas referências:

- Patela marcada entre coxa e meião

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Patela em relevo com depressões laterais e tendão patelar. |
| Volumes primários | patela |
| Volumes secundários | tendão patelar, fossa poplítea |
| Transições | Liga quadríceps à tíbia. |
| Superfície | Planos legíveis. |
| Restrições | não deslocar o eixo das pernas |
| Estado na V2 | Sem patela. |
| Critérios de aceitação | patela legível em frente e perfil |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Patela | frente, acima do meião | losango arredondado | vertical | vastos | tendão até a tíbia | alta | ausente |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SOCKTOP-HEIGHT | REF-002 | front | 42.58 | 35.98 | -6.60 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-015 | HIGH | Patela marcada | Ausente | Modelar patela e tendão |

## LEG-CALF — Panturrilhas e tornozelos

Prioridade P2 · estado na V2: `blockout_v1` · tarefa G2-06 · requisitos RA-012 · referências REF-003, REF-002

Objetos Blender: Perna D, Perna E, Meião D, Meião E

Observado nas referências:

- Panturrilha alta e volumosa sob o meião, tornozelo fino

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Gastrocnêmio posterior saliente e afunilamento até o tornozelo. |
| Volumes primários | gastrocnêmio |
| Volumes secundários | maléolos sutis |
| Transições | Contínua com a fossa poplítea. |
| Superfície | Sob tecido. |
| Restrições | folga cauda–perna ≥ 5 mm |
| Estado na V2 | Volume genérico da V1. |
| Critérios de aceitação | panturrilha legível no perfil e nas costas |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Gastrocnêmio | face posterior proximal | duas cabeças | joelho→tornozelo | meião | afina no tendão | alta na REF-003 | fraco |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SOCKS-WIDTH | REF-002 | front | 65.74 | 69.10 | +3.36 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-016 | MEDIUM | Panturrilha alta e saliente | Volume genérico | Modelar gastrocnêmio |
