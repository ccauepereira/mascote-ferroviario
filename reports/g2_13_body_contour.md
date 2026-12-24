# G2-13 · Contorno do corpo (V6 → V7) e contrato de interfaces

## 1. Resumo executivo

A V7 (`blender/blockout/mascote_sculpt_v07.blend`) refaz tronco, camisa, short, braços, mãos, pernas, meiões, chuteiras e cauda
para seguir a silhueta da REF-002 (frente) e da REF-003 (costas e perfis). A cabeça e o pescoço aprovados na V6 não mudaram em
nenhum vértice.

- As 11 regiões do corpo melhoraram e estão dentro da tolerância nas quatro vistas. A maior diferença era a cauda: 10,92 → 0,69 mm de distância média.
- Os 16 marcos e proporções conferidos estão dentro da tolerância.
- O contrato traz 15 interfaces medidas na malha, com situação `pending_approval`.
- **A aprovação visual da V7 é do usuário e ainda não aconteceu. O gate G2 não está aprovado.**

![V6 e V7, vistas gerais](../inspection/sculpt_v07/v6_v7_geral.png)

![V6 e V7, três quartos](../inspection/sculpt_v07/v6_v7_tres_quartos.png)

O que merece o seu olhar:

- **Cauda vista de frente.** A REF-002 mostra a cauda ao lado da perna; a REF-003 a mostra central. A decisão registrada é seguir a REF-003, então de frente só a curva de baixo aparece entre as pernas.
- **Largura dos braços de costas.** É a única combinação que ficou igual, não melhor (1,58 → 1,52 mm). A REF-003 mostra os braços de costas um pouco mais fechados que a REF-002 de frente; a V7 segue a REF-002.
- **Cintura.** Com 44,0 mm, está 1,7 mm mais estreita que a leitura da REF-002, perto do limite de 2 mm.
- **Mãos de perto.** O contorno e o tamanho estão certos e a emenda no punho sumiu, mas dedos e polegar ficaram menos definidos que na V6. Separar falanges é da G2-14.
- **Chuteiras.** Sem travas, por decisão sua (UD-008), e sem cadarço, que é da G2-15.

## 2. Commit de origem

| Item | Valor |
| --- | --- |
| Branch | `feat/g2-13-body-contour`, criada da `main` |
| Commit de origem | `1a9e29203ce8643f63e068eed7664fa213a44ba7` |
| Mudanças locais antes de começar | nenhuma |
| Branch já existente com esse nome | não |
| CAD-00 | `feat/cad-00-capability` (`2fb3a58`), só leitura; nenhum arquivo em comum |
| ADR-001 | só existe em `origin/docs/adr-01-four-agent-review`; lido como proposta, não como norma |

## 3. Estado da V6

A V6 foi aprovada pelo usuário em 24/12/2026 (`d34a2f8`) e está protegida. Hashes do git conferidos antes e depois:

| Arquivo | Blob |
| --- | --- |
| mascote_blockout_v01.blend | `cb8b4f7614946f1b70da502a946e3345ad67bed8` |
| mascote_blockout_v02.blend | `00e240195bf7156beabd30dd2178f560f8752c4b` |
| mascote_sculpt_v03.blend | `0881fdcb4ab20eb74b6f77b78ab35af217039be7` |
| mascote_sculpt_v04.blend | `d889059d0da9170285e072c90a826985c7bc0d1a` |
| mascote_sculpt_v05.blend | `4bab72f993ae83cdb8b9e17bfe69f910eb0f32dd` |
| mascote_sculpt_v06.blend | `a4826f4bb673120c8eca0a8138f3b473b9f72a1f` |

## 4. Método de extração de contornos

`scripts/sculpt_v07/contours.py` guarda a leitura e gera `engineering/measurements/body_contours_2d.csv`: 972 pontos em 11
contornos (camisa, short, cauda e, de cada lado, braço, perna, meião e chuteira), nas quatro vistas.

