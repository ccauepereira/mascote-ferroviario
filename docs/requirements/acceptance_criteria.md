# Gates e arquitetura de testes

| Gate | Entrada e pré-condições | Testes e evidências obrigatórias | Aceite e autoridade | Reprovação |
| --- | --- | --- | --- | --- |
| G1 blockout | Malha e origem identificadas, REF-001; RF-001–007, RA-001–004, RA-007–010, RA-017 | Dimensões, apoios, renders cinco vistas e revisão visual | Técnico registra ressalvas; usuário aprova aparência e liberação | Dimensão fora da faixa acordada ou silhueta/apoio reprovado |
| G2 escultura | G1 aprovado, revisão das divergências REF-001/002/003; RA-001–017, RNF-001–014 | Comparação de vistas e closes, regressão regional, arcadas e musculatura volumétrica; evidências e decisão | GPT integra, Claude revisa e usuário aprova aparência e identidade | Arcada ausente, volume anatômico falho ou aprovação visual ausente |
| G3 multipartes | G2 aceito; RM-003–009, RF-008–010 | Topologia por sólido, interseções, espessuras, montagem virtual e cupom de conectores; relatórios | GPT responde por montagem, Claude revisa, usuário aceita resultado | Caminho bloqueado, peça inválida ou folga sem calibração |
| G4 fabricação | G3 aceito; RM-001–014, RF-011, RNF-009/014 | Reimportação STL/3MF, fatiamento, consumos, cupons e montagem física, estabilidade e resistência registradas | GPT integra evidência, operador registra testes; usuário aceita produto | Qualquer peça inviável, montagem falha ou teste físico ausente |

G1 V2 tem aprovação técnica com ressalvas e aprovação estética registrada pelo usuário em 24/12/2026, no commit c995ce6. Liberação do próximo estágio consta no handoff 04. Ela não aprova G2 nem as novas divergências REF-002/003. G2–G4 permanecem pendentes.

Testes unitários cobrem funções matemáticas, interpolação e casos extremos; integração abre cópias de BLEND e executa scripts em diretório isolado; testes geométricos medem escala, normais, fechamento, interseções, espessura e distâncias com método explícito. Regressão compara hashes ou coordenadas das regiões protegidas e renders das adjacentes. Visual exige material neutro, mesma câmera e comparação por humano. Aceitação física usa cupons, montagem e registros. Folga por amostragem vértice–superfície é limite superior da distância real, e uma malha individual fechada não prova que a montagem seja imprimível.
