# Hook sob demanda do `doc_gate.py` (leia só quando o usuário aprovar instalar o hook; sem aprovação, nunca instale)
1. **Instale:** troque `S` pelo caminho absoluto da instalação em `~/.claude/skills` (Espelho de `references/governanca.md`) e junte o bloco à chave `hooks` do `settings.json` do Claude Code; `PostToolUse` já existe -> acrescente o item à lista, nunca a substitua.
```json
{"PostToolUse": [{"matcher": "Write|Edit|MultiEdit", "hooks": [{"type": "command", "command": "python3 \"S/scripts/doc_gate.py\" --hook"}]}]}
```
   - Pronto quando o arquivo segue JSON válido e a lista tem cada item antigo mais este.
2. **Prove antes de confiar:** grave por `Write` um `SKILL.md` de 100 linhas em pasta temporária. Pronto quando o achado `teto` volta na resposta da escrita; não voltou -> o hook não roda nesta sessão: diga ao usuário.
- **Ferramentas:** `Write`, `Edit` e `MultiEdit` disparam o hook | escrita por Bash (`cp`, `sed`, heredoc) não dispara: o `matcher` não lista Bash.
- **Arquivos:** `SKILL.md`, `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` e todo arquivo de pasta de skill (alguma pasta-mãe tem `SKILL.md`) -> teto e codificação (só `.md`; teto: docstring de `scripts/doc_gate.py`) e bytes do arquivo inteiro.
- **Achado:** `FALHA` volta ao modelo por stderr com exit 2: resumo + até 40 achados + `+N achados` | lista inteira: rode o gate (comando: linha Gate de `references/governanca.md`).
- **Silêncio (exit 0):** arquivo fora dessa lista | arquivo não `.md` que não decodifica em UTF-8 | JSON inválido | stdin vazio ou sem objeto JSON completo em 5 s | erro do próprio hook | caminho com acento sob `LC_ALL=C`, `PYTHONUTF8=0` e `PYTHONCOERCECLOCALE=0`.
- **Modos:** CRIAR e COMPRIMIR gravam doc de instrução: o hook cobre | AVALIAR grava o scorecard fora da pasta da skill: silêncio | invariantes ficam fora do hook: só o comando com `--invariantes` confere.
- **Convívio:** o item do turnitout (`stevanato-skill-prose-ptbr`) fica na mesma lista; os 2 nunca tratam o mesmo arquivo (Armadilhas de `references/governanca.md`).
- **Subagente:** o Claude Code aplica hook `PostToolUse` ao `Write` de subagente (ensaio de 2026-11-17: o hook do turnitout reescreveu o arquivo).
- **Não confirmado:** Codex e Gemini: o bloco é do Claude Code; no Codex a escrita passa por `apply_patch`, sem prova de que o JSON do hook traz `tool_input.file_path`. Com ou sem hook, o gate do fecho de CRIAR e COMPRIMIR continua obrigatório.
