# Governança de doc de instrução: fonte única, camadas, gate e espelho (leia antes de gravar em pasta de skill, kernel, espelho ou instalação)
- **Fonte única:** 1 fonte por regra entre kernel, skills e arquivos da skill: quem precisa da regra aponta a dona pelo nome, nunca copia nem resume.
- **Camadas** | Reserve o kernel global (`AGENTS.md`, `CLAUDE.md` e `GEMINI.md`) para regras comuns e a seção de cada plataforma. Use `SKILL.md` para roteamento, referências sob demanda e `assets/` ou `scripts/` para dados e ferramentas.
- `S` = pasta absoluta desta skill, sempre entre aspas. Só teto e bytes, rode `python3 "S/scripts/doc_gate.py" ALVO...` sem modo.
- **Gate:** `python3 "S/scripts/doc_gate.py" [--kernel] [--invariantes ARQ] ALVO...`. Acrescente `--largura` na poda. Para uso, saídas, escapes e limites, consulte a docstring de `scripts/doc_gate.py` (rode sem `ALVO`).
- Hook aprovado, siga `references/hooks.md`. Alterou scripts, rode `python3 -B "S/scripts/test_doc_gate.py"` e exija `ok N`.
- **Fonte e cópias**. Identifique a estrutura antes de gravar regras, lições ou notas de site. Sem fonte autorizada, entregue a linha e o destino.
  - Com `scripts/instalar.py` e `como-instalar.md` na raiz, edite `skills/<nome>/` e `kernel/`. Preserve as instalações. Nunca grave em `~/.claude/skills/synced/` nem duplique a skill nas duas pastas do Codex.
  - Mantenha `agents/openai.yaml` na fonte conforme `skills/stevanato-skill-code/agents/openai.yaml`. Defina `display_name`, `short_description` e `default_prompt` com `$<skill>` em `interface`.
  - Rode o gate na fonte e simule a distribuição pelo passo 2 de `como-instalar.md`. Só instale a pedido. Siga o guia para conferir plataforma, kernel e carga.
  - Só com a estrutura legada `Claude/`, `Codex/` e `Gemini/` indicada pelo usuário, siga `references/espelhos.md`.
- Ao instalar ou atualizar o pacote a pedido, siga `como-instalar.md` da raiz para os globais. Fora da instalação, altere o global só com aprovação.
- Altere `settings.json`, `hooks.json` e skills de terceiros só com aprovação. Sem aprovação, entregue a cópia de trabalho e o caminho.
- **Ponteiro:** conteúdo de arquivo de instrução de repositório -> `stevanato-skill-code`.

## Armadilhas de gravação (CRIAR, COMPRIMIR e o scorecard de AVALIAR)
- **Hook do turnitout:** arquivo gravado por `Write` ou `Edit` em pasta sem `SKILL.md` é reescrito; gravado por shell dentro de repositório git, o evento `Stop` o reescreve no fim do turno.
  - Eventos: `references/hook.md` de `stevanato-skill-prose-ptbr` | extensões e exclusões: `references/filtro.md` dela.
  - Ensaio: abertura banida apagada, palavra citada sem aspas trocada; com `SKILL.md` na pasta, 0 linhas mudaram.
  - Vale para o scorecard de AVALIAR, o inventário e o rascunho de COMPRIMIR e a pasta de CRIAR antes do `SKILL.md`.
  - Grave por shell fora de repositório git (heredoc, `printf '%s\n' LITERAL >> inventario.txt`) ou ponha `turnitout: off` no arquivo; no inventário, só o shell (a linha `turnitout: off` viraria invariante ausente). Pronto quando `diff` entre o texto pretendido e o arquivo gravado sai vazio.
- **Escape:** o `Write` grava o caractere no lugar da sequência de escape (barra invertida + `u2014`; ensaio: 3 de 3 viraram caractere, até em string crua): o arquivo ganha o caractere que proíbe e só a checagem de bytes acha.
  - Em script, monte o caractere pelo número (`chr(0x2014)`); em `.md`, escreva `U+2014`.
