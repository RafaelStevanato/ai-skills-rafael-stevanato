<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-improve

> Evaluated: 2026-12-19
> Source: skills/stevanato-skill-improve
> Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 90.04/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | user-invoked |
| Files | 14 |
| Criteria scored / N/A | 16 scored, 2 N/A |

## Scorecard

### Axis 1: Trigger

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 1 | Invocation design | 2x | 95/100 | `disable-model-invocation: true` (`SKILL.md:4`), `allow_implicit_invocation: false` (`agents/openai.yaml:6`) e trava de pedido direto antes de ferramentas (`SKILL.md:12`). |
| 2 | Description quality | 2x | 90/100 | 1 linha humana sem lista em `SKILL.md:3`, abaixo de 1024 caracteres e sem sinais de tag. |

### Axis 2: Structure

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 3 | Steps vs. reference clarity | 1x | 90/100 | Fases ordenadas `0 -> 7` em `SKILL.md` e `references/deploy-and-rollback.md`; superfícies de auditoria co-locadas em `references/audit-*.md`. |
| 4 | Branch-aware disclosure & pointers | 2x | 92/100 | Tabela em `SKILL.md:49-56` liga cada ramo (`--scope=code`, `security`, `cloudflare`, `ai`, `docs`, `ui`, `--all`) à referência exata; `deploy-and-rollback.md` só entra fora de `--dry-run` (`SKILL.md:39,68`). |
| 5 | Conciseness | 2x | 90/100 | `SKILL.md` em 75 linhas; 14 arquivos passam `doc_gate.py --largura` com `FALHA 0`; `deploy-and-rollback.md` está no limite de 99 linhas. |
| 6 | Coherent scope | 1x | 76/100 | Orquestrador amplo na `main`, contido por escopo explícito obrigatório (`SKILL.md:13-32`) e delegação às skills da casa (`SKILL.md:49-56`). |

### Axis 3: Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 85/100 | Termos repetidos `fail-closed`, `least-privilege` (`audit-security.md:2`), `static-first`, `cache-safe` (`audit-cloudflare-quota.md:2,16,32`), `--dry-run` e `main` (`SKILL.md:7,26`); referências antigas usam menos termos âncora. |
| 8 | Completion criteria & legwork | 2x | 94/100 | Toda fase de `SKILL.md` (`:32,:44,:58,:64,:75`) e todo passo de `audit-security.md`, `audit-cloudflare-quota.md`, `audit-ui-desktop-mobile.md`, `audit-ai-readiness.md`, `audit-code-and-arch.md` e `deploy-and-rollback.md` fecha em `Pronto quando`. |
| 9 | Gotchas section | 2x | 92/100 | `Armadilhas` com falhas concretas em `deploy-and-rollback.md:71-74`, `audit-security.md:31-35` e `audit-cloudflare-quota.md:38-43`; `audit-code-and-arch.md` e `audit-ui-desktop-mobile.md` não têm seção dedicada. |
| 10 | Grounded in expertise | 2x | 94/100 | Tetos reais do plano Free Cloudflare (`100k` req/dia, `1k` KV writes/dia, `5M` D1 rows/dia, `_headers` ignorado em Pages Functions, `caches.default` no-op em `workers.dev`, `run_worker_first: true` -> `429`, WAF Free sem regex) e vetores reais de AppSec (`audit-security.md:6-14,31-35`). |
| 11 | Avoids railroading | 1x | 84/100 | Comandos derivados de manifestos e CI (`deploy-and-rollback.md:17-23,53`) e eixos não aplicáveis marcados `N/A`; pergunta fixa em `SKILL.md:14` justificada pela trava de escopo. |

### Axis 4: Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 88/100 | Regras testáveis com sinal, ação e prova; leve generalidade residual em `audit-code-and-arch.md:13` e `audit-ui-desktop-mobile.md:10`. |
| 13 | Single source of truth | 1x | 93/100 | `audit-code-and-arch.md:12` aponta cibersegurança para `references/audit-security.md`; franquia Cloudflare vive só em `references/audit-cloudflare-quota.md`. |
| 14 | Relevance & sediment | 1x | 92/100 | Sem ponteiro morto nem histórico legado; `references/audit-ai-readiness.md` mantém fim de linha CRLF (`CR=31`). |

