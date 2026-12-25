# G3 · Geometria de produção (G3-02 a G3-06)

**Situação:** todas as verificações passaram; substituída pela g3_v02, [aprovada pelo usuário em 25/12/2026](g3_07_08.md). Feita da V9.1 e da PARTS-01, que não mudaram. Especificação: [G3-01](../docs/g3/G3-01_LISTA_DE_PECAS.md).

- **Peças:** 27 mais 12 pinos soltos e 3 cupons. Todas fechadas, até 4 cores, maior lado 145,1 mm.
- **Aparência:** 228258 pontos à vista comparados com a V9.1 em 14 direções. Desvio de 0,000 mm (até 0,0005) em todos, menos 5, que ficam entre 0,001 e 0,003 mm. 449 pontos caem na folga de 0,1 mm das juntas.
- **Montagem virtual:** nenhuma interferência em 90 pares de peças vizinhas.
- **Furos:** folga medida igual à pedida (0,4 mm); menor parede 1,30 mm (pino_base_D_calcanhar em base_corpo).
- **Massa estimada:** 228,0 g (mascote 170,4, pinos 14,1, base 43,5), sem suporte nem purga. É **estimativa** (parede de 1,2 mm, miolo de 15 %, PLA 1,24 g/cm³), não fatiamento nem pesagem.
- **Tombamento:** 29,8° para frente, o lado mais fraco. Centro de massa a 87,7 mm da mesa e a 50,2 mm da borda de apoio.

![Vista explodida](../inspection/g3_v01/explodida.jpg)

![V9.1 e G3 montado](../inspection/g3_v01/montada_frente_e_costas.jpg)

Mais: [três quartos](../inspection/g3_v01/montada_tres_quartos.jpg) · [boca e escudo de perto](../inspection/g3_v01/montada_boca_e_escudo.jpg).

## Peças

| Peça | Cores | Volume (mm³) | Massa estimada (g) | Caixa (mm) |
| --- | --- | ---: | ---: | --- |
| arcada_inferior | branco, vermelho-escuro | 284 | 0,35 | 24,8 × 12,7 × 14,7 |
| arcada_superior | branco, vermelho-escuro | 338 | 0,42 | 28,2 × 19,8 × 14,9 |
| base_corpo | preto | 20675 | 25,64 | 145,1 × 135,5 × 10,8 |
| base_topo | branco, preto, vermelho | 14369 | 17,82 | 145,1 × 135,5 × 1,2 |
| braco_D | cinza | 13426 | 8,34 | 25,3 × 38,0 × 53,6 |
| braco_E | cinza | 13426 | 8,34 | 25,3 × 38,0 × 53,6 |
| cabeca | cinza | 35386 | 19,79 | 40,9 × 64,1 × 53,0 |
| chuteira_D | preto | 7154 | 5,51 | 26,3 × 38,9 × 21,4 |
| chuteira_E | preto | 7154 | 5,51 | 26,3 × 38,9 × 21,4 |
| cupom_AD5X | qualquer | 7416 | 9,20 | 60,0 × 61,0 × 10,0 |
| cupom_Ender-3_V3 | qualquer | 7404 | 9,18 | 60,0 × 61,0 × 10,0 |
| cupom_SPARKX_i7 | qualquer | 7406 | 9,18 | 60,0 × 61,0 × 10,0 |
| garganta | vermelho-escuro | 1798 | 1,71 | 17,8 × 8,8 × 16,6 |
| lingua | vermelho-escuro | 528 | 0,65 | 13,6 × 17,1 × 6,1 |
| meiao_D | branco, preto, vermelho | 7391 | 9,16 | 24,0 × 26,4 × 28,4 |
| meiao_E | branco, preto, vermelho | 7391 | 9,16 | 24,0 × 26,4 × 28,4 |
| olho_D | branco | 62 | 0,08 | 7,2 × 5,7 × 4,5 |
| olho_E | branco | 67 | 0,08 | 7,2 × 5,7 × 4,3 |
| perna_D | cinza | 3944 | 3,55 | 23,4 × 27,3 × 16,4 |
| perna_E | cinza | 3944 | 3,55 | 23,4 × 27,3 × 16,4 |
| plaquinha_peito | branco, dourado, preto, vermelho | 667 | 0,83 | 21,5 × 5,1 × 25,5 |
| plaquinha_short | branco, dourado, preto, vermelho | 111 | 0,14 | 8,4 × 6,3 × 11,8 |
| punho_D | branco, preto, vermelho | 1940 | 2,41 | 17,4 × 30,5 × 12,8 |
| punho_E | branco, preto, vermelho | 1940 | 2,41 | 17,4 × 30,5 × 12,8 |
| short | branco | 57302 | 23,97 | 62,1 × 42,8 × 38,5 |
| tronco_1_barra | branco | 11737 | 7,61 | 45,7 × 41,1 × 10,4 |
| tronco_2_faixa_preta | preto | 11932 | 8,21 | 52,2 × 43,1 × 8,4 |
| tronco_3_meio | branco | 10213 | 8,33 | 59,0 × 45,8 × 7,0 |
| tronco_4_faixa_vermelha | vermelho | 20200 | 12,59 | 60,2 × 51,1 × 20,6 |
| tronco_5_peito | branco | 65916 | 27,67 | 90,0 × 52,2 × 31,8 |

