<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Detalhes do rosto e do pescoço

Catálogo da tarefa G2-12, lido por `scripts/sculpt_v06/`. Fonte: [face_details.json](../../engineering/specifications/face_details.json). R vem da referência; P é proposta aprovada (usuário, 24/12/2026).

scripts/sculpt_v06 lê este arquivo. enabled=false ou intensity=0 desliga a camada; phase escolhe em qual das três fases ela entra. Sistema da cabeça: eixos do BLEND antes da inclinação (P29); X é o módulo, os dois lados são espelhados, exceto P6 e P7. space=neck usa os eixos do BLEND.

Para ajustar sem refazer, mude `enabled` ou `intensity` e rode `scripts/sculpt_v06/build.py`. O tamanho medido na malha fica em [reports/sculpt_v06_validation.md](../../reports/sculpt_v06_validation.md).

## Primário: forte, visto de longe

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| R-EYE | Olho fundo sob a pálpebra | HEAD-EYE | A | Pálpebra de cima corta o terço superior da íris na diagonal; olho fundo na órbita; íris grande olhando para a frente. | centro do globo, planos das pálpebras e raio da íris | sim | 1 | 0.5 | 3.8 | cobertura da íris e recuo do olho em relação ao supercílio, em mapa ortográfico |
| R-BROW | Marquise do supercílio | HEAD-BROW | A | Placa grossa sobre o olho, ponta de dentro baixa e a de fora subindo para a têmpora; fenda entre os supercílios; sulco no meio da testa até a nadadeira; ruga acima do supercílio. | eixo e raio da placa; sulco mediano e ruga | sim | 1 | 0.6 | 1.2 | supercílio pelo menos 2 mm à frente do olho, de perfil; ângulo em relação à horizontal |
| R-SNOUT | Bulbo, asas e sulco do focinho | HEAD-SNOUT | B | Bulbo com asas de narina; narinas pequenas embaixo da ponta; sulco entre focinho e bochecha, do canto do olho até a boca. | asa, narina e caminho do sulco | sim | 1 | 0.6 | 1.4 | largura do focinho sobre a do rosto; profundidade do sulco |
| R-SMILE | Dobras do sorriso | HEAD-JAW | B | Rolo da bochecha até o canto da boca; duas dobras largas e curvas atrás do canto; borda fina do lábio; vinco sob o lábio de baixo; queixo redondo. | caminhos das dobras e raio da borda do lábio | sim | 1 | 0.7 | 1.5 | profundidade e largura das dobras na malha |
| R-TEETH | Dentes densos | HEAD-TEETH | B | 14 em cima, triangulares, e 12 embaixo, de ponta mais cheia, com as bases quase encostando; faixa fina de gengiva. | meia base, meia espessura e altura de cada dente; perfil | sim | 1 | — | 0.9 | largura a 1 mm da ponta, raiz na gengiva e folga entre vizinhos |
| R-NECK | Pescoço separado da cabeça | NECK | A | Pescoço largo descendo reto até a gola; curva para dentro sob o queixo; dobras verticais nas laterais; visível dos lados da mandíbula. | caminho do sulco mandíbula–pescoço e dobras verticais | sim | 1 | 0.7 | 1.6 | ângulo entre mandíbula e pescoço, de perfil; largura visível do pescoço, de frente |
| P4 | Pálpebra de baixo grossa | HEAD-EYE | B | Aro grosso da pálpebra de baixo com bolsa (membrana nictitante). | raio e afastamento da bolsa | sim | 1 | 0.6 | 1.4 | relevo da bolsa em relação ao sulco vizinho |
| P6 | Sorriso de canto | HEAD-MOUTH | B | O canto da boca sobe do lado direito anatômico (X+). | elevação do canto | sim | 1 | 1.2 | — | diferença de altura entre os dois cantos |
| P7 | Supercílio direito mais baixo | HEAD-BROW | B | Supercílio do lado X+ um pouco mais baixo, apertando o olho. | descida do supercílio | sim | 1 | 0.8 | — | diferença de altura entre os supercílios |
| P19 | Rugas entre os supercílios | HEAD-BROW | B | Duas rugas verticais entre os supercílios. | caminhos | sim | 0.9 | 0.6 | 1.1 | profundidade na malha |
| P23 | Presas | HEAD-TEETH | B | Par central de cima mais longo; dentes levemente para dentro. | alongamento do par central e inclinação | sim | 1 | 0.6 | — | par central mais longo que o vizinho; inclinação para dentro |
| P24 | Maçãs do rosto | HEAD-CRANIUM | A | Maçãs cheias, empurradas pelo sorriso, em arco por cima do canto da boca. | eixo e raio do rolo da bochecha | sim | 1 | 0.8 | 4 | relevo de frente e de três quartos |
| P29 | Cabeça inclinada | HEAD-CRANIUM | A | Cabeça 8° para baixo, olhando por baixo dos supercílios. | ângulo e eixo de giro (y, z) | sim | 1 | — | — | ângulo medido entre a V5 e a V6 |
| P30 | Bochecha sob o olho | HEAD-EYE | B | Bochecha empurra a pálpebra de baixo no sorriso. | elevação da pálpebra de baixo | sim | 1 | 0.5 | — | altura da pálpebra de baixo sobre a íris |