1. **Leitura:** pontos lidos à mão sobre recortes com grade.
2. **Ajuste:** cada ponto foi levado à borda mais forte da imagem, na normal do contorno. Deslocamento médio de 1,6 px, máximo de 6,0 px.
3. **Lado oposto:** parte do espelho da leitura e é ajustado na própria imagem.
4. **Oclusão:** pontos encobertos e pontos nas travas fecham o polígono, mas não entram nas medidas.

Todos os pontos são `reference_estimate`, com imagem, vista, resolução, confiança e observação. Marcos já existentes são citados em
`landmark_id`. Coxas e ombros não têm contorno próprio, porque estão cobertos pela roupa: entram como short e camisa.

**De pixels para milímetros** (`scripts/sculpt_v07/project.py`): uma escala única por referência, sem deformar a imagem.

| Vista | Referência | px por mm | Linha da sola | Alinhamento horizontal |
| --- | --- | ---: | ---: | --- |
| Frente | REF-002 | 8,032 | 1522 | eixo sagital em x 505,5 |
| Costas | REF-003 | 4,059 | 781 | eixo sagital em x 322,5 |
| Perfil esquerdo | REF-003 | 4,059 | 781 | focinho (Y 39,7) em x 612 |
| Perfil direito | REF-003 | 4,059 | 781 | focinho (Y 39,7) em x 1439 |

As imagens são ilustrações em perspectiva, não vistas ortográficas calibradas. As duas também discordam entre si em alguns pontos. Por
isso a tolerância não é zero, e os números medem semelhança de silhueta, não verdade dimensional.

## 5. Alterações por fase

| Fase | Commit | O que mudou |
| --- | --- | --- |
| Dados | `ce34a63` | contornos, projeção e comparação |
| A | `2faae20` | pernas, joelhos, panturrilhas, meiões, chuteiras e cauda |
| B | `9cbd94d` | ombros sob a manga, braços, antebraços e mãos fechadas |
| C | `1e88ef1` | tronco, camisa e short; curva interna da cauda sem vinco; topo da coxa fechado |
| Acerto | `aae2fcb` | boca da chuteira em curva contínua, sem degraus (geometria final) |

- **Cauda:** nasce no centro, logo abaixo do cós, desce, projeta-se para trás e sobe em gancho até afinar. A cauda inteira é uma peça só.
- **Meiões:** a estimativa de 42,6 mm foi conferida. A borda é inclinada: vai de cerca de 38,8 mm na frente, no centro, a 43,6 mm no lado de fora, e 42,6 mm é uma altura intermediária real.
- **Chuteiras:** a redução de cerca de 9,6 mm é legítima. V6 (48,04 mm) e referência (38,39 mm) são a mesma medida, a extensão no perfil. No eixo do pé, a chuteira tem cerca de 40 mm.
- **Ombros:** 87,53 mm é a largura dos deltoides, em Z 143, e a V7 tem 86,50 mm. A barra da manga é mais larga (93,13 mm) e continua na faixa de 86 a 94 mm.
- **Mãos:** mão e antebraço viraram uma malha só. `Punho fechado D` e `E` foram absorvidos por `Braço D` e `E`. Nenhum outro nome mudou.

Os BLEND intermediários das fases A e B estão nos commits delas. A receita final está em `scripts/sculpt_v07/body.py`; a cauda e as
pernas mudaram de novo na fase C, então refazer A ou B hoje inclui essas correções.

![Braços e mãos](../inspection/sculpt_v07/v6_v7_bracos.png)

![Pernas, meiões e chuteiras](../inspection/sculpt_v07/v6_v7_pernas.png)

![Cauda, tronco e cintura](../inspection/sculpt_v07/v6_v7_cauda_e_tronco.png)

## 6. Comparação V6 × V7

Distância simétrica entre os contornos visíveis, em mm, com as quatro vistas somadas. Os valores por vista estão em
[v07_contour_comparison.csv](../engineering/measurements/v07_contour_comparison.csv).

