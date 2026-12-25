# Validação da V8 (musculatura e mãos, G2-14)

Medições em mm, com `mascote_sculpt_v08.blend` salvo e reaberto em Blender 4.0.2; a V7.2 foi medida na mesma execução. **Aprovação técnica não significa aprovação visual.** O usuário aprovou a V8 em 25/12/2026.

## Mãos

| Grandeza | Medido | Exigido | Resultado |
| --- | --- | --- | --- |
| vales no corte pelos dedos (≥ 0,5 mm) | 3 | 3 | Sim |
| menor profundidade do sulco entre dedos, mm | 0.74 | ≥ 0,6 | Sim |
| menor largura do sulco a meia profundidade, mm | 1.1 | ≥ 0,8 | Sim |
| distância entre os eixos dos dedos, mm | [4.8, 4.8, 4.8] | 4.8 ± 0,6 | Sim |
| picos na linha dos nós (≥ 0,6 mm) | 4 | 4 | Sim |
| saliência de cada nó (indicador → mínimo), mm | [1.2, 1.23, 0.97, 0.85] | 0,8 a 1,2 (±0,15), indicador e médio maiores | Sim |
| sulco sob o polegar sobre o indicador, mm | 1.59 | ≥ 0,5 | Sim |
| sulco sob o polegar sobre o medio, mm | 1.15 | ≥ 0,5 | Sim |
| largura do pulso em X e Y, mm | [11.4, 15.9] | menor que a da mão [17.6, 21.1] | Sim |
| aresta máxima da malha, mm | 0.19 | ≤ 0,25 | Sim |
| arestas acima de 0,2 mm, % | 0.0 | ≤ 1 | Sim |
| união Braço D + Mão D | 0 arestas abertas, 1 sólido(s) | fechada, 1 sólido | Sim |
| união Braço E + Mão E | 0 arestas abertas, 1 sólido(s) | fechada, 1 sólido | Sim |

## Objetos protegidos

| Item | Situação | Resultado |
| --- | --- | --- |
| objetos alterados em relação à V7.2 | Braço D, Braço E, Camisa • caixa torácica, Perna D, Perna E | Sim |
| objetos novos | Mão D, Mão E | Sim |
| objetos idênticos à V7.2 (SHA-256) | 23: 01_frontal, 02_traseira, 03_lateral_esquerda, 04_lateral_direita, 05_tres_quartos, Cabeça • focinho e mandíbula, Cauda, Chuteira D, Chuteira E, Dentes inferiores, Dentes superiores, Escudo, Gengiva inferior, Gengiva superior, Língua, Meião D, Meião E, Olho D, Olho E, Preenchimento, Principal, Recorte, Shorts • pelve e coxas | Sim |
| blender/blockout/mascote_blockout_v01.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_blockout_v02.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v03.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v04.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v05.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v06.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v07.blend | hash do git igual ao aprovado | Sim |
| blender/blockout/mascote_sculpt_v07_2.blend | hash do git igual ao aprovado | Sim |
| body_interfaces.json | congelado e igual ao da main | Sim |

## Interfaces congeladas, medidas de novo na V8

Diferença para o contrato. Limites: 0,1 mm, 0,5° e 0,1 mm.

| Interface | Posição (mm) | Normal (°) | Seção (mm) | Resultado |
| --- | --- | --- | --- | --- |
| left_ankle | 0.000 | 0.00 | 0.000 | Sim |
| left_arm | 0.019 | 0.18 | 0.010 | Sim |
| left_shorts_hem | 0.000 | 0.00 | 0.000 | Sim |
| left_sock_top | 0.000 | 0.04 | 0.000 | Sim |
| left_sole | 0.000 | 0.00 | 0.000 | Sim |
| neck | 0.000 | 0.06 | 0.000 | Sim |
| right_ankle | 0.000 | 0.00 | 0.000 | Sim |
| right_arm | 0.019 | 0.18 | 0.010 | Sim |
| right_shorts_hem | 0.000 | 0.00 | 0.000 | Sim |
| right_sock_top | 0.000 | 0.04 | 0.000 | Sim |
| right_sole | 0.000 | 0.00 | 0.000 | Sim |
| shirt_hem | 0.022 | 0.00 | 0.020 | Sim |
| shorts_waist | 0.000 | 0.00 | 0.000 | Sim |
| tail_root | 0.000 | 0.05 | 0.000 | Sim |

## Topologia

