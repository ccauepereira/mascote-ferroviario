# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G3-04, G3-06, G3-03, G3-02 e G3-05: geometria de produção (g3_v01), feita da V9.1 e da PARTS-01. **Aguarda aprovação do usuário; sem merge.** A V9.1 (G2-15.2) continua sendo a última versão aprovada. O gate G2 continua aberto.

## Branch e commit de entrega
feat/g3-geometria, criada da main em 79bfa2c. Sem merge.

## Versão da malha
blender/production/g3_v01.blend e fabrication/g3/stl/ (um STL por peça e cor, mais 3 cupons), gerados por scripts/g3/run.sh a partir da V9.1 e da PARTS-01. A base fica só em references/private/g3/, e os STLs da base e das plaquinhas só neste computador (.gitignore).

## Arquivos alterados
Novos: blender/production/g3_v01.blend, scripts/g3/, fabrication/g3/stl/, engineering/specifications/g3_joints.json, docs/g3/ROTEIRO_MONTAGEM_A_SECO.md, inspection/g3_v01/ e reports/g3_geometria.md. Atualizados: .gitignore, docs/roadmap/ROADMAP.md e agents/CLAUDE/.

## Regiões modificadas
Nenhuma superfície à vista fora das juntas. Todas as regiões foram cortadas em peças; a boca virou quatro módulos (DCLAUDE-047).

## Regiões protegidas
V1 a V9.1, PARTS-01 e body_interfaces.json não mudaram. Os desvios medidos em relação à V9.1 estão no relatório.

## Requisitos envolvidos
Decisões D1 a D8 da G3-01; UD-018, 019, 020, 025, 026, 027, 033, 034 e 035.

## Testes executados
scripts/g3/run.sh conferir e sabotar em Blender 4.0.2; tests/es03; scripts/es03/validate_kit.py; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g3_geometria.md, inspection/g3_v01/ e engineering/specifications/g3_joints.json. Da V9.1: reports/g2_15_2_client_adjustment.md e inspection/sculpt_v09_1/.

## Problemas pendentes
Aprovação do usuário. Folgas são hipóteses até o teste dos cupons. Massa é estimativa até o fatiamento (G3-07). Escudo do short com letras de 0,30 mm. Resistência do topo da base só no teste físico. Listras do punho vistas de perfil continuam em aberto.

### PARTS-01, concluída em paralelo
Chuteiras, meiões e base em escudo, feitas nas interfaces congeladas e conferidas na V8. Relatório: reports/parts_01.md; medidas e verificações: engineering/specifications/parts_01.json. Decisões do usuário: UD-025 (mascote de costas para o "FAC", substitui a UD-017), UD-026 (base compacta) e UD-027 (meião liso).
- **Malhas:** blender/parts/parts_01/parts_01.blend e fabrication/parts_01/ (STL e 3MF por cor). Os objetos Meião e Chuteira da V8 são substituídos por elas; o BLEND da V8 não mudou.
- **Base:** deriva do escudo do clube e fica só em references/private/parts_01/, até o usuário autorizar; o script é público.
- **Montagem:** scripts/parts_01/assemble.py junta V8, peças e base e corta a perna no plano de `sock_top`.
- **Para o G3:** folgas nominais zero, nenhum conector; dois pinos sugeridos por pé no JSON.

## Próxima tarefa recomendada
G2-10 (integração), a partir da V9.1. A G2-16 (cauda) ficou sem objeto.

### Para o GPT Work: interfaces G2→G3
- **Contrato:** engineering/interfaces/body_interfaces.json, versão 2.0.0, situação `frozen` (25/12/2026), 13 interfaces. O mascote não tem cauda (UD-034, PC-004): não criar conector nem divisão de cauda. A versão 1.0.0 está em body_interfaces_v1_0_0.json, só para os validadores antigos. Só o Claude Code o altera. Validar com `python3 scripts/sculpt_v07/validate_interfaces.py`.
- **Medidas:** as 13 interfaces foram medidas na V7. Posição, normal, eixos e seção são medidos; a geometria está aprovada; folga de fabricação e tolerância de projeto seguem pendentes.
- **Coordenadas:** global do BLEND, 1 unidade = 1 mm, sistema à direita. X+ é o lado direito anatômico (esquerda da imagem de frente), Y+ é a frente, Z+ é para cima. A origem é o ponto médio entre os contatos das solas, projetado no fundo da base; solas em Z 12. A normal sai da peça de `source_object` para a que se encaixa nela. A fórmula local→global está em `coordinate_system.global_from_local`.
- **Campos pedidos no relatório da CAD-00:** source_commit = `geometry_source_commit`; position = `position_mm`; orientation = `normal_vector` + `tangent_reference`; contact_geometry = `cross_section`; nominal_dimensions = `nominal_dimensions_mm`; clearance_policy = `manufacturing_clearance_status`; approval = `approval_status`; dependencies = `dependent_components`.
- **Regiões proibidas:** cabeça e pescoço aprovados; faixa de 3 mm de cada lado de cada interface (proposta); superfícies visíveis das mãos e dos joelhos. Não cortar a malha nem criar conectores definitivos.
- **Pode avançar em paralelo:** base e plaquinhas (G3-01 a G3-03), cupons (G3-06a) e estudo paramétrico de encaixe usando as seções congeladas; folgas seguem pendentes.
- **Limitações:** peças sólidas e sobrepostas, sem parede, folga ou divisão; short e camisa sobrepostos; incertezas são de medição, não de impressão. Medido em Blender 4.0.2; a CAD-00 usa 4.3.2, sem verificação cruzada.
- **Mudança de interface exige:** 1) solicitação; 2) justificativa; 3) impacto; 4) componentes afetados; 5) nova versão do contrato; 6) revalidação; 7) aprovação do usuário. Vale para posição, normal, seção, lado, objeto de origem, unidade e sistema de coordenadas.

- **UD-020:** a plaquinha do peito leva as duas estrelas; a base continua sem estrela. Vale para a G3-03.