| Região | V6 média / P95 / máx. | V7 média / P95 / máx. | Tolerância média / P95 | Dentro | Avaliação |
| --- | ---: | ---: | ---: | --- | --- |
| Ombros e mangas | 2.31 / 5.40 / 6.0 | 1.04 / 2.50 / 3.1 | 1.46 / 2.93 | Sim | melhorou |
| Tronco | 3.58 / 9.18 / 13.4 | 0.98 / 2.85 / 3.5 | 1.74 / 3.48 | Sim | melhorou |
| Braços | 2.62 / 7.89 / 10.5 | 0.86 / 2.50 / 3.6 | 1.66 / 3.32 | Sim | melhorou |
| Antebraços | 2.72 / 5.84 / 6.6 | 0.78 / 2.00 / 2.5 | 1.65 / 3.30 | Sim | melhorou |
| Mãos | 3.50 / 7.77 / 9.1 | 0.68 / 2.06 / 2.6 | 1.64 / 3.28 | Sim | melhorou |
| Short | 3.61 / 7.60 / 13.5 | 0.74 / 1.75 / 3.2 | 1.65 / 3.30 | Sim | melhorou |
| Coxas e joelhos | 5.55 / 27.00 / 29.3 | 0.74 / 1.58 / 5.3 | 1.65 / 3.30 | Sim | melhorou |
| Panturrilhas (meião) | 3.93 / 8.05 / 17.6 | 0.43 / 1.25 / 1.9 | 1.65 / 3.29 | Sim | melhorou |
| Tornozelos (meião) | 2.68 / 6.75 / 8.5 | 0.55 / 1.50 / 2.7 | 1.66 / 3.31 | Sim | melhorou |
| Chuteiras | 2.11 / 6.33 / 9.1 | 0.59 / 1.41 / 2.7 | 1.66 / 3.32 | Sim | melhorou |
| Cauda | 10.92 / 38.30 / 45.9 | 0.69 / 1.50 / 4.0 | 1.97 / 3.94 | Sim | melhorou |

| Medida | Referência | V6 | V7 | Desvio da V7 | Tolerância | Dentro |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Largura dos deltoides em Z 143 | 87.53 | 93.50 | 86.50 | -1.03 | ±2.00 | Sim |
| Largura total com os braços | 107.20 | 107.50 | 107.00 | -0.20 | ±2.00 | Sim |
| Largura da cintura em Z 102,5 | 45.69 | 51.00 | 44.00 | -1.69 | ±2.00 | Sim |
| Altura da barra da camisa sobre o cós, no eixo | 88.40 | 82.88 | 88.62 | +0.22 | ±2.00 | Sim |
| Largura do short na bainha, em Z 69,5 | 62.87 | 60.00 | 62.50 | -0.37 | ±2.00 | Sim |
| Altura do ponto baixo da bainha | 54.41 | 51.12 | 53.88 | -0.53 | ±2.00 | Sim |
| Altura do ponto alto da borda do meião | 42.58 | 35.62 | 43.12 | +0.55 | ±2.00 | Sim |
| Largura externa dos meiões | 65.74 | 70.00 | 66.00 | +0.26 | ±2.00 | Sim |
| Altura da base do punho | 66.24 | 62.38 | 65.88 | -0.36 | ±2.00 | Sim |
| Largura do punho em Z 89,4 | 19.17 | 16.50 | 19.50 | +0.33 | ±2.00 | Sim |
| Largura externa das chuteiras | 84.66 | 82.50 | 86.00 | +1.34 | ±2.00 | Sim |
| Largura de uma chuteira | 25.77 | 26.50 | 26.75 | +0.98 | ±2.00 | Sim |
| Comprimento da chuteira no perfil | 38.39 | 48.50 | 40.00 | +1.61 | ±3.94 | Sim |
| Profundidade do peito | 52.17 | 45.25 | 53.25 | +1.08 | ±3.94 | Sim |
| Altura da ponta da cauda | 76.04 | 59.88 | 76.62 | +0.58 | ±3.94 | Sim |
| Altura do arco inferior da cauda | 42.32 | 16.88 | 41.62 | -0.70 | ±3.94 | Sim |

## 7. Métricas e tolerâncias

