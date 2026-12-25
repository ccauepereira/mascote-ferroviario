# PARTS-01 · Chuteiras, meiões e base em escudo

As três peças estão modeladas, exportadas e conferidas: 68 verificações, nenhuma pendência de medida. **Falta a aprovação visual do usuário.** Fatiamento, encaixe e impressão não foram testados.

Branch `feat/parts-01`, criada de `feat/g2-13-2-tail-path` (`5f73cc4`, V7.2 aprovada). Nenhum `.blend` do corpo, contrato, backlog ou handoff foi alterado; o registro no backlog fica para a integração (G2-10).

![Chuteira e meião](../fabrication/parts_01/renders/prancha_pecas.png)

![Peças montadas na V7.2, sem a base](../fabrication/parts_01/renders/prancha_conjunto_sem_base.png)

## Decisões que tomei e precisam do seu aval

1. **Letras da base giradas.** Com a faixa na frente e a ponta para trás, o escudo inteiro fica de cabeça para baixo para quem olha de frente. Como a UD-017 pede "FAC de frente para quem olha", girei as letras para ficarem legíveis e pus a metade vermelha à esquerda de quem olha, como no escudo do peito. O contorno e as demais áreas são os do SVG. A versão com o escudo rígido, igual ao original, também está pronta (`base_letras_escudo.blend`, privada).
2. **A sola entra 0,6 mm na base.** Um rebaixo de 0,6 mm com a sola parando em Z 12 deixaria a chuteira suspensa. A sola desce até Z 11,4, dentro do rebaixo. O plano de contato do contrato continua em Z 12 e a altura total continua 200 mm.
3. **Listras paralelas à borda do meião.** Os planos de corte são perpendiculares à normal de `sock_top` (inclinada 8,8°), como nas referências, e não ao eixo tornozelo–joelho.

## Chuteiras

| Item | Medida | Limite |
| --- | --- | --- |
| Pegada × `right_sole` / `left_sole` | 0,061 / 0,078 mm | ≤ 0,1 |
| Boca × `right_ankle` / `left_ankle` | 0,029 / 0,030 mm | ≤ 0,1 |
| Sola lisa (UD-008) | plana em 0,01 mm | sem travas |
| Borda da sola acima da base | 2,60 a 2,95 mm, com friso de 0,67 mm | 2,5 a 3 |
| Costuras (profundidade × largura) | 0,50–0,55 × 1,1–1,3 mm | ≥ 0,5 × 0,8 |
| Cadarço (relevo × largura a meia altura) | 0,82 × 0,96 mm, 5 cruzamentos | ≥ 0,5 × 0,9 |

- A lingueta sobe a Z 32,8; a chuteira lisa da V7.2 ia a 30,8. Comprimento e largura não passam dos da V7.2.
- As costuras saíram mais largas que os 0,8 mm pedidos, porque mais estreitas não chegavam a 0,5 mm de profundidade nesta malha.
- A subida da ponta é discreta (a borda da sola cresce 0,35 mm), porque a pegada tem de encostar inteira na base.

## Meiões

| Item | Medida | Limite |
| --- | --- | --- |
| Topo × `right_sock_top` / `left_sock_top` | 0,050 / 0,051 mm | ≤ 0,1 |
| Base × `right_ankle` / `left_ankle` | 0,029 / 0,030 mm | ≤ 0,1 |
| Listra preta / vermelha, abaixo da borda | 3,0–5,1 / 6,4–8,4 mm | REF-002/003 |
| Divisa entre as cores | vértices coincidentes; sulco em V de 0,3 mm | sem vão nem sobreposição |
| Canelado (profundidade × largura) | 0,55–0,58 × 0,81–1,34 mm | 0,5 × 0,8 |

- Punho dobrado de 9,5 mm de altura, 0,72 mm mais grosso que a perna.
- O meião é maciço e termina num plano em `sock_top`. A perna da G2-14 precisa ser cortada nesse plano na integração.
- O canelado é mais grosso que o da referência, pelo mínimo de impressão.

## Base

Menor largura que cumpre todas as regras: **134,66 mm, usada 134,7 × 125,8 × 12 mm**.

| Regra | Resultado |
| --- | --- |
| Faixa "FAC" livre à frente das biqueiras (≥ 2 mm) | 2,0 mm; as letras ficam a 5,4 mm |
| Solas dentro da área branca interna (≥ 3 mm) | 3,02 mm. **É a regra que define o tamanho** |
| Centro de massa dentro da base (≥ 8 mm) | 38,5 mm com a base; 34,7 mm só o mascote |
| Cauda sem tocar a base | 23,5 mm acima |
| Mesas de 220 × 220 e 260 × 260 mm | cabe nas três |

