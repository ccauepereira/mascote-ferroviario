<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Cauda

## TAIL — Cauda

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-13 · requisitos RA-017 · referências REF-003, REF-002, REF-001

Objetos Blender: Cauda, Shorts • pelve e coxas

Observado nas referências:

- REF-003: cauda central descendente vista de trás e gancho voltado para trás no perfil (configuração escolhida)
- REF-001/002 mostram gancho lateral, preterido pela decisão do usuário
- Seção cheia e redonda, afunilando em ponta

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Raiz sacral espessa no plano médio, descida central atrás das pernas, barriga arredondada e ponta elevada em gancho voltado para trás. |
| Volumes primários | raiz, barriga, ponta |
| Volumes secundários | sulco ventral visível na REF-003 |
| Transições | Sai do sacro através do short. |
| Superfície | Lisa; sulco ventral opcional. |
| Restrições | eixo no plano sagital (X≈0); alvos estimados: ponta em Z≈88 mm e arco inferior em Z≈54 mm, fora das faixas da V2 (66–73 e 28–39); largura estimada na barriga ≈17 mm; folga cauda–membro inferior ≥ 5 mm |
| Estado na V2 | Gancho lateral conforme REF-001/002; precisa ser refeito para a configuração escolhida. |
| Critérios de aceitação | de costas: cauda central sem retorno lateral; de perfil: gancho voltado para trás como na REF-003 |
| Evidência exigida | frente, costas e duas laterais |

Proporções (mm; referência estimada por perspectiva, sem calibração):

| Métrica | Referência | Vista | Estimativa | V2 | Diferença | Leitura |
|---|---|---|---|---|---|---|
| M-TAIL-LATERAL | REF-002 | front | 51.67 | 52.56 | +0.89 | compatível |
| M-TAIL-TIP-HEIGHT | REF-002 | front | 62.75 | 59.96 | -2.79 | compatível |
| M-TAIL-TIP-HEIGHT | REF-003 | side_left | 76.04 | 59.96 | -16.08 | divergente |
| M-TAIL-LOW-HEIGHT | REF-002 | front | 23.90 | 16.94 | -6.96 | divergente |
| M-TAIL-LOW-HEIGHT | REF-003 | side_left | 42.32 | 16.94 | -25.38 | divergente |
| M-TAIL-REACH | REF-003 | side_left | 91.29 | 93.64 | +2.35 | compatível |

Divergências da V2:

| ID | Severidade | Desejado | Atual | Ação |
|---|---|---|---|---|
| F-021 | HIGH | Cauda central com gancho para trás (REF-003) | Gancho lateral conforme REF-001/002 | Refazer a trajetória conforme a REF-003 na G2-09 |
