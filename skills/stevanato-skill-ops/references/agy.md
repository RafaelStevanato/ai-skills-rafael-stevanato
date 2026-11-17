# AGY: chamada do `agy` em 5 passos (leia antes de montar o comando)
1. **Preparo:** confira o `agy` com `~/.local/bin/agy --version`; use quando o usuário pedir ou como segunda opinião de outro modelo.
   - Faça login com `agy` uma vez; motivo: credenciais ficam no keyring do sistema, e em SSH o login imprime um link de autorização.
   - Atualize com `agy update` só se o usuário pedir; motivo: o binário já se atualiza sozinho nas execuções normais.
   - Pronto quando a conferência acima respondeu (nunca condicione regra à versão) e vale 1 das 2 condições de uso | sem resposta -> parada: o `agy` não está disponível; diga ao usuário | falha de autenticação aparece na chamada: passo 5.
2. **Chamada:** chame em modo headless com `agy -p "<prompt>"`; motivo: sem `-p`, abre a interface interativa e trava a execução.
   - Adicione `--output-format json` para ler a resposta em script; motivo: campo `finished_reason` indica resposta cortada.
   - Adicione `--print-timeout <tempo>`; motivo: sem ele, a execução espera tarefas em segundo plano e pode não terminar.
   - Pronto quando o comando leva `-p`, `--output-format json` e `--print-timeout <tempo>` (JSON em toda chamada: o passo 5 lê `finished_reason` dele).
3. **Modo:** use `--mode plan` em análise pura; motivo: impede edição de arquivo.
   - Use `--mode accept-edits` só em tarefa delegada com escopo fechado.
   - Use `--sandbox` em execução de código não confiável; motivo: restringe comandos do terminal.
   - Padrão = `--mode plan` (o comando headless do kernel já o leva); troque por `--mode accept-edits` só no caso acima.
   - Pronto quando o comando leva 1 só `--mode`, cada flag deste passo responde a 1 condição da tarefa (análise pura | tarefa delegada de escopo fechado | código não confiável) e, com `--mode accept-edits`, o `<prompt>` diz o que editar e onde parar.
4. **Modelo e agente:** liste modelos com `agy models`; escolha Claude Sonnet 5.5 ou Opus 5.5 para julgamento de código.
   - Não controle subagentes internos do `agy`; motivo: a delegação ocorre dentro do próprio CLI. Use `--agent <nome>` para escolher o agente da sessão.
   - Pronto quando, em julgamento de código, o modelo escolhido consta na saída de `agy models`, e nenhuma instrução do `<prompt>` comanda subagente interno.
5. **Paradas e prova:** execute o comando só depois de conferir as 2 paradas.
   - Nunca use `--dangerously-skip-permissions` sem pedido explícito do usuário; motivo: aprova toda ferramenta sem revisão.
   - Envie código proprietário ou dados de usuário ao `agy` só com aprovação do usuário; motivo: por padrão, a Google usa dados de interação para melhorar o produto, e a opção de sair fica em `/config`.
   - Volte ao modelo ou à ferramenta anterior quando `agy` falhar por cota, autenticação ou erro `429`.
   - Pronto quando: cada parada tem o pedido ou a aprovação do usuário, ou ficou fora do comando | `finished_reason` lido e citado com o valor (resposta cortada nunca entra como completa) | falha por cota, autenticação ou `429` devolvida ao modelo ou à ferramenta anterior com o erro exato.