| Objeto | Vértices | Sólidos | Bordas abertas | Arestas com 3+ faces | Faces degeneradas | Túneis | Volume (mm³) | Resultado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Camisa • caixa torácica | 291943 | 1 | 0 | 0 | 0 | 0 | 131036 | Sim |
| Braço D | 81821 | 1 | 0 | 0 | 0 | 0 | 13287 | Sim |
| Braço E | 81821 | 1 | 0 | 0 | 0 | 0 | 13287 | Sim |
| Perna D | 50126 | 1 | 0 | 0 | 0 | 0 | 14826 | Sim |
| Perna E | 50126 | 1 | 0 | 0 | 0 | 0 | 14826 | Sim |
| Mão D | 162457 | 1 | 0 | 0 | 0 | 0 | 4866 | Sim |
| Mão E | 162457 | 1 | 0 | 0 | 0 | 0 | 4866 | Sim |

## Simetria

| Peça | Desvio ao espelho (mm) | Resultado |
| --- | --- | --- |
| Braço | 0.000 | Sim |
| Mão | 0.000 | Sim |
| Perna | 0.000 | Sim |
| Camisa | 0.029 | Sim |

## Listras (ondulação periódica)

Raio em torno do eixo do membro, sem a tendência local; conta a janela em que um seno de 0,8 a 1,5 mm de período passa de 0,01 mm.

| Peça | Janelas de 6 mm | Com ondulação | Limite | Resultado |
| --- | --- | --- | --- | --- |
| Braço D | 282 | 1.8 % | ≤ 4 % | Sim |
| Perna D | 72 | 2.8 % | ≤ 4 % | Sim |

## Nadadeira do antebraço (B4)

| Medida | mm | Exigido | Resultado |
| --- | --- | --- | --- |
| espessura na base | 2.17 | ≥ 1.6 | Sim |
| espessura perto da borda | 1.93 | ≥ 1.2 | Sim |
| saliência além do braço | 6.56 | ≥ 2 (marcante) | Sim |
| folga até a camisa e o short | 10.57 | ≥ 0,8 | Sim |

## Encaixes e folgas

| Conferência | Situação | Resultado |
| --- | --- | --- |
| 11 pares que não podem se tocar | todos separados | Sim |
| 8 encaixes | todos sobrepostos | Sim |
| perna dentro do short acima de Z 69,5 | 0 pontos para fora | Sim |
| perna dentro do meião abaixo de Z 51 | 0 pontos para fora | Sim |
| braço dentro da manga acima de Z 133 | 0 pontos para fora | Sim |

## Relevo e largura medidos na malha

Cortes atravessados em cinco pontos de cada curva; vale a mediana. Curvas junto de uma interface congelada ou que a medida não separa de uma quina ficam de fora da contagem.

| Detalhe | Curvas medidas | Pedido (mm) | Medido (mm) | Largura pedida (mm) | Largura medida (mm) | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| R-HAND | 10/10 | 0.5–0.85 | 0.59 | 1.05 | 0.89 | Sim |
| B2 | 8/8 | 0.5–0.55 | 0.54 | 1.5 | 1.51 | Sim |
| B30 | 2/2 | 0.55–0.65 | 0.83 | 1.2 | 1.14 | Sim |
| R-ARM | 4/4 | 0.6–0.7 | 0.69 | 2.4 | 2.52 | Sim |
| B22 | 3/3 | 0.7–0.7 | 0.53 | 2.8 | 2.81 | Sim |
| B23 | 1/1 | 0.55–0.55 | 0.56 | 2 | 1.87 | Sim |
| B20 | 4/4 | 0.55–0.65 | 0.68 | 4.2 | 4.32 | Sim |
| B1 | 7/7 | 0.65–0.8 | 0.72 | 1.15 | 1.07 | Sim |
| B21 | 2/2 | 0.55–0.55 | 0.69 | 0.95 | 1.08 | Sim |
| B18 | 1/1 | 0.55–0.55 | 0.56 | 1.1 | 1.03 | Sim |
| B25 | 1/1 | 0.6–0.6 | 0.83 | 1.8 | 2.40 | Sim |
| B27 | 1/1 | 0.55–0.55 | 1.57 | 1.6 | 2.27 | Sim |
| B28 | 1/1 | 0.55–0.55 | 0.55 | 1.8 | 1.74 | Sim |
| B29 | 1/1 | 0.65–0.65 | 0.68 | 1.1 | 0.97 | Sim |
| R-TORSO | 1/1 | 0.6–0.6 | 0.60 | 4.2 | 3.72 | Sim |
| B15 | 4/4 | 0.55–0.65 | 0.64 | 2.8 | 2.41 | Sim |
| B16 | 2/2 | 0.5–0.55 | 0.48 | 4.5 | 4.14 | Sim |
| B17 | 2/2 | 0.5–0.55 | 1.14 | 5.5 | 7.25 | Sim |

