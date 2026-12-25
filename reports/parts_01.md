# PARTS-01 · Chuteiras, meiões e base em escudo

As três peças estão modeladas, exportadas e conferidas: 77 verificações, nenhuma pendência de medida. **Falta a aprovação visual do usuário.** Fatiamento, encaixe e impressão não foram testados.

Branch `feat/parts-01`, criada de `feat/g2-13-2-tail-path` (`5f73cc4`, V7.2) e conferida na **V8 aprovada**. Nenhum `.blend` do corpo nem o contrato de interfaces foi alterado.

![Chuteira e meião](../fabrication/parts_01/renders/prancha_pecas.png)

![Peças montadas na V8, sem a base](../fabrication/parts_01/renders/prancha_conjunto_sem_base.png)

## Revisão de 25/12/2026, pedida pelo usuário

- **Base virada.** O mascote fica de costas para o "FAC": faixa atrás dos calcanhares, ponta do escudo para a frente. O escudo é o do SVG, só girado; de frente ele aparece em pé, com as letras legíveis e o vermelho à esquerda. Isso **substitui a UD-017** e a frase do pedido original ("faixa na frente, ponta para trás"). Registrado como UD-025; a base compacta é a UD-026 e o meião liso, a UD-027.
- **Base compacta.** Escolhida pelo usuário depois de ver os dois tamanhos: 145,1 mm em vez de 153,6 mm. Ela abre mão da regra "solas dentro da área branca com 3 mm"; os 3 mm passam a contar até o fim da base.
- **Meião liso.** Saíram o canelado e as rugas. Formato, punho dobrado e listras continuam.

## Decisões que tomei e precisam do seu aval

1. **A sola entra 0,6 mm na base.** Um rebaixo de 0,6 mm com a sola parando em Z 12 deixaria a chuteira suspensa. A sola desce até Z 11,4, dentro do rebaixo. O plano de contato do contrato continua em Z 12 e a altura total continua 200 mm.
2. **Listras paralelas à borda do meião.** Os planos de corte são perpendiculares à normal de `sock_top` (inclinada 8,8°), como nas referências, e não ao eixo tornozelo–joelho.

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
| Superfície lisa: maior ondulação (perna / tornozelo / punho) | 0,009 / 0,002 / 0,035 mm | ≤ 0,1 |

- Punho dobrado de 9,5 mm de altura, 0,72 mm mais grosso que a perna.
- O meião é maciço e termina reto no plano de `sock_top`, onde a perna assenta.

## Base

Menor largura com as solas a 3 mm do fim da base: **145,03 mm, usada 145,1 × 135,5 × 12 mm**.

| Regra | Resultado |
| --- | --- |
| Faixa "FAC" livre atrás dos calcanhares (≥ 2 mm) | 2,0 mm; as letras ficam a 5,7 mm |
| Solas até o fim da base (≥ 3 mm) | 3,03 mm. **É a regra que define o tamanho** |
| Solas dentro da área branca interna (≥ 3 mm no pedido original) | **não cumprida, por escolha do usuário**: a biqueira cobre a borda branca naquele ponto e entra 0,22 mm na borda preta |
| Centro de massa dentro da base (≥ 8 mm) | 50,4 mm com a base; 50,0 mm só o mascote |
| Cauda sem tocar a base | 23,5 mm acima, e 8,9 mm para dentro do contorno |
| Mesas de 220 × 220 e 260 × 260 mm | cabe nas três |

Cálculo: o calcanhar está em Y −15,77, então a faixa começa em Y −17,77. Daí para a frente o escudo afunila, justamente onde os pés abrem. A escala cresce até a biqueira ficar a 3 mm do contorno: 0,8901 mm por unidade do SVG × 163,01 unidades.

A base passa da estimativa inicial da `geometry_spec` (104 a 116 mm). As opções calculadas, com os pés no mesmo lugar:

| Opção | Tamanho | O que muda |
| --- | --- | --- |
| **Compacta, escolhida** | 145,1 × 135,5 mm | a biqueira cobre a borda branca |
| Sola no limite da borda branca | 145,7 × 136,1 mm | a biqueira encosta na linha da borda, sem cobrir |
| Pedido original | 153,6 × 143,5 mm | solas a 3 mm da borda branca |

