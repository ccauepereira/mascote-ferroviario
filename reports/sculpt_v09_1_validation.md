# Validação da V9.1 (sem cauda, escudo do peito 20% menor)

## V9.1 contra a V9

**0 falha(s) nesta comparação.**

| Item | Medida | Passou |
| --- | --- | --- |
| Cauda | retirada (UD-034) | Sim |
| Demais objetos (25), short e escudo do short incluídos | 0,000 mm: malhas idênticas, vértice a vértice | Sim |
| Cores do short | iguais, face a face | Sim |
| Objetos novos | nenhum | Sim |
| Camisa, fora do escudo e das estrelas do peito | 0.000 mm | Sim |
| Largura do escudo do peito | 26.9 → 21.5 mm (80%) | Sim |
| Altura do escudo do peito | 25.2 → 20.2 mm | Sim |
| Centro do escudo do peito | (-0.00; 122.60) → (-0.00; 122.60), 0.00 mm | Sim |
| Estrela D | 5.3 → 4.3 mm de largura | Sim |
| Estrela E | 5.3 → 4.3 mm de largura | Sim |
| Arquivo da V9 | mesmo hash: não foi sobrescrito | Sim |

# Validador da V9, rodado sobre a V9.1

Medições em mm no BLEND salvo e reaberto; a V8 foi medida na mesma execução. **Aprovação técnica não significa aprovação visual.**

**0 falha(s) e 10 ponto(s) marcado(s) para o usuário decidir.**

## Marcado para decisão

- punho_D: a barra da manga da V8 (congelada) está a até 4.19 mm da referência em side_right (média +2.38)
- punho_D preta_topo em side_right: P95 3.84 mm (média +2.09); em relação à barra só 0.57 mm: o resto é a barra congelada da V8
- punho_D vermelha_base em side_right: P95 3.91 mm (média +2.10); em relação à barra só 0.55 mm: o resto é a barra congelada da V8
- punho_D vermelha_topo em side_right: P95 4.00 mm (média +2.11); em relação à barra só 0.47 mm: o resto é a barra congelada da V8
- punho_E: a barra da manga da V8 (congelada) está a até 4.27 mm da referência em side_left (média +2.57)
- punho_E preta_topo em side_left: P95 3.81 mm (média +2.30); em relação à barra só 0.55 mm: o resto é a barra congelada da V8
- punho_E vermelha_base em side_left: P95 3.89 mm (média +2.31); em relação à barra só 0.47 mm: o resto é a barra congelada da V8
- punho_E vermelha_topo em side_left: P95 4.02 mm (média +2.27); em relação à barra só 0.51 mm: o resto é a barra congelada da V8
- escudo_short: traços abaixo de 0.45 mm: contorno preto 0.20, borda branca 0.31, haste das letras 0.30, miolo do A 0.19
- escudo_short: 8.8 mm de altura, risco de letra ilegível

## Divergências conscientes da referência

Decididas pelo usuário. Não são erro e nenhum agente deve "corrigir".

- UD-008: chuteira de sola lisa; a referência mostra travas.
- UD-015: costas sem nome e sem número.
- UD-020: escudo do peito com duas estrelas; a referência mostra uma.
- UD-033: short com duas estrelas e escudo 4,5 mm mais alto, todo acima da costura da bainha; a referência mostra uma estrela e o escudo sobre a costura.
- UD-027: meião liso; a referência mostra canelado.
- UD-034: mascote sem cauda; a referência mostra uma.
- UD-035: escudo do peito e estrelas 20% menores que na referência, no mesmo centro.

## Geometria protegida

| Item | Situação | Passou |
| --- | --- | --- |
| Cabeça V6 (8 objetos) | 0,000 mm: malhas idênticas, vértice a vértice | Sim |
| Demais objetos da V8 (11): braços, mãos, pernas, peças simples | 0,000 mm: malhas idênticas | Sim |
| Objetos novos | escudo_peito_branco, escudo_peito_preto, escudo_peito_vermelho, escudo_short_branco, escudo_short_preto, escudo_short_vermelho, estrela_peito_D_dourado, estrela_peito_E_dourado, estrela_short_D_dourado, estrela_short_E_dourado | Sim |
| Arquivos V1 a V8 | mesmo hash do git | Sim |
| body_interfaces.json | congelado, mesmo hash | Sim |
| parts_01.blend | 0,000 mm: arquivo idêntico, usado por vínculo | Sim |

