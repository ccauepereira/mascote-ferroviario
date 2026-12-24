# Especificação geométrica para 200 mm

## Sistema de coordenadas

- Sistema cartesiano destrógiro. **Z+** aponta para cima, **Y+** acompanha a frente do focinho e a ponta do escudo, **X+** aponta para a direita anatômica do mascote.
- **O = (0, 0, 0)** é a projeção do ponto médio dos centros das duas áreas de apoio das solas sobre o plano inferior da base. O plano sagital nominal é X = 0. Na vista de frente, olhando de Y+ para a origem, X+ aparece à esquerda da imagem. Na traseira aparece à direita.
- Especificação em mm. No Blender, usar Metric, Unit Scale 0,001 e exibição em milímetros, com 1 unidade de cena correspondendo a 1 mm de projeto. Conferir a dimensão de 200 mm na cena e no futuro fatiador, pois o STL é adimensional. Usar projeções alinhadas aos eixos definidos aqui.
- Cotas de projeto: plano inferior Z = 0 e topo da crista Z = 200. Hipótese inicial: plano das solas Z = 12, com espessura da base de 10–14 a explorar e altura do personagem de 186–190 de acordo com a espessura adotada. Mantendo Z = 12, o personagem tem 188 mm.

## Método de extração

Medições aproximadas na prancha de 546 × 832 px, com origem da imagem no canto superior esquerdo. Na figura principal, usei a crista em v ≈ 9 px, apoio representativo das duas solas em v ≈ 376 px e eixo frontal em u ≈ 206 px. Com a base nominal de 12 mm, o fator de trabalho é `k = (200 − 12) / (376 − 9) ≈ 0,512 mm/px`, aplicável às projeções do personagem nessa figura. Para alturas frontais, `Z ≈ 12 + (376 − v) × k`. Para posições laterais na imagem frontal, `X ≈ (206 − u) × k`. Os pés estão em perspectiva, então o plano de apoio foi aproximado entre os contatos visíveis.

| Marco frontal | Leitura na imagem | Conversão aproximada |
| --- | --- | --- |
| Ponta da crista | v ≈ 9 | Z = 200 |
| Olhos e queixo | v ≈ 50 e 108 | Z ≈ 179 e 149 |
| Contorno dos ombros da camisa | u ≈ 118–294 | largura ≈ 90 |
| Extremos dos braços, abaixo das mangas | u ≈ 102–310 | largura ≈ 106 |
| Cintura e bainha dos shorts | v ≈ 211 e 276 | Z ≈ 97 e 63 |
| Topo dos meiões | v ≈ 304–312 | Z ≈ 45–49 |
| Centro visual das chuteiras na vista principal | u ≈ 143 e 269 | X ≈ +32 e −32, com escorço no plano de apoio |
| Ponta e parte inferior visíveis da cauda | v ≈ 260 e 332 | Z ≈ 71 e 35 |

As duas laterais foram lidas cada uma em sua própria escala. No perfil rotulado “lateral direita”, a altura entre a crista e a sola é da ordem de 100 px e o envelope do focinho à crista posterior ocupa cerca de 33–35 px. No outro perfil, a altura também fica perto de 100 px e o envelope da cabeça ocupa cerca de 31–33 px. Esses quocientes sugerem perto de 60 mm de profundidade total para a cabeça, com margem para perspectiva e recorte. O eixo dos tornozelos foi usado como referência aproximada de Y. As distâncias em Y, as seções ocultas e a planta da base são envelopes preliminares. As coordenadas em pixels são leituras arredondadas. As faixas abaixo expressam incerteza visual, sem interpretação estatística.

## Estimativas para o blockout

Altura, largura e profundidade são extensões em Z, X e Y. Para elementos em par, as dimensões valem por lado quando indicado. A coluna posição usa limites aproximados ou um centro nominal. Envelopes se sobrepõem nas transições anatômicas. **Alta** indica contorno confirmado em mais de uma vista ou na vista principal e no detalhe. **Média** indica contorno razoavelmente legível em uma vista, com outra dimensão inferida. **Baixa** indica volume oculto, projeções divergentes ou detalhe pequeno. A confiança destaca a dimensão mais incerta.

