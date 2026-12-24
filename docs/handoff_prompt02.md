> **Substituído — documento histórico.** O ponto de partida atual é [HANDOFF_G2.md](reverse_engineering/HANDOFF_G2.md). O texto abaixo foi mantido como estava e não deve ser seguido como instrução.

# Handoff para o Prompt 02

**Situação.** O planejamento geométrico do Prompt 01/08 está concluído. A próxima etapa proposta é o blockout, com aprovação de proporções antes da escultura de detalhes.

## Insumos de trabalho

- Abrir o anexo WebP original de 546 × 832 px pelo nome e hash registrados no [índice da referência](../references/README.md). Usar os quatro quadros menores para evidência de vista e a figura grande/detalhes para expressão, roupa e silhueta.
- Consultar a [análise da prancha](reference_analysis.md) e a [tabela geométrica](geometry_spec.md). Blender 4.3.2 e `bpy` em background estão acessíveis no Work. Verificar como a aprovação visual e a escultura interativa poderão ser feitas no ambiente antes de depender delas.
- Trabalhar a 200 mm, com base nominal de 12 mm e personagem de 188 mm. O pé da origem está na face inferior da base diretamente abaixo do ponto médio dos dois apoios. Z+ sobe, Y+ aponta para o focinho, X+ aponta à direita anatômica.

## Decisões para o primeiro blockout

1. Alinhar crista e solas nas vistas, manter o centro sagital e estabelecer os dois apoios. A base preliminar é um escudo sem estrela, orientado para Y+. Usar a largura estimada de 108 mm e confirmar a planta quando o posicionamento dos pés estiver definido.
2. Travar o volume geral: ombros perto de 90 mm, largura total dos braços perto de 106 mm, cintura perto de Z = 97, joelhos entre Z ≈ 44 e 65 e punhos entre Z ≈ 75 e 99. A cabeça tem aproximadamente 50 mm de altura e profundidade inicial próxima de 60 mm.
3. Reservar quatro volumes de leitura da cabeça: crânio e supercílios, focinho projetado, mandíbula contínua e crista com extensão para a nuca. Marcar a abertura da boca cedo. Adiar dentes, textura e microdobras.
4. Fazer da cauda um arco único que desce a partir da região pélvica posterior e retorna para o lado anatômico esquerdo. Confrontar a ponta alta da frontal/traseira e o arco baixo dos perfis, registrando a solução escolhida antes dos detalhes.
5. Conferir quatro vistas e pelo menos um ângulo em três quartos. Aprovar o perfil do focinho, os volumes de punhos e músculos, o espaço entre braços e tronco e a folga da cauda. Usar a [estratégia de modelagem](modeling_strategy.md) e a [matriz](risk_matrix.md) como critérios de aceite.
6. Manter a [divisão preliminar](multipart_plan.md) como guia para preservar áreas de montagem. Cortes definitivos, conectores, cores do fatiador e a versão de 180 mm entram após a aprovação estética.

## Pendências que afetam decisões

| Decisão | Como resolver |
| --- | --- |
| Profundidade e curvatura do focinho | Comparar perfis normalizados e ensaiar a transição da comissura ao queixo em três quartos. |
| Implantação, trajetória e ponta da cauda | Garantir continuidade no dorso, folga da perna e leitura do gancho frontal/traseiro. Registrar onde o perfil difere do quadro lateral. |
| Dimensão da base, folgas, orientação e cores | Fechar depois dos apoios e da aprovação da escultura. Usar fatiamento e cupons pequenos por interface ou detalhe crítico. |
| Autoria ou permissão de redistribuição da prancha | Acessar a cópia original pelo anexo enquanto a inclusão do WebP no GitHub público estiver pendente. |