## Interfaces congeladas, medidas de novo na V9

Diferença para o contrato. Limites: 0,1 mm, 0,5° e 0,1 mm. O plano dos braços é medido nos pontos da V8 levados à superfície da V9: ele é um ajuste por vértices, e o corte de cor acrescenta 65 vértices na barra da manga sem mover a superfície (na malha direta o ajuste gira 0,6°).

| Interface | Posição (mm) | Normal (°) | Seção (mm) | Passou |
| --- | --- | --- | --- | --- |
| left_ankle | 0.000 | 0.00 | 0.000 | Sim |
| left_arm | 0.019 | 0.18 | 0.010 | Sim |
| left_shorts_hem | 0.003 | 0.03 | 0.000 | Sim |
| left_sock_top | 0.000 | 0.04 | 0.000 | Sim |
| left_sole | 0.000 | 0.00 | 0.000 | Sim |
| neck | 0.000 | 0.06 | 0.000 | Sim |
| right_ankle | 0.000 | 0.00 | 0.000 | Sim |
| right_arm | 0.019 | 0.18 | 0.010 | Sim |
| right_shorts_hem | 0.002 | 0.00 | 0.010 | Sim |
| right_sock_top | 0.000 | 0.04 | 0.000 | Sim |
| right_sole | 0.000 | 0.00 | 0.000 | Sim |
| shirt_hem | 0.073 | 0.14 | 0.050 | Sim |
| shorts_waist | 0.000 | 0.00 | 0.000 | Sim |
| tail_root | — | — | sem uso: Cauda foi retirada | Sim |

## Sólidos de cor

Cada face de cada sólido é da superfície da peça, de um sólido só, ou é divisa, de dois sólidos em sentidos opostos: por isso não há lacuna nem sobreposição.

| Peça | Cor | Vértices | Corpos | Arestas abertas ou faces soltas | Volume (mm³) | Passou |
| --- | --- | --- | --- | --- | --- | --- |
| Camisa • caixa torácica | branco | 250469 | 5 | 0 | 93937.3 | Sim |
| Camisa • caixa torácica | vermelho | 56108 | 1 | 0 | 22976.2 | Sim |
| Camisa • caixa torácica | preto | 43867 | 3 | 0 | 14296.5 | Sim |
| Camisa • caixa torácica | todas | — | — | 0 faces da pele sem dono, 0 faces de divisa sem par | 131210.0 = peça 131210.0 | Sim |
| Shorts • pelve e coxas | branco | 65192 | 1 | 0 | 62400.9 | Sim |
| Shorts • pelve e coxas | todas | — | — | 0 faces da pele sem dono, 0 faces de divisa sem par | 62400.9 = peça 62400.9 | Sim |
| escudo_peito | branco | 856 | 4 | 0 | 58.6 | Sim |
| escudo_peito | preto | 2217 | 1 | 0 | 253.8 | Sim |
| escudo_peito | vermelho | 208 | 1 | 0 | 23.2 | Sim |
| escudo_peito | todas | — | — | 0 | 335.6 | Sim |
| estrela_peito_D | dourado | 82 | 1 | 0 | 7.6 | Sim |
| estrela_peito_D | todas | — | — | 0 | 7.6 | Sim |
| estrela_peito_E | dourado | 82 | 1 | 0 | 7.6 | Sim |
| estrela_peito_E | todas | — | — | 0 | 7.6 | Sim |
| escudo_short | branco | 516 | 4 | 0 | 9.8 | Sim |
| escudo_short | preto | 1083 | 1 | 0 | 42.3 | Sim |
| escudo_short | vermelho | 42 | 1 | 0 | 3.9 | Sim |
| escudo_short | todas | — | — | 0 | 56.0 | Sim |
| estrela_short_D | dourado | 60 | 1 | 0 | 3.2 | Sim |
| estrela_short_D | todas | — | — | 0 | 3.2 | Sim |
| estrela_short_E | dourado | 60 | 1 | 0 | 3.2 | Sim |
| estrela_short_E | todas | — | — | 0 | 3.2 | Sim |

