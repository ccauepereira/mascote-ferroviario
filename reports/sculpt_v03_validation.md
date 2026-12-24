# Validação da V3 (G2-01)

`mascote_sculpt_v03.blend` comparado com a V2, Blender 4.0.2. **Aprovação dimensional e topológica não é aprovação visual**, que é do usuário.

## Arquivos protegidos

- `blender/blockout/mascote_blockout_v01.blend`: blob `cb8b4f761494` — ok
- `blender/blockout/mascote_blockout_v02.blend`: blob `00e240195bf7` — ok

## Objetos fora da tarefa

16 de 16 malhas idênticas à V2 (vértices, faces, transformação, modificadores e material): Braço D, Braço E, Camisa • caixa torácica, Cauda, Chuteira D, Chuteira E, Escudo, Meião D, Meião E, Olho D, Olho E, Perna D, Perna E, Punho fechado D, Punho fechado E, Shorts • pelve e coxas.
Malha alterada: `Cabeça • focinho e mandíbula` (38394 → 38724 vértices).

## Zonas protegidas dentro da malha da cabeça

A malha é única; o atlas não traz máscaras 3D. Cada vértice da V2 na zona deve existir na V3 na mesma posição.

| Zona | Vértices V2 | Idênticos | Maior desvio (mm) | Resultado |
| --- | ---: | ---: | ---: | --- |
| HEAD-EYE (até 6 mm do centro do olho) | 1050 | 1050 | 0.000000 | ok |
| HEAD-BROW (arco superciliar) | 3080 | 3080 | 0.000000 | ok |
| HEAD-JAW/MOUTH (queixo, mandíbula e cavidade; Z < 162, Y > -1) | 8598 | 8598 | 0.000000 | ok |
| Comissuras (dobra do lábio) | 2228 | 2228 | 0.000000 | ok |
| Todas as zonas com peso 0 (definição em v03_head.py) | 19352 | 19352 | 0.000000 | ok |

Vértices da V3 a mais de 0,05 mm de qualquer vértice da V2: 10908; limites X ±20.9, Y -28.1 a 36.1, Z 158.1 a 200.0.

## Cotas

| Grandeza (mm) | V2 | V3 | Faixa | Resultado |
| --- | ---: | ---: | --- | --- |
| Altura total | 200.00 | 200.00 | 199.5–200.5 | ok |
| Base | 12.00 | 12.00 | 11.9–12.1 | ok |
| Personagem | 188.00 | 188.00 | 187.5–188.5 | ok |
| Cabeça, altura queixo–crista | 51.09 | 51.09 | 48–53 | ok |
| Cabeça, largura acima de Z 163 | 39.84 | 40.47 | 36–43 | ok |
| Cabeça, profundidade acima de Z 163 | 61.13 | 64.19 | 52–66 | ok |
| Ombros com mangas | 93.13 | 93.13 | 86–94 | ok |
| Braços com punhos | 106.99 | 106.99 | 104–108 | ok |
| Focinho, Y máximo | 36.34 | 36.10 | 35.8–36.8 | ok |
| Focinho, Z da ponta | 171.27 | 172.60 | — | — |
| Queixo, Z mínimo | 148.91 | 148.91 | — | — |
| Punho, Z mínimo | 74.46 | 74.46 | — | — |
| Cauda, Z da ponta | 71.96 | 71.96 | 66–73 | ok |
| Cauda, Z do arco inferior | 28.94 | 28.94 | 28–39 | ok |
| Cauda, Y posterior | -57.31 | -57.31 | — | — |
| Folga cauda–membro inferior | 6.03 | 6.03 | ≥ 5 | ok |
| Folga mãos–shorts | 4.94 | 4.94 | ≥ 0.8 | ok |

Topo da nadadeira: Z = 200.0000 mm — ok.
Nadadeira acima do crânio (topo − maior Z com |X| > 7): 7.98 → 8.65 mm (leitura da REF-002: 9,59). Recuo máximo da nadadeira (Y mínimo acima de Z 190): -19.94 → -28.09.

## Topologia das malhas de controle

| Malha | Vértices | Bordas abertas | Arestas > 2 faces | Degeneradas | Ilhas | Túneis | Resultado |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Braço D | 15662 | 0 | 0 | 0 | 1 | 0 | ok |
| Braço E | 15662 | 0 | 0 | 0 | 1 | 0 | ok |
| Cabeça • focinho e mandíbula | 38724 | 0 | 0 | 0 | 1 | 0 | ok |
| Camisa • caixa torácica | 25828 | 0 | 0 | 0 | 1 | 0 | ok |
| Cauda | 888 | 0 | 0 | 0 | 1 | 0 | ok |
| Chuteira D | 288 | 0 | 0 | 0 | 1 | 0 | ok |
| Chuteira E | 288 | 0 | 0 | 0 | 1 | 0 | ok |
| Escudo | 18 | 0 | 0 | 0 | 1 | 0 | ok |
| Meião D | 224 | 0 | 0 | 0 | 1 | 0 | ok |
| Meião E | 224 | 0 | 0 | 0 | 1 | 0 | ok |
| Olho D | 2552 | 0 | 0 | 0 | 1 | 0 | ok |
| Olho E | 2552 | 0 | 0 | 0 | 1 | 0 | ok |
| Perna D | 320 | 0 | 0 | 0 | 1 | 0 | ok |
| Perna E | 320 | 0 | 0 | 0 | 1 | 0 | ok |
| Punho fechado D | 10668 | 0 | 0 | 0 | 1 | 0 | ok |
| Punho fechado E | 10668 | 0 | 0 | 0 | 1 | 0 | ok |
| Shorts • pelve e coxas | 13868 | 0 | 0 | 0 | 1 | 0 | ok |

Autointerseções na cabeça (pares de faces sem vértice comum): V2 0, V3 0 — ok.
Simetria da cabeça, maior desvio ao espelho: 0.0000 mm — ok.
Espessura da nadadeira acima de Z 190: mínima 0.26 mm, percentil 1 2.11 mm, mediana 5.63 mm. Não há espessura mínima calibrada; isso é da etapa G3/G4.

## Alcance

Não foram verificados: união entre peças, espessura mínima de fabricação, fatiamento, impressão e abertura em Blender 4.3.2. Nenhum STL ou 3MF foi gerado.

**Resultado: todas as verificações passaram.**
