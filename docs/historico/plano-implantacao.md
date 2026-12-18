> Arquivo histórico do [plano original](../SKILLS-PLAN.md). Para uso atual siga o [instalador](../../como-instalar.md).

## 3. Checklist por skill (Etapa B)
- Carregue `skill-evaluation` + `ponytail` + `turnitout-ptbr`; leia por inteiro `SKILL.md`, scripts e referências das origens da skill da vez; aplique 100% das instruções extras do turno de aprovação.
- Teto e forma: `wc -l` < 100 no `SKILL.md` (meta <= 80) e em todo `.md` da skill; ASD-STE100 denso; nenhuma regra repetida em outra `stevanato-skill-*` (exceto microcopy e ponto de vista visual, previstos na seção 1).
- Bytes: zero ocorrência de `U+2014`, `U+2013`, `U+00A0`, `U+00AD`, `U+200B`, `U+200C`, `U+200D`, `U+2060`, `U+FEFF` na pasta da skill; verifique com `grep -rnP`, porque o turnitout ignora `SKILL.md` e pastas de skill. Exceção: `LICENSE-*` de terceiro fica literal (a cláusula 3 da licença RCD
  exige a cópia integral).
- Scripts: copie com o mesmo nome, final de linha LF, e rode 1 caso real de cada um; o turnitout passa os 25 testes; nenhum caminho absoluto de pasta legada.
- Zero perda: cada item das linhas da seção 1 com destino na skill aparece no `SKILL.md` ou em referência com ponteiro; literais, limiares e comandos idênticos à origem.
- Nota: avalie a skill nova com `skill-evaluation`; `python3 ~/.claude/skills/skill-evaluation/scripts/score.py --fail-below 80 crit:score:weight ...` passa com os 18 critérios; trigger eval feito ou marcado como pulado.
- Sincronia: fonte em `R/Claude/` -> espelhos `R/Codex/` e `R/Gemini/` -> instalação em `~/.claude/skills` e `~/.codex/skills`; `diff -rq` entre fonte e instalação sem saída além das adaptações de plataforma.
- Limites: não altere skill legada, `~/.claude/settings.json` nem `~/.codex/hooks.json`; pare e responda em 1 linha: "Concluída [nome-da-skill] ([X] linhas, scripts validados). Podemos avançar para a Skill [N+1]/5 ([próximo-nome])? Se tiver instruções adicionais, envie agora."

## 4. Decisões abertas (responda na aprovação da skill indicada)
- **Skill 1 (feita em 2026-11-15; padrões aplicados sem resposta do usuário):** Codex instalado em `~/.codex/skills` (alternativa: `~/.agents/skills`); Gemini só em staging (alternativa: instalar em `~/.gemini/config/skills`); pendentes: hook on-demand do gate (a doc do host não confirma que
  vale para subagente, e a chave `hooks` impede o envio ao claude.ai) e trigger eval (rodar depois de implantar o kernel; prompts em `avaliacoes/stevanato-skill-code.EVALUATION.md`).
- **Skill 2 (feita em 2026-11-15; padrões aplicados sem resposta do usuário):** papéis SYSTEM e referências RCD destilados; 44 imagens e integração Jev descartadas; Codex em `~/.codex/skills`, Gemini só em staging; nota independente 81,19 na 4ª avaliação (75,0 a 76,0 nas 3 primeiras);
  pendentes: instalar hooks (`references/hooks.md`), trigger eval (prompts em `avaliacoes/stevanato-skill-ui-dopamine.EVALUATION.md`) e ensaio em React + Tailwind.
- **Skill 3 (feita em 2026-11-17; padrões aplicados, decisões em `decisoes-usuario.md`):** integração Jev de `anti-ai-slop-escrita-ptbr` descartada (registrada no `NOTICE`); nota final 78,88 (B), final por decisão do usuário, sem nova rodada; pendentes: reapontar o hook (`references/hook.md`)
  e trigger eval (prompts em `avaliacoes/stevanato-skill-prose-ptbr.EVALUATION.md`).
- **Skill 4 (feita em 2026-11-17; padrões aplicados):** `CC-BY-NC-4.0` do `motion-ad` migrada sem reescrita, com atribuição a danny.md e aviso de uso não comercial no VIDEO (alternativa: reescrever template e scripts); compatibilidade com anúncio pago segue decisão do usuário; nota final 80,38
  (A); pendentes: conflito WebMCP, texto integral da licença (o `NOTICE` aponta a URI; baixar pede aprovação) e trigger eval (prompts em `avaliacoes/stevanato-skill-growth-media.EVALUATION.md`).
- **Skill 5 (feita em 2026-11-17; padrões aplicados):** regra de JS do navegador com 3 exceções nomeadas; escopo de 3 domínios mantido (partir só com aprovação); hook do `doc_gate.py` documentado em `references/hooks.md`, não instalado; nota final 81,46 (A); pendentes: login, flag de modelo e
  unidade de `--print-timeout` do `agy` (a origem não diz), trigger eval (prompts em `avaliacoes/stevanato-skill-ops.EVALUATION.md`) e teste de campo da tabela Codex e Gemini.
- **Feito (2026-11-17, com aprovação): lock `playwright-core` fixado em 1.64.1** (revisão 1248; render real sem download).
- **Feito (2026-11-17): Codex em `~/.agents/skills`**; a cópia antiga de `~/.codex/skills` foi para o backup (o Codex lê as 2 pastas e mostraria cada skill 2 vezes).
- **Repositório de entrega:** `/home/rafael-stevanato/Área de trabalho/stevanato-skills/` com `skills/` (5 skills, cópia Codex), `kernel/` (`CLAUDE.md` e `AGENTS.md`), `docs/` (plano, avaliações e decisões), `scripts/instalar.py` (`--plataforma claude|codex|gemini`, `--kernel`, `--simular`;
  backup em `~/.stevanato-backup/<data-hora>/`) e `como-instalar.md` (guia de 7 passos para o agente).
- **Feito (2026-11-17, com aprovação): kernel implantado** em `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` e `~/.gemini/GEMINI.md`; `~/.gemini/config/GEMINI.md` foi para o backup.
- **Feito (2026-11-17): hooks** - turnitout reapontado para a `prose-ptbr`; `slop_scan` e `check_usage_boundary` da `ui-dopamine` e `doc_gate` da `ops` instalados no Claude Code; Codex reapontado para a `ui-dopamine` (o usuário aprova em `/hooks`).
- **Feito (2026-11-17): 11 skills legadas movidas** para `~/Área de trabalho/skills-antigas/` (31 pastas).
- **Feito (2026-11-17): Antigravity instalado**.