| Elemento | Altura (mm) | Largura (mm) | Profundidade (mm) | Posição relativa | Confiança | Evidência visual |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Base em escudo | 10–14, nominal 12 | 104–116 | 85–110 | Z 0–12 nominal, planta inicial X ±54, Y −46 a +54 | Baixa na profundidade, média no contorno | Figura principal, perfis e quadro isolado da base |
| Cabeça com crista | 48–53 | 36–43 | 52–66 | Centro em X ≈ 0, Z 149–200, Y nominal −24 a +37 | Média, alta na assinatura frontal | Frontal grande, ampliação e dois perfis |
| Crista/continuação posterior | 11–18 | 4–9 | 16–27 | No eixo X ≈ 0, chega a Z = 200, majoritariamente Y ≤ 0 | Baixa em seção, média no perfil | Topo frontal, perfis e nuca traseira |
| Focinho | 14–21 | 24–32 | 17–25 | X ≈ 0, Z 162–182, setor anterior da cabeça, Y ≈ +14 a +37 | Média | Detalhe de cabeça e projeção nos dois perfis |
| Mandíbula e queixo | 17–24 | 30–38 | 29–42 | X ≈ 0, Z 149–171, ponta anterior em Y ≈ +29 a +35 | Média | Contorno do sorriso, queixo frontal e dois perfis |
| Abertura visível da boca | 12–19 | 21–29 | 8–15 de recesso inicial | Centro X ≈ 0, Z ≈ 163, no setor anterior do focinho | Baixa no recesso, média na silhueta | Figura principal e detalhe em três quartos |
| Olho visível, cada | 3–5 | 4–7 | 2–4, incluindo recesso aparente | X ≈ ±11–14, Z ≈ 178–181, anterior e abaixo do supercílio | Baixa em profundidade | Frontal grande e ampliação de cabeça |
| Pescoço e transição da nuca | 12–19 | 35–43 | 31–42 | X ≈ 0, Z ≈ 143–161, Y ≈ −21 a +17 | Média | Colar cinza frontal, contorno traseiro e lateral |
| Tronco em camisa, incluindo ombros | 57–65 | 86–94 | 40–51 | X ≈ 0, Z 94–156, Y ≈ −23 a +24 | Média em Y, alta no contorno frontal | Figura principal, costas e dois perfis |
| Peito entre mangas | 26–34 | 68–79 | 42–51 | X ≈ 0, centro em Z ≈ 126, Y ligeiramente anterior à pelve | Média | Faixas na frontal e saliência anterior no perfil |
| Cintura e parte alta da pelve | 16–23 | 49–58 | 31–42 | X ≈ 0, Z ≈ 87–109, Y ≈ −19 a +17 | Média | Barra da camisa, perfil de abdômen e costas |
| Braço superior exposto, cada | 23–30 | 16–22 | 20–28 | X ≈ ±40–43, Z 99–130, Y próximo ao plano dos ombros | Média | Contorno do braço frontal e detalhe da manga |
| Antebraço e punho, cada | 28–35 | 16–23 | 18–26 | X ≈ ±42–45, Z 81–115, punho levemente à frente do cotovelo | Média | Figura principal, detalhe muscular e posição lateral |
| Mão fechada, cada | 19–25 | 17–22 | 17–24 | X ≈ ±40–44, Z 75–99, Y ≈ +4 a +14 no centro | Média em X/Z, baixa em Y | Punhos na figura principal e sua silhueta traseira |
| Shorts e coxas cobertas, conjunto | 33–40 | 58–66 | 33–44 | Centrados em X, Z 62–99, Y ≈ −23 a +19 | Média | Bainhas na frontal e volumes em costas/perfis |
| Joelho e trecho visível da perna, cada | 15–21 | 19–25 | 20–28 | X ≈ ±20–25, Z 44–65, face anterior do joelho em Y+ | Média | Trecho cinza entre shorts e meiões, frontal e perfil |
| Meiões, panturrilhas e tornozelos, cada | 20–27 | 18–24 na panturrilha, 11–16 no tornozelo | 17–24 | X ≈ ±24–29, Z 22–48 | Média | Todos os quadros de corpo, com melhor leitura frontal |
| Chuteira, cada | 13–19 | 20–27 | 43–55 | Centro do apoio em X ≈ ±27–32, Z 12–29, Y do conjunto ≈ −24 a +29 | Média | Figura principal, vista lateral e detalhe da sola |
| Cauda completa e raiz presumida (V1/V2) | 64–84 | 32–48 | 29–50 | Raiz X ≈ 0 a −8, Y ≈ −18 a −24, Z ≈ 94–108. Extremo lateral X ≈ −44 a −51, extremo posterior Y ≈ −48 a −64 | Baixa | Frontal e traseira mostram gancho lateral. Perfis sustentam a curva posterior. Raiz está oculta. |
| Corpo grosso da cauda, seção local | 12–20 | 11–18 | 12–20 | Arco atrás da perna esquerda anatômica, parte baixa em Z ≈ 28–39 | Baixa | Detalhe da cauda e largura aparente na frontal |
| Ponta da cauda (V1/V2) | 9–15 no trecho terminal | 3–7 no trecho terminal | 3–7 no trecho terminal | Ponta em Z ≈ 66–73 na frontal/traseira, cerca de Z 31–42 no perfil para a leitura da extremidade inferior. Prioridade inicial para o retorno alto. | Baixa | Gancho frontal e traseiro em conflito com os perfis |
| Escudo do peito | 24–28 | 23–28 | 0,5–1,0 de relevo inicial de projeto | X ≈ 0, Z ≈ 109–136 na figura principal, sobre a curvatura anterior | Média no contorno, baixa no relevo | Figura principal e destaque do uniforme. Para incluir a ponta inteira, conferir o centro e o alcance vertical no blockout. |
| Estrela do peito | 6–8 | 6–8 | 0,5–1,0 de relevo inicial de projeto | X ≈ 0, centro Z ≈ 140 | Média no contorno, baixa no relevo | Figura principal e destaque do uniforme |

