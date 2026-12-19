# DIAGNOSTICAR: alvo identificado ou falha reproduzida (leia antes de inspecionar ou depurar)
1. **Obtenha o alvo quando a ação depender de janela.**
   - Nunca deduza `ahk_exe`, `ahk_class` ou ClassNN pelo nome comercial do aplicativo.
   - Window Spy = padrão; use `../assets/inspetor.ahk` só se faltar a ferramenta; motivo: o inspetor lê a janela sob o ponteiro sem capturar o conteúdo dos campos.
   - No Window Spy, ative a janela e aponte para o controle.
   - Se usar o inspetor, execute-o e aponte para o alvo em até 3 segundos.
   - Se precisar da pessoa, peça só o executável, a classe e o controle exibidos, sem captura da tela.
   - Se faltar ClassNN ou houver apenas um contêiner, consulte a linha UIA de `armadilhas.md`.
   - Pronto quando cada alvo tem seletor observado que o distingue ou a coleta pendente está especificada sem inventar valores.
2. **Isole a primeira divergência.**
   - Registre versão real (`A_AhkVersion`), linha, mensagem e menor sequência que produz o sintoma.
   - Para erro de carga, use o interpretador da versão correta com `/ErrorStdOut` em um caso sem efeitos externos.
   - Para falha em execução, compare gatilho, HWND, foco, retorno da chamada e estado lido após a ação.
   - Consulte pelo sintoma em `armadilhas.md` e altere só a primeira condição divergente.
   - Pronto quando o mesmo caso demonstra a falha e a correção ou identifica a primeira evidência que falta para reproduzi-la.
