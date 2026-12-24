# Protocolo multiagente

| Etapa | Ação verificável | Saída |
| --- | --- | --- |
| PRE-FLIGHT | Conferir branch, SHA, git status, tarefa, arquivos existentes, requisitos e reserva das regiões. Identificar blobs dos BLEND protegidos. | Contexto de origem e conflito registrado |
| LEITURA | Ler SKILL.md, handoff mais recente do outro agente, requisitos aplicáveis e evidência no commit citado. | Fontes e contradições identificadas |
| PLANEJAMENTO | Preencher contrato de tarefa, escopo, proteção, dependências, gates e testes proporcionais. | Contrato revisável |
| EXECUÇÃO | Alterar somente escopo autorizado, em nova versão quando houver geometria. Definir responsável exclusivo pela versão. | Diff e alterações identificáveis |
| VALIDAÇÃO | Rodar verificações necessárias, registrar comando, ambiente, resultado e evidência. Separar inspeção visual, teste automatizado e aprovação humana. | Resultado e pendências |
| COMMIT | Conferir diff, hashes protegidos, requisitos e branch. Registrar commit e publicar somente quando autorizado. | SHA de entrega verificável |
| HANDOFF | Atualizar histórico, decisões relevantes e handoff do agente, incluindo referência ao HEAD e pendências. | Próximo agente consegue retomar |

Se uma alteração local, reserva de região ou branch concorrente conflitar, interromper apenas a operação em conflito, preservar o estado e continuar atividades independentes autorizadas. Não presumir que uma reserva Markdown bloqueia outros processos: verificar comunicação e estado antes de editar.

Mudança de requisito aprovado exige pedido, identificador, justificativa, impacto, dependências, autorização do usuário e registro da decisão. Atualizar rastreabilidade e regressões relacionadas após autorização. Divergências não resolvidas ficam registradas como proposta, sem alterar o texto aprovado.
