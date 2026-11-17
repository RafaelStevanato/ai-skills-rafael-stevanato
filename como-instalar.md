# Como instalar: Stevanato AI Agents Skills

Guia para agente de IA (Claude Code, Codex ou Gemini no Google Antigravity). Siga os passos na ordem e pare no critério de cada um.
- `REPO` = pasta deste arquivo. Use `python3` no Linux e no macOS; use `python` no Windows.
- O que tem aqui: `skills/` (5 skills `stevanato-skill-*`) | `kernel/` (instrução global: `CLAUDE.md` para o Claude Code, `AGENTS.md` para o Codex e o Antigravity) | `scripts/instalar.py` (instalador) | `docs/` (plano e notas de avaliação; não instale).

## 1. Identifique a plataforma
| Você é | `--plataforma` | Skills vão para | Kernel vai para |
|---|---|---|---|
| Claude Code (CLI, app desktop ou extensão de IDE) | `claude` | `~/.claude/skills/<nome>/` | `~/.claude/CLAUDE.md` |
| Codex da OpenAI (CLI, app ou extensão de IDE) | `codex` | `~/.agents/skills/<nome>/` | `~/.codex/AGENTS.md` |
| Gemini no Google Antigravity (app, IDE ou CLI `agy`) | `gemini` | `~/.gemini/config/skills/<nome>/` | `~/.gemini/GEMINI.md` (conteúdo de `kernel/AGENTS.md`) |
- Use a sua própria identidade de agente. Não sabe qual é? Pergunte ao usuário antes de seguir.
- Instale na plataforma em que você roda. Outra plataforma da mesma máquina: repita os passos 2 a 6 com a outra `--plataforma`, só se o usuário pedir.
- Pronto quando: `--plataforma` escolhida.

## 2. Simule
`python3 REPO/scripts/instalar.py --plataforma <p> --kernel --simular`
- O instalador valida as 5 skills (frontmatter, `name` igual à pasta, `description` sem `<` nem `>`, `SKILL.md` com menos de 100 linhas) e lista cada ação com o prefixo `simular: `, sem gravar nada.
- `exit 1` ou linha `erro:` = pare e mostre a linha ao usuário. `exit 2` = comando errado: confira o caminho e a plataforma.
- Pronto quando: a última linha termina em `exit 0`. A pasta de backup que a simulação mostra é só prévia: a instalação real cria outra, com outra data-hora.

## 3. Pergunte 1 vez sobre o kernel
- O kernel troca o arquivo de instrução global do usuário (coluna "Kernel vai para"); o arquivo atual vai para o backup.
- Se o usuário já pediu "tudo" ou "com o kernel", não pergunte. Senão, pergunte: "Instalo as 5 skills e troco suas diretrizes globais pelo kernel novo? O arquivo atual fica no backup."
- Resposta não ou sem resposta: instale só as skills (passo 4 sem `--kernel`).
- Pronto quando: você sabe se vai com `--kernel`.

## 4. Instale
`python3 REPO/scripts/instalar.py --plataforma <p> [--kernel]`
- O que o instalador faz: copia cada skill (sem `agents/` no Claude e no Gemini; com `agents/openai.yaml` no Codex) | deixa intacto o destino igual (`igual:`).
- Destino diferente: o instalador o move para `~/.stevanato-backup/<data-hora>/` antes de copiar (`backup:`) | ao fim, roda o teste de cada skill (`teste ok:` ou `teste FALHOU:`).
- Codex: o instalador move a cópia antiga de `~/.codex/skills/<nome>` para o backup, porque o Codex lê `~/.codex/skills` e `~/.agents/skills` e mostraria a skill 2 vezes.
- Gemini com `--kernel`: o instalador grava `~/.gemini/GEMINI.md` e move `~/.gemini/config/GEMINI.md` para o backup, porque o Antigravity soma os 2 arquivos e as regras entrariam 2 vezes.
- `teste FALHOU:` = a skill ficou instalada; mostre a linha ao usuário. Teste de vídeo pode pedir `node` 20+ e `ffmpeg`: falta de ferramenta não bloqueia as outras skills.
- Pronto quando: as 5 skills aparecem como `instalada:` ou `igual:` (com `--kernel`, o kernel aparece como `kernel:` ou `igual:`), 0 linhas `erro:` e a última linha termina em `exit 0`.