Cálculo: a biqueira está em Y 23,17, então a faixa termina em Y 25,17. Daí para trás o escudo afunila, e a escala cresce até o ponto crítico da sola ficar a 3 mm da borda branca: 0,8263 mm por unidade do SVG × 163,01 unidades.

A base passa da estimativa inicial da `geometry_spec` (104 a 116 mm). Não parei porque, na montagem, ela fica proporcional ao mascote (braços com 107 mm). Tamanhos menores exigem abrir mão de uma regra:

| Opção | Tamanho | O que muda |
| --- | --- | --- |
| **Feita** | 134,7 × 125,8 mm | nada |
| Solas até a borda preta | 127,2 × 118,8 mm | as solas podem cobrir parte da borda branca |
| Sem a margem de 3 mm | 126,7 × 118,4 mm | a sola encosta na linha da borda branca |
| 116 mm | 116 × 108 mm | a sola passa 4,1 mm da borda branca |

- Seis regiões de cor em três sólidos: as cores ocupam só 1,2 mm no topo e o resto é preto. O chanfro superior é de 0,6 mm. Sem estrelas e sem texto lateral.
- A soma dos três sólidos é igual ao volume da base inteira (diferença de 0,01 mm³).
- **A cauda passa 28,7 mm para fora do contorno da base**, atrás e do lado esquerdo. Vale considerar na embalagem.

## Massas (PLA maciço, 1,24 g/cm³)

| Peça | Volume (mm³) | Massa (g) |
| --- | ---: | ---: |
| Chuteira, cada | 7.758 | 9,6 |
| Meião, cada (branco 7,5 · preto 1,3 · vermelho 1,2) | 8.001 | 9,9 |
| Base (preto 154,6 · branco 5,6 · vermelho 1,8) | 130.716 | 162,1 |
| **Total** | **162.234** | **201,2** |

São valores de peça maciça; com preenchimento parcial, a base cai bastante. Purga e suportes só saem no fatiador.

## Arquivos

- `blender/parts/parts_01/parts_01.blend`: chuteiras e meiões.
- `fabrication/parts_01/`: `chuteira_D`, `chuteira_E`, `meiao_D` e `meiao_E` em 3MF (cada cor é um objeto, `peça_cor`) e um STL por sólido de cor.
- `engineering/specifications/parts_01.json`: parâmetros, medidas, pinos sugeridos (dois por pé) e todas as verificações.
- `scripts/parts_01/`: forma, construção, base, exportação, validação e renders.
- **Fora do git**, em `references/private/parts_01/`: base em BLEND, STL e 3MF, montagem com a V7.2, renders e a comparação com a REF-002/003.

Os arquivos exportados usam as coordenadas do projeto. No fatiador, abra o 3MF como **um só objeto com várias partes**; soltas, as listras do meião cairiam na mesa.

## Verificações

- STL e 3MF foram relidos: mesmos triângulos, caixas, volumes, nomes e cores, todos fechados. O 3MF segue o caminho da CAD-00, mas a `lib3mf` não existe nesta máquina, então a releitura foi feita só com leitor próprio.
- O validador acusou os erros provocados: listra 0,2 mm fora do lugar, chuteira deslocada 0,3 mm, pegada deslocada 0,15 mm e face removida.
- `validate_kit.py`, `check_agent_architecture.py` e os 49 testes de `tests/es03` passaram. V1 a V7.2 têm os mesmos hashes da `main`.
- Medido em Blender 4.0.2; não verificado no 4.3.2.

## Pendências

- Letras "FAC": aprovação do clube, inclusive se elas podem ser giradas na base.
- G3: conectores e folgas. Hoje a folga é zero nos dois encaixes (meião na chuteira e chuteira na base); impressas assim, as peças não entram. A parede da boca da chuteira tem 1,3 mm no ponto mais fino medido.
- G3/G4: imprimir o meião com o plano das listras paralelo à mesa reduz as trocas de cor.
- G2-14: cortar a perna no plano de `sock_top`.

## Como reproduzir

```bash
python3 scripts/parts_01/surfaces.py shoe /tmp/parts01
```

```bash
python3 scripts/parts_01/surfaces.py sock /tmp/parts01
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/build.py -- /tmp/parts01
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/base.py
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- pecas /tmp/parts01/pecas.json
```

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- base /tmp/parts01/base.json
```

O `base.py` precisa do `escudo_limpo.svg` em `references/private/`. O `--letras escudo` gera a versão rígida.
