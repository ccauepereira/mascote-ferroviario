# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-14: musculatura e mãos (V7.2 → V8). **A V8 foi aprovada pelo usuário em 25/12/2026** e está protegida. O gate G2 continua aberto.

## Branch e commit de entrega
feat/g2-14-musculature, criada da main em 5f73cc4. Um commit por fase. Merge na main autorizado pelo usuário em 25/12/2026, por avanço direto; a main aponta para o HEAD que contém este registro.

## Versão da malha
blender/blockout/mascote_sculpt_v08.blend, gerada por scripts/sculpt_v08/build.py a partir da V7.2 e de engineering/specifications/body_details.json.

## Arquivos alterados
Novos: o BLEND da V8, scripts/sculpt_v08/, engineering/specifications/body_details.json, engineering/schemas/body_details.schema.json, docs/reverse_engineering/BODY_DETAILS.md (gerado), inspection/sculpt_v08/, reports/g2_14_musculature.md e reports/sculpt_v08_validation.md. Atualizados: scripts/sculpt_v07/render.py (closes 50–61), scripts/es03/ (kit passa a validar o catálogo do corpo), tests/es03/test_kit.py, decisões, backlog, README, ROADMAP e agents/CLAUDE/.

## Regiões modificadas
HAND, ARM-SHOULDER, ARM-UPPER, ARM-FOREARM, TORSO-CHEST, LEG-THIGH, LEG-KNEE, LEG-CALF e CLOTH-SHIRT. O short não mudou.

## Regiões protegidas
Cabeça, pescoço, cauda, meiões, chuteiras, short, base e escudos idênticos à V7.2 (SHA-256). A entrega não mudou V1 a V7.2 nem body_interfaces.json; as interfaces foram medidas de novo na V8 e continuam dentro de 0,1 mm, 0,5° e 0,1 mm.

## Requisitos envolvidos
RA-008 a RA-012.

## Testes executados
scripts/sculpt_v08/validate.py e sabotage.py em Blender 4.0.2; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g2_14_musculature.md, reports/sculpt_v08_validation.md e inspection/sculpt_v08/.

## Problemas pendentes
As mãos viraram peças próprias (Mão D e Mão E), que entram 3 mm no antebraço: o G3 precisa unir ou dividir. Perto das interfaces congeladas (3 mm) não há relevo, o que limita o alto do braço e a B26. Quadríceps, panturrilha e faixa lateral aparecem pouco porque o short e o meião cobrem quase toda a perna. C-MOUTH-001 continua aberto.

### PARTS-01, concluída em paralelo
Chuteiras, meiões e base em escudo, feitas nas interfaces congeladas e conferidas na V8. Relatório: reports/parts_01.md; medidas e verificações: engineering/specifications/parts_01.json. Decisões do usuário: UD-025 (mascote de costas para o "FAC", substitui a UD-017), UD-026 (base compacta) e UD-027 (meião liso).
- **Malhas:** blender/parts/parts_01/parts_01.blend e fabrication/parts_01/ (STL e 3MF por cor). Os objetos Meião e Chuteira da V8 são substituídos por elas; o BLEND da V8 não mudou.
- **Base:** deriva do escudo do clube e fica só em references/private/parts_01/, até o usuário autorizar; o script é público.
- **Montagem:** scripts/parts_01/assemble.py junta V8, peças e base e corta a perna no plano de `sock_top`.
- **Para o G3:** folgas nominais zero, nenhum conector; dois pinos sugeridos por pé no JSON.

## Próxima tarefa recomendada
G2-15, a partir da V8: camisa, short e rebaixos das plaquinhas. Meiões e chuteiras já estão na PARTS-01.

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
