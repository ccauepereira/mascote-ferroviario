# GPT-SYNC-01 — Auditoria de retorno e pré-planejamento G3

**Data:** 2026-12-24. **Agente:** GPT Work. **Base remota conferida:** main = feat/g2-11-face-details = `5fbcfef07e0de97dbe6f6b9db9a25bcd0170c643` (comparação: identical, 0 commits). **V6:** aprovação registrada em `d34a2f8`. **Escopo realizado:** leitura de documentos, diagnóstico e plano; **nenhuma geometria alterada**.

## Situação e bloqueio documental
O roteiro GPT-SYNC-01 faz referência a um ZIP com `docs/roadmap/ROADMAP.md`, `docs/decisions/USER_DECISIONS.md` e dois briefings. Esse ZIP **não estava disponível** entre os anexos montados ou pesquisáveis nesta sessão. Os caminhos ROADMAP.md e USER_DECISIONS.md não foram encontrados na `main` no momento da auditoria. Logo **não foram criados substitutos**, nem atualizados os backlogs com descrições inventadas de G2-13…16 ou G3-01…G4-05. Não foi executado o merge documental solicitado para `main` porque dependia da aplicação exata do ZIP e da validação da árvore resultante. **Não marcar DOC-01 como concluído**. A integração V6 já existia na main e não foi repetida.

## Fontes efetivamente inspecionadas
`SKILL.md`, `AGENTS.md`, `docs/multipart_plan.md`, `docs/requirements/manufacturing.md`, `docs/risk_matrix.md`, `engineering/specifications/backlog_g2.json`, `engineering/specifications/face_details.json`, `agents/GPT/{HISTORY,DECISIONS,HANDOFF}.md`, `agents/CLAUDE/HANDOFF.md`, `reports/claude_g2_12_review.md`, `docs/reverse_engineering/HANDOFF_G2.md` e `README.md`. Sem acesso ao ZIP/briefings, o status de UD-001…UD-019 deriva **apenas da instrução do usuário nesta tarefa**, sem auditoria de seus textos normativos.

## A. Inconsistências reais e atualizações necessárias
1. **Backlog G2 defasado:** `backlog_g2.json` ainda possui G2-04 a G2-09 individuais, bem como G2-10 dependente dessas tarefas; faltam G2-13…16 e as marcações de absorção solicitadas. G2-02 ainda aparece como tarefa apesar da integração pela G2-11. A fonte normativa das novas descrições/dependências é o ZIP, ausente.
2. **Plano multipartes preliminar defasado:** `multipart_plan.md` cita a **estrela**, zonas de cor para escudos e chuteiras como parte das pernas, enquanto a instrução vigente determina **base exata do escudo sem estrela/texto**, FAC frontal, plaquinhas multicolor deitadas em rebaixo, sola lisa e planejamento de custo/purga por máquina. As oito peças são hipótese inicial, não arquitetura congelada. Não substituir o documento original; acrescentar adendo UD-010…019 após ler os textos.
3. **SRS/manufatura incompleta para a encomenda comercial:** RM-010 exige mapa de cor, mas ainda não define orçamento por peça, purga, tempo/máquina, taxa de refugo e montagem. RM-006/007/009 cobrem cortes/encaixes/cola, mas devem incorporar explicitamente superfícies de cola, acesso, montagem e rebaixos de placas; formalizar proposta de mudança conforme RG-010, sem reescrever requisito aprovado silenciosamente.
4. **Documentação antiga:** `docs/risk_matrix.md` menciona estrela e filetes; rever o risco estético sob as novas decisões. `SKILL.md` ainda não aponta para ROADMAP e USER_DECISIONS porque os arquivos não chegaram. `README.md` já registra V6 aprovada; faltam links dos novos documentos.
5. **Geometria V6:** `reports/claude_g2_12_review.md` confirma 36 detalhes comandados por `face_details.json`, inclinação da cabeça de 8°, 14+12 dentes e sulcos ~0,50–0,60 mm próximos do limite. As malhas de boca e olhos são sólidas separadas e **não foram validadas como conjunto imprimível**. Verificação 4.3.2 e fatiamento seguem pendentes.
6. **Ambiguidade de status:** G1 aprovado com ressalvas; cabeça V6 visualmente aprovada; **G2 global não aprovado**, pois corpo, roupa, cauda etc. não estão integrados.

## B. Parecer sobre as oito peças e estratégia por impressora
Oito peças continuam um **baseline de comparação**, não um número ótimo de produção. A divisão inicial base (1), corpo (1), cabeça (1), braços (2), pernas+chuteiras (2), cauda (1) soma 8. Ela **não conta plaquinhas decorativas**, cortes adicionais de cor e possíveis separações da boca/olhos. Contabilizar separadamente peças estruturais e inserts; nunca afirmar "8 peças finais" se os inserts foram acrescentados.

