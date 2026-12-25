# Handoff Claude Code

## Agente responsável
Claude Code.

## Tarefa concluída
G2-15.2: ajuste do cliente (V9 → V9.1): **sem cauda** (UD-034) e escudo do peito 20% menor com as estrelas (UD-035). A V9 não foi aprovada pelo cliente. **A V9.1 foi aprovada pelo usuário em 25/12/2026** e está protegida. O gate G2 continua aberto.

## Branch e commit de entrega
feat/g2-15-cores-v9, criada da main em 74f356a. Sem merge: ainda não autorizado.

## Versão da malha
blender/blockout/mascote_sculpt_v09_1.blend, gerada por scripts/sculpt_v09_1/build.py a partir da V9, que por sua vez é gerada por scripts/sculpt_v09/build.py a partir da V8 e de engineering/specifications/color_map.json. A V9.1 é a última versão aprovada.

## Arquivos alterados
Na V9.1: o BLEND, scripts/sculpt_v09_1/, inspection/sculpt_v09_1/, reports/g2_15_2_client_adjustment.md, reports/sculpt_v09_1_validation.md, o color_map.json (passa a descrever a V9.1) e pequenos ajustes nos verificadores da V9. Na V9, novos: o BLEND da V9, scripts/sculpt_v09/, engineering/specifications/color_map.json, engineering/schemas/color_map.schema.json, engineering/measurements/color_boundaries_2d.csv e color_emblems_2d.csv, inspection/sculpt_v09/, reports/g2_15_colors.md e reports/sculpt_v09_validation.md. Atualizados: scripts/es03/validate_kit.py, tests/es03/test_kit.py, decisões, backlog, README, ROADMAP e agents/CLAUDE/.

## Regiões modificadas
CLOTH-SHIRT, CLOTH-SHORTS e EMBLEM, só nas bordas da roupa e nos assentos dos escudos. TAIL: retirada na V9.1.

## Regiões protegidas
Cabeça, braços, mãos e pernas idênticos à V8, vértice a vértice. Na V9.1, tudo fora da cauda e do escudo do peito está a 0,000 mm da V9. Camisa e short a 0,000 mm da V8 fora das zonas editadas. V1 a V8, PARTS-01 e body_interfaces.json com o mesmo hash.

## Requisitos envolvidos
RA-013 e RA-014; UD-008, 009, 014, 015, 018, 020, 027, 033, 034 e 035.

## Testes executados
scripts/sculpt_v09_1/validate.py (inclui o da V9) e scripts/sculpt_v09/sabotage.py em Blender 4.0.2; scripts/es03/validate_kit.py; tests/es03; scripts/check_agent_architecture.py.

## Evidências disponíveis
reports/g2_15_2_client_adjustment.md, reports/sculpt_v09_1_validation.md e inspection/sculpt_v09_1/; da V9, reports/g2_15_colors.md, reports/sculpt_v09_validation.md e inspection/sculpt_v09/.

## Problemas pendentes
PC-004 (retirar `tail_root` e `tail_segment` do contrato) aguarda o usuário; até lá o GPT não deve criar conector nem divisão de cauda. O usuário decide o tamanho do escudo do short (8,8 mm de altura, letras em risco), a cor da boca (C-MOUTH-001) e as listras do punho vistas de perfil. A base precisa ser aliviada para o teto de 45 g. As peças ainda se sobrepõem entre si; cortes e folgas são do G3. O color_map.json é do Claude Code; o GPT só lê.

### PARTS-01, concluída em paralelo
Chuteiras, meiões e base em escudo, feitas nas interfaces congeladas e conferidas na V8. Relatório: reports/parts_01.md; medidas e verificações: engineering/specifications/parts_01.json. Decisões do usuário: UD-025 (mascote de costas para o "FAC", substitui a UD-017), UD-026 (base compacta) e UD-027 (meião liso).
- **Malhas:** blender/parts/parts_01/parts_01.blend e fabrication/parts_01/ (STL e 3MF por cor). Os objetos Meião e Chuteira da V8 são substituídos por elas; o BLEND da V8 não mudou.
- **Base:** deriva do escudo do clube e fica só em references/private/parts_01/, até o usuário autorizar; o script é público.
- **Montagem:** scripts/parts_01/assemble.py junta V8, peças e base e corta a perna no plano de `sock_top`.
- **Para o G3:** folgas nominais zero, nenhum conector; dois pinos sugeridos por pé no JSON.

## Próxima tarefa recomendada
Merge da branch, se o usuário autorizar. Depois, G2-10 (integração), a partir da V9.1. A G2-16 (cauda) ficou sem objeto.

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
