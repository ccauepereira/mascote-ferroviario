# 🦈 Mascote do Ferroviário · miniatura 3D multiparte

Miniatura colecionável do mascote do **Ferroviário Atlético Clube**: um tubarão musculoso com o uniforme do
clube, esculpido em código com agentes de IA e preparado para impressão **FDM em PLA**, em peças que se
encaixam, cada uma na sua cor.

![Mascote montado, frente e costas](inspection/g3_v01/montada_frente_e_costas.jpg)

| | |
| --- | --- |
| **Altura** | 200 mm, da base ao topo da cabeça (180 mm previsto para uma etapa futura) |
| **Peças** | 27 peças, 12 pinos e 3 cupons de folga |
| **Material** | PLA, teto de **300 g** por mascote (alvo 280 g), contando peças, base, suporte e purga |
| **Impressoras** | Creality Ender-3 V3 (1 cor) · Creality SPARKX i7 (4 cores) · Flashforge AD5X (4 cores) |
| **Entrega** | Um **3MF mestre** para as três máquinas, STLs, BLEND e manual do operador |
| **Ferramentas** | Blender, Python, GitHub, Claude Code e GPT Work ([SKILL.md](SKILL.md)) |

---

## 📍 Onde estamos

```mermaid
flowchart LR
    G1["G1<br/>Blockout<br/>✅ V2"] --> G2["G2<br/>Escultura e cores<br/>✅ V9.1"]
    G2 --> G3["G3<br/>Multiparte e 3MF<br/>✅ g3_v02"]
    G3 --> T["Teste físico<br/>cupons + cubo de purga<br/>⏳"]
    T --> G4["G4<br/>Ajustes e produção<br/>⏳"]
    G4 --> E["🏁 Entrega"]

    classDef ok fill:#d9f2e3,stroke:#2e7d4f,color:#123
    classDef next fill:#fff3cd,stroke:#b8860b,color:#321
    class G1,G2,G3 ok
    class T,G4,E next
```

**Próximo passo:** fatiar o 3MF mestre nas três máquinas, imprimir os cupons de folga e o cubo de purga,
ajustar a folga e imprimir o mascote de teste. Detalhes no [manual do operador](docs/g3/MANUAL_OPERADOR.md).

---

## 🧭 Como o projeto funciona

O método que deu certo foi **tratar a escultura como software**: a referência vira requisito, o requisito vira
dado, o dado gera a geometria e um validador mede o resultado.

```mermaid
flowchart TD
    R["🖼️ Referências<br/>frente, costas e laterais"] --> ER["🔍 Engenharia reversa<br/>medir contorno, proporções e detalhes"]
    ER --> SPEC["📋 Especificação como dado<br/>JSON com cada detalhe, liga/desliga e intensidade"]
    SPEC --> BUILD["⚙️ Script do Blender<br/>campos implícitos → malha"]
    BUILD --> V["📐 Validador<br/>contorno, expressão, mínimos de FDM"]
    V --> SAB["💣 Testes de sabotagem<br/>o modelo é estragado de propósito<br/>e o validador tem que reprovar"]
    SAB --> REV["👀 Revisão do arquiteto<br/>+ aprovação visual do usuário"]
    REV -->|ajustes| SPEC
    REV -->|aprovado| VER["🔒 Nova versão protegida<br/>nunca sobrescrita"]
```

**Contorno primeiro, detalhe depois.** O contorno é encaixado na referência por sobreposição na mesma escala.
Só então entram os detalhes (músculos, veias, dentes, rugas), cada um descrito num JSON que o script lê.

---

## 🤖 Quem faz o quê

```mermaid
flowchart LR
    U(["👤 Usuário<br/>decide e aprova"])
    A["🧠 Claude · arquiteto<br/>planeja, escreve prompts, revisa"]
    CC["🛠️ Claude Code<br/>esculpe, corta e valida"]
    GPT["📊 GPT Work<br/>multiparte, custo, revisão"]
    GH[("🗂️ GitHub<br/>versões, decisões,<br/>relatórios")]
    P["🖨️ Operador<br/>imprime, pesa e monta"]

    U <--> A
    A -->|prompt| CC
    A <-->|debate técnico| GPT
    CC -->|branch + relatório| GH
    GPT -->|branch + parecer| GH
    GH -->|revisão| A
    GH -->|3MF + manual| P
    P -->|medidas do teste| A
```