### Conditional criteria

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 15 | Setup flow | 1x | N/A | Categoria `code-quality-and-review`; descoberta de stack é por repositório em `SKILL.md:34-44`. |
| 16 | Memory mechanism | 1x | N/A | Categoria `code-quality-and-review`; execução sem estado persistente além do SHA Git. |
| 17 | Scripts & libraries | 1x | 94/100 | 4 scripts stdlib (`baseline_metrics.py`, `check_doc_budget.py`, `audit_sec_cf.py`, `verify_gate.sh`) e 2 suítes (`test_improve.py`, `test_audit_sec_cf.py`), seguros em `--dry-run`. |
| 18 | On-demand hooks | 1x | 82/100 | `deploy-and-rollback.md:44` define `verify_gate.sh --scan` como checagem sob demanda pré-commit sem instalar hooks permanentes. |

## Trigger Eval

N/A: user-invoked skill, no description to test.

## Failure Modes Detected

| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Sprawl (borderline) | `references/deploy-and-rollback.md:99` | Arquivo no teto exato de 99 linhas; qualquer adição futura estoura o gate | Empurrar tabela de descoberta ou recuperação para referência atrás de ponteiro se precisar crescer |
| Sediment (line endings) | `references/audit-ai-readiness.md:1-31` | Arquivo antigo com 31 quebras CRLF | Normalizar para LF quando tocar o arquivo |
| Weak steering (minor) | `references/audit-code-and-arch.md:1-27` | Sem seção `Armadilhas` dedicada e menos leading words que as referências novas | Adicionar 2-3 armadilhas observadas de refatoração/contrato na próxima revisão |

## Prioritized Actions

### 1. Criar margem abaixo do teto em `deploy-and-rollback.md`

**Evidence:** `references/deploy-and-rollback.md:1-99` (99/99 linhas).

**Fix:** Extrair a subseção de recuperação ou a tabela de descoberta para trás de ponteiro se o arquivo precisar de novas regras.

### 2. Normalizar LF em `references/audit-ai-readiness.md`

**Evidence:** `references/audit-ai-readiness.md` tem `CR=31` contra `CR=0` nos demais 13 arquivos.

**Fix:** Converter CRLF para LF em rodada futura de manutenção.

### 3. Alinhar seção `Armadilhas` nas referências legadas

**Evidence:** `references/audit-code-and-arch.md` e `references/audit-ui-desktop-mobile.md` não trazem `## Armadilhas`, ao contrário de `audit-security.md`, `audit-cloudflare-quota.md` e `deploy-and-rollback.md`.

**Fix:** Registrar falhas observadas de contrato e layout ao atualizar esses eixos.

## Bonus Patterns

| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | Fases 3-5 repetem prova focal, gate de lote (`verify_gate.sh`) e smoke test com rollback (`deploy-and-rollback.md:28,52-69,89-99`). |
| Output templates | Present | Tabela `Métrica \| Antes \| Depois \| Delta` (`SKILL.md:72`) e JSON estruturado de `baseline_metrics.py` e `audit_sec_cf.py`. |
| Procedures over declarations | Present | Passos investigativos adaptáveis por stack e manifesto em todas as referências. |
| Defaults over menus | Present | Padrões claros (`--dry-run` prevalece, static-first, allowlist de CORS, `workers_dev=false`) com exceções justificadas. |
| Trace-checkable steering | Present | `fail-closed`, `least-privilege`, `static-first`, `cache-safe`, `Pronto quando`. |

## Grade Scale

|Grade|Range|Meaning|
|-------|-------|---------|
|A|80-100|Production-quality, reference skill|
|B|60-79|Good skill, minor improvements needed|
|C|40-59|Functional but significant gaps|
|D|20-39|Needs substantial rework|
|F|0-19|Skeleton only, not production-ready|

---

*Generated by stevanato-skill-ops AVALIAR (derived from [skill-evaluation](https://github.com/fabricioctelles/skills) v2.1.0),
merging the [Anthropic skill quality framework](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) with Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0) methodology.*
