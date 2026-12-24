<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Olhos, supercílios, mandíbula, boca e dentes

## HEAD-EYE — Olhos e órbitas

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-11 · requisitos RA-003 · referências REF-002, REF-003

Objetos Blender: Cabeça • focinho e mandíbula, Olho D, Olho E

Observado nas referências:

- Olho amendoado com esclera ampla, íris e pálpebra inferior marcada em anel
- Órbita funda sob o supercílio

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Globo dentro de cavidade profunda, pálpebras formando aro, olhar voltado para a frente e levemente para baixo. |
| Volumes primários | globo, cavidade orbital |
| Volumes secundários | pálpebra superior e inferior, íris em relevo |
| Transições | Aro contínuo com bochecha e supercílio. |
| Superfície | Lisa; íris definida por relevo ou cor. |
| Restrições | simetria bilateral; área visível de cada olho 6–7 mm de largura por 4–5 mm de altura (pedido do usuário); V6 (detalhes R-EYE, P4 e P30): a pálpebra de cima cobre parte da íris na diagonal, então a abertura fica mais baixa que os 4–5 mm da V5 |
| Estado na V2 | Globo recuado com pálpebra inferior discreta e área visível pequena. |
| Critérios de aceitação | olhar intenso sem depender de cor; área visível comparável à REF-002 |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-EYE-SPACING | REF-002 | front | 20.17 | 19.80 | -0.37 | compatível |
| M-EYE-HEIGHT | REF-002 | front | 165.96 | 165.90 | -0.06 | compatível |
| M-EYE-HEIGHT | REF-003 | side_left | 166.35 | 165.90 | -0.45 | compatível |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-007 | MEDIUM | Olho maior, com aro de pálpebras | Área visível pequena | Ampliar abertura palpebral e esculpir aro |

## HEAD-BROW — Supercílios

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-11 · requisitos RA-003 · referências REF-002, REF-003

Objetos Blender: Cabeça • focinho e mandíbula

Observado nas referências:

- Placas espessas em V, descendo para o centro
- Extremidade externa angulosa, com vinco superior
- Vale profundo entre os arcos

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Saliência óssea larga e facetada que cobre a metade superior do olho e se prolonga para a têmpora. |
| Volumes primários | arco superciliar |
| Volumes secundários | vinco superior, vale central |
| Transições | Contínuo com testa e ponte nasal. |
| Superfície | Planos suaves com um vinco legível. |
| Restrições | não elevar a crista nem alargar a cabeça além dos limites; dentro do contorno frontal da cabeça, sem sair para os lados; V6 (R-BROW): de perfil, pelo menos 2 mm à frente do globo ocular; o supercílio X+ é um pouco mais baixo de propósito (P7, by_design) |
| Estado na V2 | Arcos arredondados em forma de rolo, ponta externa bulbosa. |
| Critérios de aceitação | inclinação em V e pontas angulosas visíveis de frente e três quartos |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-EYE-SPACING | REF-002 | front | 20.17 | 19.80 | -0.37 | compatível |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-008 | LOW | Placas angulosas em V | Rolos arredondados com ponta bulbosa | Facetar e afinar a ponta externa |

## HEAD-JAW — Maxila, mandíbula e comissuras

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-03 · requisitos RA-004 · referências REF-002, REF-003

Objetos Blender: Cabeça • focinho e mandíbula

Observado nas referências:

- Boca aberta em U largo com comissuras altas junto aos olhos
- Mandíbula inferior curta e espessa, com lábio grosso
- Dobras de sorriso concêntricas na bochecha

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Maxila sob o focinho e mandíbula robusta em U, com lábio de seção arredondada e duas a três dobras atrás de cada comissura. |
| Volumes primários | maxila, corpo mandibular, ramo |
| Volumes secundários | lábios, dobras de comissura, queixo |
| Transições | Ramo funde-se ao masseter e ao pescoço. |
| Superfície | Dobras largas, imprimíveis; sem microvincos. |
| Restrições | queixo em Z≈149 mm; frente da mandíbula (Z 148–156) 12–16 mm atrás da ponta do focinho (Y 20–24); alvo pedido pelo usuário, sobre leitura estimada na REF-003; V6: queixo, frente e recuo da mandíbula são medidos nos eixos da cabeça, antes da inclinação de 8° (P29) |
| Estado na V2 | Sorriso em V com comissuras altas; mandíbula longa e fina de perfil; sem dobras. |
| Critérios de aceitação | mandíbula espessa de perfil; comissuras com dobras; boca compatível com duas arcadas |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-CHIN-HEIGHT | REF-002 | front | 136.33 | 136.91 | +0.58 | compatível |
| M-CHIN-HEIGHT | REF-003 | side_left | 137.06 | 136.91 | -0.15 | compatível |
| M-MOUTH-WIDTH | REF-002 | front | 29.26 | 31.60 | +2.34 | divergente |
| M-JAW-SETBACK | REF-003 | side_left | 15.26 | 3.44 | -11.82 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-005 | HIGH | Mandíbula curta e espessa, lábio grosso, dobras na comissura | Mandíbula longa e fina, sem dobras | Engrossar mandíbula e acrescentar dobras |

