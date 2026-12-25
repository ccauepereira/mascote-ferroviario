# G2-15: cores, short e escudos (V9)

Malha: `blender/blockout/mascote_sculpt_v09.blend`, feita a partir da V8. Fonte das cores e das bordas:
[color_map.json](../engineering/specifications/color_map.json). Medidas e provas: [sculpt_v09_validation.md](sculpt_v09_validation.md).
As sobreposições com a REF-002 e a REF-003 são privadas. **A V9 não foi aprovada pelo cliente; o ajuste, aprovado, está na [V9.1](g2_15_2_client_adjustment.md).**

![Frente](../inspection/sculpt_v09/01_frente.png)

| Costas | Três quartos | Short |
| --- | --- | --- |
| ![Costas](../inspection/sculpt_v09/02_costas.png) | ![Três quartos](../inspection/sculpt_v09/05_tres_quartos.png) | ![Short](../inspection/sculpt_v09/79_short.png) |

## Decisões que dependem do usuário

| Assunto | O que a V9 traz | Opções |
| --- | --- | --- |
| Escudo do short | 9,0 × 8,8 mm, o tamanho da referência. **Abaixo de 11 mm: as letras podem sair ilegíveis.** Contorno de 0,20 mm e letras de 0,30 mm, contra o mínimo de 0,45 mm | Manter; ou ampliar. As letras chegam a 0,45 mm com cerca de 13,4 mm de largura; o contorno, só com cerca de 20 mm |
| Cor da boca (C-MOUTH-001) | Vermelho-escuro (120, 28, 28) no interior, nas gengivas e na língua, como na referência | Aprovar; ou reduzir uma cor na cabeça |
| Punhos vistos de perfil | Listras a até 4,0 mm da REF-003, acima da tolerância de 1,5 mm. A barra inteira da manga da V8 está nessa diferença; da barra para cima, as listras acertam a até 0,6 mm | Aceitar; ou abrir uma proposta formal para mudar a manga, porque a barra é interface congelada |

## O que mudou

- **Camisa:** faixas vermelha e preta contínuas em volta do tronco, punhos com listra vermelha, branca e preta, gola em cordão, dobras acima do cós.
- **Short:** todo branco, com cós e costura da bainha em relevo. Sem listras laterais, porque a referência não as mostra.
- **Escudos:** plaquinhas do SVG oficial, uma peça por cor, 1,2 mm de espessura e 0,4 mm acima da roupa, com as costas na mesma curva do assento.
- **Pedido do usuário (UD-033):** o short tem duas estrelas e o escudo subiu 4,5 mm. A ponta fica 0,8 mm acima do sulco da bainha.

Ficaram de fora, por limite do escopo: as dobras do short na virilha e as costuras diagonais dos ombros que a referência mostra. A V8 só
podia mudar nas bordas da roupa e nos assentos.

## Medição da referência

Incerteza de leitura: ±1,00 mm na REF-002 e ±1,97 mm na REF-003.

| Item | Referência | V9 |
| --- | --- | --- |
| Faixa vermelha, frente (Z no meio) | 124,5 a 133,0 | igual, P95 até 0,4 mm |
| Faixa preta, frente (Z no meio) | 110,6 a 119,2 | igual, P95 até 0,6 mm |
| Faixas, costas e perfis | mesmas alturas, curvas para cima nas costas | P95 até 0,5 mm |
| Listras do punho, na vertical | preta 1,7 a 2,0; branca 1,25; vermelha 1,7 a 1,9 | 1,45 / 1,30 / 2,10, paralelas à barra da manga |
| Gola | faixa de 1,8 a 2 mm | cordão de 0,65 × 2,2 mm |
| Cós, borda de baixo (Z) | 97 na frente e 100,5 nos lados e nas costas | igual |
| Escudo do peito | 26,9 × 25,1 mm, centrado, reto | cantos a até 0,3 mm |
| Escudo do short | 9,0 × 8,8 mm, lado esquerdo anatômico, 8,5° | cantos a até 0,7 mm, depois de somados os 4,5 mm da UD-033 |

## Assentos

O peito e a coxa não foram achatados: cada assento segue a curva da roupa.

| Assento | Distância a um plano (mm) | Variação das normais | Ajuste da roupa (mm) |
| --- | --- | --- | --- |
| Escudo do peito | −1,59 a +1,09 | 27,9° | 0,63 |
| Estrelas do peito | −0,13 a +0,07 | 7,5° | 0,05 |
| Escudo do short | −0,72 a +0,31 | 26,6° | 0,02 |

O rebaixo tem 0,8 mm e sobra muito mais que 2 mm de material embaixo. **Nenhuma divisa aparece sobre um escudo.** Por baixo da
plaquinha do peito as faixas continuam, escondidas no fundo do rebaixo: um fundo de uma cor só somaria trocas em cerca de 125 camadas.

## Volume e massa

Massa teórica com PLA a 1,24 g/cm³, sem contar duas vezes o que se sobrepõe. **Nada foi fatiado.** A coluna "estimada" supõe parede de
1,2 mm e miolo de 15 %; é hipótese, não medida.

| Peça | Volume (cm³) | Maciça (g) | Estimada (g) |
| --- | --- | --- | --- |
| Camisa | 131,1 | 162,6 | 43,2 |
| Short | 59,9 | 74,3 | 22,7 |
| Cabeça, olhos, dentes e boca | 39,5 | 49,0 | 19,0 |
| Braços e mãos | 28,3 | 35,1 | 16,4 |
| Pernas | 9,9 | 12,3 | 5,0 |
| Cauda | 17,4 | 21,6 | 9,2 |
| Meiões e chuteiras | 32,2 | 39,9 | 27,7 |
| Plaquinhas e estrelas | 0,6 | 0,7 | 0,7 |
| **Mascote sem base** | **319,1** | **395,6** | **143,9** |

