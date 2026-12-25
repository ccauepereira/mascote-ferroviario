# Manual do operador · Mascote G3 v02

Para quem vai imprimir e montar. Direita e esquerda são **do mascote**: a direita dele é a esquerda de quem olha de frente.

**Arquivo:** `mascote_g3_mestre.3mf`, um só para tudo. Ele tem o escudo do clube: não publique e não mande para grupos abertos.

> **Atenção:** o arquivo foi montado e conferido por programa, mas ainda **não foi aberto num fatiador**. Nada foi impresso. Se algo abrir diferente do que está aqui, pare e avise.

## 1. Abrir o arquivo

1. **AD5X:** abra no Orca-Flashforge como **projeto** (não como "só geometria"). O perfil salvo é o da AD5X: bico 0,4 mm, camada de 0,16 mm.
2. Confira: **13 mesas**, cada uma com a máquina no nome.
3. Confira as 6 cores: 1 branco, 2 preto, 3 vermelho, 4 cinza, 5 dourado, 6 vermelho-escuro.
4. **Ender-3 V3 e SPARKX i7:** abra o mesmo arquivo no Creality Print e troque a impressora. O perfil não passa de uma máquina para a outra: escolha o perfil da máquina e confira a tabela abaixo antes de fatiar.

| Ajuste | Valor em todas as máquinas |
| --- | --- |
| Camada | 0,16 mm |
| Paredes | 2; nas peças com furo de pino, 3 (já marcado peça por peça) |
| Preenchimento | 15% gyroid |
| Suporte | árvore automática, só nas peças marcadas |
| Purga | jogar no suporte |

Não gire as peças: a posição de cada uma foi escolhida para gastar menos suporte.

## 2. Primeiro: cupons e cubo de purga

**Não imprima o mascote antes desta parte.**

### Cupons de folga (mesas 1, 2 e 3)

Um por máquina. Cada cupom é uma régua com 12 furos e três pinos: 5, 8 e 10 mm.

1. Espere esfriar e limpe só a rebarba solta.
2. Passe cada pino pelos quatro furos da linha dele. A folga está gravada ao lado: 0,2 · 0,3 · 0,4 · 0,5 mm.
3. Anote o **menor** furo em que o pino entra com a mão e não balança.

| Máquina | Pino 5 | Pino 8 | Pino 10 |
| --- | --- | --- | --- |
| Ender-3 V3 | | | |
| SPARKX i7 | | | |
| AD5X | | | |

- **Tudo em 0,4:** pode seguir.
- **Deu outro número:** pare e mande a tabela. O furo é refeito no computador com um número só. Não resolva escalando a peça.

### Cubo de purga (AD5X)

**O cubo não está no arquivo**, porque não está no repositório do projeto. Use o seu, com pelo menos duas cores (branco e preto mostram melhor a mancha).

1. No fatiador, anote as **gramas de purga** e o **número de trocas de cor**.
2. Pese à parte o cubo e tudo que saiu de purga (torre e sobras).
3. Divida o peso da purga pelo número de trocas: são as **gramas por troca**.
4. Olhe o branco logo depois do preto. Se está limpo, repita com o multiplicador de purga menor: 1,0, depois 0,6, depois 0,3.
5. Fique com o **menor multiplicador sem mancha** e use nas mesas 10 a 13.

| Multiplicador | Peso do cubo (g) | Purga (g) | Trocas | g por troca | Branco limpo? |
| ---: | --- | --- | --- | --- | --- |
| 1,0 | | | | | |
| 0,6 | | | | | |
| 0,3 | | | | | |

## 3. Mesa por mesa

![As mesas do arquivo, vistas de cima](../../inspection/g3_v02/mesas.jpg)

Em cada mesa, anote o que o fatiador mostrar e o que a balança der. O teto é 300 g para tudo, com alvo de 280 g.

| Mesa | Peça (g) | Suporte (g) | Purga (g) | Tempo | Peso real (g) |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |
| 13 | | | | | |

### Mesa 1 - cupom de folga - Ender-3 V3

**Máquina:** Ender-3 V3 · **Cor:** qualquer uma

Qualquer cor.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| — | `cupom_Ender-3_V3_qualquer_cor` | qualquer | 2 | não | 61,0 × 60,0 × 10,0 |

### Mesa 2 - cupom de folga - SPARKX i7

**Máquina:** SPARKX i7 · **Cor:** qualquer uma

Qualquer cor.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| — | `cupom_SPARKX_i7_qualquer_cor` | qualquer | 2 | não | 61,0 × 60,0 × 10,0 |

### Mesa 3 - cupom de folga - AD5X

**Máquina:** AD5X · **Cor:** qualquer uma

Qualquer cor. Imprima o cubo de purga logo depois.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| — | `cupom_AD5X_qualquer_cor` | qualquer | 2 | não | 61,0 × 60,0 × 10,0 |