Regras de governança ([arquitetura dos agentes](docs/architecture/AGENT_ARCHITECTURE.md)):

- **Um executor por tarefa** e outro agente revisando.
- **Push só em branch.** Merge na `main` só com aprovação do usuário.
- **Versões aprovadas nunca são sobrescritas.** Cada mudança vira uma versão nova.
- **Toda decisão do usuário vira uma UD** em [USER_DECISIONS.md](docs/decisions/USER_DECISIONS.md).
- **Referências e arquivos com o escudo do clube ficam privados**, fora do GitHub.

---

## 🗺️ Evolução das versões

```mermaid
flowchart LR
    V2["V2<br/>blockout"] --> V3["V3<br/>cabeça"] --> V4["V4<br/>mandíbula<br/>e dentes"] --> V5["V5<br/>cabeça<br/>integrada"] --> V6["V6<br/>cara de mau"]
    V6 --> V7["V7.2<br/>contorno do corpo<br/>+ interfaces"] --> V8["V8<br/>musculatura<br/>e mãos"] --> V9["V9<br/>cores, short<br/>e escudos"] --> V91["V9.1<br/>ajuste do cliente"]
    V91 --> G3a["g3_v01<br/>peças e encaixes"] --> G3b["g3_v02<br/>3MF mestre"]
```

| Versão | Etapa | O que entrou | Arquivos |
| --- | --- | --- | --- |
| V2 | G1 | Proporções e blockout aprovados | [blend](blender/blockout/mascote_blockout_v02.blend) · [validação](reports/blockout_v02_validation.md) |
| V3 | G2-01 | Cabeça, focinho, nadadeira e pescoço | [blend](blender/blockout/mascote_sculpt_v03.blend) · [parecer](reports/claude_g2_01_review.md) |
| V4 | G2-03 | Mandíbula, gengivas e dentes | [blend](blender/blockout/mascote_sculpt_v04.blend) · [parecer](reports/claude_g2_03_review.md) |
| V5 | G2-11 | Cabeça integrada | [blend](blender/blockout/mascote_sculpt_v05.blend) · [parecer](reports/claude_g2_11_review.md) |
| V6 | G2-12 | Expressão e detalhes do rosto | [blend](blender/blockout/mascote_sculpt_v06.blend) · [parecer](reports/claude_g2_12_review.md) |
| V7.2 | G2-13 | Contorno do corpo e contrato de interfaces congelado | [blend](blender/blockout/mascote_sculpt_v07_2.blend) · [relatório](reports/g2_13_body_contour.md) |
| V8 | G2-14 | Musculatura e mãos | [blend](blender/blockout/mascote_sculpt_v08.blend) · [relatório](reports/g2_14_musculature.md) |
| — | PARTS-01 | Chuteiras, meiões e base em escudo | [relatório](reports/parts_01.md) |
| V9 | G2-15 | Cores, short e escudos | [blend](blender/blockout/mascote_sculpt_v09.blend) · [relatório](reports/g2_15_colors.md) · [mapa de cores](engineering/specifications/color_map.json) |
| V9.1 | G2-15.2 | Sem cauda e escudo do peito menor (pedido do cliente) | [blend](blender/blockout/mascote_sculpt_v09_1.blend) · [relatório](reports/g2_15_2_client_adjustment.md) |
| g3_v01 | G3-02 a 06 | Cortes, conectores, base e montagem virtual | [blend](blender/production/g3_v01.blend) · [relatório](reports/g3_geometria.md) |
| g3_v02 | G3-07/08 | Ajustes, massa estimada, 3MF mestre e manual | [blend](blender/production/g3_v02.blend) · [relatório](reports/g3_07_08.md) |

---

## 🧩 Multiparte

![Vista explodida com as etiquetas](inspection/g3_v02/explodida_etiquetas.jpg)

A divisão segue os métodos estudados em [quatro mascotes multiparte de clubes](docs/research/ENGENHARIA_REVERSA_MULTIPARTE.md):
**uma cor por peça, uma cor por mesa**, e multicolor só no que é pequeno.

