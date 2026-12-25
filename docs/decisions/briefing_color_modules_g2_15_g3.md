# Briefing de engenharia: cores, módulos e corte — G2-15 / G3 (UD-022 a UD-025)

**Estado:** decisões humanas registradas, engenharia e fabricação **ainda não aprovadas**. **Data:** 25/12/2026. **Vínculos:** [USER_DECISIONS.md](USER_DECISIONS.md), [ROADMAP](../roadmap/ROADMAP.md), [contrato de interfaces](../../engineering/interfaces/body_interfaces.json), [multipartes](../multipart_plan.md).

## 1. Estado-base e proteção

- A cabeça V6 permanece aprovada e **não pode ser alterada**. O requisito de garganta branca modular e dentes/olhos encaixados é uma **diretriz para engenharia futura**, não uma autorização para perfurar/cortar a V6.
- A G2-13/V7.2 foi aprovada; seu contrato `body_interfaces.json` está `frozen`. Não alterar nem recriar interfaces congeladas sem pedido de mudança com análise de impacto.
- A G2-14 ainda é a dependência da G2-15; G2-16 continua posterior à G2-15. Não iniciar fases nem declarar gates concluídos por causa deste briefing.
- A nova base e os elementos gráficos usam o vetor oficial fornecido pelo usuário, mantido privado. Respeitar UD-010, UD-017, UD-019 e UD-020. Não publicar o SVG ou seus derivados completos sem autorização.

## 2. Decisões humanas (normativas)

| ID | Exigência | Situação |
| --- | --- | --- |
| UD-022 | Garganta **branca em peça separada encaixada**, com emenda discreta se viável. | Decisão estética/arquitetural aprovada; corte, ancoragem, tolerância e alojamento ainda pendentes. |
| UD-023 | Face inferior da cauda **clara**, preservando B5. | Aprovado manter; comparar alternativas de fabricação sem redesenhar a trajetória V7.2. |
| UD-024 | **~20 peças** como cenário inicial, sem teto/piso. | Custo total e montagem decidem o particionamento final. |
| UD-025 | **Dentes e olhos brancos como módulos encaixados**, íris/pupila pintadas à mão conforme UD-018. | Arquitetura candidata aprovada para estudo; quantitativo, agrupamento e fixação dependem de testes. |

## 3. G2-15 — Contrato de entrega para Claude Code (após dependência G2-14)

**Executor:** Claude Code para roupa, escultura e zonas geométricas autorizadas. O agente de CAD GPT Work cuida das peças paramétricas que lhe forem formalmente delegadas, sempre em **arquivos BLEND próprios**, nunca editando o arquivo de escultura do Claude.

1. Ler o estado da `main`, o último handoff e `body_interfaces.json` **congelado** antes de modificar geometria. Base de trabalho geométrica atual é a versão aprovada V7.2 ou seu sucessor aprovado, e não a antiga V6 isolada.
2. Refinar camisa, short, transições de tecido e rebaixos dos escudos **sem invadir a cabeça V6 ou interfaces congeladas**. A G2-15 não ganha permissão para editar `HEAD-*`, boca, dentes, olhos ou pescoço protegidos.
3. Elaborar **mapa de zonas de cor** por objeto/região (identificador, cor semântica, prioridade estética, interface, sugestão de peça, tipo de solução, dependências). Separar dados efetivamente modelados de propostas não implementadas.
4. Distinguir quatro **estratégias candidatas**, não soluções pré-aprovadas: (A) cortes ocultos em bainha/barra; (B) transição de cor por camada na orientação de impressão; (C) módulo/plaquinha encaixada; (D) pintura **apenas** íris e pupila. Não colocar acabamento pintado em outra região.
5. **Garganta (UD-022):** especificar a peça branca e seu contorno proposto, mas **não cortar, perfurar nem salvar mudanças sobre V6**. Se a arquitetura exigir alterar a geometria aprovada da cabeça/pescoço, produzir proposta de mudança e aguardar aprovação; reservar no mapa como *interface pendente*.
6. **Dentes/olhos (UD-025):** estudar módulos brancos, inclusive arcadas superior/inferior, subconjuntos de gengiva e olhares. Documentar requisitos de montagem, espessura e posicionamento; não declarar encaixe validado sem cupons e inspeção física. Evitar dentes individuais se módulos tiverem melhor relação risco/custo, sem alterar estética aprovada.
7. **Cor no uniforme:** as faixas serão tratadas conforme identidade do clube; somente usar impressão multicolor por camada quando a orientação real da peça tornar trocas de filamento economicamente aceitáveis. Orientação “em pé” é hipótese a testar no fatiador, não regra absoluta.
8. **Cortes de roupa:** manter superfícies e bainhas que possam esconder emendas, mas não executar os cortes finais nem criar conectores definitivos; G3-04 e G3-06 são gates próprios.
9. **Estrelas e escudos:** seguir decisões vigentes, inclusive duas estrelas na plaquinha do peito (UD-020), zero estrela na base (UD-010), impressão das cores e proibição de pintura manual fora dos olhos.

