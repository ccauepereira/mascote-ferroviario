# Engenharia reversa de multiparte — 4 mascotes de clube

**Objetivo:** aprender como outros projetistas dividem mascotes de futebol em peças por cor, para
planejar o G3 do Ferroviário. Só medimos métodos e números; nenhuma geometria desses arquivos
entra no nosso projeto. Os arquivos de origem ficam fora do repositório.

**Arquivos analisados** (projetos Bambu Studio/Orca, abertos e medidos peça por peça):

| Mascote | Máquina do projeto | Altura aprox. | Peças | Volume maciço |
|---|---|---|---|---|
| Fortaleza (leão) | Flashforge AD5X | ~300 mm | 49 | 1016 cm³ |
| Flamengo (urubu) | Bambu A1 mini | ~240 mm | 62 | 621 cm³ |
| Santa Cruz (cobra coral) | Bambu A1 | ~250 mm | 64 | ~1720 cm³ (inclui montagem completa) |
| Palmeiras (periquito) | Bambu A1 mini | ~100 mm | 25 | 117 cm³ |

---

## 1. Os 8 padrões que se repetem

### P1. Uma cor por peça, uma cor por mesa
Nos quatro, **quase toda peça tem uma cor só**, e as mesas são organizadas por cor
("mesa verde escuro", "mesa branca", "SEM AMS"). O Palmeiras traz as duas versões: o mascote
inteiro para AMS numa mesa, e a versão sem AMS em 9 mesas por cor. O Flamengo põe a cor no
nome de cada arquivo ("Braço direito - cinza.stl").
**Multicolor só sobra em peças pequenas:** escudos, olhos, números, base.

### P2. Faixas horizontais viram fatias empilhadas
Onde a roupa tem faixas horizontais, o corpo é **cortado exatamente nas divisas**:
- **Fortaleza:** camisa em 7 fatias maciças de 11 a 18 mm, alternando as cores.
- **Santa Cruz:** camisa em fatias de 6 a 14 mm (branco/vermelho/preto); a **cabeça** em 5 fatias
  e o **rabo** em 13 anéis, seguindo as listras da cobra.
- **Meiões:** Flamengo (7 anéis por perna), Santa Cruz (5 anéis), Fortaleza (listra separada).

Cada fatia tem um **furo quadrado no centro** e todas entram num **pino central**, como um
espetinho. Purga zero.

### P3. Faixas finas viram tiras encaixadas em canal
O **Flamengo** faz diferente: a camisa é uma peça preta inteira (230 cm³) com **canais**, e as
listras vermelhas são **tiras curvas de ~3 mm de espessura** encaixadas por cima (5 na frente,
6 nas costas, 3 em cada ombro). As faixas laterais do short seguem o mesmo método.
Serve para faixas estreitas ou que não dão a volta no corpo.

### P4. Pinos quadrados (antirrotação)
Todos os conectores medidos têm **seção quadrada** (ou oval no ombro e na perna do Fortaleza).
O quadrado imprime bem em pé e **não deixa a peça girar**.

| Projeto | Pino | Seção | Comprimento | Furo | Folga no diâmetro | Por lado |
|---|---|---|---|---|---|---|
| Fortaleza | eixo central do tronco | ~11,1 mm | 52 mm | 11,4 mm | ~0,3 mm | ~0,15 mm |
| Fortaleza | perna (oval) | 10,8 × 12,6 mm | 42 mm | 11,1 × 13,0 mm | 0,3–0,4 mm | ~0,2 mm |
| Fortaleza | ombro (oval) | 8,4 × 9,7 mm | 8 mm | — | — | — |
| Santa Cruz | pino da camisa | 9,46 mm | 33 mm | 9,98 mm | ~0,5 mm | ~0,25 mm |
| Flamengo | conector short/camisa | 13,2 mm | 30 mm | 13,5 mm | ~0,35 mm | ~0,18 mm |
| Flamengo | furo no braço | — | — | 10,9 mm | — | — |

**Consenso:** pino quadrado de **9,5 a 13 mm**, folga total de **0,3 a 0,5 mm** (0,15 a 0,25 mm
por lado), comprimento de **30 a 50 mm** no tronco.

Nos anéis de meião do Flamengo aparecem furos **triangulares**: outro jeito de travar a rotação.

