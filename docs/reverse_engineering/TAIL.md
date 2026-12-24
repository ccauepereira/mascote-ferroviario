<!-- Gerado por scripts/es03/build_docs.py. Edite as fontes em engineering/ e gere novamente. -->

# Atlas — Cauda

## TAIL — Cauda

Prioridade P1 · estado na V2: `refined_v02` · tarefa G2-09 · requisitos RA-017 · referências REF-001, REF-002, REF-003

Objetos Blender: Cauda, Shorts • pelve e coxas

Observado nas referências:

- REF-001/002: gancho lateral à esquerda anatômica
- REF-003: cauda central descendente vista de trás e gancho voltado para trás no perfil
- Seção cheia e redonda, afunilando em ponta

| Aspecto | Definição |
|---|---|
| Anatomia 3D esperada | Raiz sacral espessa, barriga inferior arredondada e ponta elevada. A direção do gancho depende de decisão (C-TAIL-001). |
| Volumes primários | raiz, barriga, ponta |
| Volumes secundários | sulco ventral visível na REF-003 |
| Transições | Sai do sacro através do short. |
| Superfície | Lisa; sulco ventral opcional. |
| Restrições | folga cauda–membro inferior ≥ 5 mm; não alterar antes da decisão do usuário |
| Estado na V2 | Gancho lateral, coerente com REF-001/002. |
| Critérios de aceitação | configuração escolhida pelo usuário e reproduzida nas vistas |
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
| F-021 | HIGH | Configuração aprovada pelo usuário | Gancho lateral conforme REF-001/002 | Aguardar decisão C-TAIL-001 |
