# Especificação mestre

Valores canônicos em [master_spec.json](../../engineering/specifications/master_spec.json) e
[modeling_constraints.json](../../engineering/specifications/modeling_constraints.json).

## Coordenadas

- **3D** (`blender_v02_mm`): X+ direita anatômica (aparece à esquerda na vista frontal), Y+ frente,
  Z+ cima, 1 unidade = 1 mm. Base em Z 0–12; personagem em Z 12–200.
- **2D** (`image_px`): origem no canto superior esquerdo de cada imagem. Nunca misturar com o 3D.
- Conversão usada nas proporções: `(pixels / altura da figura na mesma vista) × 188 mm`, da ponta da
  nadadeira até as solas. A nadadeira maior das referências entra nessa altura.

## Referências e prioridade

| ID | Vale para |
|---|---|
| REF-001 (prancha original) | identidade, escudo, base, uniforme, conceito de cauda |
| REF-002 (frontal limpa) | cabeça, face, dentes, músculos, roupa, pernas, chuteiras |
| REF-003 (costas e laterais) | profundidade, focinho de perfil, nadadeira, braços, costas, cauda, sola |
| REF-004 (renders da V2) | estado implementado; não é referência artística |

A prioridade é por característica, região a região, em
[reference_priority.json](../../engineering/specifications/reference_priority.json).
Conflitos e decisões ficam em [REFERENCE_CONFLICTS.md](REFERENCE_CONFLICTS.md). A cauda segue a
REF-003 por decisão do usuário (24/12/2026); a V2 ainda tem a configuração lateral.

## Leitura geral da V2

- As alturas principais (olhos, focinho, queixo) e a largura total dos braços são compatíveis com a
  leitura das referências. A diferença da cabeça é de **forma** (focinho, nadadeira, mandíbula,
  dentes), não de tamanho.
- Divergências medidas: cintura ≈6,7 mm mais larga, ombros ≈5,6 mm mais largos, meião ≈6,6 mm mais
  baixo, chuteira possivelmente longa, arco da cauda mais baixo.
- Coxas, joelhos, panturrilhas, short, meiões, chuteiras e base continuam no nível do blockout V1.

## Fabricação (registrar, não resolver agora)

Alvo: 200 mm com base de 12 mm, futura variante de 180 mm, FDM colorido em várias peças com
conectores paramétricos. Dimensões visuais não são tolerâncias e nenhuma folga é final sem calibração.
Não há divisão em peças nesta etapa e a imprimibilidade não foi testada.

| Detalhe frágil | Risco | Quando decidir |
|---|---|---|
| Dentes | largura estimada de 0,8–2,0 mm; quebra e perda de ponta | cupom no G3/G4 |
| Nadadeira maior | ponta fina e balanço | espessura mínima no G2, corte no G3 |
| Ponta da cauda | balanço longo | conector e orientação no G3 |
| Dedos e polegar | sulcos podem fechar | G2, com teste em 180 mm |
| Letras dos escudos | ilegíveis com bico de 0,4 mm | G2/G3 |
| Cadarços e travas | relevo pode sumir ou reduzir apoio | G2-08 |

Detalhe pequeno não deve ser removido só por ser pequeno; deve ser engrossado ou virar cor.

## Compatibilidade

As medidas foram extraídas com Blender 4.0.2. A abertura da V2 em 4.3.2 continua **pendente**.