**Escudos peito/short/topo da base:** plaquinhas multicoloridas planas, impressas deitadas, com rebaixos e chaveamento/guia de posição são hipótese forte: orientação melhora legibilidade superficial e desacopla cores do corpo, reduzindo purga. Necessário medir resolução dos filetes, força de adesão, bordas dos rebaixos, acesso à colocação, espessura residual e visibilidade da emenda. Considerar topo do escudo com desenho e cores completos; a base é o contorno do escudo sem estrela e sem texto na estrutura, com "FAC" na frente como elemento geométrico/decorativo conforme decisão.

**Cortes por transição natural de cor:** gola, bainha da manga, barra da camisa/cós, borda dos meiões e entrada da chuteira são bons candidatos **somente** se melhorarem suporte/purga/acabamento e não criarem emendas frágeis, interferência ou cola visível. Usar comparação de cenários no fatiador em vez de transformar cada faixa em peça automaticamente.

**Cabeça:** preferir **estudo comparativo de três cenários**, não decidir por palpite: (H1) monobloco multicolor; (H2) crânio cinza + conjunto bucal branco/gengiva/escuro em inserts, olhos brancos separados; (H3) subdivisão maior incluindo região branca da garganta. H1 reduz juntas, mas pode elevar trocas/purga e marcas de suporte; H2 tende a isolar dentes/olhos e reduzir purga, mas exige interfaces e risco de rebarbas; H3 só compensa se a fronteira anatômica permitir montagem sem emenda aparente. Exigir simulação de montagem, inspeção da expressão, massas por cor, purga e tempo. Apenas íris/pupila podem ser pintadas; demais cores exigem filamento conforme instrução do usuário.

**Máquinas:** Ender-3 V3 para geometrias monocromáticas e cupons; SPARKX i7 e AD5X para módulos até quatro filamentos por operação. Cinco cores globais não implicam cinco por peça. Confirmar perfil, volume útil com torre/brim e compatibilidade do 3MF. Atribuição de máquina deve ser otimizada por fila, qualidade, purga, disponibilidade e risco; não presumir que a multicolorida será sempre mais barata.

**Estimativa de custo — fórmula, sem números fictícios:** `C_total = Σ(m_peca_g + m_suporte_g + m_purga_g)*preco_R$/g + Σ(t_maquina_h*energia_kW*R$/kWh) + C_adesivo + C_acabamento + C_montagem + C_refugo + C_depreciacao`. Registrar origem dos preços e datas. Para demanda comercial, calcular também unidade boa, lote e sensibilidade à taxa de refugo; não supor custo nulo de tempo de máquina.

## C. Planejamento das tarefas que podem iniciar sem terminar a escultura
| Tarefa | Entradas | Saídas planejadas | Aceite/condição de parada |
|---|---|---|---|
| G3-01 mapa cor×peça×máquina/custo | decisões vigentes, palette e regiões da V6, tabelas de material/preços/perfis, duas alternativas de cortes | CSV/JSON de cenários, cores por peça, impressão designada, custo com purga e tempo, riscos | Cores da boca e zona branca indefinidas → manter variantes; sem preço e perfis verificados → estimativa paramétrica, não orçamento fechado |
| G3-02 base em escudo | escudo oficial licenciado em vetor/curvas, UD base, 200 mm, apoio dos pés e centro de massa | especificação do contorno, topo decorado, FAC frontal, zonas de cola e testes de estabilidade | Sem vetor fiel, espaço para apoios ou decisão de legibilidade → apenas estudo, não liberar fabricação |
| G3-03 plaquinhas | contornos oficiais de escudos, regiões torso/short/base, resolução das três máquinas | desenho de recessos com limites e guias, espessura, tolerâncias a calibrar e proposta de sequência de colagem | Se a impressão plana não atingir legibilidade ou rebaixo enfraquecer parede → rever escala/estratégia |
| G3-06a cupons conectores | geometria de interfaces candidatas, PLA/lotes, bicos, orientações, máquinas e adesivo | matriz de teste em 3 impressoras, folgas experimentais, corpos de prova, formulário CSV de força/encaixe | Sem materiais/perfis reais, o plano é válido; **fabricar** apenas após aprovação da fase de testes; sem geometria final → usar cupons genéricos, não afirmar tolerância definitiva |

**Atenção:** GPT-SYNC-01 deve somente definir as tarefas; não modelar nem imprimir. A prontidão acima é de **planejamento preliminar**. O ROADMAP ausente pode exigir ajuste dos IDs.

## D. Interface obrigatória G2 → G3 a repassar ao Claude
- Preservar V6 e criar novas versões; manter cabeça e face protegidas.
- Para toda nova massa muscular/roupa, registrar no JSON: região, malha/objeto, dependência, intensidade/ativação do detalhe, landmarks, envelope protegido, evidência da silhueta e necessidade de suporte.
- Marcar **candidatas** a faces de corte na bainha das mangas, gola, barra camisa/cós, borda meião e boca da chuteira. Não cortar até G3; reservar superfície suficiente para corte e alinhamento sem atingir músculos/pele.
- Reservar **zonas de cola** e trajetórias de inserção para braços, pernas, cabeça, cauda, chuteiras e escudos; evitar locais sem acesso para adesivo.
- Prever **rebaixos** dos escudos no peito e short, mantendo parede residual; registrar cotas como hipóteses até G3.
- Evitar sulcos, dentes ou extremidades com secções não imprimíveis; registrar espessuras locais e limites de inspeção. Requisitos RM-003…009 e RM-010…014 se aplicam conforme gate.
- Para a base: pés/chuteiras terão sola lisa e interface de colagem sobre a base; não modelar travas.
- Para o corpo: manter cores por fronteiras sem depender de tinta; apenas íris e pupila admitem pintura manual.
- Evitar alterações volumétricas da cabeça que invalidem a expressão aprovada; qualquer incompatibilidade de interface pede proposta separada.