## Secundário: médio

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| P5 | Sulcos labiais | HEAD-MOUTH | B | Dois sulcos curtos no canto da boca. | caminhos dos sulcos | sim | 0.8 | 0.5 | 1.1 | profundidade na malha |
| P8 | Rugas de rosnado | HEAD-SNOUT | B | Duas rugas horizontais no alto do focinho. | caminhos no plano superior | sim | 0.8 | 0.5 | 1.1 | profundidade na malha |
| P10 | Masseter saltado | HEAD-JAW | A | Volume do masseter no canto do rosto. | elipsoide do masseter | sim | 0.8 | 0.6 | 6 | volume visível de três quartos |
| P11 | Pescoço de touro | NECK | A | Músculos marcados dos lados do pescoço, do ângulo da mandíbula à gola. | cordões musculares | sim | 0.8 | 0.7 | 3.5 | relevo dos cordões |
| P12 | Ponta da língua | HEAD-MOUTH | B | Ponta da língua aparecendo entre os dentes de baixo. | altura e avanço da ponta | sim | 0.8 | — | 3 | língua acima da base dos dentes, sem tocá-los |
| P15 | Ponte com plano superior | HEAD-SNOUT | A | Ponte do focinho com plano superior achatado e quina suave. | altura do plano e suavidade da quina | sim | 0.8 | 0.6 | 5 | planura do topo da ponte |
| P17 | Ângulo da mandíbula | HEAD-JAW | A | Ângulo da mandíbula marcado. | elipsoide do ângulo | sim | 0.8 | 0.6 | 5 | ângulo visível de três quartos |
| P18 | Pés de galinha | HEAD-EYE | B | Dois vincos no canto de fora do olho. | caminhos | sim | 0.8 | 0.5 | 1 | profundidade na malha |
| P21 | Onda no lábio de cima | HEAD-MOUTH | B | Onda leve do lábio de cima sobre os dentes da frente. | amplitude | sim | 0.8 | 0.5 | 6 | variação de altura da borda do lábio |
| P22 | Gengiva recortada | HEAD-MOUTH | B | Gengiva sobe no meio do dente e desce entre os vizinhos. | amplitude do recorte | sim | 0.8 | 0.5 | 2 | variação de altura da gengiva |
| P26 | Trapézio | NECK | A | Trapézio subindo da gola até a nuca. | eixo e raio do músculo | sim | 0.8 | 0.7 | 6 | relevo de costas |
| P28 | Narinas dilatadas | HEAD-SNOUT | B | Narinas mais abertas, com aro. | aumento da abertura e raio do aro | sim | 0.8 | 0.5 | 1 | largura da abertura e relevo do aro |

