<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-improve

> Evaluated: 2026-12-19
> Source: skills/stevanato-skill-improve
> Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 91.52/100 |
| Grade | A |
| Category | code-quality-and-review |
| Invocation | user-invoked |
| Files | 15 |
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
| 3 | Steps vs. reference clarity | 1x | 92/100 | Fases ordenadas `0 -> 7` em `SKILL.md` e `references/deploy-and-rollback.md`; protocolo de profundidade em `references/deep-discovery.md` e superfícies co-locadas em `references/audit-*.md`. |
| 4 | Branch-aware disclosure & pointers | 2x | 94/100 | Tabela em `SKILL.md:49-56` liga cada ramo à referência exata; `references/deep-discovery.md` entra na fase 1 (`SKILL.md:58`) e `deploy-and-rollback.md` só fora de `--dry-run`. |
| 5 | Conciseness | 2x | 90/100 | `SKILL.md` em 76 linhas; 15 arquivos passam `doc_gate.py --largura` com `FALHA 0`; `deploy-and-rollback.md` segue no limite de 99 linhas. |
| 6 | Coherent scope | 1x | 78/100 | Orquestrador amplo na `main`, contido por escopo explícito (`SKILL.md:13-32`), `honest-stop` (`deep-discovery.md:32-34`) e delegação às skills da casa. |

### Axis 3: Steering

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 7 | Leading words | 2x | 90/100 | Termos repetidos `N1 -> N2 -> N3`, `4 Travas`, `zero-bloat`, `honest-stop`, `fail-closed`, `least-privilege`, `static-first`, `cache-safe`, `--dry-run` e `main`. |
| 8 | Completion criteria & legwork | 2x | 95/100 | Toda fase de `SKILL.md` e todo passo de `deep-discovery.md`, `audit-*.md` e `deploy-and-rollback.md` fecha em `Pronto quando`. |
| 9 | Gotchas section | 2x | 94/100 | `Armadilhas` com falhas concretas em `deep-discovery.md:36-39`, `deploy-and-rollback.md:71-74`, `audit-security.md:32-36` e `audit-cloudflare-quota.md:39-44`. |
| 10 | Grounded in expertise | 2x | 95/100 | Escalonamento anti-saturação (`N1 -> N2 -> N3`), trade-offs reais entre frentes (polling vs 100k/dia, cache vs cookie, docs cumulativos vs contexto), tetos Cloudflare Free e vetores AppSec. |
| 11 | Avoids railroading | 1x | 88/100 | Comandos derivados de manifestos/CI, eixos `N/A` e `honest-stop` explícito para 0 edições quando não há ganho líquido. |

### Axis 4: Pruning

| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| 12 | No-ops (deletion test) | 2x | 89/100 | Regras testáveis com sinal, ação e trava; leve generalidade residual em `audit-code-and-arch.md:14` e `audit-ui-desktop-mobile.md:11`. |
| 13 | Single source of truth | 1x | 94/100 | `deep-discovery.md` centraliza `N1 -> N2 -> N3`, `4 Travas` e `honest-stop`; cada `audit-*.md` acrescenta só 1 linha específica do domínio. |
| 14 | Relevance & sediment | 1x | 96/100 | Sem ponteiro morto, sem log cumulativo no repo alvo e `audit-ai-readiness.md` normalizado para LF (`CR=0` nos 15 arquivos). |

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
| Weak steering (minor) | `references/audit-code-and-arch.md:1-28` | Sem seção `Armadilhas` dedicada | Adicionar 2-3 armadilhas observadas de refatoração/contrato na próxima revisão |

## Prioritized Actions

### 1. Criar margem abaixo do teto em `deploy-and-rollback.md`

**Evidence:** `references/deploy-and-rollback.md:1-99` (99/99 linhas).

**Fix:** Extrair a subseção de recuperação ou a tabela de descoberta para trás de ponteiro se o arquivo precisar de novas regras.

### 2. Alinhar seção `Armadilhas` nas referências legadas

**Evidence:** `references/audit-code-and-arch.md` e `references/audit-ui-desktop-mobile.md` não trazem `## Armadilhas`, ao contrário de `deep-discovery.md`, `audit-security.md`, `audit-cloudflare-quota.md` e `deploy-and-rollback.md`.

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
