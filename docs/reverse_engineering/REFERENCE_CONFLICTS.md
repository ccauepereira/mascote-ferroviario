<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Conflitos entre referências

Soluções provisórias são reversíveis e não são configuração final.

## C-TAIL-001 — TAIL

| Campo | Conteúdo |
|---|---|
| Referências | REF-001;REF-002;REF-003 |
| Diferença | REF-001/002 mostram gancho lateral à esquerda anatômica; REF-003 mostra cauda central atrás e gancho voltado para trás no perfil |
| Impacto geométrico | Define trajetória, silhueta frontal, folga das pernas, recorte do short e futuro conector |
| Alternativas | A) manter a V2 (lateral); B) REF-003 (central, gancho para trás); C) raiz central com barriga para trás e ponta girada ~45° para a esquerda, visível de frente e no perfil |
| Solução provisória | UD-021, decidida pelo usuário em 24/12/2026: raiz central, descida pelo centro e gancho para o lado esquerdo, com a ponta visível de frente (substitui a opção B) |
| Precisa de decisão humana | não |
| Estado | resolvido |

## C-TAIL-002 — TAIL

| Campo | Conteúdo |
|---|---|
| Referências | REF-002;REF-003 |
| Diferença | Ponto inferior da cauda ≈24 mm acima das solas na REF-002 e ≈42 mm na REF-003 |
| Impacto geométrico | Muda o comprimento do arco e a folga para a panturrilha |
| Alternativas | Seguir a vista da configuração escolhida em C-TAIL-001 |
| Solução provisória | Arco inferior segue a REF-002 (≈24 mm acima das solas), consequência da UD-021; o desvio do perfil da REF-003 fica registrado |
| Precisa de decisão humana | não |
| Estado | resolvido |

## C-FIN-001 — HEAD-FIN

| Campo | Conteúdo |
|---|---|
| Referências | REF-001;REF-003 |
| Diferença | A nadadeira da REF-003 é bem maior que a leitura da prancha pequena |
| Impacto geométrico | Silhueta lateral, fragilidade e corte de impressão |
| Alternativas | A) REF-003; B) intermediária |
| Solução provisória | Opção A, decidido pelo usuário em 24/12/2026: nadadeira conforme REF-003 |
| Precisa de decisão humana | não |
| Estado | resolvido |

## C-CLEAT-001 — CLEAT

| Campo | Conteúdo |
|---|---|
| Referências | REF-001;REF-003 |
| Diferença | REF-003 mostra travas mas UD-008 exige sola lisa |
| Impacto geométrico | Área de apoio e colagem chuteira–base |
| Alternativas | A) travas B) sola lisa |
| Solução provisória | Sola lisa UD-008 decidida pelo usuário em 24/12/2026 |
| Precisa de decisão humana | não |
| Estado | resolvido |

## C-SCALE-001 — BASE

| Campo | Conteúdo |
|---|---|
| Referências | REF-001 |
| Diferença | A prancha cita 23–24 cm; o projeto é de 200 mm |
| Impacto geométrico | Nenhum após a decisão da SRS |
| Alternativas | — |
| Solução provisória | 200 mm conforme SRS |
| Precisa de decisão humana | não |
| Estado | resolvido |

## C-FILE-001 — BASE

| Campo | Conteúdo |
|---|---|
| Referências | REF-001 |
| Diferença | O arquivo local da prancha é JPEG 546×832 e o registro cita WebP com outro SHA-256 |
| Impacto geométrico | Proveniência; mesma resolução e conteúdo visual |
| Alternativas | Usar o original WebP se for recuperado |
| Solução provisória | Usar o JPEG local |
| Precisa de decisão humana | não |
| Estado | aberto |

## C-MOUTH-001 — HEAD-MOUTH

| Campo | Conteúdo |
|---|---|
| Referências | REF-002;REF-003 |
| Diferença | As referências mostram o interior da boca e as gengivas em vermelho-escuro; docs/multipart_plan.md prevê cinza, preto e branco para a cabeça |
| Impacto geométrico | Número de cores da cabeça, trocas de filamento, purga e separação das peças da boca |
| Alternativas | A) quarta cor vermelha no interior e nas gengivas; B) interior preto e gengivas cinza; C) interior preto e gengivas vermelhas só se a peça for pintada à parte |
| Solução provisória | Sem decisão: malhas separadas e material neutro; decidir no G3 |
| Precisa de decisão humana | sim |
| Estado | aberto |