## Toda face tem cor

| Peça | Situação | Passou |
| --- | --- | --- |
| Camisa • caixa torácica | 674722 faces, 0 sem cor | Sim |
| Camisa • caixa torácica | 0 faces com cor diferente da do color_map | Sim |
| Shorts • pelve e coxas | 130380 faces, 0 sem cor | Sim |
| Shorts • pelve e coxas | 0 faces com cor diferente da do color_map | Sim |
| Demais objetos | 35 objetos com região no color_map | Sim |

## Divisas contra a REF-002/003

Altura da divisa na malha menos a da referência, na mesma coluna da imagem. Tolerância de 1,5 mm no P95; de 1,5 a 2,2 mm fica marcado; acima disso é falha. Nos punhos vale a distância da listra até a barra da manga, porque a barra é interface congelada e a forma dela já vem da V8.

| Peça | Divisa | Vista | Pontos | Média (mm) | P95 (mm) | P95 até a barra (mm) | Incerteza da leitura (mm) | Passou |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| camisa | preta_base | back | 82 | -0.11 | 0.17 | — | ±1.97 | Sim |
| camisa | preta_base | front | 42 | +0.53 | 0.59 | — | ±1.00 | Sim |
| camisa | preta_base | side_left | 25 | -0.29 | 0.42 | — | ±1.97 | Sim |
| camisa | preta_base | side_right | 26 | -0.31 | 0.42 | — | ±1.97 | Sim |
| camisa | preta_topo | back | 82 | -0.01 | 0.15 | — | ±1.97 | Sim |
| camisa | preta_topo | front | 43 | +0.04 | 0.14 | — | ±1.00 | Sim |
| camisa | preta_topo | side_left | 26 | -0.05 | 0.29 | — | ±1.97 | Sim |
| camisa | preta_topo | side_right | 26 | -0.12 | 0.34 | — | ±1.97 | Sim |
| camisa | vermelha_base | back | 82 | +0.01 | 0.20 | — | ±1.97 | Sim |
| camisa | vermelha_base | front | 43 | +0.04 | 0.10 | — | ±1.00 | Sim |
| camisa | vermelha_base | side_left | 26 | -0.09 | 0.24 | — | ±1.97 | Sim |
| camisa | vermelha_base | side_right | 26 | -0.13 | 0.24 | — | ±1.97 | Sim |
| camisa | vermelha_topo | back | 82 | -0.01 | 0.25 | — | ±1.97 | Sim |
| camisa | vermelha_topo | front | 43 | +0.23 | 0.37 | — | ±1.00 | Sim |
| camisa | vermelha_topo | side_left | 26 | -0.35 | 0.44 | — | ±1.97 | Sim |
| camisa | vermelha_topo | side_right | 24 | -0.39 | 0.46 | — | ±1.97 | Sim |
| punho_D | barra (forma da V8) | back | 33 | -0.21 | 0.40 | — | ±1.97 | Sim |
| punho_D | barra (forma da V8) | front | 30 | +0.30 | 0.57 | — | ±1.00 | Sim |
| punho_D | barra (forma da V8) | side_right | 52 | +2.38 | 4.19 | — | ±1.97 | **Marcado** |
| punho_D | preta_topo | back | 33 | -0.99 | 1.34 | 1.06 | ±1.97 | Sim |
| punho_D | preta_topo | front | 30 | +0.03 | 0.24 | 0.41 | ±1.00 | Sim |
| punho_D | preta_topo | side_right | 52 | +2.09 | 3.84 | 0.57 | ±1.97 | **Marcado** |
| punho_D | vermelha_base | back | 33 | -0.96 | 1.32 | 1.07 | ±1.97 | Sim |
| punho_D | vermelha_base | front | 30 | +0.23 | 0.37 | 0.27 | ±1.00 | Sim |
| punho_D | vermelha_base | side_right | 52 | +2.10 | 3.91 | 0.55 | ±1.97 | **Marcado** |
| punho_D | vermelha_topo | back | 35 | -0.89 | 1.41 | 1.16 | ±1.97 | Sim |
| punho_D | vermelha_topo | front | 28 | +0.80 | 0.98 | 0.65 | ±1.00 | Sim |
| punho_D | vermelha_topo | side_right | 52 | +2.11 | 4.00 | 0.47 | ±1.97 | **Marcado** |
| punho_E | barra (forma da V8) | back | 31 | -0.32 | 0.54 | — | ±1.97 | Sim |
| punho_E | barra (forma da V8) | front | 30 | +0.83 | 1.00 | — | ±1.00 | Sim |
| punho_E | barra (forma da V8) | side_left | 54 | +2.57 | 4.27 | — | ±1.97 | **Marcado** |
| punho_E | preta_topo | back | 31 | -1.10 | 1.37 | 0.96 | ±1.97 | Sim |
| punho_E | preta_topo | front | 30 | +0.41 | 0.66 | 0.67 | ±1.00 | Sim |
| punho_E | preta_topo | side_left | 54 | +2.30 | 3.81 | 0.55 | ±1.97 | **Marcado** |
| punho_E | vermelha_base | back | 31 | -1.08 | 1.40 | 1.03 | ±1.97 | Sim |
| punho_E | vermelha_base | front | 30 | +0.61 | 0.80 | 0.46 | ±1.00 | Sim |
| punho_E | vermelha_base | side_left | 54 | +2.31 | 3.89 | 0.47 | ±1.97 | **Marcado** |
| punho_E | vermelha_topo | back | 32 | -0.98 | 1.47 | 1.07 | ±1.97 | Sim |
| punho_E | vermelha_topo | front | 30 | +1.18 | 1.41 | 0.50 | ±1.00 | Sim |
| punho_E | vermelha_topo | side_left | 54 | +2.27 | 4.02 | 0.51 | ±1.97 | **Marcado** |

