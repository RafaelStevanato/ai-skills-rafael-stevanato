# Hook sob demanda: o filtro ligado aos eventos do Claude Code (leia quando o usuário aprova instalar, reapontar ou remover o hook, ou há dúvida se o hook está ativo)
- Nunca instale, reaponte nem remova sem aprovação do usuário: o instalador grava no `settings.json` dele.
- **Ativo e para onde aponta?** `grep -n turnitout_ptbr.py ~/.claude/settings.json`: linha achada = ativo (também em subagente); o caminho nela diz qual cópia do filtro roda (fora de `S` = outra pasta; o que fazer: `## Gravação com hook ativo`).

## Gravação com hook ativo (vale com o laço de `## Fecho` do `SKILL.md`)
- Arquivo com texto antigo do usuário: só por `Edit`, nunca por `Write` (o hook filtra o arquivo inteiro do `Write`).
- Hook apontado para `S`: nos arquivos do `Write`, `Edit` e `MultiEdit`, o laço começa no `--check` (1 passada do hook pode deixar resíduo).
- Hook apontado para outra pasta: laço inteiro em todo arquivo gravado e releia as trocas do hook.
- **Armadilha (ensaio):** com o hook apontado para a cópia legada, o `Write` gravou `examinar` onde esta pasta grava `analisar`, e o `--check` daqui saiu `0` sobre o resultado; o motor legado também grava `UsAR` onde este grava `USAR`. Troque à mão.

## Eventos (o que o instalador registra; cada entrada roda `S/scripts/turnitout_ptbr.py` com `timeout` 10)
- `PostToolUse`, matcher `Write|Edit|MultiEdit`: `Write` -> arquivo inteiro | `Edit` e `MultiEdit` -> as linhas onde o texto do `new_string` aparece no arquivo; `new_string` curto ou repetido também alcança a linha antiga do usuário (no ensaio, `new_string` `cache` reescreveu a linha do usuário que o continha).
- `UserPromptSubmit`, sem matcher: só marca o início do turno; não filtra nada.
- `Stop`, matcher `""`: varre o arquivo que mudou no turno sem passar pelo `PostToolUse` (gravado por Bash ou script), só com o turno marcado e só dentro de repositório git: rastreado -> linhas novas contra o HEAD | novo -> inteiro | mais velho que o início do turno -> intacto. Não devolve mensagem.
- O hook não cobre arquivo gravado por Bash fora de git: rode o laço de `## Fecho` do `SKILL.md` nele. Extensão, proteção e exclusão: as de `references/filtro.md`.
- Ao mudar um arquivo no `PostToolUse` o hook devolve `turnitout-ptbr higienizou <caminho>. Releia o arquivo antes de editá-lo de novo.`: releia antes do próximo `Edit`.

## Instalar, reapontar e remover
- `python3 "S/scripts/install_hooks.py" [--settings CAMINHO] [--uninstall]`; sem `--settings` o alvo é `~/.claude/settings.json`.
- Instalar troca todo hook que cita `turnitout_ptbr.py` pelos 3 eventos acima (instalar desta pasta reaponta o hook para o filtro daqui) | nunca duplica: repetido, imprime `nada a fazer` e não grava | faz o backup `settings.json.bak-turnitout-<AAAAMMDD-HHMMSS>` ao lado antes de gravar (`-1`, `-2`... se o nome já existe) | preserva fim de linha, recuo e os outros hooks.
- `--uninstall` remove só as entradas que citam `turnitout_ptbr.py`.
- O hook instalado fica permanente. Hook só durante 1 tarefa, quando o `grep` do topo não acha linha antes de instalar: peça 1 aprovação para os 2 passos (instalar no início, `--uninstall` ao fim) e confira o fim com o `grep` do topo sem linha achada.
- Saída: `0` = ok ou nada a fazer | `1` = erro, com o `settings.json` intacto (`turnitout_ptbr.py` ou `rules_ptbr.json` ausente ao lado do instalador, JSON inválido, `"hooks"` fora do formato); releitura que difere depois de gravar também sai `1`, com o arquivo já gravado e o backup ao lado | `2` = uso inválido.

## Prova antes de confiar
1. Ensaio: copie o `settings.json` para uma pasta temporária, rode o instalador com `--settings <cópia>` e compare com `diff <original> <cópia>`. Pronto quando o `diff` só mostra entradas do filtro; apague a pasta temporária (ela guarda a cópia e o backup da cópia).
2. Depois de instalar: grave com `Write`, fora das exclusões de `references/filtro.md` (pasta de skill, `.claude` e as demais), 1 arquivo `.md` com a linha `Além disso, o hook roda.` (no arquivo, sem aspas nem crases). Pronto quando o arquivo relido traz `O hook roda.` e o resultado do `Write` trouxe a mensagem do hook.
- Host sem hook (claude.ai, Codex, Gemini): o instalador só serve ao Claude Code; use só o CLI.
- **Armadilhas (vistas em ensaio):** `Edit` logo depois da mensagem do hook, com o `old_string` de antes, falhou com `String to replace not found in file.` | arquivo que precisava manter frase banida (sonda de teste) perdeu 2 aberturas no `Write`: proteja com aspas duplas, crases ou `turnitout: off` (`## Proteções e exclusões` de `references/filtro.md`).