- **Média e P95** da distância simétrica: de cada ponto da referência à malha e de cada ponto da malha à referência. O máximo aparece só como informação, porque um ponto de encontro entre peças pode dominá-lo.
- **Tolerância da média:** o erro de leitura já registrado na ES-03, antes da V7 existir: 1,00 mm na REF-002 e 1,97 mm na REF-003, ponderado pelos pontos de cada vista. No P95 vale o dobro.
- **Tolerância dos marcos:** o dobro do erro de leitura, porque cada medida combina dois pontos.
- **Melhorou ou piorou:** diferença de média acima de 0,1 mm; abaixo disso, igual.
- As faixas antigas de `modeling_constraints.json` continuam valendo, menos as da ponta (66–73) e do arco (28–39) da cauda, que descrevem o gancho lateral da V2. O próprio arquivo manda revê-las. Ele não foi alterado.

## 8. Preservação da cabeça

Cabeça, olhos, gengivas, dentes, língua, base, câmeras e luzes têm o mesmo SHA-256 de coordenadas, faces, transformação, materiais e
modificadores da V6. Expressão, inclinação de 8°, PC-002 e PC-003 não mudam por consequência. As duas medidas que dependem da camisa
foram refeitas: pescoço visível de lado 4,0 → 4,0 mm e ângulo entre mandíbula e pescoço 83,6° → 83,6°. A camisa foi ajustada em
torno da gola sem tocar a malha do pescoço.

## 9. Estado dos achados

Matriz completa em [v07_findings_matrix.csv](../engineering/quality/v07_findings_matrix.csv). `resolved_technically` quer dizer que a medida
fechou; **nenhum achado foi encerrado**, e `v02_findings.csv` continua com todos em aberto até a sua aprovação.

| ID | Região | Mudança | Medida comparada | Estado | Pendência | Próxima |
| --- | --- | --- | --- | --- | --- | --- |
| F-010 | ARM-UPPER | Bíceps, tríceps e braquial como volumes próprios, saindo de baixo da manga | Contorno dos braços: 2,62 → 0,86 mm (média) | `partially_resolved` | Sulcos profundos e definição fina | G2-14 |
| F-011 | ARM-SHOULDER | Trapézio, deltoide e manga em curva contínua; barra da manga inclinada | Deltoides em Z 143: 93,50 → 86,50 mm (REF-002: 87,53 ± 2,00); com a barra da manga 93,13 mm, na faixa 86–94 | `resolved_technically` | Aprovação visual do usuário | G2-14 |
| F-012 | ARM-FOREARM | Braquiorradial, flexores e extensores separados; afunila até o punho | Contorno dos antebraços: 2,72 → 0,78 mm (média) | `partially_resolved` | Definição fina dos três grupos | G2-14 |
| F-013 | HAND | Mão e antebraço numa malha só; dorso, nós, quatro dedos em massa e polegar por cima | Contorno das mãos: 3,50 → 0,68 mm; largura do punho 16,50 → 19,50 mm (REF-002: 19,17) | `partially_resolved` | Dedos e polegar menos definidos de perto que na V6; falanges, unhas e pele | G2-14 |
| F-014 | LEG-THIGH | Vastos medial e lateral e reto femoral visíveis abaixo da bainha | Contorno de coxas e joelhos: 5,55 → 0,74 mm (média) | `partially_resolved` | Separação fina entre os músculos | G2-14 |
| F-015 | LEG-KNEE | Patela, tendão e sulcos laterais | Mesma medida de F-014 (a região do contorno é única) | `resolved_technically` | Aprovação visual do usuário | G2-14 |
| F-016 | LEG-CALF | Panturrilha alta, com duas cabeças atrás e afunilamento até o tornozelo | Contorno das panturrilhas: 3,93 → 0,43 mm (média) | `resolved_technically` | Aprovação visual do usuário | G2-14 |
| F-017 | CLOTH-SHIRT | Cintura, peito, costas e barra no contorno; borda simples na gola, na manga e na barra | Contorno do tronco: 3,58 → 0,98 mm; cintura 51,00 → 44,00 mm (REF-002: 45,69) | `transferred_to_g2_15` | Gola em cordão, dobras, costuras e relevos | G2-15 |
| F-018 | CLOTH-SHORTS | Cós, ganchos, volume dos glúteos e bainha inclinada | Contorno do short: 3,61 → 0,74 mm; bainha 60,00 → 62,50 mm (REF-002: 62,87) | `transferred_to_g2_15` | Dobras, costuras e escudo | G2-15 |
| F-019 | CLOTH-SOCKS | Borda subiu e ficou inclinada como nas referências; panturrilha legível sob o meião | Ponto alto da borda: 35,62 → 43,12 mm acima das solas (REF-002: 42,58 ± 2,00) | `resolved_technically` | Canelado e listras | G2-15 |
| F-020 | CLEAT | Bico arredondado, calcanhar, boca e sola lisa e plana (UD-008) | Extensão no perfil: 48,50 → 40,00 mm (REF-003: 38,39 ± 3,94) | `partially_resolved` | Lingueta, cadarços, costuras e painéis | G2-15 |
| F-021 | TAIL | Cauda central refeita: nasce sob o cós, desce, vai para trás e sobe em gancho | Contorno da cauda: 10,92 → 0,69 mm; ponta 59,88 → 76,62 e arco 16,88 → 41,62 mm acima das solas (REF-003: 76,04 e 42,32) | `resolved_technically` | Aprovação visual; textura e acabamento da raiz | G2-16 |
| F-022 | EMBLEM | Nenhuma: fora do escopo da G2-13 | — | `transferred_to_g2_15` | Relevos e rebaixos de escudo e estrela | G2-15 |