### Mesa 4 - cinza - Ender-3 V3

**Máquina:** Ender-3 V3 · **Cor:** cinza

Os braços ficam em pé, com a mão na mesa. A cabeça é a peça com mais suporte: tire o suporte da boca com pinça, sem forçar os lábios.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 1 | `cabeca_cinza` | cinza | 3 | sim | 63,7 × 40,7 × 53,0 |
| 15 | `braco_D_cinza` | cinza | 3 | sim | 45,0 × 26,2 × 51,3 |
| 16 | `braco_E_cinza` | cinza | 3 | sim | 45,0 × 26,2 × 51,3 |
| 18 | `perna_D_cinza` | cinza | 3 | sim | 25,9 × 21,9 × 15,2 |
| 19 | `perna_E_cinza` | cinza | 3 | sim | 25,9 × 21,9 × 15,2 |

### Mesa 5 - branco - Ender-3 V3

**Máquina:** Ender-3 V3 · **Cor:** branco

O short fica de cabeça para baixo, com o cós na mesa.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 8 | `tronco_5_peito_branco` | branco | 3 | sim | 90,0 × 52,2 × 31,8 |
| 17 | `short_branco` | branco | 3 | sim | 62,1 × 42,8 × 38,5 |

### Mesa 6 - preto - Ender-3 V3

**Máquina:** Ender-3 V3 · **Cor:** preto

O corpo da base fica de cabeça para baixo. Não ponha suporte dentro dele. Os 12 pinos vão deitados e podem ser de qualquer cor.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 27 | `base_corpo_preto` | preto | 3 | não | 145,1 × 135,5 × 10,8 |
| P1 | `pino_central_qualquer_cor` | qualquer | 3 | não | 48,7 × 10,0 × 10,0 |
| P2 | `pino_pescoco_qualquer_cor` | qualquer | 3 | não | 22,7 × 8,0 × 8,0 |
| P3 | `pino_ombro_D_qualquer_cor` | qualquer | 3 | não | 23,3 × 8,3 × 8,0 |
| P3 | `pino_ombro_E_qualquer_cor` | qualquer | 3 | não | 23,3 × 8,3 × 8,0 |
| P4 | `pino_perna_D_qualquer_cor` | qualquer | 3 | não | 33,6 × 8,5 × 8,0 |
| P4 | `pino_perna_E_qualquer_cor` | qualquer | 3 | não | 33,6 × 8,5 × 8,0 |
| P5 | `pino_tornozelo_D_qualquer_cor` | qualquer | 3 | não | 14,7 × 5,0 × 5,0 |
| P5 | `pino_tornozelo_E_qualquer_cor` | qualquer | 3 | não | 14,7 × 5,0 × 5,0 |
| P6 | `pino_base_D_calcanhar_qualquer_cor` | qualquer | 3 | não | 13,2 × 5,0 × 5,0 |
| P6 | `pino_base_D_antepe_qualquer_cor` | qualquer | 3 | não | 13,2 × 5,0 × 5,0 |
| P6 | `pino_base_E_calcanhar_qualquer_cor` | qualquer | 3 | não | 13,2 × 5,0 × 5,0 |
| P6 | `pino_base_E_antepe_qualquer_cor` | qualquer | 3 | não | 13,2 × 5,0 × 5,0 |

### Mesa 7 - branco - SPARKX i7

**Máquina:** SPARKX i7 · **Cor:** branco

A barra (12) fica virada, com a face lisa na mesa.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 12 | `tronco_1_barra_branco` | branco | 3 | não | 45,7 × 41,1 × 10,4 |
| 10 | `tronco_3_meio_branco` | branco | 3 | sim | 59,0 × 45,8 × 7,0 |

### Mesa 8 - preto - SPARKX i7

**Máquina:** SPARKX i7 · **Cor:** preto

As chuteiras ficam com a sola na mesa.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 11 | `tronco_2_faixa_preta_preto` | preto | 3 | não | 52,2 × 43,1 × 8,4 |
| 22 | `chuteira_D_preto` | preto | 3 | sim | 40,7 × 18,2 × 21,4 |
| 23 | `chuteira_E_preto` | preto | 3 | sim | 40,7 × 18,2 × 21,4 |

### Mesa 9 - vermelho - SPARKX i7

**Máquina:** SPARKX i7 · **Cor:** vermelho

Fica de cabeça para baixo, com a aba do escudo para cima. A aba é fina: tire da mesa pela borda, não por ela.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 9 | `tronco_4_faixa_vermelha_vermelho` | vermelho | 3 | sim | 60,2 × 51,1 × 20,6 |

### Mesa 10 - branco, preto e vermelho - AD5X

**Máquina:** AD5X · **Cor:** branco, preto, vermelho

