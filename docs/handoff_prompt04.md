> **Substituído — documento histórico.** O ponto de partida atual é [HANDOFF_G2.md](reverse_engineering/HANDOFF_G2.md). O texto abaixo foi mantido como estava e não deve ser seguido como instrução.

# Handoff após a correção do G1

**Estado: Gate G1 aprovado pelo usuário em 24/12/2026, com a V2 da branch `fix/claude-g1-anatomy`.** O Prompt 04 está liberado e ainda não foi iniciado. O veredito técnico e as ressalvas estão em [claude_g1_review.md](../reports/claude_g1_review.md), as medidas em [blockout_v02_validation.md](../reports/blockout_v02_validation.md).

## O que abrir

- [mascote_blockout_v02.blend](../blender/blockout/mascote_blockout_v02.blend) é a base de trabalho. A V1 permanece intacta.
- [Comparação geral](../inspection/blockout_v02/comparacao_geral.png), [cabeça](../inspection/blockout_v02/comparacao_cabeca.png) e [anatomia](../inspection/blockout_v02/comparacao_anatomia.png).

## Como a V2 está construída

| Arquivo | Papel |
| --- | --- |
| `scripts/v02_anatomy.py` | Massas anatômicas em mm: crânio, supercílios, lábios, músculos, dedos, camisa, eixo da cauda. **É aqui que se ajusta a forma.** |
| `scripts/v02_field.py` | União e corte suaves e geração da malha de quads. Python puro. |
| `scripts/correct_blockout_v02.py` | Abre a V1, troca as malhas e grava só a V2. |
| `scripts/validate_blockout_v02.py` | Reabre as duas versões, mede e escreve o relatório. |
| `scripts/render_blockout_v02.py` | Cinco vistas e seis closes em argila única. |
| `scripts/compare_v01_v02.py` | Pranchas V1 × V2. Único que usa Pillow, fora do Blender. |

Cada massa tem posição, raio e um valor `k`, a largura da transição em mm. `k` baixo mantém o sulco entre músculos, `k` alto funde as massas.

## Reprodução a partir da raiz

```sh
blender -b blender/blockout/mascote_blockout_v01.blend --python-exit-code 1 -P scripts/correct_blockout_v02.py
blender -b --python-exit-code 1 -P scripts/validate_blockout_v02.py
blender -b blender/blockout/mascote_blockout_v02.blend -P scripts/render_blockout_v02.py -- inspection/blockout_v02
```

Para iterar mais rápido, `V02_ONLY=Cabeça V02_COARSE=1.5 V02_OUT=/tmp/teste.blend` limita a região e a resolução e grava em outro arquivo. Para a comparação, renderizar a V1 com o mesmo script em uma pasta temporária e passar essa pasta a `compare_v01_v02.py`.

## Cuidados

- **Rodar o corretor sobrescreve a V2.** Depois de qualquer escultura manual, salvar como V3.
- Execução em Blender **4.0.2**. A V1 foi gravada em 4.3.2, e a 4.0.2 avisa sobre dados de interface de versão mais nova. As sete malhas mantidas foram conferidas vértice a vértice. A abertura da V2 em 4.3.2 ainda precisa ser confirmada.
- Os objetos `Manga`, `Polegar`, `Supercílio`, `Pupila`, `Narina`, `Pescoço` e `Crista` não existem mais. Eles fazem parte de `Camisa`, `Punho fechado`, `Olho` e `Cabeça`. O validador da V1 não roda sobre a V2.
- As malhas novas são densas e não têm loops de animação ou de corte. A divisão por cor e por peça exigirá cortes ou retopologia local.

## Sequência sugerida

1. Resolver as ressalvas listadas na revisão, começando pelas da cabeça.
2. Modelar gengiva e dentes dentro do recesso bucal existente.
3. Trazer pernas, meiões, chuteiras e shorts ao mesmo nível do tronco. Eles continuam no nível da V1.
4. Só depois tratar uniforme, escudo, conectores e multipartes.