## 10. Contrato de interfaces

[body_interfaces.json](../engineering/interfaces/body_interfaces.json), com [schema](../engineering/schemas/body_interfaces.schema.json) e
[validador](../scripts/sculpt_v07/validate_interfaces.py). Geometria medida: commit `aae2fcb413b5ac0f7fb40f10b87a5a796baad991`. Commit do
contrato: `f906fcb5db3c22bf684379f26f72b0a9b75f733b`; fica registrado aqui porque o arquivo não pode conter o próprio hash.

| Interface | Objeto | Posição X / Y / Z | Normal | Seção u × v | Incerteza | Desvio do plano |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `left_ankle` | Meião E | -24.57 / -5.62 / 27.00 | 0.00 / 0.00 / -1.00 | 12.08 × 13.78 | ±0.05 | 0.00 |
| `left_arm` | Braço E | -36.46 / -9.28 / 127.51 | 0.40 / 0.00 / 0.92 | 19.14 × 26.22 | ±0.16 | 0.88 |
| `left_shorts_hem` | Shorts • pelve e coxas | -17.64 / -1.10 / 67.05 | -0.10 / -0.02 / -1.00 | 27.18 × 31.38 | ±0.06 | 0.73 |
| `left_sock_top` | Meião E | -21.38 / -5.74 / 53.50 | 0.12 / 0.10 / 0.99 | 22.03 × 24.35 | ±0.05 | 0.44 |
| `left_sole` | Chuteira E | -29.79 / 3.96 / 12.00 | 0.00 / 0.00 / -1.00 | 25.68 × 38.77 | ±0.10 | 0.00 |
| `neck` | Cabeça • focinho e mandíbula | 0.00 / -7.87 / 156.94 | 0.00 / -0.36 / -0.93 | 41.06 × 28.40 | ±0.27 | 2.52 |
| `right_ankle` | Meião D | 24.57 / -5.62 / 27.00 | 0.00 / 0.00 / -1.00 | 12.08 × 13.78 | ±0.05 | 0.00 |
| `right_arm` | Braço D | 36.46 / -9.28 / 127.51 | -0.40 / 0.00 / 0.92 | 19.14 × 26.22 | ±0.16 | 0.88 |
| `right_shorts_hem` | Shorts • pelve e coxas | 17.64 / -1.10 / 67.05 | 0.10 / -0.02 / -1.00 | 27.18 × 31.37 | ±0.06 | 0.73 |
| `right_sock_top` | Meião D | 21.38 / -5.74 / 53.50 | -0.12 / 0.10 / 0.99 | 22.03 × 24.35 | ±0.05 | 0.44 |
| `right_sole` | Chuteira D | 29.79 / 3.96 / 12.00 | 0.00 / 0.00 / -1.00 | 25.68 × 38.77 | ±0.09 | 0.00 |
| `shirt_hem` | Camisa • caixa torácica | 0.00 / -2.82 / 102.75 | 0.00 / -0.08 / -1.00 | 45.46 × 40.49 | ±0.10 | 2.11 |
| `shorts_waist` | Shorts • pelve e coxas | 0.00 / -2.71 / 104.38 | 0.00 / 0.00 / 1.00 | 43.30 × 38.10 | ±0.07 | 0.42 |
| `tail_root` | Cauda | 0.00 / -22.14 / 90.50 | 0.00 / 0.33 / 0.94 | 13.14 × 14.87 | ±0.05 | 0.00 |
| `tail_segment` | Cauda | 0.00 / -35.15 / 64.29 | 0.00 / 1.00 / 0.01 | 17.85 × 22.28 | ±0.06 | 0.00 |