Peça larga e fina (1,2 mm). Mesa bem limpa, e espere esfriar antes de soltar.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 26 | `base_topo_branco-preto-vermelho` | branco, preto, vermelho | 3 | não | 145,1 × 135,5 × 1,2 |

### Mesa 11 - branco, preto e vermelho - AD5X

**Máquina:** AD5X · **Cor:** branco, preto, vermelho

Meiões com o cano na mesa e punhos deitados: as listras ficam paralelas à mesa, com poucas trocas de cor.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 20 | `meiao_D_branco-preto-vermelho` | branco, preto, vermelho | 3 | sim | 26,2 × 24,0 × 27,6 |
| 21 | `meiao_E_branco-preto-vermelho` | branco, preto, vermelho | 3 | sim | 26,2 × 24,0 × 27,6 |
| 13 | `punho_D_branco-preto-vermelho` | branco, preto, vermelho | 3 | sim | 30,5 × 19,1 × 5,9 |
| 14 | `punho_E_branco-preto-vermelho` | branco, preto, vermelho | 3 | sim | 30,5 × 19,1 × 5,9 |

### Mesa 12 - branco, preto, vermelho e dourado - AD5X

**Máquina:** AD5X · **Cor:** branco, preto, vermelho, dourado

São 4 cores: branco, preto, vermelho e **dourado**. Ponha o dourado no lugar do cinza (posição 4 da AD5X). Peças pequenas: guarde num pote.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 24 | `plaquinha_peito_escudo_branco-preto-vermelho` | branco, preto, vermelho | 2 | não | 21,5 × 20,1 × 3,5 |
| 24 | `plaquinha_peito_estrela_D_dourado` | dourado | 2 | não | 4,2 × 4,0 × 1,5 |
| 24 | `plaquinha_peito_estrela_E_dourado` | dourado | 2 | não | 4,2 × 4,0 × 1,5 |
| 25 | `plaquinha_short_escudo_branco-preto-vermelho` | branco, preto, vermelho | 2 | não | 13,5 × 12,8 × 4,0 |
| 25 | `plaquinha_short_estrela_D_dourado` | dourado | 2 | não | 3,8 × 3,7 × 2,4 |
| 25 | `plaquinha_short_estrela_E_dourado` | dourado | 2 | não | 3,8 × 3,7 × 2,8 |

### Mesa 13 - branco e vermelho-escuro - AD5X

**Máquina:** AD5X · **Cor:** branco, vermelho-escuro

São 2 cores: branco e **vermelho-escuro**. Ponha o vermelho-escuro no lugar do cinza (posição 4 da AD5X). Peças minúsculas e frágeis.

| Etiqueta | Peça no arquivo | Cores | Paredes | Suporte | Tamanho na mesa (mm) |
| ---: | --- | --- | ---: | --- | --- |
| 3 | `arcada_superior_branco-vermelho_escuro` | branco, vermelho-escuro | 2 | sim | 28,2 × 19,4 × 14,9 |
| 4 | `arcada_inferior_branco-vermelho_escuro` | branco, vermelho-escuro | 2 | sim | 24,8 × 12,7 × 14,2 |
| 6 | `olho_D_branco` | branco | 2 | sim | 7,2 × 2,8 × 5,2 |
| 7 | `olho_E_branco` | branco | 2 | sim | 7,0 × 3,2 × 5,2 |
| 2 | `garganta_vermelho_escuro` | vermelho-escuro | 3 | não | 17,8 × 16,6 × 8,8 |
| 5 | `lingua_vermelho_escuro` | vermelho-escuro | 2 | sim | 17,1 × 13,5 × 6,1 |

## 4. Etiquetas

Quando a peça sair da mesa, cole um pedaço de fita com o número dela, num lugar que fique escondido.

![Peças com as etiquetas](../../inspection/g3_v02/explodida_etiquetas.jpg)

| Etiqueta | Peça | Etiqueta | Peça |
| ---: | --- | ---: | --- |
| 1 | Cabeça com a nadadeira | 15 | Braço direito |
| 2 | Garganta | 16 | Braço esquerdo |
| 3 | Arcada de cima | 17 | Short |
| 4 | Arcada de baixo | 18 | Perna direita |
| 5 | Língua | 19 | Perna esquerda |
| 6 | Olho direito | 20 | Meião direito |
| 7 | Olho esquerdo | 21 | Meião esquerdo |
| 8 | Peito, ombros e mangas | 22 | Chuteira direita |
| 9 | Faixa vermelha | 23 | Chuteira esquerda |
| 10 | Faixa branca do meio | 24 | Escudo e estrelas do peito |
| 11 | Faixa preta | 25 | Escudo e estrelas do short |
| 12 | Barra da camisa | 26 | Topo da base |
| 13 | Punho direito | 27 | Corpo da base |
| 14 | Punho esquerdo |  |  |