**Cauda:** Decisão do usuário em 24/12/2026: a cauda segue a REF-003 (central, gancho voltado para trás). As linhas de cauda acima descrevem a configuração lateral da V1/V2. Alvos estimados para a nova, ainda por revisar no validador: ponta em Z ≈ 88 mm e arco inferior em Z ≈ 54 mm.

O intervalo de altura do escudo inclui sua parte superior e sua ponta. Use o marco frontal v ≈ 137–187 px (Z ≈ 109–134), com ajuste visual da largura após vestir a camisa. O comprimento dos braços e das pernas é medido por região visível, com sobreposições em punho, joelho e tornozelo. Para a base, as áreas de apoio devem ser inspecionadas no polígono real do escudo, principalmente junto às quinas traseiras.

## Aceitação geométrica

- Altura total nominal de 200 mm, com verificação digital de ±0,5 mm. As duas solas devem apresentar regiões planas e coplanares em Z = 12 na proposta nominal.
- Conferir primeiro cinco relações na frontal: cabeça com crista ≈ 25% da altura total, largura dos ombros ≈ 45%, largura máxima dos braços ≈ 53%, separação entre centros dos apoios ≈ 54–64 mm e cintura na vizinhança de Z = 97. Ajustes que melhorem a coerência com a prancha devem ficar registrados.
- Em perfil, conferir focinho, queixo, crista/nuca, apoio do pé e arco da cauda. Em três quartos, conferir se a boca faz a transição entre a abertura frontal e a profundidade lateral. A frente da camisa deve ler como tecido sobre o tórax em ambos os perfis.
- A cauda deve aparecer central vista de trás, com o gancho voltado para trás no perfil (REF-003), mantendo folga das pernas.
- Para 180 mm, fator geométrico inicial de 0,90 antes de revisar espessuras, detalhes finos, folgas e conectores em mm reais. A altura final continua sendo medida da base à crista.