## Escudos contra a REF-002

No short, a referência é a posição medida mais os 4,5 mm que o usuário mandou subir (UD-033); o centro é o do par de estrelas.

| Escudo | Ponto | Referência (X; Z) | V9 (X; Z) | Distância (mm) | Passou |
| --- | --- | --- | --- | --- | --- |
| escudo_short | acima da costura da bainha (UD-033) | — | — | 0.83 de folga | Sim |
| escudo_peito | topo_direita | (10.7; 132.7) | (10.8; 132.5) | 0.21 | Sim |
| escudo_peito | topo_esquerda | (-10.6; 132.7) | (-10.8; 132.5) | 0.25 | Sim |
| escudo_peito | ponta | (0.0; 112.3) | (0.0; 112.5) | 0.21 | Sim |
| escudo_short | topo_direita | (-19.2; 80.5) | (-18.8; 79.9) | 0.67 | Sim |
| escudo_short | topo_esquerda | (-26.7; 81.7) | (-26.5; 81.3) | 0.53 | Sim |
| escudo_short | ponta | (-24.2; 72.6) | (-24.5; 72.5) | 0.31 | Sim |
| estrela_short | centro | (-23.1; 82.7) | (-22.7; 82.7) | 0.38 | Sim |

## Divisa atravessando escudo

As faixas param no contorno do rebaixo. Por baixo da plaquinha elas continuam, escondidas, para não somar trocas de cor em cada camada.

| Escudo | Situação | Trechos à vista | Passou |
| --- | --- | --- | --- |
| escudo_peito | 416 trechos escondidos no fundo do rebaixo | 0 | Sim |
| estrela_peito_D | 0 trechos escondidos no fundo do rebaixo | 0 | Sim |
| estrela_peito_E | 0 trechos escondidos no fundo do rebaixo | 0 | Sim |
| escudo_short | short de uma cor só: não há divisa | 0 | Sim |
| estrela_short_D | short de uma cor só: não há divisa | 0 | Sim |
| estrela_short_E | short de uma cor só: não há divisa | 0 | Sim |

