# Handoff GPT Work

## Agente responsável
Trilha GPT Work; a ES-03 foi concluída pelo Claude Code a pedido do usuário. Nenhum arquivo parcial da ES-03 estava publicado ou acessível no início.

## Tarefa concluída
ES-03: kit de engenharia reversa 3D (especificações, medidas, atlas, conflitos, backlog, validador e testes).

## Branch e commit de entrega
Branch feat/es03-reverse-engineering-kit. Commit de entrega é o HEAD que contém este handoff; origem b294e202d9f15db1ecf0a2d96d8a2f1a42cbcccb (docs/es02-agent-architecture). Integrado na main a pedido do usuário.

## Versão da malha
V2 812f71f, medida em Blender 4.0.2. V1 e V2 sem alteração.

## Arquivos alterados
Novos: engineering/, docs/reverse_engineering/, inspection/reverse_engineering/, scripts/es03/ e tests/es03/. Atualizados: agents/GPT/ (histórico, decisões, handoff) e uma linha em agents/CLAUDE/HISTORY.md.

## Regiões modificadas
Nenhuma região geométrica.

## Regiões protegidas
V1 e V2 completas; requisitos, exceto a redação da cauda (PC-001); scripts de modelagem.

## Requisitos envolvidos
RG-001, RG-002, RG-003, RG-005, RG-009, RM-011 e RA-001 a RA-017.

## Testes executados
scripts/es03/validate_kit.py (inclui JSON Schema 2020-12 em três contratos); 14 testes em tests/es03, 13 deles com falhas injetadas; scripts/check_agent_architecture.py; blobs dos dois BLENDs conferidos antes e depois. Não houve teste de impressão nem abertura em Blender 4.3.2.

## Evidências disponíveis
docs/reverse_engineering/README.md como entrada; engineering/; inspection/reverse_engineering/v02_analysis/. Mapas e comparações com as referências são privados e foram entregues ao usuário fora do repositório.

## Problemas pendentes
Cauda decidida (REF-003) e RA-017 atualizado; falta refazer a geometria (G2-09). Decidir C-CLEAT-001; testar V2 em Blender 4.3.2; calibrar fabricação; conferir a proveniência da REF-001 (JPEG local, registro em WebP) e das REF-002/003 frente aos IDs de biblioteca da SRS. As medidas de referência são leituras em perspectiva sem calibração.

## Próxima tarefa recomendada
G2-01 (cabeça, focinho, nadadeira e pescoço), conforme docs/reverse_engineering/HANDOFF_G2.md e autorização do usuário.
