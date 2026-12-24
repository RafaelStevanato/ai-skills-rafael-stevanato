# Windows (leia antes de integrar cada recurso real)
| Recurso | Implementação e prova |
|---|---|
| Trabalho demorado | Tire disco, rede, diálogos bloqueantes, processos e decodificação da thread de UI. Use um worker com fila limitada e cancelamento. Mostre saturação em vez de perder um comando. |
| Atualização da tela | No egui, envie o estado alterado por `try_send`. Marque a revisão enviada só após sucesso. Chame `request_repaint` ao entregar. Drene com `try_recv`. Agrupe progresso e preserve o resultado terminal. No Tauri, siga Eventos em [Tauri](tauri.md). |
| Bandeja | Só oculte a janela depois de criar o ícone e a ação de restaurar. Se falhar, minimize na barra de tarefas. Restaure visibilidade, tamanho e foco. Ofereça Sair. |
| Atalho global | Registre a nova combinação antes de liberar a anterior. Em conflito, preserve a anterior e mostre como trocar. Libere o registro ao sair. |
| Suspensão ou troca de dispositivo | Confira o dispositivo ativo ao retomar. Se a saída de áudio ficar inválida, reabra a padrão na última posição com limite de tentativas. Exponha a falha persistente sem travar a janela. |
| Win32 | Isole a chamada em escopo `unsafe` mínimo. Documente a validade dos ponteiros e a posse dos handles. Confira retornos e libere recursos na thread exigida pela API. |
| Preferências | Guarde dados por usuário e app em `%LOCALAPPDATA%`. Separe cache descartável, configurações versionadas e documentos do usuário. Preserve o arquivo inválido ao recuperar. |
| Gravação segura | Compare a revisão sob a trava da escrita. Grave temporário exclusivo na mesma pasta, sincronize com `sync_all`, feche, preserve a última versão válida e substitua atomicamente. Em falha, mantenha o original e o rascunho. |
| Credenciais | Use o Credential Manager do usuário ou DPAPI no escopo do usuário para blobs locais. Exclua segredos de preferências, eventos, logs e argumentos. Ao recuperar uma cópia antiga, exija nova autorização para vínculos sensíveis. |
| Encerramento | Interrompa a admissão de tarefas. Cancele ou conclua o trabalho pendente e confirme gravações antes de encerrar. Libere listeners e workers sem bloquear o processamento de mensagens. |

## Armadilhas
| Sintoma | Causa observada | Ação |
|---|---|---|
| O app só fecha à força | A janela fechou com uma tarefa recém-iniciada ainda pendente. | Confirme a conclusão pelo estado da tarefa antes de fechar. |
| Som para com `0x88890004` | O dispositivo de áudio foi invalidado no meio do uso. | Reabra a saída. Não trate como erro de arquivo nem cancelamento. |
| Dois escritores gravam por cima | A revisão foi comparada antes da trava. | Compare sob a trava. Simule dois escritores na mesma revisão e confirme a recusa do segundo sem alterar o arquivo. |