### P5. Logos e escudos como plaquinhas encaixadas
- **Palmeiras:** o escudo e a marca do fornecedor são **cortados na camisa** (parte negativa com o
  mesmo desenho) e impressos à parte como "rolhas". O rebaixo é do mesmo desenho, com folga
  quase nula (~0,05 mm por lado). As letras do patrocinador também são encaixe.
- **Flamengo:** escudo da camisa com ~14 × 17 mm e ~0,8 mm de espessura média; escudo e número do
  short em vermelho, separados.
- **Santa Cruz:** escudo de ~21 × 20 mm, multicolor (2 cores) numa mesa própria.
- **Fortaleza:** escudo do peito de ~21 mm, multicolor, mesa própria.

**Tamanho do escudo do peito nos quatro: 14 a 21 mm**, em bonecos de 240 a 300 mm.

### P6. Rosto em pecinhas
- **Flamengo:** dentes brancos (2 peças, ~1,3 mm de espessura média), olhos brancos, **íris laranja
  e pupilas pretas como pecinhas** (nada pintado), bico amarelo separado.
- **Palmeiras:** olhos de 2,7 mm em duas versões: multicolor para AMS ou uma cor só.
- **Santa Cruz:** olhos brancos separados com a pupila pintada no fatiador.

### P7. Base: multicolor fina ou camadas coladas
- **Santa Cruz:** base 162 × 149 × 17 mm, 3 cores, impressa no AMS.
- **Palmeiras:** base redonda de 90 mm, 2 cores no AMS.
- **Fortaleza:** placa do escudo de 2 mm e **camadas de 1 mm de cada cor por cima**, impressas
  separadas e coladas.

### P8. Configurações de impressão

| Projeto | Camada | Paredes | Preenchimento | Suporte | Purga |
|---|---|---|---|---|---|
| Fortaleza | 0,16 | 2 | 15% crosshatch | árvore | torre; **multiplicador 0,3**; purga no suporte |
| Flamengo | 0,20 | 2 | **5% gyroid** | árvore | torre; mult. 1; purga no suporte |
| Santa Cruz | 0,14 | 4 | 15% grid | não | torre; mult. 1; purga no suporte |
| Palmeiras | 0,16 | 2 | 15% gyroid | árvore | torre; mult. 1; purga no suporte |

**Leitura:** 2 paredes é o normal; preenchimento de 5 a 15%; purga sempre jogada no suporte; o
Fortaleza (mesma AD5X do teu pai) corta a purga para 30% do padrão.

---

## 2. O que isso muda no Ferroviário

| Nosso item | Método escolhido | De onde veio |
|---|---|---|
| Tronco (branco, faixa vermelha, branco, faixa preta, branco) | **Fatias cortadas nas divisas**, com pino central quadrado | Fortaleza, Santa Cruz |
| Punhos das mangas (listras) | **Anéis** ou tiras em canal, o que der menos peça | Flamengo, Santa Cruz |
| Escudo do peito | **Plaquinha encaixada**, menor (cliente pediu; referências usam 14–21 mm) | Palmeiras, Flamengo |
| Escudo do short | Plaquinha encaixada | Palmeiras, Flamengo |
| Dentes, gengiva/boca, olhos | **Pecinhas de uma cor** encaixadas na cabeça cinza | Flamengo |
| Pupila | Pintada à mão (UD-018) | — |
| Meiões | **Anéis empilhados** (corpo branco + listra preta + listra vermelha) | Flamengo, Santa Cruz |
| Braços, mãos, pernas, cabeça, cauda | Peças cinza de uma cor | todos |
| Base | **Corpo em uma cor + topo colorido em camadas** (ou multicolor fino) | Fortaleza / Santa Cruz |
| Conectores | **Pinos quadrados**, folga inicial **0,4 mm no diâmetro** | média dos quatro |
| Fatiamento | 0,16 mm, 2 paredes (3 em peça com encaixe), 10–15% gyroid, árvore, purga no suporte | média dos quatro |

**Observação sobre a camisa:** se a fatia passar pelo escudo do peito, o rebaixo fica dividido entre
duas fatias. Isso não é problema: a plaquinha, colada depois, **trava as duas fatias juntas**.

---

## 3. Plano do G3 — multiparte do Ferroviário

