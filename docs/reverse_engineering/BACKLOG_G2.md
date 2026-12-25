<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Backlog do refinamento (G2)

Situação de cada tarefa em [HANDOFF_G2.md](HANDOFF_G2.md). Contrato completo de cada uma em [backlog_g2.json](../../engineering/specifications/backlog_g2.json). Na ordem sugerida:

## G2-01 — Cabeça, focinho, nadadeira e pescoço

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | HEAD-CRANIUM, HEAD-SNOUT, HEAD-FIN, NECK |
| Objetos Blender | Cabeça • focinho e mandíbula, Camisa • caixa torácica |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-001, RA-002, RA-007 |
| Referências | REF-001, REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | nenhuma |
| Objetivo geométrico | Perfil cônico de tubarão, nadadeira dorsal grande, narinas em fenda e dobras branquiais, dentro do envelope da cabeça. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-003, F-004, F-006 e F-009 resolvidos; topo em Z=200 e focinho em Y 35,8–36,8 |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-02 — Olhos e supercílios

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-11 |
| Regiões editáveis | HEAD-EYE, HEAD-BROW |
| Objetos Blender | Cabeça • focinho e mandíbula, Olho D, Olho E |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-003 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-01 |
| Objetivo geométrico | Absorvida pela G2-11 (revisão integrada da cabeça). Objetivo original: ampliar a abertura dos olhos com aro de pálpebras e facetar os supercílios em V. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-007 e F-008 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-03 — Mandíbula, gengivas e dentes

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | HEAD-JAW, HEAD-MOUTH, HEAD-TEETH |
| Objetos Blender | Cabeça • focinho e mandíbula, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-004, RA-005, RA-006 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_sculpt_v03.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-01 |
| Objetivo geométrico | Mandíbula curta e espessa com dobras, gengivas, língua e duas arcadas ancoradas, nos objetos Gengiva superior, Gengiva inferior, Língua, Dentes superiores e Dentes inferiores. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis; largura mínima dos dentes medida |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-001, F-002 e F-005 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-04 — Ombros, bíceps e tríceps

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-14 |
| Regiões editáveis | ARM-SHOULDER, ARM-UPPER, TORSO-CHEST |
| Objetos Blender | Braço D, Braço E, Camisa • caixa torácica |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-008 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | nenhuma |
| Objetivo geométrico | Separar bíceps, braquial e tríceps preservando comprimento do braço e envelope. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-010 e F-011 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-05 — Antebraços e mãos

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-14 |
| Regiões editáveis | ARM-FOREARM, HAND |
| Objetos Blender | Braço D, Braço E, Punho fechado D, Punho fechado E |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-009, RA-010 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-04 |
| Objetivo geométrico | Três grupos no antebraço, falanges e punho contínuo. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-012 e F-013 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-06 — Coxas, joelhos e panturrilhas

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-14 |
| Regiões editáveis | LEG-THIGH, LEG-KNEE, LEG-CALF |
| Objetos Blender | Meião D, Meião E, Perna D, Perna E, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-011, RA-012 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | nenhuma |
| Objetivo geométrico | Quadríceps, patela e gastrocnêmio sem mover apoios. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis; solas coplanares em Z=12 |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-014, F-015 e F-016 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-07 — Camisa, short e emblemas

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-15 |
| Regiões editáveis | CLOTH-SHIRT, CLOTH-SHORTS, EMBLEM |
| Objetos Blender | Camisa • caixa torácica, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-013, RA-014 |
| Referências | REF-001, REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-04, G2-06 |
| Objetivo geométrico | Gola, barras, dobras, cós e relevo do escudo. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-017, F-018 e F-022 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-08 — Meiões e chuteiras

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-15 |
| Regiões editáveis | CLOTH-SOCKS, CLEAT |
| Objetos Blender | Chuteira D, Chuteira E, Meião D, Meião E |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-015, RA-016 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-06 |
| Objetivo geométrico | Meiões e chuteiras com sola lisa (UD-008), absorvida pela G2-15. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis; apoio estável |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-019 e F-020 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-09 — Cauda

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Absorvida por | G2-16 |
| Regiões editáveis | TAIL, CLOTH-SHORTS |
| Objetos Blender | Cauda, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-017 |
| Referências | REF-001, REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_blockout_v02.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-07 |
| Objetivo geométrico | Refazer a cauda central com gancho para trás (REF-003) e ajustar a abertura do short. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis; folga cauda–perna ≥ 5 mm; revisar no validador as faixas de Z da cauda para os alvos da REF-003 |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | F-021 resolvido |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-11 — Revisão integrada da cabeça (absorve a G2-02)

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, NECK |
| Objetos Blender | Cabeça • focinho e mandíbula, Camisa • caixa torácica, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua, Olho D, Olho E |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-001, RA-002, RA-003, RA-004, RA-005, RA-006, RA-007 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_sculpt_v04.blend, engineering/specifications/anatomy_regions.json, engineering/quality/v02_findings.csv |
| Dependências | G2-01, G2-03 |
| Objetivo geométrico | Silhueta frontal em ovo com bochechas mais largas que os supercílios, supercílios dentro do contorno, olhos maiores, focinho em bulbo, queixo redondo sem anel, dentes maiores, brânquias sutis e canto da boca sem degrau. |
| Testes | validação dimensional com os limites de PC-002 e PC-003; corpo idêntico ao da V4; topologia: malhas fechadas, sem túneis; medidas dos dentes |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | itens 1 a 8 do pedido aprovados visualmente pelo usuário; F-005, F-007 e F-008 resolvidos |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |

## G2-12 — Expressão e detalhes do rosto e do pescoço (o pedido do usuário a chama de G2-11)

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, HEAD-FIN, NECK |
| Objetos Blender | Cabeça • focinho e mandíbula, Camisa • caixa torácica, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua, Olho D, Olho E |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-001, RA-002, RA-003, RA-004, RA-005, RA-006, RA-007 |
| Referências | REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_sculpt_v05.blend, engineering/specifications/face_details.json, engineering/measurements/expression_measures.csv |
| Dependências | G2-11 |
| Objetivo geométrico | Dar expressão à V5: olhar fundo sob a marquise dos supercílios, sorriso com dobras, curva sob o queixo, pescoço visível, cabeça 8° para baixo e as 30 propostas aprovadas, por camadas lidas de face_details.json. |
| Testes | corpo idêntico ao da V5; topologia: malhas fechadas, sem túneis; medidas de expressão dentro da tolerância; relevo e largura mínimos de cada detalhe; contorno contra a V5 inclinada |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | usuário aprova a expressão e os detalhes; F-007 e F-008 resolvidos |
| Parar se | inclinação de 8° fora dos limites; detalhe que só lê bem abaixo do mínimo de impressão; soma dos detalhes poluindo o rosto; alteração em arquivo protegido |

## G2-13 — Contorno do corpo (V6 → V7)

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | TORSO-CHEST, ARM-SHOULDER, ARM-UPPER, ARM-FOREARM, HAND, LEG-THIGH, LEG-KNEE, LEG-CALF, CLOTH-SHIRT, CLOTH-SHORTS, CLOTH-SOCKS, CLEAT, TAIL |
| Objetos Blender | Braço D, Braço E, Camisa • caixa torácica, Cauda, Chuteira D, Chuteira E, Meião D, Meião E, Perna D, Perna E, Punho fechado D, Punho fechado E, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-008, RA-009, RA-010, RA-011, RA-012, RA-013, RA-014, RA-015, RA-016, RA-017 |
| Referências | REF-002, REF-003 |
| Entradas | blender/blockout/mascote_sculpt_v06.blend, engineering/specifications/anatomy_regions.json, engineering/specifications/face_details.json, docs/decisions/USER_DECISIONS.md, docs/decisions/briefing_body_details.md |
| Dependências | G2-12 |
| Objetivo geométrico | Silhueta do tronco, braços, pernas e cauda contra REF-002/003; encaixe cabeça–pescoço–gola. Não esculpir detalhes antes de acertar o contorno. |
| Testes | contorno frente/costas/perfis sobre REF-002/003; regressão dos objetos protegidos; dimensões e forma além de envelopes; topologia e marcos; regiões de interface G2→G3 |
| Evidências | renders da malha real mesmas câmeras; resultado de comparação de silhueta; lista de objetos e alterações; hashes protegidos |
| Concluída quando | vistas frontal, traseira e perfis alinhadas; cabeça V6 intacta |
| Parar se | alteração da cabeça V6 aprovada; conflito de decisão do usuário; região protegida modificada; falha geométrica crítica |

