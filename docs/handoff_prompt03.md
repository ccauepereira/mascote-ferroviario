> **Substituído — documento histórico.** O ponto de partida atual é [HANDOFF_G2.md](reverse_engineering/HANDOFF_G2.md) e `scripts/generate_blockout.py` agora exige `V01_OUT`. O texto abaixo foi mantido como estava e não deve ser seguido como instrução.

# Handoff após o Prompt 02

**G1 em revisão.** A V1 experimental mede 200 mm incluindo a base. A prioridade da retomada é corrigir a anatomia primária da mesma versão e repetir o gate antes da escultura detalhada.

- Abrir [mascote_blockout_v01.blend](../blender/blockout/mascote_blockout_v01.blend), a [inspeção por vista](../reports/anatomy_issues.md) e a [validação numérica](../reports/blockout_validation.md). Recuperar a prancha pelo [registro do original](../references/README.md).
- Preservar eixos e origem, base de 12 mm, largura dos ombros, projeção anterior do focinho e apoios a X = ±28 mm. Manter o envelope da cabeça e a posição da ponta caudal durante a revisão facial.
- Começar na coleção da cabeça. Na malha integrada de crânio, focinho e mandíbula, ajustar as seções das comissuras, projetar os planos laterais da mandíbula e aprofundar as órbitas. Integrar os supercílios ao volume do crânio. Conferir expressão nas cinco câmeras com material neutro.
- Em seguida, redefinir a passagem deltoide–cotovelo–punho, o volume do peito sob a camisa e a implantação da cauda na pelve. A tabela de medidas do Prompt 01 continua como referência dimensional. O veredito visual está em aberto.
- A V1 conserva malhas de controle sob os modificadores. Se editar diretamente o BLEND, guardar a revisão antes de rodar o gerador: ele reconstrói a cena e grava no caminho da V1. Para validar uma edição manual, abrir o arquivo editado e rodar somente o validador.

## Reprodução a partir da raiz do repositório

Executado no Work com Blender 4.3.2 em background, render Cycles em CPU, sem dependências Python externas. O gerador salva a cena, reabre o arquivo e produz os cinco PNGs na mesma execução. O validador lê a cena salva e escreve o relatório Markdown.

```sh
blender -b -t 9 --python-exit-code 1 -P scripts/generate_blockout.py
blender -b blender/blockout/mascote_blockout_v01.blend --python-exit-code 1 -P scripts/validate_blockout.py
```
