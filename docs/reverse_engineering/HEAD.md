<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Cabeça, focinho, nadadeira dorsal e pescoço

## HEAD-CRANIUM — Crânio

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-01 · requisitos RA-001 · referências REF-003, REF-002, REF-001

Objetos Blender: Cabeça • focinho e mandíbula

Observado nas referências:

- Cúpula larga na altura das bochechas, com sulco mediano da testa até a ponta do focinho
- Nuca alta e contínua com o pescoço espesso

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Volume craniano ovalado, mais largo nas bochechas que na testa, com quilha mediana rasa e nuca que desce sem degrau até a gola. |
| Volumes primários | calota, bochechas/masseter |
| Volumes secundários | quilha mediana, têmporas |
| Transições | Sem degrau para pescoço e base da nadadeira. |
| Superfície | Lisa nos planos grandes; sulcos apenas onde há dobra anatômica. |
| Restrições | cabeça com crista 48–53 mm de altura; largura 36–43 mm; profundidade do focinho à nuca, sem a nadadeira, 52–66 mm (PC-003); de frente, largura nas bochechas pelo menos 1,2 × a largura nos supercílios; alvo do usuário sobre leitura estimada na REF-002 |
| Estado na V2 | Crânio e crista numa malha única; topo liso, sem quilha mediana. |
| Critérios de aceitação | silhueta frontal e lateral reconhecível como tubarão |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-HEAD-HEIGHT | REF-002 | front | 51.67 | 51.09 | -0.58 | compatível |
| M-HEAD-HEIGHT | REF-003 | side_left | 50.94 | 51.09 | +0.15 | compatível |
| M-HEAD-WIDTH | REF-002 | front | 36.98 | 39.84 | +2.86 | divergente |
| M-HEAD-DEPTH | REF-003 | side_left | 64.23 | 60.84 | -3.39 | divergente |

## HEAD-SNOUT — Focinho e narinas

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-01 · requisitos RA-002 · referências REF-003, REF-002

Objetos Blender: Cabeça • focinho e mandíbula

Observado nas referências:

- Perfil cônico, ponta arredondada alta que recua por baixo até a arcada superior
- Ponta larga de frente, com duas narinas pequenas em fenda
- Ponte nasal contínua entre os supercílios

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Cone de base larga: plano superior quase reto e descendente, ponta rombuda, face inferior recuando em diagonal para a maxila. Narinas pequenas, inclinadas, na face ântero-superior. |
| Volumes primários | corpo do focinho, maxila |
| Volumes secundários | lóbulo da ponta, recesso das narinas |
| Transições | Funde-se às órbitas pela ponte nasal e à maxila sem vinco. |
| Superfície | Lisa; narinas com recesso mínimo imprimível. |
| Restrições | ponta anterior em Y 35,8–40 mm (PC-002) |
| Estado na V2 | Ponta rombuda que cai para baixo, narinas redondas e grandes; o conjunto lê como réptil. |
| Critérios de aceitação | perfil cônico de tubarão nas duas laterais; narinas em fenda |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SNOUT-HEIGHT | REF-002 | front | 160.61 | 159.27 | -1.34 | compatível |
| M-SNOUT-HEIGHT | REF-003 | side_left | 159.95 | 159.27 | -0.68 | compatível |
| M-HEAD-DEPTH | REF-003 | side_left | 64.23 | 60.84 | -3.39 | divergente |
| M-SNOUT-BEYOND-CHEST | REF-003 | side_left | 18.70 | 15.62 | -3.08 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-003 | HIGH | Focinho cônico de tubarão, ponta alta que recua por baixo | Ponta rombuda que cai e mandíbula comprida | Refazer o perfil sagital do focinho dentro do envelope Y |
| F-006 | MEDIUM | Narinas pequenas em fenda | Dois furos redondos grandes | Reduzir e alongar os recessos |

## HEAD-FIN — Nadadeira dorsal

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-01 · requisitos RA-001 · referências REF-003, REF-002, REF-001

Objetos Blender: Cabeça • focinho e mandíbula

Observado nas referências:

- Lâmina grande e triangular, bordo de ataque longo desde o alto da testa
- Ponta varrida para trás e bordo de fuga côncavo

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Nadadeira de base larga começando no alto do crânio e descendo até a nuca, espessura decrescente até o bordo. |
| Volumes primários | lâmina |
| Volumes secundários | bordo de fuga côncavo, filete de base |
| Transições | Filete largo na união com o crânio. |
| Superfície | Lisa, bordos arredondados. |
| Restrições | topo em Z=200 mm, altura total inalterada; V6: altura reduzida para manter o topo em Z=200 com a cabeça inclinada; pelo menos 2,6 mm a 1 mm da borda |
| Estado na V2 | Lâmina estreita e pequena na parte de trás do crânio. |
| Critérios de aceitação | silhueta lateral com a nadadeira grande da REF-003; espessura mínima calibrável |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-FIN-ABOVE-SKULL | REF-002 | front | 9.59 | 7.44 | -2.15 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-004 | HIGH | Nadadeira grande e varrida para trás | Lâmina pequena e estreita | Alargar a base e a lâmina mantendo o topo em Z=200 |

## NECK — Pescoço e nuca

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-01 · requisitos RA-007 · referências REF-002, REF-003

Objetos Blender: Cabeça • focinho e mandíbula, Camisa • caixa torácica

Observado nas referências:

- Pescoço quase tão largo quanto a cabeça
- Três dobras curvas paralelas na lateral, evocando brânquias
- Entra por baixo da gola

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Coluna grossa e cônica com dobras curvas atrás da mandíbula. |
| Volumes primários | coluna cervical |
| Volumes secundários | três dobras branquiais |
| Transições | Sem colar solto; gola assenta sobre o pescoço. |
| Superfície | Sulcos largos e rasos. |
| Restrições | não alterar a largura da gola sem revisar a camisa; V6 (R-NECK): curva para dentro sob o queixo e pescoço visível dos lados da mandíbula, de frente |
| Estado na V2 | Volume liso, sem dobras. |
| Critérios de aceitação | dobras legíveis nas laterais e três quartos |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-HEAD-DEPTH | REF-003 | side_left | 64.23 | 60.84 | -3.39 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-009 | MEDIUM | Três dobras branquiais | Pescoço liso | Esculpir dobras largas |
