# INTERFACE: painel operável por teclado (leia antes de projetar uma GUI)
1. **Escolha a superfície.**
   - `Gui()` do AutoHotkey v2 = padrão; use WebView2/HTML só se controles nativos não resolverem o layout, painel ou tabela rica; motivo: a GUI nativa abre sem carregar um navegador externo.
   - Para ações de desktop do painel, siga o passo 2 de `automacao.md`.
   - Pronto quando cada ação tem controle, estado visível e forma de cancelamento.
2. **Monte o fluxo.**
   - Use `Segoe UI` em tamanho legível e separe título, campos e ação principal pelo peso e pelo espaço.
   - Use rótulos em português simples que indiquem a ação e seu efeito.
   - Agrupe controles com `Section` e alinhe por `xm`, `ym`, `yp` e margens relativas.
   - Preserve a escala automática de DPI e reserve espaço para o maior texto de estado.
   - Use `Default` para Enter, `&` para mnemônicos distintos e `OnEvent("Escape", ...)` para cancelar ou fechar.
   - Pronto quando a ordem de Tab percorre todos os campos, Enter e Esc têm destino e o layout comporta os textos de 100% a 175% de escala.
3. **Controle a execução.**
   - Leia os valores com `Submit(false)` e aponte o primeiro campo inválido antes de iniciar.
   - Mostre o estado e o progresso da tarefa com um botão visível de pausa ou cancelamento.
   - Aplique a linha Callback de `armadilhas.md` e trate o fechamento durante a tarefa como cancelamento.
   - Reative os comandos no fim, inclusive após erro.
   - Pronto quando cada saída deixa o painel utilizável ou fechado e nenhuma ação continua após cancelar.
4. **Guarde preferências recorrentes.**
   - `A_AppData` (%AppData%) = padrão; grave o `.ini` em `A_ScriptDir` só no modo portátil com escrita permitida; motivo: a pasta do executável pode recusar gravação.
   - Use `IniRead` com valor inicial e `IniWrite` só para preferências validadas, sem credenciais.
   - Pronto quando a primeira abertura dispensa o arquivo e a próxima recupera cada preferência salva.
