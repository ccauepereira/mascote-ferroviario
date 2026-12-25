# Roteiro até a entrega: mascote Ferroviário (200 mm, PLA, multipartes)

Atualizado em 24/12/2026 a partir das decisões do usuário (ver [USER_DECISIONS.md](../decisions/USER_DECISIONS.md)).
Este é o mapa geral das fases. O detalhe de cada tarefa fica em `engineering/specifications/backlog_g2.json` e `backlog_g3_g4.json`, que são as fontes; este arquivo resume.

## Contexto do produto

- Encomenda do próprio Ferroviário Atlético Clube, com licença de uso da imagem por contrato. É um produto **comercial**: custo de material, purga, tempo de impressão e montagem fazem parte dos requisitos.
- O diferencial é a **musculatura**, o formato e o acabamento. Os detalhes precisam sobreviver à impressão FDM (bico de 0,4 mm).
- Impressão em três máquinas, com a cor definida por peça e máquina: Ender-3 V3 (1 cor), SPARKX i7 (até 4 cores, CFS Lite) e AD5X (até 4 cores).

## Método (aprendido na cabeça, vale para todo o resto)

1. **Contorno primeiro:** encaixar a silhueta na REF-002/REF-003, de frente, de costas e de perfil, com sobreposição na mesma escala.
2. **Detalhe depois:** catálogo em JSON (camada R da referência + camada P de propostas aprovadas), lido pelo script de modelagem, com cada detalhe ligado ou desligado e uma intensidade.
3. **Zonas duras e moles** para não deixar o modelo "gordo".
4. **Medidas de forma e expressão** no validador, além dos envelopes.
5. Tarefas por bloco coerente, sem fatiar demais. Uma sessão de agente por tarefa.

## Estado

| Fase | Situação |
| --- | --- |
| ES-01 a ES-03 (requisitos, arquitetura, engenharia reversa) | concluídas |
| G1 (silhueta e volumes primários) | aprovado com ressalvas |
| G2-01, G2-03, G2-11 (cabeça) | aprovadas |
| G2-12 (expressão e detalhes do rosto, V6) | aprovada e protegida |
| G2-13 (contorno do corpo, V7.2) | aprovada e protegida; interfaces congeladas |
| G2-14 (musculatura e mãos, V8) | aprovada e protegida |
| PARTS-01 (chuteiras, meiões e base) | peças feitas e conferidas na V8; [relatório](../../reports/parts_01.md). Conectores e folgas são do G3 |
| G2-15 (cores, short e escudos, V9.1) | aprovada na V9.1, sem cauda e com o escudo do peito menor; V9.1 é a base atual e está protegida; [relatório](../../reports/g2_15_2_client_adjustment.md) |
| G2-16 (cauda) | sem objeto: mascote sem cauda (UD-034) |
| G2-10 | pendente |

## Fase G2: escultura (Claude Code)

| ID | Tarefa | Depende de | Observação |
| --- | --- | --- | --- |
| G2-12 ✅ | Expressão e detalhes do rosto e pescoço (V5 → V6) | G2-11 | Aprovada. Briefing: [briefing_face_details.md](../decisions/briefing_face_details.md). Inclui a inclinação de 8° da cabeça. |
| G2-13 | Contorno do corpo (V6 → V7) | G2-12 | Silhueta de tronco, braços, pernas e cauda contra a REF-002/003; encaixe cabeça–pescoço–gola. Substitui o ponto de partida das antigas G2-04 a G2-09. |
| G2-14 | Musculatura | G2-13 | Braços, mãos, tronco e pernas com o máximo de detalhe muscular imprimível. Absorve as G2-04, G2-05 e G2-06. Briefing: [briefing_body_details.md](../decisions/briefing_body_details.md). |
| G2-15 | Roupa e chuteiras | G2-14 | Camisa, short, meião e chuteira de sola lisa. Rebaixos para as plaquinhas dos escudos. Absorve G2-07 e G2-08. |
| G2-16 | Cauda | G2-15 | Sem objeto: o mascote ficou sem cauda (UD-034). Absorve a G2-09. |
| G2-10 | Integração e aprovação do G2 | todas | Personagem inteiro, coerência entre regiões, aprovação visual do usuário. |

A G2-02 foi absorvida pela G2-11.

