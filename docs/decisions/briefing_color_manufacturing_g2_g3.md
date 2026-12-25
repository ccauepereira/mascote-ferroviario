# Briefing de fabricação por cores — G2-15 ↔ G3

**Estado:** orientação técnica decorrente das decisões humanas UD-022–UD-025 (25/12/2026). Não é autorização para modificar geometrias protegidas, iniciar G2-17 ou concluir G3. **Base:** `main@5f73cc42acc3c2f54e1a4436e209e25c92529ed4`.

## Precedência, artefatos protegidos e responsáveis

1. V6 (cabeça/expressão), V7.2 (G2-13) e o contrato congelado `engineering/interfaces/body_interfaces.json` devem ser preservados sem alterações in-place. A G2-13 já está **aprovada**: não reabrir nem reescrever suas interfaces.
2. **Claude Code** é dono da modelagem orgânica G2-14/G2-15/G2-16 e dos validadores de cada versão. **GPT Work** é dono de análise G3, software, CAD paramétrico quando demonstradamente executável e CI. **Não há Codex**. Um executor por tarefa/arquivo; nenhum BLEND compartilhado.
3. **G2-15** mapeia regiões de cor e áreas de separação **candidatas** do corpo. Não efetua cortes de produção, não cria conectores e não altera a V6.
4. **G3-01** estuda alternativas por custo; **G3-04** decide as linhas de corte após aprovação do corpo/integração e comparação com G2-15; **G3-06** calibra e desenvolve encaixes físicos. O operador confirma viabilidade em teste real.
5. A criação de uma tarefa **G2-17 (cabeça modular, V6.1)** foi **sugerida pelo Claude Chat**, mas **não tem ID/posição aprovados no backlog**. É necessária proposta de mudança específica que esclareça nomenclatura V6.1 versus história V7/V7.2 e a ordem correta relativamente à G2-10. Não presumir que G2-10 encerra a integração se existir uma nova tarefa geométrica pendente.
6. A sugestão “dia 26/dia 27” veio de um plano conversado; são datas indicativas, **não prazos nem liberações automáticas**.

## Paleta proposta (sujeita a análise de fabricação)

| Material/cor | Aplicações candidatas | Restrição |
| --- | --- | --- |
| Cinza | pele da cabeça, braços, pernas e superfície predominante da cauda | Preservar forma/cores já aprovadas |
| Branco | camisa, short, meiões, dentes, escleras, garganta e região inferior clara da cauda | A garganta será módulo branco separado (UD-022); cauda clara preservada (UD-023) |
| Vermelho | faixas da roupa; proposta de boca, gengiva e língua | Cor/arquitetura da boca depende de viabilidade e contrato específico; não editar V6 |
| Preto | faixas da roupa, chuteiras, base | Pintura preta manual **só íris/pupila** |
| Amarelo | estrelas do escudo do uniforme | A base permanece **sem estrelas**, conforme UD-010/019; peito possui duas conforme UD-020 |

Máquinas de referência: Ender-3 V3 monocromática, SPARKX i7 e Flashforge AD5X multicoloridas até 4 cores conforme UD-012. Nenhuma peça deve pressupor 5 filamentos simultâneos numa máquina de 4 cores. Qualquer paleta por peça é cenário até avaliação real no fatiador. O vetor oficial FAC foi confirmado pelo usuário; continua privado, fora do GitHub público.

## G2-15 — instruções para Claude Code

**Entrada:** corpo V7.2 aprovado, contrato congelado, resultado de G2-14, REF-002/003 privados, UD-008, UD-015, UD-018, UD-020–025.

1. Definir um **mapa anatômico de zonas de cor** da camisa, short, mangas, meiões e interfaces com chuteiras e cauda. Cada região deverá possuir ID, cor nominal, referência, objeto e superfície candidata, sem modificar o escopo da cabeça.
2. Preservar faixas pretas/vermelhas, escudos em rebaixos (peito com duas estrelas conforme UD-020), meias, sola lisa (UD-008) e **sem nome/número nas costas** (UD-015).
3. Propor fronteiras o mais **simples e planas possíveis quando coerentes com a estética e a modelagem**, permitindo impressão por mudança de altura; porém **não impor orientação de impressão nem prometer uma troca por faixa**. A orientação depende de suporte, acabamento, resistência e fatiamento.
4. Nas bordas de manga, barra da camisa, cós, bainha de short, borda de meião, boca da chuteira e gola: avaliar **abas/saias de sobreposição** com alinhamento, superfície para cola e ausência de emenda aparente. Na G2-15, essas regiões são **pré-cortes candidatos**, não peças separadas definitivamente.
5. Registrar zona branca inferior da cauda B5 como requisito de interface com G2-16/G3, sem mudar a trajetória lateral/posterior da UD-021 nem interferir no contrato congelado da V7.2.
6. Especificar requisitos de acesso/fixação de olhos, dentes e garganta **somente como solicitação para tarefa futura de cabeça modular**. **Não cortar, cavar nem alterar** cabeça/pescoço V6 e não alegar que os módulos já são fabricáveis.
7. Emitir mapas de cor/peças e vistas ortográficas/3D com identificadores e geometria real, incertezas, alternativas e detalhes mínimos FDM. Manter referência privada fora do repositório.
8. Prosseguir no próprio BLEND/versionamento autorizado de G2-15; proteger V6/V7.2; testes de regressão do corpo e da cabeça. Atualizar registros Claude e entregar proposta a G3 sem publicar 3MF definitivos.
9. A aprovação estética e de zonas de cor é do usuário. Uma região aprovada visualmente não representa corte/junta aprovado fisicamente.