**Saídas G2-15:** novo BLEND versionado quando a tarefa começar, catálogo/matriz de cores, indicação clara de propostas vs. geometrias realizadas, renders reais, medidas, regressão das regiões protegidas, proposta de interfaces e handoff G3. Não marcar G2-15 como concluída antes de autorização e aprovação humana.

## 4. G2-16 — Preservação da cauda

- Manter **a trajetória e a inserção da V7.2 aprovada** (UD-021) e interfaces congeladas.
- Incorporar a proposta visual de face inferior clara (B5, UD-023), sem assumir que a cauda inteira será multicolorida nem que a peça clara esteja resolvida.
- Entregar comparação de três soluções: (i) cauda cinza + módulo inferior claro, (ii) cauda multicolor, (iii) divisão física em regiões de cor, com critérios de resistência, custo, suporte e aparência.
- **Não** apresentar a cauda totalmente cinza como alternativa aprovada para produção; eliminar B5 exigiria nova decisão humana.

## 5. G3-01 — Mapa de cores, peças, máquinas e custo

**Executor:** GPT Work. Trabalhar no planejamento agora, sem alterar o BLEND do Claude.

Preparar matriz com, no mínimo, `piece_id`, `region_id`, `semantic_color`, `color_source`, `machine_candidate`, `orientation_candidate`, `strategy_A_B_C_D`, `source_geometry`, `status`, `risk`, `notes`.

### Paleta de estudo (não confundir com plano aprovado por peça)

| Filamento | Regiões candidatas |
| --- | --- |
| Cinza | pele, cabeça, braços, pernas, cauda |
| Branco | uniforme, dentes, brancos dos olhos, garganta modular |
| Vermelho | faixas e, **a confirmar em C-MOUTH-001**, boca/gengivas |
| Preto | faixas, chuteiras, base |
| Amarelo | elementos de estrela exigidos pela referência |

As cores por peça e o uso exato de amarelo permanecem dependentes das referências aprovadas; **a separação em peças não está fechada**. Comparar Ender-3 V3, SPARKX i7 e Flashforge AD5X pelos limites reais de cores, volumes e perfis, sem afirmar custo sem fatiamento.

Comparar pelo menos três cenários de quantidade: `menos de 20`, `aproximadamente 20` e `mais de 20` peças, sem comprometer o cálculo com faixas imutáveis. **Contar unidades físicas e tempo de montagem separadamente.**

### Custos e mudanças de filamento

`Custo total por unidade = material útil + suporte + purga + energia + tempo/equipamento + mão de obra de montagem + cola/consumíveis + refugo estimado`.

Calcular trocas e purga a partir do **fatiamento real da orientação escolhida**. Uma fronteira de cor só gera troca simples quando as cores ocupam camadas separadas naquela orientação; zonas lado a lado na mesma camada podem gerar múltiplas trocas por camada. A purga depende também da transição e do perfil da impressora.

Registrar valores como `medido`, `simulado no fatiador` ou `estimado`, sem mesclar níveis de evidência.

## 6. G3-04 / G3-06 — Cortes, juntas e validação física

- G3-04 compara o plano de oito partes históricas com a arquitetura de ~20 peças e outras alternativas, incluindo bordas de roupa, plaquinhas, cauda, garganta e arcadas/olhos.
- G3-06 é responsável pelas especificações e validações de conectores, folgas, antirrotação, ordem de montagem, superfície de cola, manutenção da expressão e zonas sem colagem visível.
- Cupons prioritários: assentamento de plaquinhas; interfaces braços/pernas; chuteira/base; cabeça/pescoço; cauda; módulos de olhos, gengiva, dentes e garganta. A lista é de **prioridades de estudo**, não de interfaces finais aprovadas.
- Testes físicos reais nas máquinas são necessários antes de declarar encaixes aprovados. O plano de montagem não deve fragilizar elementos finos ou tornar a pintura da íris impossível após montar os olhos.

## 7. Condições de parada e evidências mínimas

Parar alterações geométricas se a solução exigir: (1) editar V6; (2) alterar V7.2/contrato congelado; (3) criar cortes definitivos antes de G3-04; (4) folgas não medidas apresentadas como aprovadas; (5) publicar imagens vetoriais privadas; (6) reduzir a fidelidade do rosto ou da cauda sem aprovação humana.

Antes de propor liberação à produção, exigir: comparação de renders, geometrias reprodutíveis, regressão de proteção, simulações por fatiador e ensaios de cupons/encaixes. **Decisão humana de arquitetura não equivale a geometria fabricável já aprovada.**
