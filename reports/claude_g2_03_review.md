# Parecer técnico da G2-03 (V4)

Malha: `blender/blockout/mascote_sculpt_v04.blend`. Medidas, dentes e prova de regressão:
[sculpt_v04_validation.md](sculpt_v04_validation.md). A comparação com REF-002 e REF-003 foi feita em
particular, porque as referências não podem ser publicadas (RG-009).

![Boca, V3 e V4](../inspection/sculpt_v04/comparacao_boca.png)

![Cabeça, V3 e V4](../inspection/sculpt_v04/comparacao_cabeca.png)

## Situação dos achados

| Achado | O que mudou | Situação | O que ainda difere da referência |
| --- | --- | --- | --- |
| F-001 dentes (CRITICAL) | Duas arcadas geométricas, 16 superiores e 14 inferiores, com o par maior perto do meio e tamanhos caindo até as comissuras. Menor largura a 1 mm da ponta: 1,09 mm. Menor raiz dentro da gengiva: 1,27 mm. | Tratado; aguarda aprovação visual | Os dentes da referência são mais cheios e quase se tocam; na V4 sobra 0,4 mm entre os de cima e 0,7 mm entre os de baixo. De perfil, os últimos inferiores ficam atrás da parede da mandíbula. |
| F-002 gengivas e língua (HIGH) | Cordão gengival superior e inferior seguindo o teto e o assoalho medidos na malha, e língua baixa com sulco no meio. | Tratado; aguarda aprovação visual | As gengivas são cordões lisos, sem o recorte entre os dentes. A cor vermelho-escura é o conflito C-MOUTH-001. |
| F-005 mandíbula (HIGH) | Frente passou de Y 32,9 para 23,5, isto é, de 3,4 para 12,8 mm atrás do focinho, com o queixo em Z 148,8. Lábio grosso com rebordo à frente da gengiva, borda lateral baixada e duas dobras atrás de cada comissura. | Tratado; aguarda aprovação visual | Na referência a mandíbula fica um pouco mais atrás (leitura de 15 mm) e as dobras são mais redondas e separadas das pregas branquiais. |

`engineering/quality/v02_findings.csv` descreve a V2 e mantém os três em `open` até a aprovação visual.

## Decisões do pedido

- **Mandíbula:** alvo de 12–16 mm atrás do focinho atingido (12,8). A leitura da REF-003 está no kit como
  `reference_estimate` (M-JAW-SETBACK, 15,3 mm).
- **Contagem 16/14:** mantida.
- **Maxila e lábio superior:** não mudaram. A gengiva superior se apoia no teto da boca já existente. Os
  17 688 vértices acima da linha do lábio estão nas posições da V3.
- **Largura da boca:** mantida em 31,6 mm. Reduzir exigiria mover a comissura, que é comum ao lábio superior e à
  bochecha, e a redução era opcional.
- **Cor:** nada decidido. As peças usam o material neutro do modelo; C-MOUTH-001 fica para o G3.

## Ressalvas

- No alto e no fundo da boca, de perfil, há um pequeno degrau em ângulo junto à comissura. Ele é da borda do
  lábio superior, que já existia na V3 e não podia mudar.
- A largura da cabeça acima de Z 163 foi de 40,14 para 40,86 mm por causa das bordas das dobras (faixa 36–43).
- As gengivas, a língua e os dentes são sólidos separados que atravessam uns aos outros e a cabeça. A união, a
  parede entre a boca e o exterior e a impressão dos dentes (RM-003, RM-008) ficam para o G3 e o G4.
- 0,9 mm é uma largura geométrica. Só o cupom impresso diz se o dente sai e resiste.
- Só Blender 4.0.2 foi usado. A 4.3.2 continua sem verificação.

## Como refazer

```bash
V04_OUT=<destino>.blend blender -b blender/blockout/mascote_sculpt_v03.blend --python-exit-code 1 -P scripts/sculpt_v04/build.py
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v04/validate.py
```

```bash
blender -b blender/blockout/mascote_sculpt_v04.blend -P scripts/render_blockout_v02.py -- inspection/sculpt_v04 01,02,03,04,05,06,07,08,12,13,14
```

```bash
blender -b blender/blockout/mascote_sculpt_v03.blend -P scripts/render_blockout_v02.py -- inspection/sculpt_v04/v3 12,13,14
```

```bash
python3 scripts/sculpt_v04/sheets.py
```

A mandíbula fica em `scripts/sculpt_v04/jaw.py`; gengivas, língua e dentes em `scripts/sculpt_v04/mouth.py`.
`build.py` recusa a V1, a V2 e a V3 como destino.

## Decisão do usuário

Em 24/12/2026 a G2-03 foi aprovada como etapa intermediária e integrada na main. A forma geral da cabeça será
revista numa tarefa integrada (V5).
