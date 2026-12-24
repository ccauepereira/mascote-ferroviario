# Parecer técnico da G2-12, expressão e detalhes do rosto e do pescoço (V6)

O pedido do usuário chama esta tarefa de G2-11. No kit ela é a **G2-12**, porque G2-11 já identifica a revisão que
gerou a V5; a branch mantém o nome pedido, `feat/g2-11-face-details`.

Malha: `blender/blockout/mascote_sculpt_v06.blend`, a partir da V5. Todas as medidas, a tabela completa dos detalhes e a
prova de que o corpo não mudou estão em [sculpt_v06_validation.md](sculpt_v06_validation.md). A comparação com REF-002 e
REF-003 foi feita em particular, na mesma escala (RG-009). **O usuário aprovou a V6 em 24/12/2026.**

![Cabeça, V5 e V6](../inspection/sculpt_v06/fase_C_cabeca.png)

![Olhos e focinho, V5 e V6](../inspection/sculpt_v06/fase_C_olhos_e_focinho.png)

![Boca e pescoço, V5 e V6](../inspection/sculpt_v06/fase_C_boca_e_pescoco.png)

As pranchas das fases A e B estão na mesma pasta.

## Como funciona

`engineering/specifications/face_details.json` é a fonte da forma: 36 itens (6 da referência, 30 propostas), cada um com
`enabled` e `intensity`. `scripts/sculpt_v06/build.py` lê o arquivo. Para testar sem editar o catálogo:
`V06_OFF=P8,P13` desliga camadas e `V06_PHASE=A` ou `B` para antes. Tabela legível:
[FACE_DETAILS.md](../docs/reverse_engineering/FACE_DETAILS.md).

## Diagnóstico do pedido

| Item | V5 | V6 |
| --- | --- | --- |
| 4. Olhos saltados | Supercílio 2,3 mm à frente do globo no corte; íris descoberta | 4,9 mm à frente; pálpebra cobre 35% da íris (44% do lado direito, 26% do esquerdo) |
| 5. Supercílios | 23° de inclinação | 32°, em placa grossa; 1,1 mm além da V5 no contorno frontal e ainda dentro das bochechas |
| 6. Queixo e pescoço | 131° entre mandíbula e pescoço; pescoço visível em 0,7 mm | 84°; pescoço visível em 4,0 mm de cada lado |
| 7. Dobras do sorriso | Alisadas | Três sulcos, de 0,55 a 0,84 mm |
| 8. Brânquias | Quase invisíveis | Cinco fendas de 0,51 a 0,54 mm |
| 9. Dentes e lábio | 16 e 14, em estaca; lábio em rolo | 14 e 12, bases encostadas, triangulares em cima e cheios embaixo; lábio de borda fina |

## Inclinação de 8° (P29)

Coube nos limites. A ponta da nadadeira subiria a Z 203,4; a nadadeira ficou **3,5 mm mais baixa** (de 10,8 para 7,4 mm
acima do crânio, medidos na vertical da cabeça) e o topo ficou em Z 200,00. O tamanho da cabeça não mudou.

## Maior desvio do contorno contra a V5 inclinada

De frente: 0,3 mm no crânio e no rosto, 1,1 mm nos supercílios. De perfil: 1,3 mm na testa, 1,4 mm no crânio, 1,5 mm no
focinho (plano da ponte, P15), 0,8 mm no queixo e 2,1 mm na nuca (trapézio, P26). As mudanças pedidas chegam a 1,7 mm de
frente e 4,1 mm de perfil no pescoço. A nadadeira muda 3,5 mm pela redução.

## O que merece o seu olhar

- **No limite da tolerância:** focinho mais largo em proporção que na referência (0,45 contra 0,39;
  tolerância 0,06). A largura do focinho vem do contorno aprovado da V5.
- **Supercílio menos inclinado que na referência:** 32° contra 40°.
- **Detalhes no mínimo de impressão:** quase todos os sulcos têm entre 0,50 e 0,60 mm. Passam no critério, mas só o cupom
  do G3/G4 diz se imprimem bem.
- **Raiz dos dentes:** a menor tem 0,87 mm dentro da gengiva (1,28 na V5), porque a gengiva recortada (P22) recua no
  meio do dente.
- **Limites pedidos por região:** a abertura do olho direito tem 4,2 mm e a do esquerdo 3,9 mm; o alvo da V5 era 4–5 mm.
  A pálpebra mais baixa é parte da R-EYE.
- **Parede entre a boca e o vão do queixo:** a curva para dentro afinou o piso da boca, que foi engrossado por dentro, onde
  não aparece: o ponto mais fino da mandíbula tem 1,75 mm. O ponto mais fino da cabeça fica entre um poro e a narina (0,92 mm).
- **Tolerâncias:** foram definidas por mim, a partir do erro de leitura das referências. Elas ajudam, mas não
  substituem a aprovação visual.
- P6 e P7 deixam a cabeça assimétrica só no canto da boca e no supercílio X+; o resto é simétrico (até 0,07 mm).

## Referências de apoio

Usadas REF-006 (poros) e REF-007 (tubarão-branco), guardadas em `references/private/`. A Wikimedia Commons informa **CC BY
2.5** para a REF-007, e não CC BY-SA 3.0 como no pedido. REF-005, REF-008, REF-009 e REF-010 não foram baixadas nem usadas.

## Limites

- As peças da boca e os olhos são sólidos separados; a união fica para o G3. Sem fatiamento, cupom, STL ou 3MF.
- A zona branca (P1) é só separação de material; a cor final fica para o G3.
- F-001, F-002, F-005, F-007 e F-008 foram resolvidos com a aprovação visual. C-MOUTH-001 (cor da boca) continua aberto.
- Só Blender 4.0.2 foi usado.

## Como refazer

```bash
V06_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v05.blend --python-exit-code 1 -P scripts/sculpt_v06/build.py
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v06/validate.py
blender -b blender/blockout/mascote_sculpt_v06.blend -P scripts/render_blockout_v02.py -- <pasta V6>
blender -b blender/blockout/mascote_sculpt_v05.blend -P scripts/render_blockout_v02.py -- <pasta V5>
python3 scripts/sculpt_v06/sheets.py <pasta V5> <pasta V6> C
```
