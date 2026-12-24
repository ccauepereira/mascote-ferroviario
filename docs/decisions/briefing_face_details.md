# Briefing aprovado: expressão e detalhes do rosto e pescoço (G2-12)

Entrada para a G2-12, aprovada pelo usuário em 24/12/2026 (UD-002 a UD-006). A tarefa converte este briefing em `engineering/specifications/face_details.json`, que passa a ser a fonte; este arquivo fica como registro do que foi pedido.

## Diagnóstico da V5

- O contorno de frente e de perfil já bate com a referência: preservar.
- O modelo está "gordo": transições largas entre massas, sem quinas.
- Olhos são contas inteiras saltadas (cara de susto); de perfil, passam da frente do supercílio.
- Supercílios perderam massa: falta a marquise sobre o olho.
- Sem curva sob o queixo; a cabeça "pousa" na gola sem pescoço visível dos lados.
- Dobras de sorriso que a V4 tinha foram alisadas; brânquias quase invisíveis.
- Dentes maiores, mas separados como estacas; lábio de baixo em rolo grosso.

## Camada R (da referência)

- R-EYE: pálpebra de cima cortando o terço superior da íris na diagonal; olho fundo; aro grosso da pálpebra de baixo com bolsa; íris grande olhando para a frente.
- R-BROW: marquise grossa sobre o olho; fenda funda entre os supercílios; sulco no meio da testa até a nadadeira; ponta de dentro baixa e a de fora subindo para a têmpora; ruga acima do supercílio.
- R-SNOUT: bulbo com asas de narina; narinas pequenas embaixo da ponta; sulco entre focinho e bochecha.
- R-SMILE: dobra do nariz ao canto da boca; 2 a 3 dobras curvas no canto da boca; cantos altos; borda fina do lábio; vinco sob o lábio de baixo; queixo redondo.
- R-TEETH: densos, com bases quase encostando; uns 14 em cima, triangulares, e 12 embaixo, de ponta mais cheia; faixa fina de gengiva.
- R-NECK: largo, descendo reto até a gola; curva para dentro sob o queixo; dobras verticais nas laterais; dobras de garganta; pescoço visível dos lados da mandíbula.

## Camada P (propostas aprovadas)

P1 barriga branca no queixo e na garganta (zona de cor) · P2 poros no focinho · P3 cinco fendas branquiais suaves · P4 pálpebra de baixo grossa · P5 sulcos labiais · P6 sorriso de canto (X+) · P7 supercílio X+ mais baixo · P8 rugas de rosnado · P9 covinha no queixo · P10 masseter saltado · P11 pescoço de touro · P12 ponta da língua · P13 linha lateral · P14 espiráculo · P15 ponte do focinho com quina · P16 nadadeira com borda grossa e nervuras · P17 ângulo da mandíbula marcado · P18 pés de galinha · P19 duas rugas entre os supercílios · P20 brilho do olho · P21 lábio de cima com onda · P22 gengiva recortada · P23 presas centrais · P24 maçãs do rosto cheias · P25 dobras na garganta · P26 trapézio até a nuca · P27 pele dobrando sobre a gola · P28 narinas dilatadas · P29 cabeça inclinada 8° · P30 bochecha apertando a pálpebra de baixo.

## Hierarquia de contraste

- Primário: R-EYE, P4, P30, R-BROW, P19, P7, R-SMILE, P6, P24, R-TEETH, P23.
- Secundário: P8, P10, P15, P17, P18, P21, P22, P28, P11, P26, P12.
- Terciário: P2, P3, P13, P14, P16, P20, P25, P27. P1 é zona de cor.

## Regras

- Relevo de pelo menos 0,5 mm e largura de pelo menos 0,8 mm; dentes com 0,9 mm a 1 mm da ponta; poros com 0,8 mm de diâmetro.
- Fora: textura de pele, serrilhado nos dentes, cicatriz.
- A íris e a pupila serão pintadas à mão de preto (UD-018): a borda da íris precisa de um degrau ou sulco nítido de pelo menos 0,3 mm para guiar o pincel. O branco do olho sai impresso.
- Fases: A (pose e estrutura), B (expressão), C (pele fina e cor), com renders entre elas.