## Catálogo de juntas

Folga dos pinos: parâmetro único em `scripts/g3/joints.py` (0,4 mm no diâmetro). **Hipótese até o teste dos cupons.**

| Pino | Lado × comprimento (mm) | Une | Menor parede (mm) |
| --- | --- | --- | ---: |
| pino_central | 10 × 48,7 | short, tronco_1_barra, tronco_2_faixa_preta, tronco_3_meio, tronco_4_faixa_vermelha, tronco_5_peito | 9,76 |
| pino_pescoco | 8 × 22,7 | tronco_5_peito, cabeca | 1,80 |
| pino_ombro_D | 8 × 23,2 | braco_D, punho_D, tronco_5_peito | 1,38 |
| pino_perna_D | 8 × 33,5 | meiao_D, perna_D, short | 2,75 |
| pino_tornozelo_D | 5 × 14,7 | chuteira_D, meiao_D | 2,98 |
| pino_base_D_calcanhar | 5 × 13,2 | base_corpo, base_topo, chuteira_D | 1,30 |
| pino_base_D_antepé | 5 × 13,2 | base_corpo, base_topo, chuteira_D | 1,30 |
| pino_ombro_E | 8 × 23,2 | braco_E, punho_E, tronco_5_peito | 1,38 |
| pino_perna_E | 8 × 33,5 | meiao_E, perna_E, short | 2,75 |
| pino_tornozelo_E | 5 × 14,7 | chuteira_E, meiao_E | 2,98 |
| pino_base_E_calcanhar | 5 × 13,2 | base_corpo, base_topo, chuteira_E | 1,30 |
| pino_base_E_antepé | 5 × 13,2 | base_corpo, base_topo, chuteira_E | 1,30 |

| Junta por contorno (folga 0,1 mm por lado) | Tipo |
| --- | --- |
| garganta → cabeca | encaixe reto por baixo, folga por contorno |
| arcada_superior → cabeca | trilho embutido na gengiva, entra de baixo para cima |
| arcada_inferior → cabeca | trilho embutido na gengiva, entra de cima para baixo |
| lingua → cabeca | apoio colado no assoalho da boca |
| olho_D → cabeca | encaixe pela frente, na direção do olhar |
| olho_E → cabeca | encaixe pela frente, na direção do olhar |
| plaquinha_peito → tronco_4_faixa_vermelha | rebaixo de fundo plano com o mesmo contorno |
| plaquinha_peito → tronco_5_peito | estrelas em rebaixos de fundo plano |
| plaquinha_short → short | rebaixo de fundo plano com o mesmo contorno |
| base_topo → base_corpo | apoio plano sobre a parede e as nervuras |
| solas → base_topo | assento de 0,6 mm com a folga por contorno |
| tornozelo do meião → boca da chuteira | encaixe, só na parte escondida |

As demais faces de junta são coincidentes (folga zero) e coladas; a posição vem dos pinos. Ordem e conferência: [roteiro da montagem a seco](../docs/g3/ROTEIRO_MONTAGEM_A_SECO.md).

