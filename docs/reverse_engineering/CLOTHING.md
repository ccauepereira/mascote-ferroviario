<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Tórax, camisa, short, meiões e emblemas

## TORSO-CHEST — Peitoral e dorsais

Prioridade P3 · estado na V2: `refined_v02` · tarefa G2-04 · requisitos RA-013 · referências REF-002, REF-003

Objetos Blender: Camisa • caixa torácica

Observado nas referências:

- Peito alto e projetado, cintura estreita
- Dorsais em V nas costas

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Caixa torácica ampla com peitorais planos e dorsais que afunilam até o cós. |
| Volumes primários | caixa, peitorais, dorsais |
| Volumes secundários | sulco esternal |
| Transições | Contínuo com deltoides e trapézio. |
| Superfície | Superfície de tecido; detalhes em CLOTH-SHIRT. |
| Restrições | ombros 86–94 mm |
| Estado na V2 | Peitoral e dorsais presentes; cintura mais larga que a referência. |
| Critérios de aceitação | silhueta em V comparável |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SHOULDER-WIDTH | REF-002 | front | 87.53 | 93.13 | +5.60 | divergente |
| M-WAIST-WIDTH | REF-002 | front | 45.69 | 52.38 | +6.69 | divergente |
| M-CHEST-DEPTH | REF-003 | side_left | 52.17 | 44.72 | -7.45 | divergente |

## CLOTH-SHIRT — Camisa, mangas e gola

Prioridade P2 · estado na V2: `refined_v02` · tarefa G2-07 · requisitos RA-013 · referências REF-002, REF-003, REF-001

Objetos Blender: Camisa • caixa torácica

Observado nas referências:

- Gola redonda em cordão
- Mangas raglã com barra de três listras
- Faixas vermelha e preta no peito e costas
- Dobras acima do cós

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Camisa ajustada: gola e barras em relevo, dobras de compressão no abdômen. |
| Volumes primários | corpo da camisa, mangas |
| Volumes secundários | gola, barras, dobras |
| Transições | Gola assenta no pescoço; mangas sobre deltoides. |
| Superfície | Faixas por cor; gola e barras em geometria. |
| Restrições | ombros 86–94 mm |
| Estado na V2 | Sem gola em cordão, sem dobras, barra da manga simples. |
| Critérios de aceitação | gola, barras e dobras legíveis |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SHOULDER-WIDTH | REF-002 | front | 87.53 | 93.13 | +5.60 | divergente |
| M-WAIST-WIDTH | REF-002 | front | 45.69 | 52.38 | +6.69 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-017 | MEDIUM | Gola em cordão, barras e dobras | Superfície lisa | Acrescentar gola, barras, dobras e estreitar cintura |

## CLOTH-SHORTS — Short

Prioridade P2 · estado na V2: `blockout_v1` · tarefa G2-07 · requisitos RA-014 · referências REF-002, REF-003

Objetos Blender: Shorts • pelve e coxas

Observado nas referências:

- Cós elástico
- Gancho com dobras diagonais
- Bainhas com costura
- Cauda sai por abertura atrás

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Cós em relevo, volume central, pernas separadas, dobras diagonais a partir do gancho e abertura para a cauda. |
| Volumes primários | pernas do short, bacia |
| Volumes secundários | cós, bainhas, dobras diagonais |
| Transições | Envolve a raiz da cauda sem lâmina fina. |
| Superfície | Relevo de 0,5–0,8 mm como ponto de partida. |
| Restrições | cós abaixo de Z=99 mm |
| Estado na V2 | Malha da V1 com volume novo só atrás; sem cós nem dobras. |
| Critérios de aceitação | cós, gancho, dobras e bainhas legíveis |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-WAIST-HEIGHT | REF-002 | front | 88.40 | 87.02 | -1.38 | compatível |
| M-SHORTS-HEM-WIDTH | REF-002 | front | 62.87 | 59.67 | -3.20 | divergente |
| M-SHORTS-HEM-HEIGHT | REF-002 | front | 54.41 | 51.02 | -3.39 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-018 | MEDIUM | Cós, gancho, dobras e bainhas | Malha da V1 sem detalhes | Modelar cós, dobras e bainhas |

## CLOTH-SOCKS — Meiões

Prioridade P2 · estado na V2: `blockout_v1` · tarefa G2-08 · requisitos RA-015 · referências REF-002, REF-003

Objetos Blender: Meião D, Meião E

Observado nas referências:

- Borda superior logo abaixo do joelho, duas faixas
- Ajuste no tornozelo

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Tecido ajustado à panturrilha com borda em relevo. |
| Volumes primários | tubo |
| Volumes secundários | borda, faixas |
| Transições | Entra na chuteira sem degrau. |
| Superfície | Faixas por cor. |
| Restrições | folga cauda–perna ≥ 5 mm |
| Estado na V2 | Mais baixo que a referência; sem panturrilha definida. |
| Critérios de aceitação | altura da borda comparável e panturrilha legível |
| Evidência exigida | render frontal, perfil e três quartos com material neutro; relatório de validação dimensional; comparação com REF-002/003 aprovada pelo usuário |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-SOCKTOP-HEIGHT | REF-002 | front | 42.58 | 35.98 | -6.60 | divergente |
| M-SOCKS-WIDTH | REF-002 | front | 65.74 | 69.10 | +3.36 | divergente |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-019 | MEDIUM | Borda ≈42,6 mm acima das solas | 35,98 mm | Subir a borda e ajustar à panturrilha |

## EMBLEM — Escudo FAC e estrelas

Prioridade P3 · estado na V2: `not_modeled` · tarefa G2-07 · requisitos RA-013 · referências REF-001, REF-002

Objetos Blender: nenhum (a criar)

Observado nas referências:

- Escudo no peito com FAC, triângulos e estrela acima
- Escudo pequeno com estrela na perna esquerda do short

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Relevo sobre a curvatura do peito e do short. |
| Volumes primários | escudo peitoral, estrela |
| Volumes secundários | escudo do short |
| Transições | Acompanha a curvatura do tecido. |
| Superfície | Relevo 0,5–1,0 mm; cores separadas. |
| Restrições | letras devem sobreviver ao bico de 0,4 mm |
| Estado na V2 | Ausente. |
| Critérios de aceitação | letras e estrela legíveis em tamanho real |
| Evidência exigida | close do peito |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-022 | MEDIUM | Escudo e estrela em relevo | Ausentes | Planejar relevo após a camisa |
