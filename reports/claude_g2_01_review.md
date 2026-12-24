# Parecer técnico da G2-01 (V3)

Malha: `blender/blockout/mascote_sculpt_v03.blend`. Medidas e prova de regressão:
[sculpt_v03_validation.md](sculpt_v03_validation.md). A comparação com REF-002 e REF-003 foi feita em
particular, na mesma escala, porque as referências não podem ser publicadas (RG-009).

![Cabeça, V2 e V3](../inspection/sculpt_v03/comparacao_cabeca.png)

## Situação dos achados

| Achado | O que mudou | Situação | O que ainda difere da referência |
| --- | --- | --- | --- |
| F-003 focinho | O dorso desce em rampa contínua até uma ponta mais fina, e o rebordo de baixo recua em diagonal até o lábio. Focinho em Y 36,29. | Resolvido no focinho e na maxila; aguarda aprovação visual | A mandíbula da V2 ainda chega quase tão à frente quanto o focinho. Na REF-003 ela é mais curta, e isso é da G2-03 (F-005). O focinho visível também parece mais curto, porque o supercílio da V2, protegido, avança sobre ele: avaliar na G2-02. |
| F-004 nadadeira | Lâmina varrida, com ataque convexo, ponta para trás (Y −19,9 → −28,2) e fuga côncava até a nuca. Topo em Z 200, profundidade da cabeça 64,45 mm. | Resolvido; aguarda aprovação visual | A REF-002 mostra a ponta levemente torcida para um lado. A V3 é simétrica, como a REF-003 de costas. |
| F-006 narinas | Dois furos redondos viraram fendas oblíquas nas laterais da ponta, com cerca de metade da profundidade. | Resolvido; aguarda aprovação visual | Na referência a fenda é mais escura; parte disso é cor, não relevo. |
| F-009 dobras | Três pregas curvas atrás da mandíbula, dos dois lados, com 1,3 a 1,6 mm de profundidade. | Resolvido; aguarda aprovação visual | Na referência elas se prolongam para baixo da gola e para a frente do pescoço. |

`engineering/quality/v02_findings.csv` descreve a V2 e continua com os achados em `open` até a aprovação visual.

## Limites

- Nenhum limite dimensional impediu a forma. A profundidade usou 64,45 dos 66 mm permitidos.
- Olhos, supercílios, mandíbula e boca estão nas posições da V2, vértice a vértice.
- A camisa não mudou. O pescoço é o da V2 até Z 155 e até Z 162 na nuca, para a gola continuar assentada.
- O canto do lábio superior à frente de Y 23 pertence à maxila e acompanhou o focinho.
- Espessura da nadadeira: 2,6 a 3,6 mm na ponta (Z 197 a 198,5, a 1 mm da borda) e cerca de 7 mm na base. O
  contorno é arredondado e afina até zero. A resistência impressa não foi testada.
- Só Blender 4.0.2 foi usado. A 4.3.2 continua sem verificação.

## Como refazer

```bash
V03_OUT=<destino>.blend blender -b blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 -P scripts/sculpt_v03/build.py
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v03/validate.py
blender -b blender/blockout/mascote_sculpt_v03.blend -P scripts/render_blockout_v02.py -- inspection/sculpt_v03 01,02,03,04,05,06,07,08
python3 scripts/sculpt_v03/sheets.py
```

A forma fica em `scripts/sculpt_v03/head.py`. `build.py` recusa a V1 e a V2 como destino.