```mermaid
flowchart TD
    CAB["🦈 Cabeça · cinza<br/>+ olhos, arcadas, língua, garganta"]
    T5["Fatia 5 · branco<br/>peito, ombros, mangas, gola"]
    T4["Fatia 4 · vermelho<br/>faixa + assento do escudo"]
    T3["Fatia 3 · branco"]
    T2["Fatia 2 · preto"]
    T1["Fatia 1 · branco · barra"]
    BR["💪 Braços + mãos · cinza"]
    PU["Punhos listrados"]
    SH["🩳 Short · branco<br/>+ escudo"]
    PE["Pernas · cinza"]
    ME["🧦 Meiões listrados"]
    CH["👟 Chuteiras · preto"]
    BA["🛡️ Base · corpo oco + topo do escudo"]
    ESC["Escudo do peito + estrelas"]

    CAB -->|pino do pescoço| T5
    BR -->|pino do ombro| T5
    PU --- BR
    ESC -->|rebaixo| T4
    T5 --- T4 --- T3 --- T2 --- T1
    T1 -->|pino central quadrado| SH
    SH -->|pino do quadril| PE
    PE --> ME
    ME -->|pino do tornozelo| CH
    CH -->|2 pinos + cola| BA
```

- **Tronco em 5 fatias** cortadas nas divisas das faixas, empilhadas num pino central quadrado: purga zero.
- **Pinos quadrados** (não giram), folga inicial de 0,4 mm no diâmetro, a confirmar com os cupons.
- **Escudos como plaquinhas** encaixadas em rebaixo, sem passar por cima de nenhuma junta.
- **Rosto em pecinhas**: a cabeça sai cinza pura; só a pupila é pintada à mão.
- Lista completa de peças, cores, máquinas e orientação: [G3-01](docs/g3/G3-01_LISTA_DE_PECAS.md).

---

## 🖨️ Do arquivo à peça na mão

```mermaid
flowchart LR
    M["📦 3MF mestre<br/>mesas por cor,<br/>máquina no nome"] --> F["✂️ Fatiar<br/>Creality Print<br/>Orca-Flashforge"]
    F --> C["🧪 Cupons de folga<br/>+ cubo de purga"]
    C --> AJ["🔧 Ajustar folga<br/>e multiplicador de purga"]
    AJ --> I["🖨️ Imprimir<br/>mesa por mesa"]
    I --> P["⚖️ Pesar<br/>peças, suporte, purga"]
    P --> MS["🧩 Montar a seco"]
    MS --> CO["🧴 Colar e conferir"]
```

- [Manual do operador](docs/g3/MANUAL_OPERADOR.md): o que imprimir, em qual máquina, com qual cor, e a ordem de montagem.
- [Roteiro da montagem a seco](docs/g3/ROTEIRO_MONTAGEM_A_SECO.md).
- [Lista de mesas e peças](engineering/specifications/g3_plates.json). O 3MF mestre fica privado, porque tem o escudo do clube.

**Massa estimada:** 228 g de peças, pinos e base. Sobram 52 g até o alvo de 280 g, e 72 g até o teto, para
suporte e purga. **O teto só é declarado cumprido depois do fatiamento e da pesagem.**

---

## 📚 Documentação

| Assunto | Onde |
| --- | --- |
| Roteiro e decisões | [ROADMAP](docs/roadmap/ROADMAP.md) · [decisões do usuário](docs/decisions/USER_DECISIONS.md) |
| Requisitos | [SRS](docs/requirements/SRS.md) |
| Engenharia reversa da referência | [kit e atlas por região](docs/reverse_engineering/README.md) · [leitura da prancha](docs/reference_analysis.md) |
| Geometria | [especificação](docs/geometry_spec.md) · [estratégia de modelagem](docs/modeling_strategy.md) |
| Agentes e governança | [arquitetura](docs/architecture/AGENT_ARCHITECTURE.md) · [protocolo](docs/architecture/AGENT_PROTOCOL.md) · [contrato de handoff](docs/architecture/HANDOFF_CONTRACT.md) |
| Fabricação | [plano multiparte original](docs/multipart_plan.md) · [G3-01](docs/g3/G3-01_LISTA_DE_PECAS.md) · [engenharia reversa de multiparte](docs/research/ENGENHARIA_REVERSA_MULTIPARTE.md) |
| Riscos | [matriz de riscos](docs/risk_matrix.md) |
| Retomar o trabalho | [handoff do G2](docs/reverse_engineering/HANDOFF_G2.md) · [índice das referências](references/README.md) |
| Histórico (substituído) | handoffs [02](docs/handoff_prompt02.md), [03](docs/handoff_prompt03.md) e [04](docs/handoff_prompt04.md) |

---