- **Sistema:** global do BLEND, em mm. X+ é o lado direito anatômico, Y+ a frente, Z+ para cima; `left_*` fica em X−. A normal sai da peça de origem para a peça que se encaixa nela.
- **Seções:** 48 pontos no plano da interface. O pescoço é uma curva no espaço, porque a gola não é plana (2,52 mm de desvio).
- **Três valores separados:** incerteza da medição (preenchida), tolerância de projeto (pendente) e folga de fabricação (pendente, sai dos cupons).
- **Limite do validador sem Blender:** uma interface central deslocada dentro da própria peça só é acusada pela medição na malha, feita em `validate.py`.
- **Áreas reservadas:** proposta de 3 mm de cada lado de cada interface, sem detalhe fino da G2-14 à G2-16. Não há corte, conector nem folga definidos.

## 11. Testes de sabotagem

Defeitos injetados em cópias temporárias, fora do repositório (`scripts/sculpt_v07/sabotage.py`). O BLEND e o contrato canônicos
foram conferidos por hash antes e depois.

| Sabotagem | Detectada | Pendências acusadas |
| --- | --- | --- |
| ombros e mangas 10% mais estreitos | Sim | 12: contorno de Ombros e mangas, todas: média 2.57, P95 6.27 (piorou); contorno de Ombros e mangas, front: média 3.25, P95 6.77 (piorou) |
| chuteiras 25% mais compridas e 20% mais largas | Sim | 11: contorno de Chuteiras, todas: média 1.66, P95 4.56 (melhorou); contorno de Chuteiras, front: média 1.27, P95 2.50 (melhorou) |
| cauda desviada para dentro da perna direita | Sim | 9: Folga cauda–membro inferior: 0.00; interseção proibida: ['Cauda × Perna D', 'Cauda × Meião D'] |
| meiões 1,2 mm à frente, com o contrato antigo | Sim | 2: contrato difere da malha: left_ankle (posição 1.20 mm, normal 0.0°, seção 0.00 mm); left_sock_top (posição 1.20 mm, normal 0.0°, seção 0.00 mm); right_ankle (posição 1.20 mm, normal 0.0°, seção 0.00 mm); right_sock_top (posição 1.20 mm, normal 0.0°, seção 0.00 mm); perna dentro do meião abaixo de Z 51: 2 pontos para fora |
| nadadeira 3 mm mais alta | Sim | 5: Altura total: 203.00; Personagem: 191.00 |
| um vértice do olho direito 0,01 mm fora do lugar | Sim | 2: objeto protegido mudou: Olho D; objetos alterados fora do previsto: ['Olho D'], ausentes ['Punho fechado D', 'Punho fechado E'], novos [] |
| largura do braço direito 1 mm maior só no contrato | Sim | 2: contrato I_DIMENSION: right_arm: width_u 20.14 não bate com a seção (19.05); contrato difere da malha: right_arm (posição 0.00 mm, normal 0.0°, seção 1.00 mm) |
| segmento da cauda 1 mm mais alto só no contrato | Sim | 1: contrato difere da malha: tail_segment (posição 1.00 mm, normal 0.1°, seção 0.00 mm) |

