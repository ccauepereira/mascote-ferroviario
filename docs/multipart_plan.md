# Estudo preliminar das multipartes

O plano de partida prevê **oito peças físicas**. A camisa e os shorts permanecem numa unidade, cada mão acompanha seu braço e cada chuteira acompanha sua perna. O escudo do peito, a estrela, as listras e os detalhes da boca podem ser zonas de cor no fatiador. A divisão será confirmada após a escultura e uma primeira leitura de suporte e purga.

| Peça | Corte candidato e motivo | Orientação a comparar e risco principal |
| --- | --- | --- |
| Base, 1 | Interface horizontal sob cada sola. O contorno do escudo esconde a junção vista de frente. Planejar uma zona estrutural contínua para distribuir a carga dos pés. | Parte inferior na mesa, escudo voltado para cima. Conferir planicidade, resistência local nos assentos e qualidade das letras. |
| Corpo vestido, 1 | Camisa, shorts e volumes cobertos numa peça. As bainhas das mangas e dos shorts ocultam as junções. Cintura como corte de reserva caso a área ou os suportes justifiquem mais uma peça. | Comparar impressão em pé com inclinação que desloque apoio para costas e parte inferior dos shorts. Evitar marcas no peito e no escudo. |
| Cabeça e pescoço visível, 1 | Contorno da gola, com a faixa cinza do pescoço associada à cabeça. A interface fica abaixo da nuca e da mandíbula, em seção mais larga. | Testar apoio em região posterior/oculta. Conferir se queixo, crista e abertura da boca dispensam contato de suporte nas superfícies de maior leitura. |
| Braços com punhos, 2 | Interfaces logo sob a bainha de cada manga. Preservam transição muscular e eliminam emendas no cotovelo ou punho. | Comparar impressão oblíqua sobre a face de montagem e outra orientação que proteja as camadas do punho. Priorizar contato de suporte no lado interno. |
| Pernas inferiores com chuteira, 2 | Começam dentro da bainha dos shorts, atravessam joelho, meião e chuteira até a sola. A separação no limite meião/chuteira fica como alternativa se a purga ou a resistência da impressão exigirem. | Comparar sola na mesa e orientação inclinada ou lateral. Conferir apoio das solas, marca de suporte no tornozelo, resistência das camadas e quantidade de trocas. |
| Cauda, 1 | Raiz larga atrás do quadril, sob a roupa ou seguindo um contorno com acesso traseiro. Manter o gancho inteiro. | Comparar arco próximo ao plano da mesa e arco inclinado. Priorizar continuidade de perímetros ao longo da curva e marcas de apoio no lado voltado para o corpo. |

## Montagem e estabilidade

- Sequência candidata: encaixar cabeça e braços no corpo, montar as duas pernas, assentar o corpo sobre a base e acoplar a cauda por trás. Antes de confirmar a sequência, simular as trajetórias lineares de inserção com os componentes vizinhos presentes. Se a cauda interferir no acesso à base, testar sua montagem antes do assentamento do conjunto.
- O contato de cada sola precisa de área plana e material ao redor. Uma base pode receber os pés por aproximação comum no eixo Z. Definir referência de posição que evite sobre-restringir os dois pés caso haja erro acumulado nas pernas. Apoiar o conjunto pelas duas solas, mantendo a cauda livre.
- Estimar o centro de massa executando um cálculo por peça com densidade efetiva ou massa do fatiador. Usar a projeção do centro sobre o polígono de contato inferior da base e verificar a menor distância a cada aresta. Meta provisória de 8 mm de margem em mesa nivelada como critério interno inicial. Conferir tombamento e balanço fisicamente na primeira montagem.
- Os valores desenhados no esquema de sola da prancha ficam registrados como conceito visual. Diâmetros, folgas, chanfros e volumes de adesivo serão parametrizados depois, com base no material ao redor, na direção de montagem e em cupom de PLA da impressora usada. Fazer um teste a seco e verificar acesso da cola antes da montagem definitiva.

## Cores e orçamento de impressão

A paleta completa tem branco, cinza, preto, vermelho e amarelo. Distribuição de partida por peça: corpo vestido em branco/vermelho/preto/amarelo, cabeça em cinza/preto/branco, braços e cauda em cinza, pernas em cinza/branco/vermelho/preto, base em preto/branco/vermelho. Atribuir cor aos filetes e selar o contraste do rosto no fatiador assim que houver malha. Para transferir o trabalho entre máquinas, manter no mestre a associação semântica de cores e verificar a importação de cada 3MF no fatiador correspondente.

| Impressora | Volume nominal (X × Y × Z) | Uso candidato |
| --- | --- | --- |
| Creality Ender-3 V3 | 220 × 220 × 250 mm | Cauda, braços e testes de uma cor. Base monocromática se a decoração for aplicada em outra operação. |
| Creality SPARKX i7 | 260 × 260 × 255 mm | Peças multicoloridas em até quatro cores com CFS Lite. |
| Flashforge AD5X | 220 × 220 × 220 mm | Peças multicoloridas em até quatro filamentos, com comparação de purga, marcas e leitura dos detalhes. |

Os envelopes estimados cabem nos volumes nominais. Conferir a área útil real com brim, suportes e torre de purga após escolher orientação e máquina. Em peça colorida, comparar no fatiador número de trocas, gramas de peça e purga, duração e regiões que recebem suporte. O quadro de 45–55 peças da prancha é um exemplo ilustrativo. O fracionamento adicional só vale quando sustenta uma cor ilegível, remove marcas de suporte ou melhora a montagem com benefício claro. O melhor primeiro gasto de PLA será um cupom representativo de interface e um recorte curto com dentes, filetes ou letras, na orientação de uso.

Fontes de especificação dos fabricantes: [Ender-3 V3](https://www.creality.com/support/creality-ender-3-v3), [SPARKX i7](https://www.creality.com/br/products/sparkx-i7) e [AD5X](https://www.flashforge.com/collections/3d-printers/products/flashforge-ad5x-3d-printer).

## Adendo — decisões comerciais e de montagem (UD-010 a UD-019)

Este documento contém a hipótese **histórica** de oito peças estruturais, não uma decisão final. Aplicam-se prioritariamente [UD-010 a UD-019](decisions/USER_DECISIONS.md) e o [ROADMAP](roadmap/ROADMAP.md): base com contorno exato do escudo, sem estrela e sem texto lateral, FAC voltado para frente e ponta para trás; topo com o desenho e as cores completos do escudo, exceto a estrela; chuteiras de sola lisa coladas; escudos como plaquinhas multicoloridas planas em rebaixos; sem nome/número nas costas; apenas íris e pupila podem ser pintadas à mão. Cores, purga, tempo, custos por máquina e número de peças serão decididos por comparação de cenários G3-01/G3-04. As interfaces de conectores são etapa específica G3-06 e terão folgas calibradas. **As menções históricas a estrela na base, texto lateral, travas e coloração por pintura no restante do documento não prevalecem sobre UD-010 a UD-019.**
