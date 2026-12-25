# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-13, revisão 2: correção do caminho da cauda (V7 → V7.2), conforme UD-021. O contorno da V7 foi aprovado pelo usuário, exceto a cauda. **A V7.2 foi aprovada pelo usuário em 25/12/2026** (commit a500a86), e `body_interfaces.json` está congelado. O gate G2 continua aberto e a G2-14 não foi iniciada.

## Branch e commit de entrega
feat/g2-13-2-tail-path, criada de feat/g2-13-body-contour em 3740fda. A entrega é o HEAD que contém este registro. Sem merge.

## Versão da malha
blender/blockout/mascote_sculpt_v07_2.blend: a V7 com a malha `Cauda` trocada. O commit da geometria está em `source_geometry_commit` de `tail_segment`.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v07_2.blend, scripts/sculpt_v07_2/, engineering/measurements/ (v07_2_objects, v07_2_tail_comparison e v07_2_tail_ref002), inspection/sculpt_v07_2/, reports/g2_13_2_tail_path.md e reports/sculpt_v07_2_validation.md. Atualizados: engineering/interfaces/body_interfaces.json (só `tail_segment`), engineering/schemas/body_interfaces.schema.json, scripts/sculpt_v07/ (contrato aceita interface de revisão; câmeras de close), tests/es03/test_interfaces.py, engineering/specifications/ (anatomy_regions e backlog_g2), engineering/quality/unresolved_conflicts.csv, docs/ (decisões, ROADMAP, atlas gerado), README.md e agents/CLAUDE/.

## Regiões modificadas
TAIL.

## Regiões protegidas
Todos os outros objetos são idênticos aos da V7 (SHA-256 de malha, transformação e materiais), e a raiz da cauda acima de `tail_root` também. V1 a V7 não foram alteradas. Nenhum arquivo da CAD-00 foi tocado.

## Requisitos envolvidos
RA-017, RM-003, RM-008 e RM-010.

## Testes executados
scripts/sculpt_v07_2/validate.py em Blender 4.0.2, sem pendência; scripts/sculpt_v07_2/sabotage.py; scripts/sculpt_v07/validate.py e sabotage.py, para a V7 continuar passando; scripts/sculpt_v07/validate_interfaces.py; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g2_13_2_tail_path.md, reports/sculpt_v07_2_validation.md, inspection/sculpt_v07_2/ e engineering/measurements/v07_2_tail_comparison.csv.

## Problemas pendentes
Merge na main não autorizado até aqui. A descida central da cauda é curta (Z 107 a 89) por causa da fenda do short. A folga entre a cauda e o short logo abaixo da raiz é de 1,3 mm, a conferir no G3. Dedos e polegar (G2-14), detalhe fino de músculos, uniforme, chuteira e cauda (G2-14 a G2-16). C-MOUTH-001 continua aberto para o G3.

## Próxima tarefa recomendada
Merge da branch, se o usuário autorizar. Depois, G2-14 (musculatura), a partir da V7.2 e sem alterar as interfaces congeladas.

### Para o GPT Work: interfaces G2→G3
- **Contrato:** engineering/interfaces/body_interfaces.json, situação `frozen` (25/12/2026). Só o Claude Code o altera. Validar com `python3 scripts/sculpt_v07/validate_interfaces.py`.
- **Medidas:** 14 interfaces foram medidas na V7 e `tail_segment` na V7.2 (campos `source_geometry_*` no item), agora do lado esquerdo e fora do plano médio. Posição, normal, eixos e seção são medidos; a geometria está aprovada; folga de fabricação e tolerância de projeto seguem pendentes. `tail_segment` é só um candidato a divisão.
- **Coordenadas:** global do BLEND, 1 unidade = 1 mm, sistema à direita. X+ é o lado direito anatômico (esquerda da imagem de frente), Y+ é a frente, Z+ é para cima. A origem é o ponto médio entre os contatos das solas, projetado no fundo da base; solas em Z 12. A normal sai da peça de `source_object` para a que se encaixa nela. A fórmula local→global está em `coordinate_system.global_from_local`.
- **Campos pedidos no relatório da CAD-00:** source_commit = `geometry_source_commit`; position = `position_mm`; orientation = `normal_vector` + `tangent_reference`; contact_geometry = `cross_section`; nominal_dimensions = `nominal_dimensions_mm`; clearance_policy = `manufacturing_clearance_status`; approval = `approval_status`; dependencies = `dependent_components`.
- **Regiões proibidas:** cabeça e pescoço aprovados; faixa de 3 mm de cada lado de cada interface (proposta); superfícies visíveis das mãos, dos joelhos e do gancho da cauda. Não cortar a malha nem criar conectores definitivos.
- **Pode avançar em paralelo:** base e plaquinhas (G3-01 a G3-03), cupons (G3-06a) e estudo paramétrico de encaixe usando as seções congeladas; folgas seguem pendentes.
- **Limitações:** peças sólidas e sobrepostas, sem parede, folga ou divisão; short e camisa sobrepostos; incertezas são de medição, não de impressão. Medido em Blender 4.0.2; a CAD-00 usa 4.3.2, sem verificação cruzada.
- **Mudança de interface exige:** 1) solicitação; 2) justificativa; 3) impacto; 4) componentes afetados; 5) nova versão do contrato; 6) revalidação; 7) aprovação do usuário. Vale para posição, normal, seção, lado, objeto de origem, unidade e sistema de coordenadas.

- **UD-020:** a plaquinha do peito leva as duas estrelas; a base continua sem estrela. Vale para a G3-03.
