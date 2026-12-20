# DISTRIBUIR: executável ou início automático (leia antes de empacotar ou iniciar no logon)
1. **Prepare o destino.**
   - `.ahk` = padrão com interpretador compatível; gere `.exe` só a pedido ou para destino sem interpretador; motivo: o script permite edição direta.
   - Resolva recursos por `A_ScriptDir`. Para preferências, siga o passo 4 de `gui.md`. Use `HKCU` para registro por usuário e evite gravar em `HKLM`, Windows ou Program Files.
   - Valide o perfil de destino com `ambiente.md`. Confira DLLs, servidores COM e arquivos auxiliares na arquitetura escolhida.
   - Pronto quando cada biblioteca, imagem e arquivo externo tem destino acessível fora da pasta de desenvolvimento.
2. **Compile se o destino exigir.**
   - No Ahk2Exe, indique fonte, saída nova e base da mesma versão principal e arquitetura das dependências.
   - Exemplo em pasta com compilador e base v2 de 64 bits: `Ahk2Exe.exe /in "Painel.ahk" /out "Painel.exe" /base "AutoHotkey64.exe" /cp 65001`.
   - Pronto quando o executável abre em outra pasta de trabalho e reproduz o gatilho e a saída do script.
3. **Configure o logon só a pedido.**
   - Crie um único atalho em `shell:startup` (`A_Startup`) para o executável ou para o interpretador com o caminho do script entre aspas como argumento.
   - Defina a pasta de trabalho. Confira destino e argumentos com `FileGetShortcut` antes de testar. Evite inicialização duplicada e indique como remover apenas esse atalho.
   - Pronto quando o atalho abre uma instância no perfil correto e a remoção dispensa alterar o aplicativo.