## Dimensões

| Grandeza | V7.2 | V8 | Faixa | Resultado |
| --- | --- | --- | --- | --- |
| Altura total | 200.00 | 200.00 | 199.5–200.5 | Sim |
| Base | 12.00 | 12.00 | 11.9–12.1 | Sim |
| Personagem | 188.00 | 188.00 | 187.5–188.5 | Sim |
| Cabeça, altura queixo–crista | 52.97 | 52.97 | 48–53 | Sim |
| Cabeça, largura acima de Z 163 | 40.01 | 40.01 | 36–43 | Sim |
| Cabeça, profundidade do focinho à nuca sem a nadadeira | 63.10 | 63.10 | 52–66 | Sim |
| Ombros com mangas | 93.13 | 93.13 | 86–94 | Sim |
| Deltoides em Z 143 | 86.49 | 86.47 | — | Sim |
| Braços com punhos | 106.82 | 107.90 | 104–108 | Sim |
| Focinho, Y máximo | 39.46 | 39.46 | 35.8–40 | Sim |
| Cauda, Z da ponta | 85.89 | 85.89 | — | Sim |
| Cauda, Z do arco inferior | 35.50 | 35.50 | — | Sim |
| Cauda, Y posterior | -47.89 | -47.89 | — | Sim |
| Chuteira, extensão em X | 26.47 | 26.47 | — | Sim |
| Chuteira, extensão em Y | 39.62 | 39.62 | — | Sim |
| Folga mãos–shorts | — | 5.54 | ≥ 0.8 | Sim |

## Quanto a superfície saiu da V7.2

| Peça | Percentil 95 (mm) | Máximo (mm) |
| --- | ---: | ---: |
| Braço e mão D | 2.63 | 6.71 |
| Perna D | 0.96 | 2.60 |
| Camisa | 0.90 | 1.23 |

## Contorno contra as referências

Mesmo método e mesmas tolerâncias da G2-13 (média: 1,00 mm na REF-002 e 1,97 mm na REF-003, ponderada pelos pontos; P95: o dobro). Referências são estimativas em perspectiva. Onde a V7.2 já estava fora, a V8 não pode piorar.

| Região | V7.2 média / P95 / máx. | V8 média / P95 / máx. | Tolerância média / P95 | Dentro | Contra a V7.2 |
| --- | ---: | ---: | ---: | --- | --- |
| Ombros e mangas | 1.04 / 2.50 / 3.1 | 1.05 / 2.50 / 3.1 | 1.46 / 2.92 | Sim | igual |
| Tronco | 0.98 / 2.85 / 3.5 | 1.02 / 2.85 / 3.5 | 1.74 / 3.48 | Sim | igual |
| Braços | 0.86 / 2.50 / 3.6 | 0.90 / 2.69 / 3.8 | 1.66 / 3.33 | Sim | igual |
| Antebraços | 0.78 / 2.00 / 2.5 | 0.91 / 2.24 / 2.9 | 1.65 / 3.30 | Sim | piorou |
| Mãos | 0.68 / 2.06 / 2.6 | 1.15 / 2.70 / 4.2 | 1.64 / 3.29 | Sim | piorou |
| Short | 0.97 / 2.30 / 14.7 | 0.94 / 2.30 / 14.7 | 1.66 / 3.31 | Sim | igual |
| Coxas e joelhos | 0.91 / 2.15 / 8.5 | 0.97 / 2.36 / 8.5 | 1.65 / 3.29 | Sim | igual |
| Panturrilhas (meião) | 1.00 / 4.85 / 9.8 | 0.91 / 5.15 / 9.8 | 1.64 / 3.28 | **Não** | igual |
| Tornozelos (meião) | 0.55 / 1.50 / 2.7 | 0.56 / 1.50 / 2.7 | 1.66 / 3.31 | Sim | igual |
| Chuteiras | 0.59 / 1.41 / 2.7 | 0.59 / 1.41 / 2.7 | 1.66 / 3.32 | Sim | igual |
| Cauda | 10.20 / 38.08 / 43.7 | 10.20 / 38.08 / 43.7 | 1.97 / 3.94 | **Não** | igual |

## Pendências

Nenhuma pendência técnica.

Fabricação, espessuras finais, divisão, conectores e folgas de impressão não foram aprovados nem avaliados aqui.