## 5. Confira a carga
- Claude Code: abra uma sessão nova e rode `/skills`; as 5 `stevanato-skill-*` aparecem.
- Codex: rode `/skills` (ou digite `$`); se as 5 não aparecem, reinicie o Codex.
- Antigravity: no CLI, rode `/skills reload` e depois `/skills`; no app, abra uma conversa nova.
- Você não consegue abrir sessão nova nem rodar `/skills`? Diga ao usuário: "abra uma sessão nova e rode `/skills`; as 5 `stevanato-skill-*` devem aparecer", e marque o item como pendente no relato.
- Pronto quando: as 5 skills aparecem na lista da plataforma, ou o item ficou pendente com o usuário.

## 6. Relate ao usuário
- 1 linha por skill (`instalada` ou `igual`) | kernel (sim ou não) | pasta de backup | testes que falharam.
- Desfazer: apague as pastas `stevanato-skill-*` da coluna "Skills vão para" da sua plataforma e copie o backup de volta para a home: `cp -a ~/.stevanato-backup/<data-hora>/. ~/`. Use a `<data-hora>` da última linha da instalação (`backup ...`).
- Skills antigas movidas no passo 7 voltam com `cp -a ~/.stevanato-backup/legadas/. ~/`.

## 7. Opcional: só com "sim" do usuário para cada item
**Hooks** (gate automático): instalar mexe em configuração do usuário. Os 3 arquivos abaixo descrevem o hook do Claude Code; no Codex e no Antigravity, instale só o hook cujo arquivo dá o formato daquele host. Nunca copie hook de outra plataforma (formato e nome de ferramenta mudam):
- Filtro PT-BR após cada gravação: `references/hook.md` de `stevanato-skill-prose-ptbr`.
- Gate de UI e veto a apostas: `references/hooks.md` de `stevanato-skill-ui-dopamine`.
- Gate de documento de instrução: `references/hooks.md` de `stevanato-skill-ops`.

**Skills antigas** (o kernel novo não chama mais nenhuma delas, mas a descrição delas segue carregada e disputa o gatilho com as novas):
- Claude Code (`~/.claude/skills/`): `caveman`, `ponytail`, `turnitout-ptbr`, `anti-slop`, `anti-slop-ui-ux`, `revenue-centric-design`, `anti-ai-slop-escrita-ptbr`, `web-discoverability`, `motion-ad`, `human-browser`, `skill-evaluation`.
- Codex: `caveman` e `ponytail` em `~/.codex/skills/`; as outras 9 da linha acima em `~/.agents/skills/`.
- Antigravity (`~/.gemini/config/skills/`): as 9 que o Codex guarda em `~/.agents/skills/`.
- Remova movendo para `~/.stevanato-backup/legadas/<caminho relativo à home>/`, nunca com `rm`.
- Antes de mover `turnitout-ptbr` do Claude Code: abra `~/.claude/settings.json`, ache os hooks que chamam `turnitout_ptbr.py` dentro dela e reaponte pelo passo Hooks acima; sem isso, o hook quebra em toda gravação.
- Antes de mover `revenue-centric-design` do Codex: abra `~/.codex/hooks.json`, ache os hooks que chamam `check_usage_boundary.py` dentro dela e reaponte para `~/.agents/skills/stevanato-skill-ui-dopamine/scripts/check_usage_boundary.py`.
- O Codex ignora hook alterado até o usuário aprovar em `/hooks`: avise o usuário.
- Nunca mexa em `~/.claude/skills/synced/`: é espelho das skills da conta claude.ai e volta no próximo sync (remova pelo claude.ai).
- Não remova skill que não está nestas listas (ex.: `customer-research`, `offers`, `gemini`): ela não faz parte deste pacote.

## Armadilhas
- Não instale em `~/.agents/skills` esperando que o Claude Code ou o Antigravity leiam: só o Codex lê essa pasta.
- `name` do frontmatter diferente do nome da pasta: o Codex rejeita e o Antigravity avisa; o instalador barra antes de copiar.
- Kernel e skills andam juntos: o kernel roteia para as 5 `stevanato-skill-*`; kernel sem as skills deixa o agente sem as regras de cada tarefa.
