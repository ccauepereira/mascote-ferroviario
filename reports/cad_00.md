# CAD-00 · Prova de capacidade

**APTO COM RESSALVAS.** CAD paramétrico, BLEND, renders, metrologia e 3MF de quatro objetos foram executados. A interoperabilidade nos fatiadores das três máquinas e a atribuição de filamentos permanecem sem ensaio.

## Ambiente e execução

Debian GNU/Linux 13, Python do sistema 3.12.16, Git 2.56.1, Blender 4.3.2 em background com Python 3.13.5, bpy, bmesh e mathutils. Workbench renderizou em ambiente headless com avisos EGL e saídas PNG válidas. O Blender não expôs operador 3MF. O exportador desta tarefa usa Python padrão e o leitor independente instalado é lib3MF.so.1. Inkscape, svgpathtools e FontTools foram usados na auditoria e na prévia privada. Nenhuma instalação foi necessária. O workspace permitiu leitura do SVG e gravação em saída isolada. A leitura e a escrita no GitHub foram feitas pelo conector.

Os comandos estão no [roteiro reproduzível](../scripts/cad/README.md). A prova inicial salvou e reabriu [cad00_primitives.blend](../blender/parts/cad00/cad00_primitives.blend), mediu 20,00 × 15,00 × 5,00 mm e produziu [probe.png](../fabrication/tests/cad00/renders/probe.png). O catálogo foi salvo, reaberto e renderizado também. As três câmeras ortográficas de inspeção são [superior](../fabrication/tests/cad00/renders/top.png), [lateral quase nivelada](../fabrication/tests/cad00/renders/side.png) e [três quartos](../fabrication/tests/cad00/renders/three_quarters.png).

## Cupons e verificação

O [BLEND demonstrativo](../blender/parts/cad00/cad00_coupons.blend) contém 12 objetos em oito configurações. O [catálogo medido](../fabrication/tests/cad00/measurements.json) cobre 32 configurações construídas em execução, com medidas, volumes e massas. Foram 15 circulares, quatro anti-rotação, nove combinações de rebaixo e folga e quatro traços FAC. A densidade de referência é 1,24 g/cm³ e a massa é volume sólido × densidade. Suportes e purga ficam a cargo do futuro fatiamento.

| Família | Dimensões e hipótese |
| --- | --- |
| Circular | Pinos de 3, 4 e 5 mm. Folgas radiais de 0,10/0,15/0,20/0,25/0,30 mm. Alojamento nominal igual ao diâmetro do pino mais duas folgas. D4 e C020 conferidos em 4,40 mm de abertura. |
| D e K | Diâmetro circular de referência 4 mm, folga nominal 0,20 mm, pino projetado 3,0 mm, alojamento 3,5 mm, inserção paralela a Z e orientação da chave a 0° ou 90° em torno de Z. D tem corte plano de 0,65 mm. K tem chaveta de 1,2 mm de largura e 0,9 mm de extensão. |
| Plaquinha | 12 × 8 × 1,2 mm. Rebaixos 1,0, 1,2 e 1,5 mm dão projeções nominais +0,2, 0 e −0,3 mm. Folga lateral por lado 0,10, 0,20 ou 0,30 mm. Área nominal de fundo para adesivo até 96 mm². A retenção depende do adesivo e do ensaio. |
| FAC genérico | Alfabeto monoline próprio construído por barras, sem fonte externa. Altura nominal de 6 mm, alívio 0,8 mm e traços nominais 0,6–1,2 mm. Junções e pontas de traço têm alargamento local. A legibilidade física permanece pendente. |

Para D/K, a área de contato real é desconhecida até a calibração. A área lateral nominal é o perímetro do perfil × 3 mm de inserção, antes de considerar deformação e a distribuição do adesivo. A folga na região da chaveta é dada pelas expansões de largura e avanço, e não representa um offset euclidiano exato no encontro de arestas.

Foram testados abertura e fundo de alojamento circular e plaquinha a partir da malha, dimensões externas, arestas fechadas, orientação coerente, áreas de face e volume assinado. O maior valor estimado no catálogo completo foi 1,0664 g por peça, abaixo do limite de 10 g. Cinco casos negativos foram rejeitados: folga inválida, diâmetro nulo, unidade incorreta, objeto ausente e malha aberta. A segunda geração independente produziu as mesmas medições. Sem resistência, encaixe físico ou legibilidade verificados. G3-06a continua pendente.

## 3MF

