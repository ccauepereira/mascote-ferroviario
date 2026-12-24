# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-13: contorno do corpo (V6 → V7) e contrato de interfaces G2→G3. **A V7 aguarda a aprovação visual do usuário.** O gate G2 continua aberto e a G2-14 não foi iniciada.

## Branch e commit de entrega
feat/g2-13-body-contour, criada da main em 1a9e292. Contornos em ce34a63; geometria nas fases A (2faae20), B (9cbd94d) e C (1e88ef1), com o acerto final em aae2fcb; contrato em f906fcb. A entrega é o HEAD que contém este registro. Sem merge.

## Versão da malha
blender/blockout/mascote_sculpt_v07.blend, derivada de blender/blockout/mascote_sculpt_v06.blend. O commit da geometria medida é aae2fcb413b5ac0f7fb40f10b87a5a796baad991.

## Arquivos alterados
Novos: blender/blockout/mascote_sculpt_v07.blend, scripts/sculpt_v07/, engineering/interfaces/body_interfaces.json, engineering/schemas/body_interfaces.schema.json, engineering/measurements/ (body_contours_2d, v07_contour_comparison, v07_landmark_comparison e v07_objects), engineering/quality/v07_findings_matrix.csv, inspection/sculpt_v07/, tests/es03/test_interfaces.py, reports/g2_13_body_contour.md e reports/sculpt_v07_validation.md. Atualizados: engineering/specifications/backlog_g2.json (só a G2-13 e a linha de situação), scripts/es03/validate_kit.py e tests/es03/test_kit.py (integração do contrato) e agents/CLAUDE/.

## Regiões modificadas
TORSO-CHEST, ARM-SHOULDER, ARM-UPPER, ARM-FOREARM, HAND, LEG-THIGH, LEG-KNEE, LEG-CALF, CLOTH-SHIRT, CLOTH-SHORTS, CLOTH-SOCKS, CLEAT e TAIL.

## Regiões protegidas
Cabeça, pescoço, olhos, boca, base, câmeras e luzes são idênticos aos da V6 (SHA-256 de malha e transformação). V1 a V6 não foram alteradas. Nenhum arquivo da CAD-00 foi tocado.

## Requisitos envolvidos
RA-008 a RA-017, RG-008, RG-009, RM-003, RM-008 e RM-010.

## Testes executados
scripts/sculpt_v07/validate.py em Blender 4.0.2, sem pendência; scripts/sculpt_v07/sabotage.py; duas construções com malhas idênticas; scripts/sculpt_v07/validate_interfaces.py; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g2_13_body_contour.md, reports/sculpt_v07_validation.md, inspection/sculpt_v07/ e os CSV em engineering/measurements/.

## Problemas pendentes
Aprovação visual da V7. Dedos e polegar menos definidos de perto que na V6 (G2-14). Detalhe fino de músculos (G2-14), uniforme e chuteira (G2-15) e cauda (G2-16). Faixas antigas da cauda em modeling_constraints.json a rever e V7 a proteger depois da aprovação. C-MOUTH-001 continua aberto para o G3.

## Próxima tarefa recomendada
Aprovação visual da V7 pelo usuário. Depois dela, G2-14 (musculatura), a partir da V7.

### Para o GPT Work: interfaces G2→G3
- **Contrato:** engineering/interfaces/body_interfaces.json, situação `pending_approval`. Só o Claude Code o altera. Validar com `python3 scripts/sculpt_v07/validate_interfaces.py`.
- **Medidas:** as 15 interfaces foram medidas na malha da V7. Posição, normal, eixos e seção são medidos; todos continuam provisórios até o usuário aprovar a V7. `tail_segment` é só um candidato a divisão.
- **Coordenadas:** global do BLEND, 1 unidade = 1 mm, sistema à direita. X+ é o lado direito anatômico (esquerda da imagem de frente), Y+ é a frente, Z+ é para cima. A origem é o ponto médio entre os contatos das solas, projetado no fundo da base; solas em Z 12. A normal sai da peça de `source_object` para a que se encaixa nela. A fórmula local→global está em `coordinate_system.global_from_local`.
- **Campos pedidos no relatório da CAD-00:** source_commit = `geometry_source_commit`; position = `position_mm`; orientation = `normal_vector` + `tangent_reference`; contact_geometry = `cross_section`; nominal_dimensions = `nominal_dimensions_mm`; clearance_policy = `manufacturing_clearance_status`; approval = `approval_status`; dependencies = `dependent_components`.
- **Regiões proibidas:** cabeça e pescoço aprovados; faixa de 3 mm de cada lado de cada interface (proposta); superfícies visíveis das mãos, dos joelhos e do gancho da cauda. Não cortar a malha nem criar conectores definitivos.
- **Pode avançar em paralelo:** base e plaquinhas (G3-01 a G3-03), cupons (G3-06a) e estudo paramétrico de encaixe usando seções provisórias, sem congelar medida.
- **Limitações:** peças sólidas e sobrepostas, sem parede, folga ou divisão; short e camisa sobrepostos; incertezas são de medição, não de impressão. Medido em Blender 4.0.2; a CAD-00 usa 4.3.2, sem verificação cruzada.
- **Mudança de interface exige:** 1) solicitação; 2) justificativa; 3) impacto; 4) componentes afetados; 5) nova versão do contrato; 6) revalidação; 7) aprovação do usuário. Vale para posição, normal, seção, lado, objeto de origem, unidade e sistema de coordenadas.
