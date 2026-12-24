# Inspeção anatômica · V1

**Gate G1 — silhueta: V1 experimental, não aprovada.** As dimensões principais e os apoios passam na inspeção digital. O focinho tem a projeção prevista, mas o sorriso e o olhar ainda dão à cabeça uma expressão mais dócil e arredondada que a do mascote na prancha. Essa diferença já aparece sem dentes ou cores e deve ser corrigida no volume.

Comparação visual da prancha original de 546 × 832 px com cinco renders de 640 × 720 px obtidos após reabrir o mesmo BLEND. As quatro vistas ortográficas usam a mesma escala. A vista oblíqua usa perspectiva. A prancha mostra o topo da base até na figura frontal, enquanto as ortográficas da V1 têm câmera nivelada. A forma da base deve ser comparada em três quartos. Para os perfis, parear pela direção do focinho.

| Vista | O que a geometria preserva | Desvio relevante |
| --- | --- | --- |
| [Frontal](../inspection/blockout_v01/01_frontal.png) | Ombros largos, cintura mais estreita, ambos os punhos separados do tronco, postura aberta, boca escavada e gancho à direita da imagem. | A margem da boca sobe pouco até os cantos e os supercílios parecem peças assentadas sobre os olhos. A prancha apresenta olhos mais fundos e queixo circundando um sorriso mais alto. O tórax tem pouco relevo sobre o abdômen. |
| [Traseira](../inspection/blockout_v01/02_traseira.png) | A cauda emerge da pelve, passa para a esquerda da imagem e deixa livres as duas solas. Há continuidade entre largura dos ombros e cintura. | A nuca termina num colar arredondado. A implantação da cauda surge abruptamente sob a cintura. A prancha oculta essa região, mas a junção ainda deveria sugerir continuidade anatômica. |
| [Lateral esquerda anatômica](../inspection/blockout_v01/03_lateral_esquerda.png) | Focinho anterior à órbita, crista inclinada para trás, mandíbula contínua, chuteira avançando à frente e cauda afastada da perna. | Maxila e queixo convergem em duas pontas de perfil. A frente da cabeça da referência é mais robusta; a transição focinho–órbita precisa de um plano intermediário mais definido. |
| [Lateral direita anatômica](../inspection/blockout_v01/04_lateral_direita.png) | A comparação do lado oposto confirma a projeção do focinho e a posição do cotovelo em relação à cintura. | O envelope dos braços está dentro da faixa, mas a passagem do deltoide ao braço é abrupta sob a manga. O antebraço tem um ventre pouco direcional e o punho parece engrossar de repente. |
| [Três quartos](../inspection/blockout_v01/05_tres_quartos.png) | Os dois apoios assentam no escudo, o arco caudal se distingue do quadril e a abertura da boca pertence a uma única malha com a face. | A órbita rasa e o contorno lateral simplificado da mandíbula dominam a expressão. Peitorais, mãos e cotovelos ainda têm pouca distinção de planos. Os pés mantêm o apoio, mas o perfil das chuteiras é mais arredondado que o da prancha. |

## Divergências e prioridades

1. **Rosto, bloqueador de G1.** Preservar a projeção anterior medida em Y = +36,30 mm. Redistribuir os volumes do focinho, das órbitas e da mandíbula dentro do envelope atual. Integrar o arco superciliar ao crânio e levar as comissuras mais para cima e para trás. Verificar frente, perfil e três quartos antes de qualquer dente.
2. **Tronco e braços.** A largura dos ombros ficou 3,40 mm acima do marco nominal de 90 mm, ainda na faixa de 86–94 mm. Manter os extremos e redistribuir volume dentro desse envelope. Diferenciar peitoral alto, deltoide coberto pela manga, cotovelo e afunilamento até a mão. Avaliar os planos com luz neutra.
3. **Cauda.** Ponta em Z = 71,86 mm, atendendo à leitura frontal de 66–73 mm. O ponto mais baixo do arco ficou em Z = 26,46 mm, cerca de 1,5 mm abaixo da faixa de 28–39 mm. Nos perfis, a ponta alta difere da extremidade baixa desenhada na prancha. Mantivemos a precedência frontal e traseira acordada no Prompt 01. A decisão estética sobre a junção da raiz continua aberta.
4. **Postura e base.** Separação amostral de 56 mm entre os centros das solas. As duas áreas assentam no escudo. Manter a posição dos pés enquanto se revisam joelho, panturrilha e chuteira.

## Condições da inspeção

Modelagem e renderização em Blender 4.3.2 via API Python em background. O arquivo contém malhas-base editáveis com subdivisão, organizadas por região, e câmeras de inspeção. A cabeça integra o recesso bucal por seções da própria superfície. Nos shorts, as duas pernas partilham a costura medial. Os volumes de roupa e pele sobrepõem-se em algumas regiões. A revisão usou os renders reais e edição das seções no gerador. A validação não incluiu uma sessão manual de Sculpt Mode, fatiamento nem ensaio físico. Ver [medições no BLEND](blockout_validation.md).
