# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-01 (cabeça, focinho, nadadeira dorsal e pescoço). Achados F-003, F-004, F-006 e F-009 atendidos na avaliação técnica; **a aprovação visual do usuário está pendente** e o G2 como um todo continua aberto.

## Branch e commit de entrega
Branch feat/g2-01-cabeca-focinho-dorsal-pescoco, publicada em origin a pedido do usuário, a partir de feat/es03-reverse-engineering-kit em 742489b (a branch remota avançou depois para 3c6acf4, com a decisão da cauda). O commit de entrega é o HEAD que contém este handoff. Sem merge.

Há uma entrega paralela da mesma tarefa em origin/feat/g2-01-head-fin-neck (9830b89), feita ao mesmo tempo. **Recomendo seguir com ela**: nadadeira maior e com ponta mais espessa, narinas mais legíveis. Esta branch fica como alternativa e não deve ser integrada junto com a outra: as duas criam blender/blockout/mascote_sculpt_v03.blend.

## Versão da malha
blender/blockout/mascote_sculpt_v03.blend, gerado a partir da V2 (812f71f) em Blender 4.0.2:

    blender -b blender/blockout/mascote_blockout_v02.blend --python-exit-code 1 -P scripts/sculpt_v03.py
    blender -b blender/blockout/mascote_sculpt_v03.blend --python-exit-code 1 -P scripts/validate_sculpt_v03.py

A V2 se regenera a partir de v02_anatomy.py com desvio 0,0 mm, por isso a V3 reaproveita o mesmo campo e a mesma rede.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v03.blend, scripts/v03_head.py, scripts/sculpt_v03.py, scripts/validate_sculpt_v03.py, reports/sculpt_v03_validation.md e inspection/sculpt_v03/. Atualizados: agents/CLAUDE/ (handoff, histórico e decisões).

## Regiões modificadas
Só a malha `Cabeça • focinho e mandíbula` (38.394 → 38.724 vértices).

- HEAD-SNOUT: perfil cônico, dorso descendente, ponta mais alta (Z 171,3 → 172,6), face inferior em diagonal e narinas em fenda inclinadas.
- HEAD-FIN: lâmina maior, base larga, ponta varrida até Y −28,1 (era −19,9), bordo de fuga côncavo, topo em Z 200.
- HEAD-CRANIUM: parte posterior rebaixada para destacar a nadadeira e sulco mediano raso na testa.
- NECK: três dobras branquiais de cada lado.

## Regiões protegidas
Os outros 16 objetos de malha são idênticos à V2. Na cabeça, 19.352 vértices de olhos, supercílios, boca, mandíbula e comissuras estão na mesma posição (desvio 0). V1 e V2 mantêm os blobs. A camisa não foi tocada.

O atlas não traz máscaras 3D: os limites entre regiões estão em scripts/v03_head.py e são interpretação. O rebordo frontal do lábio superior (Y > 27) foi tratado como focinho, porque F-003 pede o recuo até a arcada.

## Requisitos envolvidos
RA-001, RA-002, RA-007.

## Testes executados
scripts/validate_sculpt_v03.py: blobs de V1 e V2, objetos protegidos, zonas protegidas, cotas de modeling_constraints.json, topologia (bordas, não-manifold, degeneradas, ilhas, túneis), autointerseção e simetria. Todas passaram. Renders de oito vistas antes e depois pelo mesmo script e câmeras (scripts/render_blockout_v02.py). Não houve teste de impressão nem abertura em Blender 4.3.2.

## Evidências disponíveis
reports/sculpt_v03_validation.md e inspection/sculpt_v03/ (antes/, depois/ e comparacao.png). A comparação com REF-002/003 foi feita localmente e não é publicada.

## Problemas pendentes
- O focinho continua bem mais curto que o da REF-003, nesta entrega e na paralela. O supercílio, protegido, avança sobre ele (G2-02), e a mandíbula é longa (G2-03).
- Aprovação visual do usuário. Os status em engineering/quality/v02_findings.csv continuam `open` até lá.
- F-005 (G2-03): a mandíbula segue longa. O lábio superior ficou alinhado ao queixo (Y 32,5 e 32,6 nas alturas medidas); na referência a arcada superior passa à frente. Encurtar a mandíbula deve acompanhar novo ajuste do lábio.
- F-007 e F-008 (G2-02): olhos e supercílios como na V2.
- Largura da cabeça acima de Z 163 passou de 39,84 para 40,47 mm pelas dobras; dentro de 36–43, mas acima da leitura da REF-002 (≈37).
- Nadadeira acima do crânio: 8,65 mm contra ≈9,59 lidos na REF-002.
- A ponta extrema da nadadeira chega a 0,26 mm de espessura (8 de 1.378 amostras abaixo de 1,2 mm, todas junto à ponta). Calibrar no G3/G4.
- As fendas das narinas são rasas e podem sumir na impressão; conferir com cupom.

## Próxima tarefa recomendada
G2-03 (mandíbula, gengivas e dentes), depois da avaliação visual desta entrega. Não editar a cabeça em paralelo com a G2-02: é a mesma malha.