## HEAD-MOUTH — Cavidade oral, gengivas e língua

Prioridade P1 · estado na V2: `not_modeled` · tarefa G2-03 · requisitos RA-005 · referências REF-002, REF-003

Objetos Blender: Cabeça • focinho e mandíbula, Gengiva superior, Gengiva inferior, Língua

Observado nas referências:

- Cavidade escura e funda
- Gengiva contínua nas duas arcadas
- Língua baixa visível no perfil

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Recesso tridimensional com cordão gengival superior e inferior que sustenta os dentes e língua apoiada na mandíbula. |
| Volumes primários | cavidade |
| Volumes secundários | gengiva superior, gengiva inferior, língua |
| Transições | Gengivas acompanham o contorno interno dos lábios. |
| Superfície | Superfície simples; cor separa gengiva e interior. |
| Restrições | manter parede mínima entre cavidade e exterior, a calibrar no G3; V6 (P6, by_design): o canto da boca do lado X+ é mais alto de propósito |
| Estado na V2 | Recesso existe; sem gengivas e sem língua. |
| Critérios de aceitação | gengivas com largura suficiente para ancorar a raiz dos dentes |
| Evidência exigida | close da boca frontal e três quartos; seção ou render interno |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-MOUTH-WIDTH | REF-002 | front | 29.26 | 31.60 | +2.34 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-002 | HIGH | Gengivas e língua na cavidade | Cavidade lisa | Criar cordão gengival e língua |

## HEAD-TEETH — Dentes

Prioridade P1 · estado na V2: `not_modeled` · tarefa G2-03 · requisitos RA-006 · referências REF-002, REF-003

Objetos Blender: Dentes superiores, Dentes inferiores

Observado nas referências:

- Frontal: cerca de 14–16 dentes visíveis por arcada
- Perfil: cerca de 10 superiores e 9 inferiores por lado
- Superiores triangulares, com um par maior próximo ao centro; inferiores menores e arredondados na ponta
- Pontas superiores para baixo, inferiores para cima, levemente para fora

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Duas arcadas seguindo o U das gengivas, tamanhos decrescentes até as comissuras, raiz contínua na gengiva, sem dentes isolados. |
| Volumes primários | arcada superior, arcada inferior |
| Volumes secundários | par de dentes maiores |
| Transições | Base de cada dente fundida à gengiva e, se preciso, aos vizinhos. |
| Superfície | Faces lisas, pontas arredondadas para FDM. |
| Restrições | proposta de modelagem: 16 superiores e 14 inferiores (não é contagem observada); largura aparente estimada: central ≈2,0 mm, cantos ≈0,8 mm; o mínimo de trabalho do risco é 0,9–1,0 mm; largura mínima de 0,9 mm medida a 1 mm da ponta, com a raiz dentro da gengiva; V5: a pedido do usuário, bases maiores e quase encostadas, par central de cima maior e dente da frente entre 1/4 e 1/3 da abertura da boca; V6 (R-TEETH): cerca de 14 superiores triangulares e 12 inferiores de ponta mais cheia, a pedido do usuário; substitui a proposta 16/14 |
| Estado na V2 | Ausentes. |
| Critérios de aceitação | duas arcadas visíveis de frente e nos perfis; nenhum dente abaixo da espessura calibrada |
| Evidência exigida | closes frontal e laterais; medição de largura mínima; cupom impresso no G3/G4 |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-MOUTH-WIDTH | REF-002 | front | 29.26 | 31.60 | +2.34 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-001 | CRITICAL | Duas arcadas geométricas ancoradas | Sem dentes | Modelar arcadas depois das gengivas |