## Fase G3: engenharia de multipartes (GPT Work, com revisão do Claude)

> **Situação:** G3-02 a G3-06c e G3-05 entregues na branch `feat/g3-geometria` ([relatório](../../reports/g3_geometria.md)). Ajustes (`g3_v02`), massa (G3-07) e 3MF mestre com manual (G3-08) entregues na mesma branch ([relatório](../../reports/g3_07_08.md)); suporte, purga e tempo dependem do fatiamento pelo operador. **A `g3_v02` foi aprovada pelo usuário em 25/12/2026**; ainda sem merge. G3-06d (teste a seco) fica para a impressão de teste.

O que não depende da escultura final pode começar já (marcado com ⚡).

| ID | Tarefa | Depende de | Observação |
| --- | --- | --- | --- |
| G3-01 ⚡ | Mapa de cores × peças × máquinas e estimativa de custo | — | Só a íris e a pupila são pintadas à mão (UD-018); todo o resto é cor de impressora. Gramas, purga, trocas de cor e tempo por peça; custo por unidade. Estratégia para reduzir trocas de cor. |
| G3-02 ⚡ | Base em formato de escudo | — | Contorno idêntico ao escudo do clube, **sem a estrela e sem texto na lateral**, com o mascote de costas para o "FAC" e a ponta para a frente (UD-025), no tamanho compacto (UD-026), e o topo com o desenho e as cores completos do escudo (UD-019). Assentos das duas chuteiras, que ficam coladas. Estabilidade (margem de 8 mm do centro de massa) e cabimento na mesa. |
| G3-03 ⚡ | Plaquinhas de escudo (peito, short, topo da base) | — | Placas planas multicoloridas, impressas deitadas, encaixadas em rebaixo. Desenho igual ao da imagem; a do peito leva as duas estrelas do escudo oficial (UD-020). |
| G3-04 | Linhas de corte | G2-10 | Cortes nas trocas naturais de cor e material (barra da manga, barra da camisa e cós, borda do meião, boca da chuteira, gola). Ponto de partida: 8 peças de `docs/multipart_plan.md`. |
| G3-05 | Montagem virtual | G3-04, G3-06 | Interferência, ordem e trajetória de montagem, centro de massa e tombamento. |

### G3-06: Conectores (fase própria)

Os encaixes são o que separa um kit barato de colar de um produto que dá problema. Por isso ficam numa fase só deles.

| ID | Tarefa | Depende de | Observação |
| --- | --- | --- | --- |
| G3-06a ⚡ | Cupons de calibração | — | Imprimir nas três máquinas pinos e furos em vários diâmetros e folgas, chaveta anti-rotação e encaixe macho–fêmea, na orientação de uso. Registrar a folga que funciona por máquina. |
| G3-06b | Catálogo de juntas | G3-04 | Uma junta por interface: cabeça–corpo, braço–corpo (×2), perna–corpo (×2), cauda–corpo, chuteira–base (×2), plaquinhas–rebaixo. Tipo, chave anti-rotação, área de cola e alívio de cola. |
| G3-06c | Conectores parametrizados | G3-06a, G3-06b | Geometria gerada por script a partir das folgas medidas; nada de folga "chutada". |
| G3-06d | Teste a seco | G3-06c | Montagem sem cola de um conjunto impresso; ajuste e nova rodada se precisar. |

## Fase G4: fabricação e produto

| ID | Tarefa | Depende de | Observação |
| --- | --- | --- | --- |
| G4-01 | Malhas de produção | G3 | Malhas fechadas, espessuras mínimas, STL e 3MF por peça, com a cor e a máquina associadas. |
| G4-02 | Fatiamento e custo real | G4-01 | Perfis por máquina; tempo, gramas e purga reais; custo por unidade. |
| G4-03 | Impressões de teste | G4-02 | Rosto (dentes, olhos), letras das plaquinhas, um conector de cada tipo. |
| G4-04 | Primeiro protótipo completo | G4-03 | Montagem completa, fotos, lista de ajustes. |
| G4-05 | Pacote de produção | G4-04 | Lista de peças, perfis do fatiador, ordem de impressão por máquina, manual de montagem, tempo e custo por unidade. |

## Decisões ainda abertas

| Tema | Precisa antes de |
| --- | --- |
| Cor da boca (vermelho) e da barriga branca | G3-01 |
