# Estratégia de modelagem orgânica

## Ordem de construção

| Estágio futuro | Técnica | Critério para avançar |
| --- | --- | --- |
| 1. Referências e postura | Posicionar a prancha como referência de vista. Normalizar quadro a quadro pela crista e pelo plano das solas, registrar as projeções e marcar olhos, maxila, ombros, pelve, joelhos e apoios. | Vistas orientadas, figura a 200 mm com a base e marcos de comparação definidos. |
| 2. Blockout | Usar malhas-base simples e deformáveis para crânio, focinho, mandíbula, tórax, pelve e membros. Começar com simetria bilateral de corpo e cabeça e introduzir postura, torção das chuteiras e cauda assimétrica depois. Estabelecer a cavidade da boca e o espaço entre braços e tronco cedo. Volumes auxiliares servem de guia para escultura contínua. | Silhuetas frontal, traseira e laterais plausíveis e continuidade da cabeça nos três quartos. Congelar as proporções antes de esculpir detalhe. |
| 3. Malha-base orgânica | Construir as transições nuca/pescoço, peitoral/ombro, braço/cotovelo/punho, pelve/coxa e joelho/panturrilha. Usar poucos anéis ou seções orientadas ao fluxo muscular. Separar visualmente tecido, pele, chuteiras e interior da boca. | Transições coerentes em toda a volta e ausência de articulações com aparência de esferas sobrepostas. |
| 4. Escultura no Sculpt Mode | Ajustar volumes grandes com Grab, Clay Strips e Smooth, refinar planos e cavidades com controle de máscara. Esculpir o sorriso começando pelas comissuras e pela curva da mandíbula. Nas mãos, definir dorso, almofada do polegar e planos dos nós dos dedos. Nas dobras, usar direção da tração da roupa e compressão no abdômen. | Expressão reconhecível sem textura e musculatura legível com luz neutra e em tamanho real. |
| 5. Voxel Remesh seletivo | Quando a resolução irregular ou a sobreposição comprometer a pele, duplicar a malha e remalhar a região de escultura em resolução intermediária. Fixar escala antes, testar inicialmente voxel de aproximadamente 1–2 mm no blockout se a etapa pedir fusão, reduzir apenas se o volume aprovado exigir. Manter as malhas da boca e os detalhes estreitos sob controle e conferir o resultado após cada fusão. | Silhueta estável e boca, polegares, dobras, crista e folgas ainda legíveis. Desfazer ou recuperar a cópia se o remesh alterar uma borda importante. |
| 6. Retopologia e Subdivision Surface, quando justificadas | Fazer retopologia localizada onde a forma precisa de loops controláveis, bordas de cor estáveis, edição de boca ou organização para cortes. Aplicar Subdivision Surface a malhas com fluxo controlado, com loops de suporte onde for preciso preservar um contorno. Preservar cópia de escultura. | Comparação com o volume aprovado. Lábios, olhos, contorno da cauda e bordas de roupa mantêm perfil e seção. |
| 7. Preparação futura de fabricação | Derivar a malha de impressão do mestre aprovado. Avaliar fechamentos, normais, interseções, espessura, contatos, orientação e zonas de cura da cola antes dos detalhes de montagem. | Cada peça física terá um sólido fechado, orientação analisada e interface verificável. Regiões de cor seguirão o procedimento do fatiador escolhido. |

Escultura e acabamento devem seguir a leitura de volumes grandes, secundários e depois detalhes. Em FDM, canais rasos entre dedos, dentes ancorados na gengiva e poucos vincos largos preservam a leitura da expressão. Uma dezena de microvincos com o mesmo contraste cria ruído no rosto, na camisa ou nos braços. Booleanas podem ser úteis mais tarde para cortes e encaixes com superfícies de referência.

## Automação e revisão visual

| Automatizável com Blender Python | Depende de avaliação visual ou ajuste manual |
| --- | --- |
| Configurar unidades, eixos, coleções, vistas ortográficas e posicionamento inicial da referência | Aprovar a orientação e a precedência entre vistas que se contradizem |
| Criar guias de coordenadas e medir dimensões, bounding boxes, marcos e coplanaridade aproximada das solas | Decidir largura do focinho, projeção da maxila, inclinação da crista e largura natural da boca |
| Espelhar uma malha inicial, duplicar estados e aplicar remesh a objetos aprovados com parâmetros registrados | Esculpir continuidade muscular, olhar, sorriso, mãos e dobras. Decidir onde manter assimetria. |
| Identificar bordas abertas, ilhas desconectadas, degenerações, normais suspeitas e possíveis cruzamentos. Registrar folgas e espessuras críticas com método documentado. | Interpretar alarmes, avaliar transições em três quartos e decidir se um contato aparente é desejado |
| Gerar variantes paramétricas de interface, orientar peças e padronizar nomes e exportações, em etapa autorizada | Aprovar linha de corte, percurso de montagem, acesso da cola e posição de marcas de suporte |

O ambiente Work executou Blender **4.3.2** em modo background, com a API `bpy` e o operador `OBJECT_OT_voxel_remesh` disponíveis. A execução conferiu recursos e versão. A lista de ferramentas conectadas e a configuração de fábrica consultada do Blender não mostraram um gerador de malha 3D pronto para este fluxo. A estratégia usa recursos disponíveis do Blender e revisão humana de forma. O modo background está confirmado. Uma sessão interativa de Sculpt Mode ainda precisa ser demonstrada no próximo estágio. Automação em background pode criar e medir o blockout e preparar vistas para revisão, mas o refinamento anatômico exige meios de inspecionar e editar a forma iterativamente.

## Pontos de revisão com baixo custo

1. **Silhueta.** Uma única passagem nas quatro vistas, com checagem em três quartos de focinho, mandíbula, dorsal e curva da cauda.
2. **Escultura.** Uma passagem com material neutro e inspeção em escala de 200 mm. Avaliar olhos, boca, antebraços, dedos e diferença entre pele e roupa.
3. **Fabricação.** Depois da aprovação estética, estimar espessura, percurso de montagem, suporte, troca de cores e massa no fatiador. Ensaiar só as interfaces e os detalhes que condicionam o lote.

Referência de processo: [Blender 4.3 Manual — Adaptive Resolution](https://docs.blender.org/manual/en/4.3/sculpt_paint/sculpting/introduction/adaptive.html).