- Seis regiões de cor em três sólidos: as cores ocupam só 1,2 mm no topo e o resto é preto. O chanfro superior é de 0,6 mm. Sem estrelas e sem texto lateral.
- A soma dos três sólidos é igual ao volume da base inteira (diferença de 0,01 mm³).
- Vistas bem de frente, na altura dos olhos, as letras quase não aparecem, porque estão deitadas; vistas de cima, aparecem entre e ao lado das pernas.

## Encaixe na V8

| Item | Medida | Limite |
| --- | --- | --- |
| Perna para fora do topo do meião | 0,053 mm | ≤ 0,1 |
| Penetração perna–meião | 0,0007 mm | < 0,02 |
| Cauda até a peça mais próxima | 7,46 mm | ≥ 2 |
| Outras partes do corpo na altura das peças | nenhuma | nenhuma |

- Na V8 mudaram pernas, braços, mãos e camisa; cauda, short e interfaces são os da V7.2.
- A perna da V8 continua por dentro do meião. Na montagem ela é cortada no plano de `sock_top`; o BLEND da V8 não muda. A divisão definitiva é do G3-04.
- O topo do meião tinha a borda arredondada e a perna sobrava até 0,39 mm ali. Agora o corte é reto.
- Os objetos Meião, Chuteira e Escudo da V8 dão lugar às peças novas.

## Massas (PLA maciço, 1,24 g/cm³)

| Peça | Volume (mm³) | Massa (g) |
| --- | ---: | ---: |
| Chuteira, cada | 7.757 | 9,6 |
| Meião, cada (branco 7,8 · preto 1,4 · vermelho 1,2) | 8.341 | 10,3 |
| Base (preto 179,5 · branco 6,5 · vermelho 2,2) | 151.803 | 188,2 |
| **Total** | **184.000** | **228,2** |

São valores de peça maciça; com preenchimento parcial, a base cai bastante. Purga e suportes só saem no fatiador.

## Arquivos

- `blender/parts/parts_01/parts_01.blend`: chuteiras e meiões.
- `fabrication/parts_01/`: `chuteira_D`, `chuteira_E`, `meiao_D` e `meiao_E` em 3MF (cada cor é um objeto, `peça_cor`) e um STL por sólido de cor.
- `engineering/specifications/parts_01.json`: parâmetros, medidas, pinos sugeridos (dois por pé) e todas as verificações.
- `scripts/parts_01/`: forma, construção, base, exportação, validação e renders.
- **Fora do git**, em `references/private/parts_01/`: base em BLEND, STL e 3MF, montagem com a V8, renders e a comparação com a REF-002/003.

Os arquivos exportados usam as coordenadas do projeto. No fatiador, abra o 3MF como **um só objeto com várias partes**; soltas, as listras do meião cairiam na mesa.

## Verificações

- STL e 3MF foram relidos: mesmos triângulos, caixas, volumes, nomes e cores, todos fechados. O 3MF segue o caminho da CAD-00, mas a `lib3mf` não existe nesta máquina, então a releitura foi feita só com leitor próprio.
- O validador acusou os erros provocados: listra 0,2 mm fora do lugar, chuteira deslocada 0,3 mm, pegada deslocada 0,15 mm e face removida. O meião canelado da versão anterior também é reprovado na conferência de superfície lisa.
- A sobreposição entre as listras passou a ser medida pelo lado do plano de corte, que é exata; o teste anterior dava leituras falsas em pontos sobre a divisa. Na base, faces idênticas compartilhadas por dois sólidos contam como contato; com o vermelho deslocado 0,05 mm o teste acusa.
- `validate_kit.py`, `check_agent_architecture.py` e os 49 testes de `tests/es03` passaram. V1 a V8 têm os mesmos hashes da `main`.
- Medido em Blender 4.0.2; não verificado no 4.3.2.

## Pendências

- Letras "FAC": aprovação do clube.
- G3: conectores e folgas. Hoje a folga é zero nos dois encaixes (meião na chuteira e chuteira na base); impressas assim, as peças não entram. A parede da boca da chuteira tem 1,3 mm no ponto mais fino medido.
- G3/G4: imprimir o meião com o plano das listras paralelo à mesa reduz as trocas de cor.
- G2-15: camisa, short e rebaixos dos escudos continuam por fazer.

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

```bash
blender -b --factory-startup --python-exit-code 1 -P scripts/parts_01/validate.py -- encaixe /tmp/parts01/encaixe.json
```

O `base.py` precisa do `escudo_limpo.svg` em `references/private/`. O `--largura 153.6 --nome base_grande` gera a opção maior.
