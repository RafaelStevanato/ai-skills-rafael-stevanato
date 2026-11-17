# Governança de doc de instrução: fonte única, camadas, gate e espelho (leia antes de gravar em pasta de skill, kernel, espelho ou instalação)
- **Fonte única:** 1 fonte por regra entre kernel, skills e arquivos da skill: quem precisa da regra aponta a dona pelo nome, nunca copia nem resume.
- **Camadas:** kernel (`CLAUDE.md` e `AGENTS.md` globais: só o que vale em 100% das sessões) | `SKILL.md` (roteador) | referência (sob demanda) | `assets/` e `scripts/` (dado bruto: catálogo, template, JSON, snippet).
- **Gate:** `python3 "S/scripts/doc_gate.py" [--kernel] [--invariantes ARQ] ALVO...` acusa teto, caractere proibido, codificação e invariante ausente; só acusa, nunca altera arquivo. Motivo: em pasta de skill só o gate acha caractere proibido (Armadilhas, abaixo).
  - Saída: 1ª linha `doc_gate: N arquivos | FALHA n`, depois 1 linha `FALHA <arquivo>:<linha> <motivo>` por achado | exit: 0 sem `FALHA` | 1 com `FALHA` | 2 uso inválido, alvo inexistente ou erro inesperado.
  - Contrato de cada checagem (contagem do teto, `--kernel`, arquivos de licença, casamento do invariante) e dos modos `--literais` e `--hook` (`references/hooks.md`): docstring de `scripts/doc_gate.py`.
  - Leia a docstring (o comando sem `ALVO` a imprime) quando um achado ou uma contagem não bate com o esperado.
  - Teste dos scripts desta skill (`doc_gate.py` e `score.py`), depois de mexer em `scripts/`: `python3 -B "S/scripts/test_doc_gate.py"` imprime `ok N`.
- **Espelho:** fonte `<raiz>/Claude/<skill>/` -> `cp -a` -> espelhos `<raiz>/Codex/<skill>/` e `<raiz>/Gemini/<skill>/` -> instalação `~/.claude/skills/<skill>/` (da fonte) e, no Codex, `~/.agents/skills/<skill>/` (padrão) ou `~/.codex/skills/<skill>/` (do espelho Codex; nunca as 2).
  - `<raiz>` = pasta `Stevanato AI Agents Skills` do usuário: `find ~ -maxdepth 6 -type d -name "Stevanato AI Agents Skills"`.
  - Gemini: sem instalação, salvo pedido do usuário.
  - Leitura do Claude Code (conferida em 2026-11-15, como as 2 seguintes): `~/.claude/skills/<nome>/SKILL.md`; nunca instale em `~/.claude/skills/synced` (espelho do claude.ai).
  - Leitura do Codex CLI 0.167: `~/.agents/skills` (padrão, o que a doc oficial cita) e `~/.codex/skills`; mesmo nome nas 2 pastas vira 2 entradas: a mesma skill nunca fica nas 2 pastas.
  - Leitura do Antigravity (`agy`): `~/.gemini/config/skills/<nome>/` e, no projeto, `.agents/skills/<nome>/`; `/skills reload` recarrega.
  - Cópia idêntica e nunca editada à mão: mude a fonte e regenere. Diferença de plataforma vive em tabela dentro da fonte.
  - Exceção: `agents/openai.yaml`, único arquivo do espelho fora da fonte, só no Codex (chave `interface` com `display_name`, `short_description` e `default_prompt` que cita `$<skill>`; molde: `<raiz>/Codex/stevanato-skill-code/agents/openai.yaml`).
  - Prova: `diff -rq <fonte> <cópia>` sem saída; nas 2 cópias Codex, só a linha de `agents`.
- **Lição nova ou nota de site** que um passo manda gravar na fonte: edite o arquivo em `<raiz>/Claude/<skill>/`, rode o gate e regenere as cópias. `S` dentro de `~/.claude/skills`, `~/.agents/skills` ou `~/.codex/skills` é instalação, não fonte.
- **Limites (parada):** kernel global, `settings.json`, `hooks.json` e skill de terceiro só mudam com aprovação do usuário: sem aprovação -> cópia de trabalho + caminho entregue | com aprovação -> edite o alvo.
- **Ponteiro:** conteúdo de arquivo de instrução de repositório -> `stevanato-skill-code`.

## Armadilhas de gravação (CRIAR, COMPRIMIR e o scorecard de AVALIAR)
- **Hook do turnitout:** arquivo gravado por `Write` ou `Edit` em pasta sem `SKILL.md` é reescrito; gravado por shell dentro de repositório git, o evento `Stop` o reescreve no fim do turno.
  - Eventos: `references/hook.md` de `stevanato-skill-prose-ptbr` | extensões e exclusões: `references/filtro.md` dela.
  - Ensaio: abertura banida apagada, palavra citada sem aspas trocada; com `SKILL.md` na pasta, 0 linhas mudaram.
  - Vale para o scorecard de AVALIAR, o inventário e o rascunho de COMPRIMIR e a pasta de CRIAR antes do `SKILL.md`.
  - Grave por shell fora de repositório git (heredoc, `printf '%s\n' LITERAL >> inventario.txt`) ou ponha `turnitout: off` no arquivo; no inventário, só o shell (a linha `turnitout: off` viraria invariante ausente). Pronto quando `diff` entre o texto pretendido e o arquivo gravado sai vazio.
- **Escape:** o `Write` grava o caractere no lugar da sequência de escape (barra invertida + `u2014`; ensaio: 3 de 3 viraram caractere, até em string crua): o arquivo ganha o caractere que proíbe e só a checagem de bytes acha.
  - Em script, monte o caractere pelo número (`chr(0x2014)`); em `.md`, escreva `U+2014`.
