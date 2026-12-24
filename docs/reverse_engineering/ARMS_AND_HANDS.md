<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Ombros, braços, antebraços e mãos

## ARM-SHOULDER — Ombros e deltoides

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-04 · requisitos RA-008 · referências REF-002, REF-003

Objetos Blender: Camisa • caixa torácica, Braço D, Braço E

Observado nas referências:

- Deltoide arredondado sob a manga, trapézio alto

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Calota deltoide contínua com trapézio e peitoral, coberta pela manga. |
| Volumes primários | deltoide, trapézio |
| Volumes secundários | — |
| Transições | A manga acompanha o volume sem esfera destacada. |
| Superfície | Tecido. |
| Restrições | ombros 86–94 mm |
| Estado na V2 | Integrados na camisa; contorno ~5,6 mm mais largo que a estimativa da REF-002. |
| Critérios de aceitação | deltoide legível sob a manga |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Deltoide | topo do braço | calota grande | de clavícula ao úmero | peitoral e trapézio | sob a barra da manga | contorno e dobra de tecido | contorno um pouco mais largo |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SHOULDER-WIDTH | REF-002 | front | 87.53 | 93.13 | +5.60 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-011 | MEDIUM | Largura de ombros ≈87,5 mm | 93,13 mm | Recolher o contorno da manga ao integrar |

## ARM-UPPER — Bíceps, braquial, tríceps e cotovelo

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-04 · requisitos RA-008 · referências REF-002, REF-003

Objetos Blender: Braço D, Braço E

Observado nas referências:

- Bíceps esférico alto logo abaixo da manga
- Braquial separado por sulco profundo
- Tríceps volumoso no perfil e nas costas

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Três massas distintas com sulcos reais entre elas, preservando comprimento e envelope de largura. |
| Volumes primários | bíceps, tríceps |
| Volumes secundários | braquial, olécrano |
| Transições | Cotovelo contínuo, sem estrangulamento. |
| Superfície | Relevo geométrico; textura de pele não é modelada. |
| Restrições | largura máxima dos braços 104–108 mm |
| Estado na V2 | Massas presentes, porém suaves e menos separadas. |
| Critérios de aceitação | massas distinguíveis em frente, costas e perfil com luz neutra |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Bíceps | face anterior, abaixo da manga | esfera alongada alta | ombro→cotovelo | braquial e deltoide | sulco inferior nítido | alta na REF-002 | menos volumoso |
| Braquial | lateral, entre bíceps e tríceps | cunha média | oblíquo | braquiorradial | encaixa no cotovelo | média | pouco distinto |
| Tríceps | face posterior | ferradura de duas cabeças | ombro→olécrano | deltoide posterior | tendão plano | alta na REF-003 | cabeças pouco separadas |
| Cotovelo | meio do braço | estreitamento curto | — | braço e antebraço | olécrano saliente atrás | média | olécrano discreto |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-ARM-WIDTH | REF-002 | front | 107.20 | 106.99 | -0.21 | compatível |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-010 | MEDIUM | Bíceps e tríceps grandes, com sulcos profundos | Massas suaves | Aumentar separação volumétrica sem exceder o envelope |

## ARM-FOREARM — Antebraços e punhos

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-05 · requisitos RA-009 · referências REF-002, REF-003

Objetos Blender: Braço D, Braço E

Observado nas referências:

- Antebraço mais largo que o braço, com ventres alongados e sulcos entre eles
- Afunila forte no punho

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Braquiorradial alto e proeminente, flexores mediais e extensores laterais como volumes separados. |
| Volumes primários | braquiorradial, grupo flexor, grupo extensor |
| Volumes secundários | punho |
| Transições | Cruzam o cotovelo e convergem no punho. |
| Superfície | Sulcos largos; veias finas opcionais e não imprimíveis nesta escala. |
| Restrições | não exceder 108 mm |
| Estado na V2 | Ventres presentes e lisos; leve ondulação atrás. |
| Critérios de aceitação | três grupos legíveis e afunilamento até o punho |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

| Estrutura | Localização | Volume | Direção | Relação | Transição | Visibilidade | Diferença na V2 |
|---|---|---|---|---|---|---|---|
| Braquiorradial | borda lateral proximal | ventre grande em gota | cotovelo→polegar | braquial | começa acima do cotovelo | alta | menos proeminente |
| Flexores | face medial/anterior | ventre fusiforme | epicôndilo→palma | braquiorradial | tendões ao punho | média | pouco separado |
| Extensores | face lateral/posterior | dois feixes | epicôndilo→dorso | tríceps | tendões no dorso | média na REF-003 | pouco separado |
| Punho | transição para a mão | seção elíptica menor | — | antebraço e palma | sem emenda | alta | emenda visível entre malhas |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-ARM-WIDTH | REF-002 | front | 107.20 | 106.99 | -0.21 | compatível |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-012 | MEDIUM | Três grupos musculares nítidos | Volumes lisos com leve ondulação | Separar braquiorradial, flexores e extensores |

## HAND — Mãos fechadas

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-05 · requisitos RA-010 · referências REF-002, REF-003

Objetos Blender: Punho fechado D, Punho fechado E

Observado nas referências:

- Punho grande com nós dos dedos voltados à frente
- Polegar dobrado sobre os dedos, na face anterior

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Bloco de palma com quatro dedos dobrados, falanges marcadas, nós salientes e polegar por cima. |
| Volumes primários | palma, dorso |
| Volumes secundários | quatro dedos, nós, polegar |
| Transições | Dorso contínuo com o antebraço. |
| Superfície | Sulcos entre dedos largos o suficiente para FDM. |
| Restrições | folga mãos–shorts ≥ 0,8 mm |
| Estado na V2 | Dedos e polegar reconhecíveis; nós e falanges suaves; emenda no punho. |
| Critérios de aceitação | quatro dedos e polegar legíveis; sem emenda no punho |
| Evidência exigida | close frontal e três quartos |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-FIST-BOTTOM | REF-002 | front | 66.24 | 62.46 | -3.78 | divergente |
| M-FIST-WIDTH | REF-002 | front | 19.17 | 18.71 | -0.46 | compatível |
| M-FIST-HEIGHT | REF-002 | front | 20.54 | 26.34 | +5.80 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-013 | MEDIUM | Nós e falanges marcados, punho contínuo | Dedos suaves e emenda no punho | Unir mão e antebraço e marcar falanges |
