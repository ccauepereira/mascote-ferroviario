# G3-01 · Lista de peças, decisões e especificação do G3

Autor: Claude (arquiteto), no lugar do GPT por decisão do usuário. Base: V9.1 na `main`
(`mascote_sculpt_v09_1.blend`, sem cauda — UD-034; escudo do peito 20% menor — UD-035),
PARTS-01 (UD-025/026/027), `color_map.json`, `reports/g2_15_colors.md` e
`docs/research/ENGENHARIA_REVERSA_MULTIPARTE.md`.

**Regras:** a aparência da V9.1 não muda. V6, V7.2, V8, V9 e V9.1 ficam protegidas; o G3 gera
versões novas (`blender/production/g3_v01.blend` em diante). Meta ≤ 300 g (alvo 280 g) com peças,
base, suporte e purga. Entrega final: **um 3MF mestre** para as três máquinas.

---

## 1. Decisões (padrão adotado; o fatiador pode trocar com dado medido)

| # | Item | Padrão | Alternativa | Motivo |
|---|---|---|---|---|
| D1 | Tronco | **5 fatias de uma cor**, cortadas nas divisas da G2-15 (que são curvas, sobem nas costas) | Peça única em pé, multicolor (~62 trocas) | Zero purga, imprime na Ender. A alternativa só se o cubo de purga der ≤ 0,3 g/troca e o usuário preferir sem emendas |
| D2 | Escudo × juntas | O rebaixo fica **inteiro numa fatia**: onde a divisa passa por trás do escudo, o corte desvia pelo contorno do rebaixo (escondido) | — | A plaquinha não segura nada (consenso com o GPT) |
| D3 | Punhos | **Anel listrado de uma peça**, impresso deitado (2 trocas) | 3 anéis de uma cor | Menos cola, purga quase nula |
| D4 | Meião | **Peça única** com o corpo branco e as listras, impressa inclinada com as listras paralelas à mesa (4 trocas) | 3 anéis de uma cor | Menos cola; o relatório da G2-15 mediu 0 camadas mistas nessa orientação |
| D5 | Plaquinhas | **Deitadas, todas na mesma mesa**, com as costas planas | — | Várias plaquinhas dividem as mesmas trocas |
| D6 | Base | **Corpo preto oco + topo colorido fino (≥ 1,2 mm) impresso deitado** | Camadas coladas por cor | As letras e filetes do escudo são finos demais para colar soltos |
| D7 | Boca | Interior da boca, gengivas e língua viram **um módulo vermelho-escuro** encaixado; dentes de cima e de baixo, 2 módulos brancos; olhos, 2 insertos brancos; pupila pintada (UD-018) | — | Cabeça sai cinza pura |
| D8 | 3MF | **Mestre único**, salvo com perfil da AD5X; cada mesa com a máquina no nome; guia com os ajustes da i7 e da Ender; mesas ≤ 220 × 220 mm | — | Pedido do usuário |

---

## 2. Lista de peças (27 + pinos)

Massa estimada: parede de 1,2 mm e miolo de 15% (hipótese da G2-15; só o fatiador confirma).

| # | Peça | Cor | Máquina | Orientação | Liga em | Massa est. (g) |
|---|---|---|---|---|---|---|
| 1 | Cabeça + nadadeira | cinza | Ender | em pé, pescoço na mesa | fatia 5 (pino do pescoço) | 15 |
| 2 | Módulo da boca (interior, gengivas, língua) | vermelho-escuro | AD5X | o que der menos suporte | cabeça (encaixe) | 1,5 |
| 3 | Dentes de cima | branco | AD5X | deitado | módulo da boca | 0,3 |
| 4 | Dentes de baixo | branco | AD5X | deitado | módulo da boca | 0,3 |
| 5–6 | Olho D, olho E | branco | AD5X | deitado | cabeça (encaixe) | 0,4 cada |
| 7 | Fatia 1 · barra | branco | i7 | em pé | pino central, short | 6 |
| 8 | Fatia 2 · faixa preta | preto | i7 | em pé | pino central | 5 |
| 9 | Fatia 3 · entre faixas | branco | i7 | em pé | pino central | 5 |
| 10 | Fatia 4 · faixa vermelha | vermelho | i7 | em pé | pino central | 7 |
| 11 | Fatia 5 · peito, ombros, mangas, gola | branco | Ender | em pé | pino central, braços, cabeça | 20 |
| 12–13 | Punho D, punho E (listrado) | vermelho/branco/preto | AD5X | deitado | manga e braço | 1 cada |
| 14–15 | Braço + mão D, E | cinza | Ender | o que der menos suporte | manga (pino do ombro) | 8 cada |
| 16 | Short | branco | Ender | em pé | fatia 1, pernas | 22 |
| 17–18 | Perna D, E | cinza | Ender | em pé | short, meião | 2,5 cada |
| 19–20 | Meião D, E (listrado) | branco/preto/vermelho | AD5X | inclinado, listras paralelas à mesa | perna, chuteira | 6 cada |
| 21–22 | Chuteira D, E | preto | i7 | sola na mesa | meião, base | 7 cada |
| 23 | Plaquinha do peito (com as 2 estrelas) | preto/branco/vermelho/dourado | AD5X | deitada | fatia (rebaixo) | 0,5 |
| 24 | Plaquinha do short (com as 2 estrelas) | preto/branco/vermelho/dourado | AD5X | deitada | short (rebaixo) | 0,2 |
| 25 | Base · corpo oco | preto | Ender | de cabeça para baixo | chuteiras, topo | ~25 |
| 26 | Base · topo do escudo | preto/branco/vermelho | AD5X | deitado | corpo da base | ~20 |
| 27 | Pino central | qualquer | Ender | deitado | fatias 1–5, short | 2 |
| 28+ | Pinos menores (pescoço, ombros, quadril, tornozelo, base) | qualquer | Ender | deitados | — | ~2 no total |

