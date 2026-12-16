# Governança de doc de instrução: fonte única, camadas, gate e espelho (leia antes de gravar em pasta de skill, kernel, espelho ou instalação)
- **Fonte única:** 1 fonte por regra entre kernel, skills e arquivos da skill: quem precisa da regra aponta a dona pelo nome, nunca copia nem resume.
- **Camadas:** kernel (`CLAUDE.md` e `AGENTS.md` globais: só o que vale em 100% das sessões) | `SKILL.md` (roteador) | referência (sob demanda) | `assets/` e `scripts/` (dado bruto: catálogo, template, JSON, snippet).
- **Gate:** `python3 "S/scripts/doc_gate.py" [--kernel] [--invariantes ARQ] ALVO...` acusa teto, caractere proibido, codificação e invariante ausente; só acusa, nunca altera arquivo. Motivo: em pasta de skill só o gate acha caractere proibido (Armadilhas, abaixo).
  - Saída: 1ª linha `doc_gate: N arquivos | FALHA n`, depois 1 linha `FALHA <arquivo>:<linha> <motivo>` por achado | exit: 0 sem `FALHA` | 1 com `FALHA` | 2 uso inválido, alvo inexistente ou erro inesperado.
  - Contrato de cada checagem (contagem do teto, `--kernel`, arquivos de licença, casamento do invariante) e dos modos `--literais` e `--hook` (`references/hooks.md`): docstring de `scripts/doc_gate.py`.
  - Leia a docstring (o comando sem `ALVO` a imprime) quando um achado ou uma contagem não bate com o esperado.
  - Teste dos scripts desta skill (`doc_gate.py` e `score.py`), depois de mexer em `scripts/`: `python3 -B "S/scripts/test_doc_gate.py"` imprime `ok N`.
- **Fonte e cópias**. Identifique a estrutura na raiz do projeto indicado pelo usuário antes de gravar uma regra, lição ou nota de site.
  - No repositório com `scripts/instalar.py` e `como-instalar.md`, edite `skills/<skill>/`. Mantenha os modelos de instruções globais em `kernel/`.
  - Mantenha `agents/openai.yaml` na fonte conforme `skills/stevanato-skill-code/agents/openai.yaml`.
  - Em `interface`, defina `display_name`, `short_description` e `default_prompt`. Cite `$<skill>` no prompt.
  - Rode o gate na fonte. Para conferir a distribuição sem gravar, siga o passo 2 de `como-instalar.md`.
  - Instale só a pedido. Siga `como-instalar.md` para escolher a plataforma, conferir o kernel e validar a carga.
  - Preserve as instalações em `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` e `~/.gemini/config/skills`. Se faltar a fonte, prepare uma cópia de trabalho.
  - Nunca instale em `~/.claude/skills/synced/` nem duplique a mesma skill nos dois diretórios do Codex.
  - Use o fluxo de espelhos apenas se o usuário indicar a estrutura legada com `Claude/`, `Codex/` e `Gemini/`.
  - Nessa estrutura, edite `Claude/<skill>/` e regenere os espelhos com `cp -a`. Preserve `agents/openai.yaml` exclusivo de `Codex/<skill>/`.
  - Confira cada espelho com `diff -rq "<fonte>" "<cópia>"`. Aceite apenas a diferença de `agents/` no Codex.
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