[Arquivo de teste](../fabrication/tests/cad00/exports/cad00_multiobjeto.3mf) e [resultado da inspeção](../fabrication/tests/cad00/exports/cad00_multiobjeto.inspection.json). Estrutura OPC, unidade milímetro, quatro itens, índices de triângulo, fechamento orientado e coordenadas conferidos contra o Blender. Lib3mf reabriu em modo estrito com zero avisos. Foram gravadas propriedades de cor Core para branco, preto, vermelho e amarelo. A atribuição a filamentos e a preservação de nomes e cores em cada fatiador dependem da [ficha do operador](../fabrication/tests/cad00/operator_instructions.md). Módulos de impressão, suportes e perfis de máquina estão fora desse pacote.

Especificação de referência: [3MF Consortium Core](https://github.com/3MFConsortium/spec_core).

## Escudo FAC · auditoria privada

O SHA-256 do SVG recebido coincide com o informado: `032bc03e03d5dfff0d6a8b4afcec61d731accba30684a713aaf59d970138ec3d`. A identidade oficial foi indicada pelo usuário. A leitura do arquivo verificou viewBox 0 0 400 252 e dimensões declaradas 400 × 252, 16 caminhos e 27 subcontornos fechados, sem grupos, texto editável ou transforms. Os contornos analisados eram fechados. Há uma área branca de fundo que passa dos limites declarados, quatro resíduos cinza nos cantos, duas estrelas e letras convertidas em caminhos com recortes na faixa preta. As cores têm variações próximas de branco e preto. Curvas e trechos curtos sugerem retrabalho vetorial. A origem da vetorização não é demonstrável só pela estrutura.

O contorno externo deu 163,069 × 152,245 unidades (razão 0,934). A faixa preta FAC ocupa Y 74,799–109,298. A distância horizontal entre envelopes vermelho/preto é 16,133 unidades e é uma estimativa da faixa branca. A borda branca tem diferenças de 3,28 e 2,92 unidades nos extremos X e 3,73 no topo entre caixas dos contornos, sem equivaler a uma espessura normal constante. Amostragem do contorno refletido sobre o meio de sua largura deu 0,429 unidade de desvio máximo e 0,274 de RMS. O valor aproximado de 0,3 descreve melhor o RMS nesse método. As medidas são unidades do vetor.

As prévias privadas preservam o contorno e as áreas de cor, retiram fundo, resíduos e estrelas da proposta de base. Em A, os caminhos de FAC recebem ajuste de tangência em 17 junções quase colineares, com deslocamento máximo de aproximadamente 0,0222 unidade em ponto de controle. Em B, Liberation Sans Bold (SIL OFL 1.1) mantém altura semelhante, com formas e espaçamento diferentes. As duas opções têm estado **PENDING_CLUB_APPROVAL**. Uma simetrização do escudo fica sujeita à aprovação. Para G3-02, usar FAC voltado para frente e ponta para trás, topo completo sem estrelas e sem texto lateral. Para G3-03, comparar as estrelas de peito e short e solicitar definição visual antes de alterar a contagem. A prévia e os vetores ficaram em área privada.

## Insumos futuros de G3-01 e interfaces

| Origem | Informações para custo |
| --- | --- |
| Usuário | Preço do PLA por cor, tarifa elétrica, custo de adesivo, tamanho do lote e custo de mão de obra. |
| Operador | Fabricante, lote, densidade e diâmetro do PLA, bico por máquina, adesivo consumido, tempo de montagem e refugo. |
| Fatiadores | Perfil, altura de camada, velocidade, temperaturas, gramas da peça, suporte e purga, tempo de troca e de impressão. |
| Medição futura | kWh reais por máquina e operação, perdas por lote, retrabalho e custo de montagem. |

Interfaces da V7 são de responsabilidade da G2-13. Para o contrato futuro, registrar interface_id, source_task, source_version, source_commit, coordinate_system, unit, owner_region, position, orientation, contact_geometry, nominal_dimensions, clearance_policy, status, approval e dependencies. As posições e os envelopes devem vir da geometria medida pelo responsável. Nenhuma coordenada foi proposta.

## Proveniência Git

Origem `main` em `1a9e29203ce8643f63e068eed7664fa213a44ba7`. Entrega em `feat/cad-00-capability`. O SHA da entrega é o commit publicado que contém este relatório. Arquivos novos estão em scripts/cad, blender/parts/cad00, fabrication/tests/cad00 e neste relatório. Os registros do GPT foram atualizados em agents/GPT. O manifesto da árvore base preserva os blobs V1–V6, incluindo V6, e o escopo de escultura, interfaces, requisitos e decisões.