**Soma estimada:** mascote ~135 g · base ~45 g · suporte ≤ 20 g · purga ~15–25 g (plaquinhas, punhos,
meiões, topo da base) → **~215–225 g**. São **estimativas**: a conformidade com os 300 g só é declarada
depois do fatiamento (G3-07) e da pesagem da impressão de teste (G4). A base é o ponto mais apertado.

**Paleta e slots:** nenhuma mesa passa de 4 cores. Vermelho-escuro e dourado só aparecem em mesas
de peças pequenas.

---

## 3. Especificação das tarefas de geometria (executor: Claude Code)

### G3-04 · Cortes
- Tronco nas 4 divisas da G2-15 (barra/preta, preta/meio, meio/vermelha, vermelha/peito), seguindo a
  **superfície da divisa** (curva), não um plano. Faces de junta lisas e coincidentes.
- Desvio do corte por trás da plaquinha do peito (D2).
- Punhos: soltar no degrau existente entre o vermelho e o branco (`cut_candidates`).
- Perna cortada no plano `sock_top` da PARTS-01; meião e chuteira da PARTS-01 sem mudança.
- Separar cabeça, braços e short nas bordas da roupa já existentes.
- Cabeça: transformar boca, dentes e olhos em módulos (D7). **Expressão idêntica à V9.1**: o validador
  compara a superfície visível montada (cabeça + módulos) com a V9.1, com desvio 0,000 mm fora das
  juntas, e repete as medidas de expressão da G2-12 sobre a montagem.

### G3-06 · Conectores (a–d)
- **a · Cupons:** pino quadrado e furo com folga de 0,2 / 0,3 / 0,4 / 0,5 mm no diâmetro, em 3 tamanhos
  (5, 8 e 10 mm), com a folga gravada. Uma peça por máquina, ≤ 10 g.
- **b · Catálogo:** uma tabela com cada junta, tipo, medida e folga.
- **c · Conectores**, todos com folga parametrizada. **As folgas abaixo são hipóteses de calibração,
  não tolerâncias aprovadas**: os valores finais saem dos cupons impressos (G4).
  Padrão inicial: 0,4 mm no diâmetro.
  - pino central quadrado ~10 mm atravessando as 5 fatias e entrando no short;
  - pescoço (cabeça → fatia 5), ombros (braço → manga), quadril (perna → short), tornozelo (meião →
    chuteira): pinos quadrados soltos, do maior tamanho que deixe **≥ 1,2 mm de parede** em volta;
  - punho e meião: encaixe por degrau ou pino; chuteira → base: 2 pinos por pé + cola;
  - módulos da cabeça e plaquinhas: rebaixo com o mesmo contorno, folga 0,05–0,1 mm por lado;
  - plaquinhas com **costas planas** e fundo do rebaixo plano, espessura mínima 0,8 mm.
- **d · Montagem a seco física:** fica para a impressão de teste (G4), com roteiro preparado aqui:
  ordem de encaixe, o que conferir em cada junta, onde ainda não colar. A montagem **virtual** é a G3-05.

### G3-03 · Plaquinhas
Ajustar as plaquinhas da V9.1 ao rebaixo da D5 (costas planas). Manter o desenho oficial.
Registrar a ilegibilidade do escudo do short (letras de 0,30 mm) como aviso, sem mudar o tamanho.

### G3-02 · Base
Corpo oco preto, com casca de 1,2 mm e nervuras sob as chuteiras; topo do escudo como placa
separada de ≥ 1,2 mm, sem mudar o contorno de 145,1 × 135,5 mm nem o desenho (UD-025/026).
Meta: ≤ 45 g somando corpo e topo, **sem perder resistência nem estabilidade**:
- nervuras sob as duas chuteiras e na borda; casca ≥ 1,2 mm; topo apoiado em toda a área (sem vão
  que afunde ao apertar);
- estabilidade: centro de massa do mascote montado dentro do contorno da base, com o ângulo de
  tombamento informado;
- resistência confirmada só no teste físico (apertar o topo, montar e transportar).

### G3-05 · Montagem virtual
Monta todas as peças com as folgas: **nenhuma interferência**, toda peça fechada (watertight), parede
mínima ≥ 1,2 mm em volta de cada furo, nenhuma peça maior que 220 × 220 mm na orientação de impressão,
nenhuma peça com mais de 4 cores, aparência idêntica à V9.1 (render lado a lado).

---

## 4. Depois (Claude, no lugar do GPT)
Os IDs atuais do backlog não mudam. G3-07 e G3-08 são **tarefas novas, a formalizar** no backlog.
- **G3-07 · Massa:** fatiar com o perfil de cada máquina e comparar com a tabela acima.
- **G3-08 · 3MF mestre + manual do operador:** mesas por cor, nome da máquina em cada mesa, peças com a
  cor no nome; manual com etiqueta de cada peça, ordem de montagem, cola, cura e conferência.
  O 3MF é **testado separadamente** no Creality Print (i7 e Ender) e no Orca-Flashforge (AD5X):
  abrir, conferir peças e cores, fatiar. Não se presume que os perfis passam de uma máquina para outra.
- **G4:** impressão de teste com os cupons, pesagem, folga final, 3MF final.