## Encaixe

Cada junta do corpo recua em linha reta sem atravessar a vizinha. Na boca, uma busca de movimentos achou a saída de cada módulo pela frente:

| Módulo | Encosto local a vencer |
| --- | --- |
| arcada_superior | até 0,15 mm |
| arcada_inferior | até 0,30 mm |
| lingua | até 0,15 mm |
| olho_D | até 0,15 mm |
| olho_E | até 0,15 mm |

No corpo, o maior encosto é 0,27 mm (plaquinha_peito em tronco_5_peito).

## Expressão (medidas da G2-12)

| Medida | V9.1 | G3 montado |
| --- | ---: | ---: |
| Íris coberta pela pálpebra de cima (fração) | 0,35 | 0,35 |
| Supercílio à frente do olho, de perfil (mm) | 7,14 | 7,14 |
| Inclinação da borda do supercílio (°) | 32,20 | 32,72 |
| Canto da boca abaixo do centro da íris (mm) | 5,78 | 5,78 |
| Canto da boca abaixo do centro da ponta do focinho (mm) | -0,60 | -0,60 |
| Largura do focinho ÷ largura do rosto (razão) | 0,45 | 0,45 |
| Abertura da boca, altura ÷ largura (razão) | 0,22 | 0,22 |
| Espaço entre dentes ÷ largura do dente (razão) | 0,37 | 0,37 |
| Ângulo entre a mandíbula, por baixo, e o pescoço (°) | 83,64 | 83,64 |
| Pescoço visível de cada lado da mandíbula (mm) | 3,86 | 3,86 |

As duas colunas usam o mesmo método, com a gengiva somada à cabeça e só o dente visível. Por isso podem diferir das tabelas da V6.

## Sabotagem

| Erro plantado | Recusado | Motivo dado |
| --- | --- | --- |
| interferencia | sim | braco_D × punho_D: entra 0.38 mm em [35.2, 3.8, 127.5] |
| aberta | sim | base_corpo (preto): 3 arestas abertas, 3 com mais de duas faces |
| parede | sim | pino_base_D_calcanhar em base_corpo: parede de 0.70 mm |
| folga | sim | pino_base_D_calcanhar em base_corpo: folga medida 0.20 a 0.20 mm, pedida 0.4 |
| montagem | sim | meiao_D em chuteira_D: ao recuar 5 mm atravessa 1.15 mm |

As mesmas peças, sem o erro, passam na mesma verificação.

## Diferenças em relação à G3-01

1. **Boca (D7):** um módulo único não passa pela abertura de cerca de 9 mm. Ficou em quatro peças: garganta (por baixo), arcada de cima e de baixo (gengiva vermelho-escura com os dentes brancos, duas cores) e língua. Só o fundo da boca passa a vermelho-escuro; céu, assoalho e bochechas continuam cinza, como na V9.1.
2. **Assento das solas:** o topo da base tem 1,2 mm, e 0,6 mm só embaixo das solas, onde fica colado ao teto do corpo e atravessado pelos pinos.
3. **Teto do corpo da base:** tem 1,2 mm e janelas de 8 mm longe das solas e das nervuras, para caber nos 45 g. A placa vence cada vão; a rigidez só se confirma apertando a peça impressa.

## Avisos

- **Escudo do short:** as letras têm traço de 0,30 mm, abaixo do bico de 0,4 mm. Devem sair ilegíveis; o tamanho não mudou, como pede a G3-01.
- **Dentes e gengivas:** peças de 2 mm em duas cores, frágeis e com muita troca. Vale testar cedo na AD5X.
- **Escudo do clube:** os STLs da base e das plaquinhas e o BLEND da base ficam só neste computador, fora do git. As plaquinhas estão no BLEND do G3, como já estavam na V9.1.
- **Não feito aqui:** fatiamento, suporte, purga (G3-07) e teste físico (G4).

## Refazer

`scripts/g3/run.sh construir`, `conferir`, `sabotar`, `gravar` e depois `scripts/g3/report.py`. Cada Blender roda com limite de 2 GB.