## E. Decisões exclusivamente humanas / não resolvidas
1. **C-MOUTH-001:** interior da boca/gengiva será vermelho? Qual tonalidade relativa à camisa? Esta decisão afeta separação de filamento/peça e purga.
2. **Zona branca da barriga/garganta:** extensão e limite da transição no pescoço/peitoral; referência visual e se é superfície impressa em branco ou inserto. Sem essa decisão, manter cenários de custo.
3. **Fonte oficial do escudo vetorial, direito de distribuição de derivados e acabamento desejado** para FAC frontal e topo. O usuário informou licença contratual, mas confirmar restrição de redistribuição dos originais em repositório público; preferir privados até autorização explícita.
4. **Parâmetros comerciais**: custo dos filamentos e energia, capacidade de lote, mão de obra/cola e critério de margem. Sem eles, apresentar cálculos paramétricos e faixas justificadas, não preços fechados.

## Verificações e limite desta entrega
- Verificado via conector GitHub: `main` comparada a `feat/g2-11-face-details` = identical no commit `5fbcfef`; V6 aprovada em `d34a2f8`; documentos e contratos mencionados lidos por caminho.
- **Não executado:** merge documental (ZIP indisponível), build_docs.py, validate_kit.py, testes completos, Blender, fatiamento, ensaio físico.
- **Nenhum arquivo BLEND alterado, nenhum modelo ou exportação produzido.**
- Próxima integração DOC-01 somente após acesso ao ZIP exato e execução dos validadores sobre uma cópia executável do repositório.

## Atualização após recebimento do ZIP — 24/12/2026
O arquivo `atualizacao_repositorio.zip` foi disponibilizado em seguida e inspecionado. Contém exatamente `ROADMAP.md`, `USER_DECISIONS.md` (UD-001…UD-019) e os dois briefings de rosto/corpo. Os quatro documentos foram publicados **byte a byte**, com blobs Git idênticos aos do ZIP, em `docs/doc-01-roadmap` criada a partir da `main` em `5fbcfef`.

Na branch DOC-01 foram preparados os backlogs G2 e G3/G4, os registros de conflito e as atualizações README/SKILL/plano multipartes, com documentos derivados e extensões do validador/testes. Uma verificação estrutural independente em JavaScript constatou **30 tarefas (16 G2 e 14 G3/G4), 19 decisões, zero IDs de tarefas duplicados, dependências existentes e ausência de ciclos**, com G3-01/02/03/06a marcadas para início independente. A comparação Git confirmou que nenhum BLEND, STL ou 3MF foi alterado.

**Condição de liberação ainda pendente:** não foi possível baixar a árvore integral do GitHub no ambiente Python local (acesso DNS indisponível), portanto não foram executados os comandos originais `python3 scripts/es03/build_docs.py`, `python3 scripts/es03/validate_kit.py`, `python3 -m unittest discover -s tests/es03 -v` e `python3 scripts/check_agent_architecture.py`. A documentação derivada foi sincronizada por reprodução das regras de geração, mas **essa verificação não substitui a execução do gerador Python**. Consequentemente, `docs/doc-01-roadmap` **não foi integrada à main**. A exigência do usuário é testes aprovados antes do merge.

**DOC-01:** implementada na branch, aguardando testes Python completos e eventual correção das diferenças de geração. **GPT-SYNC-01:** relatório e handoff atualizados separadamente, sem merge. Este adendo substitui apenas a informação anterior de que o ZIP ainda não havia sido recebido.

## Fechamento da DOC-01 — CI real e merge (atualização posterior)
A documentação foi validada por **GitHub Actions** no PR #1 após correções no gerador derivado, no backlog G2-10 e na configuração do CI. Execução final: `51643667436` — **SUCESSO**, cobrindo regeneração `build_docs.py`, `git diff --exit-code`, `validate_kit.py`, `unittest discover -s tests/es03 -v` e `check_agent_architecture.py` com checkout de histórico completo e branch temporária. A `docs/doc-01-roadmap` foi integrada à `main` em `1a9e29203ce8643f63e068eed7664fa213a44ba7` por PR #1. Diff antes do merge: sem modificações em .blend/STL/3MF. A condição de testes foi satisfeita.

**Protocolo de quatro agentes:** proposta separada em [FOUR_AGENT_PROTOCOL_PROPOSAL.md](../docs/architecture/FOUR_AGENT_PROTOCOL_PROPOSAL.md). **Não representa debate realizado nem aceitação por Claude.** Requer revisão expressa por Claude Chat ou Claude Code, registrando concordâncias, discordâncias e evidência.
