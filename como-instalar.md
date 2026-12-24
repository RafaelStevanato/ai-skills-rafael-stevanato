# Como instalar ou atualizar as skills Stevanato

- Ao receber o pedido de instalação ou atualização, instale as skills e o arquivo global da plataforma. Use `--sem-kernel` só se o usuário pedir para manter as diretrizes atuais ou instalar só as skills.
- `REPO` = pasta deste arquivo. Use `python3` no Linux e no macOS ou `python` no Windows.
- Use `scripts/instalar.py`. O instalador lê `skills/` e o arquivo de mesmo nome em `kernel/`. Preserve o `AGENTS.md` da raiz como instrução local deste repositório.
- Em uma atualização via Git, confira a cópia de trabalho e rode `git pull --ff-only` antes de simular. Preserve alterações locais e pare se o pull falhar.
- Para executar o gate de `stevanato-skill-improve`, tenha Git, Python 3.9+ e Bash (Git Bash no Windows). Use Python 3.11+ para `tomllib`.

## 1. Identifique a plataforma
| Você é | `--plataforma` | Skills vão para | Kernel vai para |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/memory) | `claude` | `~/.claude/skills/<nome>/` | `~/.claude/CLAUDE.md` |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | `codex` | `~/.agents/skills/<nome>/` | `~/.codex/AGENTS.md` |
| [Gemini no Google Antigravity](https://antigravity.google/docs/rules/) | `gemini` | `~/.gemini/config/skills/<nome>/` | `~/.gemini/GEMINI.md` |
- Use a plataforma solicitada. Sem indicação, use a do agente atual. Pergunte só se não puder identificá-la.
- Para várias plataformas, repita os passos 2 a 6 em cada uma. Para todas, use `codex`, `claude` e `gemini`.
- Confira se os diretórios do agente correspondem à tabela, principalmente se houver `CODEX_HOME` ou `CLAUDE_CONFIG_DIR` personalizado.

## 2. Simule
`python3 "REPO/scripts/instalar.py" --plataforma <p> --simular`
- Substitua `<p>` pela plataforma do passo 1 e mantenha as aspas se o caminho tiver espaços.
- Se o pedido excluir o global, acrescente `--sem-kernel` na simulação e na instalação.
- Confira o arquivo global da plataforma e a validação de todas as skills (frontmatter sem chaves repetidas no primeiro nível, `name` igual à pasta de origem, `description` sem `<` nem `>`, `SKILL.md` com menos de 100 linhas).
- Leia as ações previstas em `simular:` e os destinos sem mudança em `igual:`. A simulação não grava arquivos.
- `exit 1` ou linha `erro:` = pare e mostre a linha ao usuário. `exit 2` = comando errado: confira o caminho e a plataforma.
- Prossiga quando a última linha terminar em `exit 0`. O caminho do backup é uma prévia sem o sufixo da instalação real.

- Use só `true` ou `false`, sem aspas, em `disable-model-invocation`. O instalador rejeita valor inválido antes da primeira cópia.

## 3. Confira o destino
- Confirme que `simular: kernel:` ou `igual:` indica o arquivo global da tabela. A instalação substitui o arquivo inteiro e guarda a versão anterior no backup.
- Com `--sem-kernel`, confira que nenhum arquivo global será movido ou gravado.
- Se houver `aviso:`, identifique o conflito no relato. Preserve os arquivos de configuração e as regras de terceiros.

## 4. Instale
`python3 "REPO/scripts/instalar.py" --plataforma <p>`
- Mantenha `--kernel` nos comandos antigos se preferir. O resultado equivale à instalação padrão.
- Com `--sem-kernel` ou conflito detectado, o instalador copia a fonte da plataforma para `stevanato-skill-code/references/kernel.md`. Use essa referência só se as regras globais estiverem ausentes.
- O instalador copia cada skill e deixa intacto o destino igual (`igual:`). O diretório `agents/` só é copiado no Codex.
- No Claude Code, `stevanato-skill-improve` vai para `~/.claude/skills/improve/` para habilitar `/improve`. Se a pasta estiver ocupada por outro conteúdo ou por um link, o instalador avisa e usa `~/.claude/skills/stevanato-skill-improve/`. Codex e Gemini usam `stevanato-skill-improve/`.
- O instalador guarda cópias identificadas como `stevanato-improve` no backup antes de instalar `stevanato-skill-improve`. O atalho `/improve` do Claude continua válido.
- O instalador também leva ao backup as cópias de `stevanato-skill-autohotkey` e `stevanato-skill-rust-windows`, que agora fazem parte de `stevanato-skill-code`.
- Se o conflito no Claude Code deixar de existir, a próxima instalação usa `improve/` e guarda a cópia anterior de `stevanato-skill-improve/` no backup.
- Confira em `backup:` os destinos que o instalador moveu antes de copiar, inclusive links quebrados.
- Se a skill de UI for atualizada, o destino é trocado inteiro: arquivos que saíram da fonte (`assets/fases/`, `references/botoes.md` e outros) ficam só no backup. Projeto que copiou o molde antigo continua com a cópia dele.
- Use a pasta `~/.stevanato-backup/<data-hora>-<sufixo>/` indicada no resumo. O sufixo separa instalações feitas no mesmo segundo.
- Codex: o instalador move a cópia antiga de `~/.codex/skills/<nome>` para o backup, porque o Codex lê `~/.codex/skills` e `~/.agents/skills` e mostraria a skill 2 vezes.
- No Gemini, a instalação padrão grava `~/.gemini/GEMINI.md` e move `~/.gemini/config/GEMINI.md` para o backup para evitar regras duplicadas.
- Mostre ao usuário cada linha `teste FALHOU:`. O instalador mantém as cópias, conclui os demais testes e retorna `exit 1`.
- Confira `node` 20+ e `ffmpeg` se o teste de vídeo falhar.
- Prossiga quando todas as skills aparecerem como `instalada:` ou `igual:`, o global solicitado aparecer como `kernel:` ou `igual:` e o resumo terminar em `exit 0`.

## 5. Confira a carga
- Repita a simulação com as mesmas opções. Exija `igual:` em cada destino e `backup nenhum`. Se instalou o global, compare o arquivo com a fonte de mesmo nome em `kernel/`.
- Reserve Improve para pedido direto. O [Claude Code](https://code.claude.com/docs/en/skills) usa `disable-model-invocation: true`. O [Codex](https://developers.openai.com/codex/skills/) usa `policy.allow_implicit_invocation: false` em `agents/openai.yaml`.
- No [Antigravity](https://antigravity.google/docs/skills/), conte a descrição no contexto. O procedimento exige pedido direto mesmo que o agente carregue a skill.
- O modo `--dry-run` permite apenas leitura. Nunca rode o projeto nem publique para testar a instalação.
- No Claude Code, abra uma sessão nova e rode `/skills`. Só a pedido, teste com `/improve --scope=docs --dry-run`. Em caso de conflito com `improve`, use `/stevanato-skill-improve --scope=docs --dry-run`.
- No Codex, rode `/skills` ou digite `$`. Reinicie o Codex se faltarem skills. Só a pedido, teste com `$stevanato-skill-improve --scope=docs --dry-run`.
- No Antigravity, rode `/skills reload` e depois `/skills` no CLI ou abra uma conversa nova no app. Só a pedido, teste com `Use stevanato-skill-improve --scope=docs --dry-run`.
- Confirme todas as skills na lista da plataforma. Se não puder abrir uma sessão nova ou listar as skills, peça ao usuário que confira e marque a verificação como pendente.

## 6. Relate ao usuário
- 1 linha por skill (`instalada` ou `igual`) | kernel (sim ou não) | pasta de backup | testes que falharam.
- Para desfazer, confirme os destinos em `instalada:` e `kernel:` no relato e mova apenas as cópias que o instalador gravou para fora dos diretórios do agente. Preserve uma pasta `improve/` alheia ou um link que o instalador pulou.
- Se houver backup, substitua `PASTA` pelo caminho completo da última linha da instalação (`backup ...`) e restaure com `cp -a "PASTA/." ~/` no Bash.
- Skills antigas movidas no passo 7 voltam com `cp -a ~/.stevanato-backup/legadas/. ~/`.

## 7. Opcional: só com "sim" do usuário para cada item
**Hooks** (gate automático). A instalação muda a configuração do usuário. Os 3 arquivos abaixo descrevem o hook do Claude Code. No Codex e no Antigravity, instale só o hook cujo arquivo dá o formato daquele host. Nunca copie hook de outra plataforma (formato e nome de ferramenta mudam).
- Filtro PT-BR após cada gravação: `references/hook.md` de `stevanato-skill-prose-ptbr`.
- Gate de UI e veto a apostas: `references/hooks.md` de `stevanato-skill-ui-dopamine`. Quem já tem o hook não muda nada: o caminho e o comando são os mesmos, só as regras do gate mudaram.
- Gate de documento de instrução: `references/hooks.md` de `stevanato-skill-ops`.

**Skills antigas** (o kernel novo não chama mais nenhuma delas, mas a descrição delas segue carregada e disputa o gatilho com as novas):
- Claude Code (`~/.claude/skills/`): `caveman`, `ponytail`, `turnitout-ptbr`, `anti-slop`, `anti-slop-ui-ux`, `revenue-centric-design`, `anti-ai-slop-escrita-ptbr`, `web-discoverability`, `motion-ad`, `human-browser`, `skill-evaluation`.
- Codex: `caveman` e `ponytail` em `~/.codex/skills/` e as outras 9 da linha acima em `~/.agents/skills/`.
- Antigravity (`~/.gemini/config/skills/`): as 9 que o Codex guarda em `~/.agents/skills/`.
- Remova movendo para `~/.stevanato-backup/legadas/<caminho relativo à home>/`, nunca com `rm`.
- Antes de mover `turnitout-ptbr` do Claude Code, abra `~/.claude/settings.json`, ache os hooks que chamam `turnitout_ptbr.py` dentro dela e reaponte pelo passo Hooks acima. Caso contrário, o hook quebra em toda gravação.
- Antes de mover `revenue-centric-design` do Codex: abra `~/.codex/hooks.json`, ache os hooks que chamam `check_usage_boundary.py` dentro dela e reaponte para `~/.agents/skills/stevanato-skill-ui-dopamine/scripts/check_usage_boundary.py`.
- O Codex ignora hook alterado até o usuário aprovar em `/hooks`: avise o usuário.
- Nunca mexa em `~/.claude/skills/synced/`: é espelho das skills da conta claude.ai e volta no próximo sync (remova pelo claude.ai).
- Não remova skill que não está nestas listas (ex.: `customer-research`, `offers`, `gemini`): ela não faz parte deste pacote.

## Armadilhas
- Use os destinos da tabela. O [Antigravity](https://antigravity.google/docs/skills/) prioriza `~/.gemini/config/skills/` sobre `~/.agents/skills/` quando os nomes coincidem.
- O instalador exige que o `name` do frontmatter coincida com a pasta de origem. O Claude Code também aceita invocar uma skill pelo nome da pasta instalada. [Como o Claude Code define o nome do comando](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name)