**Entrega mínima de G2-15:** matriz `região → cor → objeto → divisa candidata → vantagem/desvantagem de corte → restrição geométrica → evidência`, renders, relatório de alternativas e interfaces de contato **propostas**, sem alterar arquivo de interfaces congelado.

## G3 — instruções para GPT Work

**G3-01 (início independente da escultura):**
- Construir **BOM cenário**, contando separadamente peças, módulos, filamentos por job, trocas por camada, purga, suportes, tempo de impressão, energia, falhas, montagem, cola e pós-processamento. Usar aproximadamente **20 peças apenas como ponto de partida UD-024**.
- Comparar, no mínimo, cenários com menos componentes, ~20 e mais componentes, incluindo H1 (cabeça multicolor), H2 (boca/dentes/olhos/garganta modulares), H3 (subdivisão adicional se justificada). H2 é a intenção aprovada para estudo, não uma prova de fabricação.
- Calcular trocas e purga **por fatiador real e perfil/máquina**, distinguindo cores na mesma camada versus troca única de altura. Não inventar gramas, taxas, tempos ou preço.
- Separar **custo por unidade** de tempo de trabalho manual e gargalos; decisões ótimas dependem do lote e de testes de impressão. Garganta modular branca e cauda clara permanecem no cenário-base.
- Ao analisar o SVG oficial FAC e preparar insertos, conservar originais e derivados reproduzíveis em armazenamento privado.

**G3-02/G3-03 (base, escudos):**
- Base sem estrelas nem texto lateral; FAC frontal/ponta para trás; topo com cores oficiais; peça do peito com duas estrelas, segundo UD-020. Não redesenhar arte em público, não presumir tolerâncias de encaixe.
- Atuar apenas em modelo separado de CAD após prova do ambiente, evitando BLEND do Claude. Medidas de calçado/sole interface devem vir do contrato **congelado**.

**G3-04 (cortes):**
- **Não cortar até integração corporal aprovada e análise G3-01.** Comparar transição plana/filamento trocado, peça separada, inserto e casos híbridos. A aba que esconde a junta não dispensa tolerância, área de cola, acesso e análise de resistência.
- Dimensionar interfaces em cópias novas com versão, não em V6/V7.2. Proteger o bloco da cabeça até tarefa própria autorizada.

**G3-06 (conectores):**
- Calibrar folgas **por máquina/material/orientação** com cupons e medições físicas. Cupons CAD-00 demonstrativos não aprovam G3-06a.
- Testar dentes como dois módulos (superior/inferior), olhos brancos como módulos (íris/pupila pintadas), boca/gengiva vermelhas e garganta branca encaixada **somente em geometria derivada autorizada da V6**, jamais na V6 em si.
- Em peças miniaturizadas, comparar com multicolor e rejeitar soluções que não mantenham leitura estética, retenção, resistência ou sequência de montagem aceitável.

**G4:** não autorizado por esta decisão; só iniciar após Gates técnicos, protótipos e aprovação humana.

## Tabela de escolhas ainda não encerradas

| Tema | Decisão presente | Próximo gatilho |
| --- | --- | --- |
| Garganta | módulo branco separado, encaixado | Aprovar linha de emenda na nova versão |
| Parte inferior da cauda | manter clara | G3 decidir estratégia de cor; retirar exigiria nova UD |
| Número de peças | cerca de 20 como cenário | comparar custo total e montagem |
| Dentes/olhos | módulos a ensaiar, dois módulos de dentes prioritários | modelagem em nova versão de cabeça + testes físicos |
| Boca/gengiva/língua | vermelho é cenário de paleta proposto, não prova de custo/encaixe | projeto de módulos + ensaio |
| G2-17 | ID e dependências sugeridos, **não aprovados** | aprovar contrato/branch/versão e precedência de G2-10 |

## Aceitação e riscos

Apenas o usuário aprova aparência, emenda da garganta, cortes visíveis e novos gates. Não declarar testes aprovados sem execução real. Riscos abertos: fragilidade dos dentes, reentrâncias difíceis de imprimir, absorção das interfaces de cabeça na gola V7.2, montagem de módulos da boca e manutenção de duas estrelas no uniforme. Nenhuma alteração ao contrato congelado da V7.2 é autorizada por este documento.
