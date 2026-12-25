# G2-15 — requisito obrigatório de consumo de PLA (UD-029)

**Origem:** decisão explícita do usuário em 25/12/2026. **Estado:** requisito aprovado, estimativas ainda não verificadas no fatiador. **Aplicação:** Claude Code G2-15 (V9) e GPT Work G3.

## Orçamento do projeto

| Rubrica | Massa de planejamento |
|---|---:|
| Mascote, excluindo base | 165 g |
| Base | 45 g |
| Suportes | 20 g |
| Purga e resíduos de troca | 50 g |
| Reserva de engenharia | 20 g |
| **Total do teto** | **300 g** |

**Requisito:** consumo de PLA por mascote `<=300 g` incluindo peças, base, suportes e purga. **Alvo operacional** `<=280 g` sem consumir a reserva. A reserva **não** é um resíduo físico adicional. Não confundir a soma das rubricas com massa comprovada por impressão. Evitar dupla contagem: material de purga incorporado a objetos já está contabilizado nesses objetos.

## Relatório obrigatório de G2-15

Em `reports/g2_15_colors.md`, acrescentar seção **“Orçamento de PLA: 300 g (UD-029)”** contendo, com fonte, método e unidades:

1. Volume geométrico **por região e por cor** (cm³; sólidos sobrepostos não somados duas vezes).
2. Massa **teórica** por região/cor usando `rho_PLA = 1,24 g/cm³`, **distinta** da massa resultante do fatiamento. Densidade constante é hipótese de estimativa, não substitui volume de cascas, preenchimento, suportes nem configuração real.
3. Quantidade e distribuição de **camadas multicoloridas** para pelo menos 2 orientações candidatas por peça colorida, ou justificativa técnica da inviabilidade.
4. Ranking de regiões com maior risco de **purga**; registrar contagens geométricas sem inventar gramas por troca.
5. Separações candidatas que reduzam trocas **sem alterar** a aparência REF-002/003, UD-008, UD-020 etc.; não cortar produção nem antecipar G3.
6. Riscos de espessura, fragilidade, suporte, acabamento e montagem associados às economias candidatas.
7. **Estimativa preliminar de viabilidade** do teto de 300 g, mostrando massas conhecidas, não conhecidas, hipóteses, riscos e status (`plausible`, `at_risk`, `not_established`). Não declarar conformidade sem fatiamento e pesagem.

**Obrigação de alerta:** qualquer geometria nova que possa violar o teto deve aparecer explicitamente no relatório com região, causa, impacto estimado ou `não medido`, e uma alternativa sem alterar a estética. Não silenciar o desvio.

**Escopo:** a G2-15 entrega cor/zonas, volumes, indicadores geométricos e alerta. Não precisa comprovar 300 g por fatiamento; a orientação definitiva, partição e custos são decisões de G3. GPT Work valida pela configuração real de cada máquina e G4 fornece prova física.

## Critérios de verificação futuros

A G3 deverá registrar por máquina/cor/peça, em configuração real: massa fatiada, suporte, purga, tempo, contagem de trocas e consumo total. Para lotes, informar consumo por unidade válida e também cenário unitário. O operador pesará as peças, suportes e resíduos separadamente; incluir no cálculo somente uma vez qualquer purga embutida na peça ou torre. Custos de refugo entram em custo esperado separado, sem mascarar o teto de consumo do lote escolhido.

## Proteções

Nunca alterar BLENDs V1–V8 aprovados in-place, nem o contrato `engineering/interfaces/body_interfaces.json` congelado. O G2-15 gera versão nova e evidencia preservação das regiões protegidas. G3-07 é **tarefa sugerida**, não aprovada no backlog por esta instrução.
