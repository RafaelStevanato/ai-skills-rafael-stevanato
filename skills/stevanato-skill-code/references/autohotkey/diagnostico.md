# DIAGNOSTICAR: alvo identificado ou falha reproduzida (leia antes de inspecionar ou depurar)
1. **Obtenha o alvo quando a ação depender de janela.**
   - Nunca deduza `ahk_exe`, `ahk_class` ou ClassNN pelo nome comercial do aplicativo.
   - Prefira Window Spy para descobrir seletores. Use `../../assets/autohotkey/inspetor.ahk` se ele faltar ou para comparar integridade e DPI sem ler títulos ou campos.
   - No Window Spy, ative a janela e aponte para o controle.
   - Execute o inspetor e aponte para o controle em até 3 segundos. Com HWND conhecido, passe o número da janela ou do controle pelo PowerShell e leia stdout com `& $ahk 'S\assets\autohotkey\inspetor.ahk' $hwnd | Out-String` conforme `ambiente.md`.
   - Compare os RIDs de integridade do script e do alvo (4096 baixo, 8192 médio, 12288 alto). Trate “indisponível” como desconhecido. Use o mesmo contexto do script que falhou.
   - Se precisar da pessoa, peça só o executável, a classe e o controle exibidos, sem captura da tela.
   - Se faltar ClassNN ou houver apenas um contêiner, consulte a linha UIA de `armadilhas.md`.
   - Pronto quando cada alvo tem seletor observado que o distingue ou a coleta pendente está especificada sem inventar valores.
2. **Isole a primeira divergência.**
   - Registre versão real (`A_AhkVersion`), linha, mensagem e menor sequência que produz o sintoma.
   - Para instalação, erro de carga ou divergência entre PCs, siga `ambiente.md`. Para desvio de posição, siga `escala.md`.
   - Para falha em execução, compare gatilho, HWND, foco, retorno da chamada e estado lido após a ação.
   - Consulte pelo sintoma em `armadilhas.md` e altere só a primeira condição divergente.
   - Pronto quando o mesmo caso demonstra a falha e a correção ou identifica a primeira evidência que falta para reproduzi-la.