**Pinos.** Meça antes de usar: P2 e P3 são quase iguais, e P5 e P6 também.

| Pino | Onde vai | Quantos | Lado (mm) | Comprimento (mm) |
| --- | --- | ---: | ---: | ---: |
| P1 | central, do short ao peito | 1 | 10 | 48,7 |
| P2 | pescoço | 1 | 8 | 22,7 |
| P3 | ombros | 2 | 8 | 23,2 |
| P4 | pernas | 2 | 8 | 33,5 |
| P5 | tornozelos | 2 | 5 | 14,7 |
| P6 | chuteira na base | 4 | 5 | 13,2 |

## 5. Montagem a seco

**Monte tudo sem cola primeiro.** A ordem é a mesma da colagem. O que não encaixar, lixe de leve (lixa 220) onde ficar marcado. Nunca force.

| Passo | Junte | Como entra | Confira |
| ---: | --- | --- | --- |
| 1 | 26 em cima de 27 | de cima para baixo | borda nivelada em toda a volta; os quatro furos alinhados |
| 2 | 4 pinos P6, depois 22 e 23 | pinos na base, chuteiras por cima | sola assentada no rebaixo, sem balançar |
| 3 | P5, depois 20 em 22 e 21 em 23 | de cima | tornozelo dentro da boca da chuteira; listras niveladas |
| 4 | P4, depois 18 e 19, depois 17 | na direção das pernas | as duas pernas entram no short **ao mesmo tempo**: é a junta mais chata |
| 5 | P1 no short | de cima | pino no prumo |
| 6 | 12, 11, 10 e 9, nesta ordem | de cima, uma por vez | a aba vermelha desce pelo recorte das outras; sem degrau nas divisas |
| 7 | P3, depois 13 e 14 no peito (8) | na direção do braço | vermelho encostado na manga, depois branco, depois preto |
| 8 | 15 no punho 13, 16 no punho 14 | na direção do braço | o braço não gira |
| 9 | 8 em cima de 9 | de cima | divisa branca e vermelha contínua |
| 10 | 6 e 7 na cabeça (1) | pela frente | borda da pálpebra encostada |
| 11 | 3 na cabeça | pela boca: recue e suba | encosto leve, até 0,15 mm |
| 12 | 5 na cabeça | pela boca | encostada no assoalho |
| 13 | 4 na cabeça | pela boca, reta, cerca de 2 mm acima do lugar; recue e desça | encosto leve, até 0,15 mm; não torça |
| 14 | 2 na cabeça | por baixo | rente ao corte do pescoço |
| 15 | P2, depois a cabeça no peito | de cima | encosta na gola em toda a volta e não gira |
| 16 | 24 no peito e 25 no short | de frente | rente ao rebaixo; as estrelas são peças soltas, lisas atrás |

![Mascote montado](../../inspection/g3_v02/montada_frente_e_costas.jpg)

## 6. Pintura

Pinte a **íris e a pupila** de preto (um círculo só), com pincel fino, antes de colar os olhos. O branco do olho já sai na cor.

## 7. Colagem

Só depois da montagem a seco inteira. As colas abaixo são **sugestão a testar**: cole antes dois pedaços de sobra do mesmo filamento e tente soltar no dia seguinte.

| Onde | Cola sugerida (a testar) | Quanto esperar |
| --- | --- | --- |
| Pinos, base, pernas e fatias da camisa | epóxi de dois componentes, de 5 minutos | segure 10 min; mexa só depois de 1 h; força total em 24 h |
| Boca, olhos, punhos, escudos e estrelas | cianoacrilato em gel (tipo "super bonder" gel) | segure 30 s a 1 min; força total em 24 h |

- O tempo que vale é o do rótulo da cola que você comprar.
- Passe pouca cola, longe da borda, para não vazar na parte à vista.
- Cola nos pinos: só num lado, até a peça seguinte assentar.
- O cianoacrilato esbranquiça o preto: use gota pequena e lugar ventilado.
- Use luva e abra a janela.
- Cole em três blocos e deixe cada um curar: **base até o short** (passos 1 a 5), **camisa e braços** (6 a 9) e **cabeça** (10 a 14). Depois junte (15 e 16).

## 8. Conferência final

- [ ] As 27 peças e os 12 pinos foram usados, e não sobrou nada.
- [ ] O mascote fica de costas para as letras FAC da base.
- [ ] Nenhuma junta com degrau que a unha pegue.
- [ ] Escudos e estrelas retos e rentes. Dá para ler FAC no peito; no short, anote se deu.
- [ ] O topo da base não afunda ao apertar com o polegar.
- [ ] Em pé numa mesa, não balança. Inclinado de leve para a frente, volta sozinho.
- [ ] Peso total anotado, com suporte e purga, contra o teto de 300 g.
- [ ] Fotos de frente, costas e dos dois lados.