Outros 15 casos do contrato, também em cópias, estão em `tests/es03/test_interfaces.py` e `test_kit.py`: interface ausente, normal nula, dimensão negativa,
dimensão alterada, unidade errada, objeto inexistente, coordenada em texto, coordenada infinita, interface repetida, lados
trocados, interface deslocada, seção fora da peça, eixos invertidos, outra geometria e commit inventado. Todos são recusados.

## 12. Topologia e dimensões

| Grandeza | V6 | V7 | Diferença | Faixa | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | +0.00 | 199.5–200.5 | Dentro |
| Base | 12.00 | 12.00 | +0.00 | 11.9–12.1 | Dentro |
| Personagem | 188.00 | 188.00 | -0.00 | 187.5–188.5 | Dentro |
| Cabeça, altura queixo–crista | 52.97 | 52.97 | +0.00 | 48–53 | Dentro |
| Cabeça, largura acima de Z 163 | 40.01 | 40.01 | +0.00 | 36–43 | Dentro |
| Cabeça, profundidade do focinho à nuca sem a nadadeira | 63.10 | 63.10 | +0.00 | 52–66 | Dentro |
| Ombros com mangas | 93.13 | 93.13 | -0.01 | 86–94 | Dentro |
| Deltoides em Z 143 | 93.07 | 86.49 | -6.58 | — | — |
| Braços com punhos | 106.99 | 106.82 | -0.17 | 104–108 | Dentro |
| Focinho, Y máximo | 39.46 | 39.46 | +0.00 | 35.8–40 | Dentro |
| Cauda, Z da ponta | 71.96 | 88.57 | +16.61 | — | — |
| Cauda, Z do arco inferior | 28.94 | 53.55 | +24.61 | — | — |
| Cauda, Y posterior | -57.31 | -52.31 | +5.00 | — | — |
| Chuteira, extensão em X | 25.80 | 26.47 | +0.68 | — | — |
| Chuteira, extensão em Y | 48.04 | 39.62 | -8.43 | — | — |
| Folga cauda–membro inferior | — | 8.64 | — | ≥ 5 | Dentro |
| Folga mãos–shorts | — | 6.36 | — | ≥ 0.8 | Dentro |

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis ou pinças | Volume (mm³) | Parede mínima (mm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Camisa • caixa torácica | 68468 | 1 | 0 | 0 | 0 | 0 | 131960 | 22.54 |
| Shorts • pelve e coxas | 40620 | 1 | 0 | 0 | 0 | 0 | 62431 | 21.01 |
| Cauda | 20918 | 1 | 0 | 0 | 0 | 0 | 13230 | 3.81 |
| Braço D | 32098 | 1 | 0 | 0 | 0 | 0 | 18303 | 6.53 |
| Braço E | 32098 | 1 | 0 | 0 | 0 | 0 | 18303 | 6.63 |
| Perna D | 25280 | 1 | 0 | 0 | 0 | 0 | 14773 | 8.86 |
| Perna E | 25280 | 1 | 0 | 0 | 0 | 0 | 14773 | 8.86 |
| Meião D | 15576 | 1 | 0 | 0 | 0 | 0 | 8290 | 11.70 |
| Meião E | 15576 | 1 | 0 | 0 | 0 | 0 | 8290 | 10.68 |
| Chuteira D | 16224 | 1 | 0 | 0 | 0 | 0 | 7785 | 9.68 |
| Chuteira E | 16224 | 1 | 0 | 0 | 0 | 0 | 7785 | 9.68 |

Todas as malhas do corpo são fechadas, com uma casca só. Os pares que não podem se tocar estão separados. A construção foi repetida
e deu as mesmas malhas (diferença máxima de 0,000003 mm nas chuteiras, por arredondamento). Detalhes em [sculpt_v07_validation.md](sculpt_v07_validation.md). **Nada aqui aprova fabricação.**

## 13. Arquivos produzidos

- `blender/blockout/mascote_sculpt_v07.blend`
- `scripts/sculpt_v07/`: `contours`, `project`, `compare`, `export`, `body`, `build`, `sections`, `interfaces`, `validate_interfaces`, `validate`, `sabotage`, `render` e `sheets`
- `engineering/interfaces/body_interfaces.json` e `engineering/schemas/body_interfaces.schema.json`
- `engineering/measurements/`: `body_contours_2d.csv`, `v07_contour_comparison.csv`, `v07_landmark_comparison.csv` e `v07_objects.csv`
- `engineering/quality/v07_findings_matrix.csv` e `inspection/sculpt_v07/` (cinco pranchas, só com renders do modelo)
- `reports/g2_13_body_contour.md` e `reports/sculpt_v07_validation.md`

Mudanças em arquivos comuns, só para integrar o contrato: `scripts/es03/validate_kit.py` passa a chamar o validador das interfaces, e
`tests/es03/test_kit.py` ganhou um caso. `backlog_g2.json` mudou só na G2-13 e na linha de situação; os documentos gerados não mudaram.

As sobreposições com as referências são privadas e ficaram fora do repositório (UD-014 e RG-009). O SVG oficial não foi usado.

Comandos executados:

```bash
python3 scripts/sculpt_v07/contours.py
V07_OUT=<destino>.blend V07_PHASE=C blender -b blender/blockout/mascote_sculpt_v06.blend --python-exit-code 1 -P scripts/sculpt_v07/build.py
blender -b <arquivo>.blend -P scripts/sculpt_v07/export.py -- <saida>.pkl
python3 scripts/sculpt_v07/compare.py <v6>.pkl <v7>.pkl
python3 scripts/sculpt_v07/interfaces.py <v7>.pkl <commit da geometria>
python3 scripts/sculpt_v07/validate_interfaces.py
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07/validate.py
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07/sabotage.py -- <pasta temporaria>
blender -b <arquivo>.blend -P scripts/sculpt_v07/render.py -- <pasta>
python3 scripts/sculpt_v07/sheets.py <pasta V6> <pasta V7>
python3 scripts/es03/build_docs.py
python3 scripts/es03/validate_kit.py
python3 -m unittest discover -s tests/es03 -v
python3 scripts/check_agent_architecture.py
```

## 14. Commits

`ce34a63` contornos · `2faae20` fase A · `9cbd94d` fase B · `1e88ef1` fase C · `6c53749` contrato, schema e testes ·
`aae2fcb` geometria final · `f906fcb` contrato medido na geometria final ·
o commit que contém este relatório (validação, renders e registros). Sem merge na `main`.

## 15. Pendências

- Aprovação visual da V7 pelo usuário. Depois dela: proteger a V7, congelar ou revisar o contrato e atualizar os achados.
- Rever as duas faixas antigas da cauda em `modeling_constraints.json`.
- `README.md` e `HANDOFF_G2.md` ainda citam a V6 como última versão. Eles não estavam entre os arquivos autorizados.
- C-MOUTH-001 (cor da boca) continua aberto para o G3.
- Só o Blender 4.0.2 foi usado. A CAD-00 usa o 4.3.2; a abertura da V7 nele não foi verificada.

## 16. Recomendações para G2-14, G2-15, G2-16 e G3

- **G2-14:** esculpir músculos, falanges e sulcos sobre a V7 sem mover o contorno; rodar `compare.py` a cada fase e respeitar a faixa reservada nas mangas, bainhas e meiões.
- **G2-15:** gola em cordão, costuras, canelado, cadarços e rebaixos das plaquinhas. O queixo passa a 1,75 mm da camisa: a gola precisa caber nesse vão.
- **G2-16:** acabamento da raiz e textura da cauda. A folga mínima para as pernas é de 8,64 mm; a ponta afina até cerca de 2 mm de diâmetro e pede cupom.
- **G3 (GPT Work):** usar o contrato só como medida provisória. `ankle`, `sock_top`, `arm`, `shorts_waist` e `tail_root` são os candidatos naturais a divisão; `tail_segment` só se a orientação de impressão pedir.
- **O que pode andar em paralelo, regiões proibidas e limitações:** ver o [handoff](../agents/CLAUDE/HANDOFF.md).
- **Mudança de interface:** solicitação, justificativa, impacto, componentes afetados, nova versão do contrato, revalidação e aprovação do usuário, nessa ordem.