| Cor (sem a base) | Volume (cm³) | Maciça (g) | Estimada (g) |
| --- | --- | --- | --- |
| Branco | 167,5 | 207,7 | 67,3 |
| Cinza | 93,1 | 115,4 | 47,2 |
| Preto | 32,4 | 40,2 | 18,0 |
| Vermelho | 24,9 | 30,9 | 10,0 |
| Vermelho-escuro | 1,1 | 1,4 | 1,2 |
| Dourado | 0,03 | 0,04 | 0,04 |

Camisa por região (cm³): peito e ombros 53,0; faixa vermelha 21,0; entre faixas 11,1; faixa preta 12,9; barra 12,7; cada manga 7,9;
cada punho 2,3 (vermelho 0,98, branco 0,62, preto 0,67).

## Indicadores de troca de cor

Camadas de 0,2 mm, medidas por raios a cada 0,8 mm. **São indicadores, não custo real.** A orientação de impressão não foi decidida.

| Peça | Orientação candidata | Camadas | Com mais de uma cor | Trocas estimadas |
| --- | --- | --- | --- | --- |
| Camisa inteira | em pé | 304 | 77 | 120 |
| | deitada de costas | 259 | 253 | 471 |
| | de lado | 466 | 465 | 888 |
| Camisa sem os punhos | em pé | 304 | 61 | 62 |
| | deitada de costas | 259 | 253 | 465 |
| Punho separado (cada) | listras paralelas à mesa | 28 | 0 | 2 |
| | em pé | 63 | 40 | 70 |
| Plaquinha do peito | deitada | 18 | 15 | 23 |
| | em pé | 124 | 110 | 165 |
| Plaquinha do short | deitada | 12 | 8 | 14 |
| | em pé | 42 | 39 | 56 |
| Meião (cada) | listras paralelas à mesa | 138 | 0 | 4 |
| | em pé | 142 | 46 | 60 |
| | deitado | 132 | 132 | 259 |

**Maior risco de purga:** a camisa deitada ou de lado, os punhos presos à camisa e o meião deitado.

**Separações possíveis sem mudar a aparência** (nada foi cortado; estão em `cut_candidates`):

1. Soltar cada punho no degrau que já existe entre o vermelho e o branco: a camisa em pé cai de 120 para 62 trocas, mais 2 por punho.
2. Separar camisa, short, braços, pernas e cabeça nas bordas da roupa: braços, pernas, cauda e short ficam de uma cor só.
3. Imprimir as plaquinhas deitadas. Várias na mesma mesa dividem as mesmas trocas.
4. Trocar as divisas curvas das faixas por planos: quase zera as camadas mistas do tronco, mas afasta as faixas da referência em até
   1,2 a 1,6 mm. **Não aplicado**, porque a regra é a referência.

## Viabilidade dos 300 g

| Parcela | Orçamento (g) | Estimativa preliminar (g) |
| --- | --- | --- |
| Mascote | 165 | cerca de 144 |
| Base | 45 | cerca de 67 com a mesma hipótese; **estoura** |
| Suporte | 20 | não estimado; mantido o orçamento |
| Purga | 50 | depende do fatiador; mantido o orçamento |
| Reserva | 20 | 20 |
| **Total** | **300** | **cerca de 301** |

- **Mascote:** cabe, com cerca de 21 g de folga, se for impresso com parede fina e miolo baixo. Maciço, só ele teria 396 g.
- **Base (UD-026):** maciça tem 188,2 g. O teto de 45 g pede cerca de 0,8 mm de parede com miolo de 8 % ou base oca por baixo, sem mudar o
  contorno de 145,1 × 135,5 mm nem o desenho do topo.
- **Conclusão:** 300 g parece viável, sem folga, se a base for aliviada. **O alvo de 280 g não está demonstrado.** Só o fatiamento no G3 confirma.
- **Geometria nova contra a meta:** nenhuma relevante. As plaquinhas somam 0,7 g; o custo delas é em trocas, não em massa.

## Riscos de espessura e fragilidade

- Escudo do short: contorno de 0,20 mm, borda branca de 0,31 mm, letras de 0,30 mm e miolo do "A" de 0,19 mm.
- Estrelas do short: 2,5 mm de largura; fáceis de perder na montagem e com pontas finas.
- Plaquinhas curvas de 1,2 mm: deitadas, a parte de trás não encosta inteira na mesa. O G3 precisa decidir o apoio.
- Punho separado seria um anel fino, de cerca de 5 mm de altura.

## Para o G3

- `scripts/sculpt_v09/generator.py` gera um sólido fechado por cor e por objeto a partir do `color_map.json`, sem escolher orientação.
  Os sólidos não ficam no BLEND, para ele não passar de 60 MB; a prévia pintada e as plaquinhas ficam.
- O sulco de divisa de 0,3 mm existe como parâmetro, desligado.
- As peças ainda se sobrepõem entre si (braço e manga, perna e short), como na V8. Cortes, conectores e folgas são do G3.
- O corte de cor acrescentou vértices na barra da manga, sem mover a superfície. Quem medir o plano do braço direto na malha da V9 verá
  0,6° de giro no ajuste; nos pontos da V8 a diferença fica dentro do limite de 0,5°.
- O BLEND e os renders trazem o escudo do clube reconstruído do SVG oficial; o SVG e a base ficam fora do repositório.
