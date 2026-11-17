# Hooks opcionais (leia só quando o usuário aprovar instalar hook; nunca instale sem aprovação)
Troque `S` pelo caminho absoluto da pasta da skill. Os 2 blocos entram na chave `hooks` do `settings.json` do Claude Code.
- Gate de UI a cada escrita: `FALHA` volta ao modelo por stderr com exit 2; arquivo que não é de UI passa em silêncio.
```json
{"PostToolUse": [{"matcher": "Write|Edit|MultiEdit", "hooks": [{"type": "command", "command": "python3 \"S/scripts/slop_scan.py\" --hook"}]}]}
```
- Veto a apostas em todo prompt e em toda escrita: exit 2 bloqueia a operação.
```json
{"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "python3 \"S/scripts/check_usage_boundary.py\""}]}], "PreToolUse": [{"matcher": "Write|Edit|MultiEdit", "hooks": [{"type": "command", "command": "python3 \"S/scripts/check_usage_boundary.py\""}]}]}
```
- Prove antes de confiar: escreva 1 arquivo `.tsx` com `hover:-translate-y-1` e confira que o achado volta; envie 1 prompt com a palavra "cassino" e confira o bloqueio.
- Falso positivo do veto: só o usuário cria `.rcd-boundary-ok` na raiz do projeto.
- Confirmado para `PostToolUse`: o Claude Code aplica o hook ao `Write` de subagente (ensaio em `references/hooks.md` de `stevanato-skill-ops`); `PreToolUse` e `UserPromptSubmit` seguem sem prova. Com ou sem hook, o passo 4 de `references/build.md` e o veto do `SKILL.md` continuam obrigatórios.
