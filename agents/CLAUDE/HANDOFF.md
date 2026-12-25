# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
Ajustes do G3, G3-07 (massa) e G3-08 (3MF mestre e manual), sobre a g3_v02. **Aprovada pelo usuário em 25/12/2026, com merge na main autorizado no mesmo dia.** A V9.1 (G2-15.2) continua sendo a última versão aprovada da escultura. O gate G2 continua aberto.

## Branch e commit de entrega
feat/g3-geometria, criada da main em 79bfa2c. Merge na main por avanço direto.

## Versão da malha
blender/production/g3_v02.blend, gerado por scripts/g3/run.sh. fabrication/g3/stl_v02/ tem só as peças que mudaram (cabeça, short, perna esquerda, arcada de baixo e plaquinha do short); as outras seguem em fabrication/g3/stl/. O 3MF mestre, a base e os STLs com o escudo ficam só neste computador (references/private/g3/ e .gitignore).

## Arquivos alterados
Novos: blender/production/g3_v02.blend, fabrication/g3/stl_v02/, engineering/specifications/g3_emblems.json e g3_plates.json, scripts/g3/ (crest.py, ad5x.py, project.py, plates_image.py, manual.py, report_07_08.py), docs/g3/MANUAL_OPERADOR.md, inspection/g3_v02/ e reports/g3_07_08.md. Atualizados: scripts/g3/, scripts/sculpt_v09/emblems.py (opção usada só no G3), engineering/specifications/g3_joints.json, docs/g3/ROTEIRO_MONTAGEM_A_SECO.md, docs/decisions/USER_DECISIONS.md, docs/roadmap/ROADMAP.md, .gitignore e agents/CLAUDE/.

## Regiões modificadas
Escudo do short e o assento dele (UD-036); trilho e base escondida das pontas da arcada de baixo, com o canal da cabeça. Nada mais à vista mudou.

## Regiões protegidas
V1 a V9.1, g3_v01 e g3_v02 estão em `protected_files`; a geometria de produção nova começa na g3_v03. V1 a V9.1, g3_v01, os STLs da v01, PARTS-01 e body_interfaces.json não mudaram. Os desvios medidos em relação à V9.1 estão no relatório.

## Requisitos envolvidos
Decisões D1 a D8 da G3-01; UD-018, 019, 020, 025, 026, 027, 033, 034, 035 e 036.

## Testes executados
scripts/g3/run.sh conferir e sabotar em Blender 4.0.2; scripts/g3/project.py conferir (reabertura do 3MF, com sabotagem); tests/es03; scripts/es03/validate_kit.py; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g3_07_08.md, inspection/g3_v02/, engineering/specifications/g3_plates.json. Da v01: reports/g3_geometria.md e inspection/g3_v01/.

## Problemas pendentes
O 3MF ainda não foi aberto num fatiador. Suporte, purga e tempo a fatiar pelo operador; o teto de 300 g só se declara depois. Folgas são hipóteses até o teste dos cupons. Cubo de purga fora do repositório. Resistência do topo da base só no teste físico. Listras do punho vistas de perfil continuam em aberto.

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
