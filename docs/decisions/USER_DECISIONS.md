# Decisões do usuário

Registro das decisões que o usuário tomou em conversa. Ordem de autoridade do SKILL.md: decisões recentes aprovadas pelo usuário prevalecem sobre a documentação anterior. Cada linha indica onde a decisão deve ser aplicada.

## 24/12/2026

| ID | Decisão | Aplicar em |
| --- | --- | --- |
| UD-001 | Modelagem feita pelos agentes do projeto, sem ferramentas pagas de imagem para 3D. | Método geral |
| UD-002 | Estilo "bravo, mas bonito": mascote marrento que encanta pelos detalhes. Pode exagerar na cara de mau sem virar vilão. Sem cicatriz. | G2-12 |
| UD-003 | Os detalhes podem ir além da imagem de referência (camada P), desde que aprovados item por item. | G2-12, G2-14, G2-15 |
| UD-004 | Aprovadas **todas** as propostas do rosto e pescoço (P1–P30). | G2-12 |
| UD-005 | Inclinação da cabeça de 8° para baixo (mais marrento). A altura total continua 200 mm; a nadadeira compensa. | G2-12 |
| UD-006 | Sorriso de canto subindo do lado direito anatômico (X+), com o supercílio do mesmo lado um pouco mais baixo. | G2-12 |
| UD-007 | Aprovado o catálogo do corpo (B1–B20); músculo e pele com o máximo de detalhe imprimível. B9/B10 (nome e número nas costas) foram descartados depois (UD-015). | G2-14, G2-15 |
| UD-008 | **Chuteira de sola lisa.** Desvio consciente da REF-002/003, que mostram travas. Resolve C-CLEAT-001. Nenhum agente deve "corrigir" para travas. | G2-15, G3-02 |
| UD-009 | Escudo, estrela, "FAC" e faixas iguais à imagem de referência. | G2-15, G3-03 |
| UD-010 | **Base em formato idêntico ao escudo do clube, sem a estrela.** As chuteiras ficam coladas na base. | G3-02 |
| UD-011 | Produto comercial encomendado pelo clube, com licença de imagem por contrato. O custo de produção é requisito. | G3, G4 |
| UD-012 | Impressão em várias máquinas, com a cor definida por peça e máquina (Ender-3 V3, SPARKX i7, AD5X). | G3-01 |
| UD-013 | Conectores ganham uma fase própria (G3-06). | G3 |
| UD-014 | Referências visuais (REF-002, REF-003 e as de apoio) ficam privadas, fora do repositório. | Todas |
| UD-015 | **Sem nome nem número nas costas da camisa.** B9 e B10 descartados. | G2-15 |
| UD-016 | **Base sem texto**: nada de "TUBARÃO DA BARRA" nem "1933" na lateral. B13 descartado. A base é só o escudo, sem a estrela (UD-010). | G3-02 |
| UD-017 | **Base: "FAC" de frente para quem olha**, com a ponta do escudo para trás, por baixo da cauda. | G3-02, G3-03 |
| UD-018 | **Pintura à mão só na parte preta do olho** (íris e pupila). Todo o resto sai com a cor da impressora: branco do olho, dentes, gengiva, boca, faixas, escudos e estrela. | G2-12, G3-01, G3-03 |
| UD-019 | **Topo da base com o desenho completo do escudo, com as cores e as letras "FAC" como na foto**, sem a estrela. Nada pintado à mão: as cores saem da impressora (UD-018). | G3-02, G3-03 |
| UD-020 | **A plaquinha do peito leva as duas estrelas**, como no escudo oficial. A base continua sem estrela (UD-010). | G2-15, G3-03 |
| UD-021 | **Caminho da cauda que concilia as duas referências**: raiz aprovada no meio, logo abaixo do cós; desce pelo centro das costas (REF-003); o gancho desvia para o lado esquerdo anatômico (X−), para trás e para cima; de frente, a ponta aparece por fora da perna esquerda (REF-002), entre a altura da bainha do short e a do meião. Nada da cauda entre as pernas na vista de frente. Substitui a escolha anterior de seguir só a REF-003. | G2-13 (revisão 2), G2-16, G3-06 |


## 25/12/2026 — Decisões de fabricação multipartes

| ID | Decisão | Aplicar em |
| --- | --- | --- |
| UD-022 | **Garganta branca como componente separado encaixado.** Preservar o efeito visual da parte inferior clara do tubarão. A geometria e o alojamento deverão ser estudados e aprovados em versão futura; **não cortar, perfurar nem sobrescrever a cabeça/pescoço da V6**. A interface é proposta até avaliação geométrica e ensaio. | G2-15 (requisitos de cor/interface), G3-01, G3-04, G3-06 |
| UD-023 | **Manter clara a face inferior da cauda (B5),** como característica estética aprovada. Estudar alternativa de impressão ou encaixe de material claro e comparar suporte, purga, custo e resistência; não remover B5 sem nova autorização. Preservar a trajetória e as interfaces congeladas da V7.2. | G2-16, G3-01, G3-04 |
| UD-024 | **Aproximadamente 20 peças físicas é um cenário de planejamento, não uma cota rígida.** Comparar soluções com menos e mais peças com base no custo total por unidade (filamento, purga, tempo, falhas, acabamento, montagem e cola) e aceitação estética. Não aprovar cortes ou peças finais somente pelo número. | G3-01, G3-04, G3-05, G4-02 |
| UD-025 | **Dentes e olhos brancos deverão ser estudados como módulos encaixados**, mantendo pintura manual apenas da íris e da pupila (UD-018). Priorizar soluções montáveis e testáveis, como arcadas/módulos, em vez de presumir dentes soltos. Os alojamentos e interfaces são propostas até validação de espessura, montagem, tolerância e aparência; **nenhuma edição da V6 é autorizada por esta decisão**. | G2-15 (especificação de interfaces), G3-01, G3-04, G3-06 |

**Estado geométrico no registro:** G2-13/V7.2 já foi aprovada; `engineering/interfaces/body_interfaces.json` está `frozen`. Estas decisões não autorizam editar nem descongelar essa versão ou a cabeça V6. Qualquer alteração de interfaces aprovadas requer proposta de mudança, análise de impacto e nova validação dos componentes dependentes.

## Decisões anteriores já registradas em outros arquivos

- G2-01 aprovada com ressalvas; C-FIN-001 resolvido (nadadeira conforme REF-003).
- Cauda conforme a REF-003 (descendo pelo centro, gancho para trás). **Substituída pela UD-021.**
- G2-03 aprovada como etapa intermediária.
- V5 (G2-11) aprovada como base: contorno aprovado; expressão e detalhes ficam para a G2-12.
- V6 (G2-12) aprovada visualmente; V6 protegida. Fecha F-001, F-002, F-005, F-007 e F-008.
- Contorno da V7 (G2-13) aprovado, exceto a cauda; a correção é a revisão 2 (V7.2).
- V7.2 aprovada em 25/12/2026: a G2-13 está concluída e `body_interfaces.json` está congelado.
- Limites PC-002 (ponta do focinho até Y 40) e PC-003 (profundidade da cabeça sem a nadadeira, até 66 mm).