## G2-14 — Musculatura

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | TORSO-CHEST, ARM-SHOULDER, ARM-UPPER, ARM-FOREARM, HAND, LEG-THIGH, LEG-KNEE, LEG-CALF |
| Objetos Blender | Braço D, Braço E, Camisa • caixa torácica, Meião D, Meião E, Perna D, Perna E, Punho fechado D, Punho fechado E, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-008, RA-009, RA-010, RA-011, RA-012 |
| Referências | REF-002, REF-003 |
| Entradas | blender/blockout/mascote_sculpt_v06.blend, engineering/specifications/anatomy_regions.json, engineering/specifications/face_details.json, docs/decisions/USER_DECISIONS.md, docs/decisions/briefing_body_details.md |
| Dependências | G2-13 |
| Objetivo geométrico | Braços, mãos, tronco e pernas com anatomia volumétrica e detalhe máximo imprimível; script lê body_details.json com R/P, enabled e intensity. |
| Testes | contorno frente/costas/perfis sobre REF-002/003; regressão dos objetos protegidos; dimensões e forma além de envelopes; topologia e marcos; regiões de interface G2→G3 |
| Evidências | renders da malha real mesmas câmeras; resultado de comparação de silhueta; lista de objetos e alterações; hashes protegidos |
| Concluída quando | substituir G2-04/05/06; volumes primários e secundários legíveis |
| Parar se | alteração da cabeça V6 aprovada; conflito de decisão do usuário; região protegida modificada; falha geométrica crítica |

## G2-15 — Roupa e chuteiras

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | CLOTH-SHIRT, CLOTH-SHORTS, CLOTH-SOCKS, CLEAT, EMBLEM |
| Objetos Blender | Camisa • caixa torácica, Chuteira D, Chuteira E, Meião D, Meião E, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-013, RA-014, RA-015, RA-016 |
| Referências | REF-001, REF-002, REF-003 |
| Entradas | blender/blockout/mascote_sculpt_v07_2.blend, engineering/specifications/anatomy_regions.json, engineering/specifications/face_details.json, docs/decisions/USER_DECISIONS.md, docs/decisions/briefing_body_details.md, engineering/interfaces/body_interfaces.json, docs/decisions/briefing_color_modules_g2_15_g3.md |
| Dependências | G2-14 |
| Objetivo geométrico | Refinar roupa e especificar zonas de cor, bainhas ocultadoras de emendas e rebaixos, seguindo UD-008/009/015/018/020 e UD-022/024/025. Propor garganta branca e módulos de dentes/olhos SEM editar, cortar ou perfurar a cabeça V6; cortes definitivos e conectores pertencem ao G3-04/G3-06. Respeitar V7.2 e body_interfaces.json congelados. |
| Testes | contorno frente/costas/perfis sobre REF-002/003; regressão dos objetos protegidos; dimensões e forma além de envelopes; topologia e marcos; regiões de interface G2→G3; regressão explícita da V6 e da V7.2 e verificação de interfaces frozen |
| Evidências | renders da malha real mesmas câmeras; resultado de comparação de silhueta; lista de objetos e alterações; hashes protegidos; mapa de cores por região e alternativas A/B/C/D com identificação de proposta vs. implementado |
| Concluída quando | UD-008, UD-009, UD-015 e UD-018 respeitadas; substitui G2-07/08; instruções UD-022 e UD-025 registradas como propostas de interfaces sem modificação em regiões protegidas; montagem ainda sujeita a ensaios.; Iniciar só após G2-14 concluída; usar sua última versão aprovada como base, preservando V7.2 e seu contrato frozen. |
| Parar se | alteração da cabeça V6 aprovada; conflito de decisão do usuário; região protegida modificada; falha geométrica crítica; mudança na cabeça/pescoço V6 ou contrato V7.2 congelado sem autorização formal |