**Entradas:** V9.1 aprovada (com a cauda de tubarão e o escudo menor), PARTS-01 (meião, chuteira,
base), cubo de purga pesado nas duas máquinas, este relatório.
**Regra:** a aparência da V9.1 não muda; só se corta, encaixa e otimiza. V6 e V8 seguem protegidas.

### G3-01 · Lista de peças (GPT, revisão Claude)
Tabela única com cada peça: nome, cor, máquina, orientação na mesa, conector, massa estimada.
Proposta inicial (~35 peças):

| Grupo | Peças | Cor |
|---|---|---|
| Cabeça | cabeça + nadadeira (1), garganta (1), dentes de cima/baixo (2), boca/gengiva (1), olhos (2) | cinza, branco, branco, vermelho*, branco |
| Tronco | 5 fatias (barra, faixa preta, meio, faixa vermelha, peito/ombros/gola) | branco, preto, branco, vermelho, branco |
| Mangas | anéis dos punhos (2 × 2 cores) | conforme referência |
| Braços | braço + mão E/D (2) | cinza |
| Escudos | peito (plaquinha + estrelas), short (plaquinha) | multicolor pequeno |
| Short | short (1) | branco |
| Pernas | perna E/D (2) | cinza |
| Meiões | anéis (2 × 3) | branco, preto, vermelho |
| Chuteiras | chuteira E/D (2), cadarço se separar | preto |
| Cauda | cauda de tubarão (1) | cinza |
| Base | corpo (1) + camadas do topo (por cor) | preto + cores do escudo |

\* cor da boca conforme a referência (C-MOUTH-001).

### G3-02 · Cortes (Claude Code)
- Corta o tronco nas divisas planas que a G2-15 já deixou prontas.
- Corta a perna no topo do meião; separa cabeça, braços, cauda.
- Abre o encaixe da cabeça (boca, olhos, garganta) **sem mudar a expressão** (validador compara com a V6).

### G3-03 · Conectores e encaixes (Claude Code)
- **Pino central quadrado** atravessando as 5 fatias do tronco e entrando no short (~10 mm, 45–50 mm).
- Pinos quadrados: pescoço, ombros, quadril→pernas, perna→meião, meião→chuteira, cauda→costas.
- Anéis dos meiões e punhos com furo quadrado ou triangular (antirrotação).
- Plaquinhas: rebaixo com o mesmo contorno, folga 0,05–0,1 mm por lado.
- **Folga parametrizada** (padrão 0,4 mm no diâmetro) para ajustar depois do teste sem refazer.
- Validador: montagem virtual sem interferência, parede mínima ≥ 1,2 mm em volta de cada furo,
  todas as peças fechadas.

### G3-04 · Cupons de encaixe (Claude Code, imprime junto do teste)
Pino e furo com 0,2 / 0,3 / 0,4 / 0,5 mm de folga, em cada máquina. Peça pequena, ~5 g.
O resultado fixa a folga final.

### G3-05 · Mesas e fatiamento (GPT)
- Uma mesa por cor sempre que possível; multicolor só para escudos, olhos (se não pintar) e topo da base.
- Perfis: 0,16 mm, 2 paredes (3 nas peças com encaixe), 10–15% gyroid, suporte em árvore, purga no suporte.
- Multiplicador de purga a partir do **cubo de purga** (o Fortaleza usa 0,3 na AD5X).
- Peças grandes de uma cor na **Ender-3 V3**.

### G3-06 · Massa e custo (GPT) — antiga G3-07
Gramas por peça, por cor e por máquina, mais suporte e purga. Meta: **≤ 300 g (alvo 280 g)**.

### G3-07 · Exportação 3MF (GPT + Claude Code)
**Um 3MF por máquina** (Ender-3 V3, SPARKX i7, AD5X), com as mesas por cor já montadas, nomes
das peças com a cor ("Braço E - cinza") e o perfil de fatiamento salvo.

### Depois do G3
1. Teu pai imprime o mascote de teste + cupons e **pesa** peças, suporte e purga.
2. **G4:** ajusta a folga e o que o teste mostrar, gera o 3MF final e escreve a **ordem de montagem**.

**Divisão do trabalho:** Claude Code mexe na geometria (G3-02, 03, 04). GPT planeja, fatia, conta
massa e exporta (G3-01, 05, 06, 07). Claude revisa cada etapa.