## Rebaixos e plaquinhas

| Escudo | Medida | Valor (mm) | Exigido | Passou |
| --- | --- | --- | --- | --- |
| escudo_peito | material abaixo do rebaixo | 41.4 | ≥ 2 | Sim |
| escudo_peito | menor traço | 0.48 | ≥ 0.45 | Sim |
| escudo_peito | altura do escudo | 20.1 | ≥ 11 para ler as letras | Sim |
| escudo_peito | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |
| estrela_peito_D | material abaixo do rebaixo | 45.6 | ≥ 2 | Sim |
| estrela_peito_D | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |
| estrela_peito_E | material abaixo do rebaixo | 45.6 | ≥ 2 | Sim |
| estrela_peito_E | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |
| escudo_short | material abaixo do rebaixo | 30.8 | ≥ 2 | Sim |
| escudo_short | menor traço | 0.19 | ≥ 0.45 | **Marcado** |
| escudo_short | altura do escudo | 8.8 | ≥ 11 para ler as letras | **Marcado** |
| escudo_short | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |
| estrela_short_D | material abaixo do rebaixo | 33.6 | ≥ 2 | Sim |
| estrela_short_D | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |
| estrela_short_E | material abaixo do rebaixo | 29.2 | ≥ 2 | Sim |
| estrela_short_E | espessura / acima da roupa | 1.2 / 0.4 | 1,2 / 0,4 | Sim |

## Topologia

| Peça | Corpos | Arestas abertas | Volume (mm³) | Passou |
| --- | --- | --- | --- | --- |
| Camisa • caixa torácica | 1 | 0 | 131210 | Sim |
| Shorts • pelve e coxas | 1 | 0 | 62401 | Sim |

## Desvio da V8

Distância entre as superfícies, nos dois sentidos. Nos assentos o máximo é o próprio rebaixo de 0,8 mm mais o ajuste à curva.

| Peça | Zona | Máximo (mm) | Passou |
| --- | --- | --- | --- |
| Camisa • caixa torácica | fora das zonas editadas | 0.000 | Sim |
| Camisa • caixa torácica | assento escudo_peito | 1.24 | Sim |
| Camisa • caixa torácica | assento estrela_peito_D | 0.83 | Sim |
| Camisa • caixa torácica | assento estrela_peito_E | 0.83 | Sim |
| Camisa • caixa torácica | barra e dobras | 0.62 | Sim |
| Camisa • caixa torácica | gola | 0.65 | Sim |
| Camisa • caixa torácica | punhos | 0.55 | Sim |
| Shorts • pelve e coxas | fora das zonas editadas | 0.000 | Sim |
| Shorts • pelve e coxas | assento escudo_short | 0.81 | Sim |
| Shorts • pelve e coxas | assento estrela_short_D | 0.80 | Sim |
| Shorts • pelve e coxas | assento estrela_short_E | 0.81 | Sim |
| Shorts • pelve e coxas | bainhas | 0.58 | Sim |
| Shorts • pelve e coxas | cós | 0.55 | Sim |

## Bordas da roupa

| Borda | Relevo (mm) | Largura (mm) | Mínimo | Passou |
| --- | --- | --- | --- | --- |
| dobras | 0.61 | 2.39 | ≥ 0.5 × 0.8 | Sim |
| gola | 0.65 | 2.17 | ≥ 0.5 × 0.8 | Sim |
| punhos | 0.55 | 3.70 | ≥ 0.5 × 0.8 | Sim |
| barra da camisa (rolinho sobre a cintura) | 0.85 | ≥ 2 | ≥ 0.5 × 0.8 | Sim |
| bainhas | 0.57 | 1.52 | ≥ 0.5 × 0.8 | Sim |
| cós | 0.55 | 2.59 | ≥ 0.5 × 0.8 | Sim |

Fatiamento, impressão, conectores, folgas e resistência não foram avaliados aqui.