## Terciário: leve, só de perto

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| P2 | Poros sensoriais | HEAD-SNOUT | C | Cinco covinhas por lado, embaixo e na lateral do focinho. | posições, raio e profundidade | sim | 0.8 | 0.5 | 0.9 | diâmetro de pelo menos 0,8 mm e 0,5 mm de profundidade |
| P3 | Cinco fendas branquiais | NECK | C | Fendas curvas e suaves atrás das dobras do sorriso, a da frente mais alta. | caminhos, profundidade e largura | sim | 0.75 | 0.5 | 1.3 | pelo menos 0,5 mm de profundidade em cada fenda |
| P9 | Covinha no queixo | HEAD-JAW | B | Covinha rasa no meio do queixo. | posição e raio | sim | 0.7 | 0.5 | 1.6 | profundidade na malha |
| P13 | Linha lateral | HEAD-CRANIUM | C | Sulco fino de trás do olho até a nuca. | caminho | sim | 0.7 | 0.5 | 1 | profundidade na malha |
| P14 | Espiráculo | HEAD-CRANIUM | C | Covinha atrás do olho. | posição e raio | sim | 0.7 | 0.5 | 1.4 | profundidade na malha |
| P16 | Nadadeira com nervuras | HEAD-FIN | C | Borda de ataque mais grossa e três nervuras largas. | espessura da borda e nervuras | sim | 0.7 | 0.5 | 2.2 | pelo menos 2,6 mm a 1 mm da borda |
| P20 | Brilho do olho | HEAD-EYE | C | Ponto em relevo na íris. | raio e altura | sim | 0.8 | 0.5 | 0.9 | diâmetro de pelo menos 0,8 mm |
| P25 | Dobras da garganta | NECK | C | Duas dobras horizontais na garganta, sob a mandíbula. | caminhos | sim | 0.7 | 0.5 | 1.2 | profundidade na malha |
| P27 | Pele sobre a gola | NECK | C | Pele do pescoço dobrando de leve sobre a gola. | raio e altura do rolo | sim | 0.8 | 0.5 | 1.8 | rolo acima da gola sem tocar a camisa |

## Zona de cor

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 | Barriga branca | NECK | C | Queixo e garganta em material separado, com borda leve; a cor final fica para o G3. | contorno da zona e degrau da borda | sim | 0.8 | 0.5 | 1 | zona contínua e simétrica, com material próprio |

## Assimetria proposital

P6, P7: só no lado direito anatômico (X+), registrada como `by_design`. O resto da cabeça é simétrico.

## Medidas de expressão

Leituras da referência, sem calibração. A tolerância é a que o validador cobra.

| ID | Medida | Referência | Vista | Valor | Unidade | Tolerância | Mínimo | Eixos |
|---|---|---|---|---|---|---|---|---|
| EXP-IRIS-COVER | Íris coberta pela pálpebra de cima | REF-002 | front | 0.28 | fração | ±0.10 | — | cabeça |
| EXP-BROW-LEAD | Supercílio à frente do olho, de perfil | REF-003 | side_left | 7.61 | mm | ±3 | 2 | cabeça |
| EXP-BROW-ANGLE | Inclinação da borda do supercílio | REF-002 | front | 40.48 | ° | ±10 | — | cabeça |
| EXP-CORNER-EYE | Canto da boca abaixo do centro da íris | REF-002 | front | 6.14 | mm | ±1.5 | — | cabeça |
| EXP-CORNER-SNOUT | Canto da boca abaixo do centro da ponta do focinho | REF-002 | front | 0.66 | mm | ±1.5 | — | cabeça |
| EXP-SNOUT-FACE | Largura do focinho ÷ largura do rosto | REF-002 | front | 0.39 | razão | ±0.06 | — | cabeça |
| EXP-MOUTH-OPEN | Abertura da boca, altura ÷ largura | REF-002 | front | 0.35 | razão | ±0.06 | — | cabeça |
| EXP-TOOTH-GAP | Espaço entre dentes ÷ largura do dente | REF-002 | front | 0.09 | razão | ±0.10 | — | cabeça |
| EXP-JAW-NECK | Ângulo entre a mandíbula, por baixo, e o pescoço | REF-003 | side_left | 98.12 | ° | ±25 | — | pose final |
| EXP-NECK-SIDE | Pescoço visível de cada lado da mandíbula | REF-002 | front | 4.89 | mm | ±2 | — | pose final |
