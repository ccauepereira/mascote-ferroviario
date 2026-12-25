<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Detalhes do corpo

Catálogo da tarefa G2-14, lido por `scripts/sculpt_v08/`. Fonte: [body_details.json](../../engineering/specifications/body_details.json). R vem da referência; B é do briefing aprovado (usuário, 25/12/2026).

scripts/sculpt_v08 lê este arquivo. enabled=false ou intensity=0 desliga o detalhe; phase diz em qual das quatro fases ele entra (A mãos, B braços, C pernas, D tronco). Eixos do BLEND (X+ lado direito anatômico, Y+ frente, Z+ cima). As operações descrevem o lado direito; o esquerdo é o espelho. Referencial "arm" e "leg": [z, ângulo em graus em torno do eixo do membro, 0 por fora, 90 à frente, 270 atrás]. "front" e "back": [x, z] projetado na superfície. "xyz": pontos presos à superfície mais próxima.

Para ajustar sem refazer, mude `enabled` ou `intensity` e rode `scripts/sculpt_v08/build.py`. O tamanho medido na malha fica em [reports/sculpt_v08_validation.md](../../reports/sculpt_v08_validation.md).

## Primário: forte, visto de longe

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| R-HAND | Punho fechado com quatro dedos e polegar | HAND | A | Dedos com um quarto da largura do punho, unidos sem arredondar o vão; quatro nós salientes; polegar em duas partes por cima do indicador e do médio; pulso mais fino que a mão. | posição, raio e altura de cada dedo, do polegar e do pulso | sim | 1 | 0.6 | 0.8 | corte pelos dedos com 3 vales; linha dos nós com 4 picos; largura do pulso contra a do punho |
| R-ARM | Massas do braço de fisiculturista | ARM-UPPER | B | Deltoide, bíceps com pico, braquial, tríceps em ferradura, cotovelo com ponta, braquiorradial, flexores e extensores, punho mais estreito. | massas do campo com a suavidade de emenda de cada região | sim | 1 | 0.8 | 1.2 | sulcos entre as massas medidos na malha |
| B22 | Antebraço com flexores e extensores separados | ARM-FOREARM | B | Braquiorradial saltado e um sulco entre cada grupo. | curvas dos sulcos no antebraço | sim | 1 | 0.9 | 1.4 | fundura de cada sulco medida na malha |
| B20 | Três cabeças do deltoide | ARM-SHOULDER | B | As três cabeças descem da manga e convergem na inserção; marcadas de leve também na manga justa. | sulcos em V no braço e na manga | sim | 1 | 0.8 | 1.4 | fundura medida no braço e na camisa |
| B1 | Veias de fisiculturista | ARM-FOREARM | B | Três veias ramificadas e sinuosas em cada antebraço, afinando nas pontas, e uma veia longa com ramo no bíceps. | curvas, altura e largura de cada veia | sim | 1 | 0.6 | 1 | altura e largura de cada veia medidas na malha |
| R-LEG | Joelho e quadríceps de fisiculturista | LEG-KNEE | C | Gota do vasto medial, reto e vasto lateral separados, patela achatada e tendão, sem a esfera da V7. | massas do campo entre a bainha do short e o meião | sim | 1 | 0.8 | 1.2 | contorno e sulcos medidos na malha |
| B27 | Panturrilha em diamante acima do meião | LEG-CALF | C | Duas cabeças da panturrilha separadas, e a fossa atrás do joelho. | massas e curvas atrás da perna | sim | 1 | 0.8 | 1.4 | fundura do sulco do meio medida na malha |

## Secundário: médio

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| B2 | Dobras nos nós e tendões no dorso da mão | HAND | A | Dobra atrás de cada nó e quatro tendões leves no dorso. | curvas no dorso | sim | 1 | 0.5 | 0.8 | altura do tendão e fundura da dobra medidas na malha |
| B30 | Dobras de pele no punho fechado | HAND | A | Pregas curtas na raiz do polegar e no pulso. | curvas na pele | sim | 1 | 0.5 | 0.8 | fundura medida na malha |
| B23 | Bíceps com pico e divisão | ARM-UPPER | B | Divisão leve ao longo do bíceps. | curva sobre o pico | sim | 1 | 0.55 | 1.2 | fundura medida na malha |
| B21 | Tendões do punho | ARM-FOREARM | B | Três tendões na face de dentro do pulso. | curvas no pulso | sim | 1 | 0.5 | 0.9 | altura medida na malha |
| B18 | Dobras de pele no cotovelo | ARM-UPPER | B | Duas pregas curtas acima e abaixo da ponta do cotovelo. | curvas atrás do cotovelo | sim | 1 | 0.5 | 0.9 | fundura medida na malha |
| B4 | Nadadeira do antebraço | ARM-FOREARM | B | Aba triangular atrás e por fora do antebraço, varrida para o cotovelo, robusta para impressão, de ponta arredondada. | direção, base, ponta e espessura da aba | sim | 1 | — | 1.2 | espessura na base e na borda, saliência e distância ao corpo |
| B25 | Joelho musculoso | LEG-KNEE | C | Contorno da patela e do tendão. | curvas em torno da patela | sim | 1 | 0.6 | 1 | fundura medida na malha |
| B26 | Quadríceps separado abaixo do short | LEG-THIGH | C | Sulcos entre o reto e os vastos. Feita pelos volumes das cabeças: um sulco cairia na faixa de 3 mm junto da bainha do short, reservada à interface. | curvas na coxa | sim | 1 | — | — | Volumes visíveis abaixo da bainha; sem curva de sulco para medir. |
| R-TORSO | Peito e costas sob a camisa | TORSO-CHEST | D | Peitorais marcados embaixo e costas com menos músculo que na V7. | volume das escápulas, dorsais e sulco da coluna | sim | 1 | 0.55 | 2 | perfil e vista de costas contra a V7.2 |

## Terciário: leve, só de perto

| ID | Detalhe | Região | Fase | Descrição | Parâmetro | Ligado | Intensidade | Relevo alvo (mm) | Largura alvo (mm) | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|
| B28 | Faixa lateral da coxa | LEG-THIGH | C | Sulco ao longo da lateral. | curva na lateral | sim | 1 | 0.6 | 1.6 | fundura medida na malha |
| B29 | Veias na panturrilha | LEG-CALF | C | Duas veias curtas e sinuosas. | curvas atrás da perna | sim | 1 | 0.55 | 1 | altura medida na malha |
| B15 | Gomos do abdômen | TORSO-CHEST | D | Linha do meio e dois vincos de cada lado, suaves. | curvas na camisa | sim | 1 | 0.55 | 1.8 | fundura medida na malha |
| B16 | Trapézio e clavícula na gola | TORSO-CHEST | D | Clavícula em relevo raso abaixo da gola e contorno do trapézio nas costas. | curvas na camisa | sim | 1 | 0.55 | 2 | altura medida na malha |
| B17 | Escápulas e dorsais na camisa | TORSO-CHEST | D | Contorno suave das escápulas e da borda dos dorsais. | curvas nas costas | sim | 1 | 0.55 | 2.6 | fundura medida na malha |
