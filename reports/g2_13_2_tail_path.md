# G2-13, revisão 2: caminho da cauda (V7 → V7.2)

Situação: **aprovada pelo usuário em 25/12/2026** (commit aprovado: a500a86). O contrato de interfaces passou a `frozen` e a V7.2 é versão protegida.

## O que o usuário pediu

O contorno da V7 foi aprovado, exceto a cauda: de frente, a parte de baixo aparecia como uma bola entre as pernas, embaixo do short. UD-021 define o caminho: raiz aprovada no meio, descida pelo centro das costas, desvio para o lado esquerdo anatômico (X−), gancho para trás e para cima e ponta por fora da perna esquerda. UD-020 (duas estrelas na plaquinha do peito) só foi registrada; vale para a G3-03.

## O que mudou

- `blender/blockout/mascote_sculpt_v07_2.blend` é a V7 com a malha `Cauda` trocada. Os outros 27 objetos são idênticos (SHA-256 de malha, transformação e materiais).
- Acima de `tail_root` a raiz é a da V7 (diferença máxima de 0,001 mm; a seção continua com 153,5 mm²).
- Abaixo dele, o campo passa gradualmente da forma da V7 para o caminho novo (`scripts/sculpt_v07_2/tail.py`). A primeira montagem deixava um degrau na emenda, que foi eliminado.
- No contrato, só `tail_segment` mudou: agora fica do lado esquerdo, em [−33,05; −36,86; 44,93], com seção de 18,63 × 18,86 mm, medida na V7.2. O item declara o arquivo, o commit e o hash dessa geometria.

## Regras medidas

Vistas ortográficas a 4 px/mm; o quadro completo está em [sculpt_v07_2_validation.md](sculpt_v07_2_validation.md).

| Regra | Resultado |
| --- | --- |
| De frente, nada da cauda entre as pernas, abaixo do short | 0 pixels |
| De frente, ponta por fora da perna esquerda, sem encostar | X −44,7; folga de 11,5 mm no plano |
| Altura da ponta (entre meião, Z 55,3, e bainha, Z 66,9) | Z 66,4 |
| Arco inferior (faixa 28–39) | Z 35,5 |
| De costas, centrada até o desvio | Z 107 a 89; depois, só do lado esquerdo |
| Folga cauda–pernas (mínimo 5 mm) | 8,3 mm |
| Folga cauda–base (mínimo 20 mm); a ponta não toca a base | 23,5 mm |
| Folga cauda–short abaixo de Z 80 (mínimo 1 mm) | 1,3 mm |

## Contorno contra as referências

| Vista | Referência | V7: média / P95 / máx. (mm) | V7.2: média / P95 / máx. (mm) |
| --- | --- | ---: | ---: |
| Frente | REF-002 | 39,6 / 42,9 / 43,1 | 1,42 / 6,04 / 8,59 |
| Costas | REF-003 | 0,68 / 1,25 / 2,00 | 16,2 / 42,7 / 43,7 |
| Perfil esquerdo | REF-003 | 0,75 / 1,77 / 4,01 | 5,71 / 16,3 / 19,1 |
| Perfil direito | REF-003 | 0,65 / 1,12 / 3,82 | 6,76 / 16,8 / 19,0 |

As duas referências discordam, então o caminho não coincide com as duas ao mesmo tempo:

- **De frente** a cauda passou a acompanhar a REF-002: extremo lateral 50,9 mm (referência 51,7) e arco a 23,4 mm das solas (24,0). A média de 1,42 mm ainda passa do erro de leitura (1,00 mm), principalmente por causa da ponta.
- **A ponta** está a 54,4 mm das solas; na REF-002 está a 62,9 mm (Z 75), acima da bainha. Ficou em Z 66,4 porque UD-021 pede a ponta entre a bainha e o meião.
- **De costas e de perfil** o afastamento da REF-003 é o previsto: o gancho vai para o lado e o arco desce 18 mm abaixo do da REF-003.

## Limites conhecidos

- **A descida central é curta.** A fenda entre as pernas do short sobe até Z 79. Como a cauda não pode aparecer nela de frente, o desvio começa logo abaixo da raiz. Descer mais pelo centro exigiria mexer no short, fora deste escopo.
- **Folga de 1,3 mm** entre a cauda e o short logo abaixo da raiz. A conferir no G3, ao definir divisão e paredes.
- Medido em Blender 4.0.2, sem verificação cruzada com o 4.3.2.

## Verificações

Validador da V7.2 sem pendência; seis defeitos injetados; validador e sabotagens da V7 repetidos; contrato de interfaces; kit ES-03; testes em `tests/es03`; arquitetura de agentes.

## Como reproduzir

```bash
V072_OUT=/tmp/v072.blend blender -b blender/blockout/mascote_sculpt_v07.blend --python-exit-code 1 -P scripts/sculpt_v07_2/build.py
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/sculpt_v07_2/validate.py
```