## G2-16 — Cauda

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | TAIL, CLOTH-SHORTS |
| Objetos Blender | Cauda, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RA-017 |
| Referências | REF-003 |
| Entradas | blender/blockout/mascote_sculpt_v07_2.blend, engineering/specifications/anatomy_regions.json, engineering/specifications/face_details.json, docs/decisions/USER_DECISIONS.md, docs/decisions/briefing_body_details.md, engineering/interfaces/body_interfaces.json, docs/decisions/briefing_color_modules_g2_15_g3.md |
| Dependências | G2-15 |
| Objetivo geométrico | Preservar a trajetória aprovada da cauda V7.2 (UD-021), sua raiz, inserção e interfaces congeladas; estudar a região inferior clara B5 mantida por UD-023, sem escolher cortes nem folgas finais antes de G3. |
| Testes | contorno frente/costas/perfis sobre REF-002/003; regressão dos objetos protegidos; dimensões e forma além de envelopes; topologia e marcos; regiões de interface G2→G3 |
| Evidências | renders da malha real mesmas câmeras; resultado de comparação de silhueta; lista de objetos e alterações; hashes protegidos |
| Concluída quando | cauda aprovada em frente/trás/perfis, folgas revalidadas; substitui G2-09; B5 mantido e opções de fabricação documentadas, com decisão de interface/custo reservada a G3.; Iniciar só após G2-14 concluída; usar sua última versão aprovada como base, preservando V7.2 e seu contrato frozen. |
| Parar se | alteração da cabeça V6 aprovada; conflito de decisão do usuário; região protegida modificada; falha geométrica crítica |


## G2-10 — Integração anatômica

| Campo | Conteúdo |
|---|---|
| Agente sugerido | Claude Code |
| Regiões editáveis | HEAD-CRANIUM, HEAD-SNOUT, HEAD-EYE, HEAD-BROW, HEAD-JAW, HEAD-MOUTH, HEAD-TEETH, HEAD-FIN, NECK, TORSO-CHEST, ARM-SHOULDER, ARM-UPPER, ARM-FOREARM, HAND, LEG-THIGH, LEG-KNEE, LEG-CALF, CLOTH-SHIRT, CLOTH-SHORTS, CLOTH-SOCKS, CLEAT, TAIL, EMBLEM |
| Objetos Blender | Braço D, Braço E, Cabeça • focinho e mandíbula, Camisa • caixa torácica, Cauda, Chuteira D, Chuteira E, Dentes inferiores, Dentes superiores, Gengiva inferior, Gengiva superior, Língua, Meião D, Meião E, Olho D, Olho E, Perna D, Perna E, Punho fechado D, Punho fechado E, Shorts • pelve e coxas |
| Regiões protegidas | todas as demais do atlas |
| Requisitos | RNF-001, RNF-013 |
| Referências | REF-001, REF-002, REF-003, REF-004 |
| Entradas | blender/blockout/mascote_sculpt_v06.blend, engineering/specifications/face_details.json, docs/roadmap/ROADMAP.md, docs/decisions/USER_DECISIONS.md |
| Dependências | G2-12, G2-13, G2-14, G2-15, G2-16 |
| Objetivo geométrico | Unificar transições, comparar as vistas e preparar a aprovação do G2. O arquivo body_details.json será criado durante G2-14 e consumido pela integração apenas quando existir; usar a última malha G2 aprovada no momento da execução, não sobrescrever V6. |
| Testes | validação dimensional; regressão das regiões protegidas; topologia: malhas fechadas, sem túneis; comparação de vistas e closes |
| Evidências | renders com material neutro nas mesmas câmeras; validação dimensional; lista de vértices ou objetos alterados |
| Concluída quando | coerência global da escultura e aprovação estética humana para G2 |
| Parar se | conflito sem decisão que afete a região; dimensão fora de modeling_constraints.json; alteração em arquivo protegido |
