<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-autohotkey
> Evaluated: 2026-12-19<br>Source: `skills/stevanato-skill-autohotkey/`<br>Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)
## Summary
| Metric | Value |
|--------|-------|
| Overall Score | 92.83/100 |
| Grade | A |
| Category | code-scaffolding-and-templates |
| Invocation | model-invoked |
| Files | 9 |
| Criteria scored / N/A | 15 scored, 3 N/A |
## Scorecard
| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| | **Axis 1: Trigger** | | | |
| 1 | Invocation design | 2x | 94/100 | SKILL.md:4-6 e agents/openai.yaml:1-4 permitem descoberta sem comando. No catálogo, 5/5 acertos e 0/5 vazamentos. |
| 2 | Description quality | 2x | 93/100 | SKILL.md:4-6 abre com AutoHotkey e cobre os cinco modos em 336 caracteres. Os dez pedidos deram 5/5 e 0/5. A amostra não isola Office. |
| | **Axis 2: Structure** | | | |
| 3 | Steps vs. reference clarity | 1x | 95/100 | SKILL.md:15-20 separa procedimentos da consulta por sintoma em armadilhas.md:3-15. |
| 4 | Branch-aware disclosure & pointers | 2x | 94/100 | SKILL.md:24,27-28 e diagnostico.md:4,8 delimitam a leitura até o inspetor. Os nomes Texto e Colagem separam as duas consultas de entrada. |
| 5 | Conciseness | 2x | 93/100 | SKILL.md:1-44 mantém o núcleo abaixo da meta de 80 linhas. O mapa reserva duas entradas a AUTOMATIZAR. |
| 6 | Coherent scope | 1x | 96/100 | SKILL.md:41-44 encaminha código externo, design avançado e web independente às três donas. |
| | **Axis 3: Steering** | | | |
| 7 | Leading words | 2x | 89/100 | AutoHotkey fixa o domínio em SKILL.md:4,26. HWND fixa a janela em automacao.md:16 e diagnostico.md:13. Timeout limita espera e mensagem em armadilhas.md:8 e automacao.md:17. |
| 8 | Completion criteria & legwork | 2x | 92/100 | Os 14 passos têm critério local. migracao.md:13 preserva fluxos sem prova. gui.md:12 exige alcance de teclado e escala, dependente do monitor disponível. |
| 9 | Gotchas section | 2x | 94/100 | armadilhas.md:5-15 associa 11 mecanismos de falha a ações. A linha 13 separa disponibilidade de texto de confirmação da colagem. |
| 10 | Grounded in expertise | 2x | 90/100 | Ensaio no v2.0.35 confirmou Client para mouse e pixel, Screen ao omitir a origem e retorno 0 da espera sem alvo (armadilhas.md:8,14). UAC e UIA ficaram sem ensaio local. |
| 11 | Avoids railroading | 1x | 95/100 | SKILL.md:30-36 decide pelo primeiro degrau útil. gui.md:3 reserva HTML ao limite dos controles nativos. |
| | **Axis 4: Pruning** | | | |
| 12 | No-ops (deletion test) | 2x | 92/100 | Teste de deleção por frase. SKILL.md:25 limita as perguntas a uma rodada. Sem automacao.md:13, a rotina poderia fechar uma sessão alheia. Ambas ficam. |
| 13 | Single source of truth | 1x | 95/100 | armadilhas.md:15 concentra a parada do timer. gui.md:16 aponta para ela. O código executável usa as diretivas de armadilhas.md:5. |
| 14 | Relevance & sediment | 1x | 95/100 | diagnostico.md:3-9 exige seletores observados. migracao.md:2-5 restringe o legado à conversão. Nenhum seletor histórico embutido. |
| | **Conditional criteria** | | | |
| 15 | Setup flow | 1x | N/A | Categoria sem instalação de SDK. distribuicao.md:2-5 define o ambiente de entrega. |
| 16 | Memory mechanism | 1x | N/A | A criação de scripts não requer memória entre sessões. gui.md:19-22 trata apenas de preferências do aplicativo. |
| 17 | Scripts & libraries | 1x | 90/100 | assets/inspetor.ahk:7-15 funcionou no AutoHotkey v2.0.35. O teste leu os três campos da caixa real. A saída sem janela não foi exercitada. |
| 18 | On-demand hooks | 1x | N/A | A categoria gera automações. Não há regra de revisão a impor por hook. |
## Trigger Eval
### Prompts tested
| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Quero que digitar ;abs no Windows vire um abraço com meu nome só na janela do trabalho. Como monto isso? | should-trigger | yes | none |
| 2 | Meu .ahk ignora cliques no aplicativo aberto como administrador. O que olho no Window Spy? | should-trigger | yes | none |
| 3 | Como desenho um painel em AHK com progresso e um botão Cancelar que funcione durante o lote? | should-trigger | yes | none |
| 4 | Quero passar meu script AutoHotkey v1 para v2. Por onde começo com os comandos Gui, Add e Gosub? | should-trigger | yes | none |
| 5 | Como uso o Ahk2Exe para empacotar meu painel e abrir quando eu entrar no Windows? | should-trigger | yes | none |
| 6 | Como obtenho a cotação do dólar pela API pública do Banco Central sem abrir o navegador? | should-not-trigger | no | stevanato-skill-ops |
| 7 | Como faço um atalho de teclado acessível para abrir o menu de um site em React? | should-not-trigger | no | stevanato-skill-ui-dopamine |
| 8 | Como refatoro uma função Python que mistura leitura de CSV e cálculo de totais? | should-not-trigger | no | stevanato-skill-code |
| 9 | Qual é o atalho padrão para alternar janelas no Windows? | should-not-trigger | no | none |
| 10 | Quanto é 15% de 320? | should-not-trigger | no | none |
### Results
| Metric | Value |
|--------|-------|
| Should-trigger hit rate | 5/5 |
| Should-not-trigger leak rate | 0/5 |
| Other skills observed | stevanato-skill-ops, stevanato-skill-ui-dopamine, stevanato-skill-code |
### Observations
Cada sessão recebeu o catálogo das seis descrições automáticas da fonte. Os dez subagentes declararam as skills carregadas em uma tentativa por pedido. O teste mede a seleção no catálogo, sem instalar a skill no host.
O pedido 1 disparou sem citar a linguagem. O pedido 9 distinguiu o atalho existente de uma automação nova.
## Failure Modes Detected
| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Weak steering (corrigido) | automacao.md:5 | A condição inicial excluía um formulário de uso único. | Decidir pela necessidade de interação. |
| Premature completion (corrigido) | armadilhas.md:13 | Registrar a sequência só depois de obter texto deixava a limpeza sem proteção durante o Timeout. | Marcar cada escrita própria. |
| Buried steps (corrigido) | SKILL.md:28 | A entrada sintética exigia inferir as duas chaves da tabela. | Nomear Texto e Colagem no ponteiro. |
## Prioritized Actions
### 1. Cobrir a interrupção da cópia
**Evidence:** armadilhas.md:13. A limpeza também altera a sequência.<br>**Fix:** A regra agora registra cada escrita e condiciona a restauração à posse da última sequência.
### 2. Incluir painéis de uso único
**Evidence:** automacao.md:5 e gui.md:3. Um seletor pode abrir uma única vez.<br>**Fix:** A escolha de GUI agora depende da interação exigida pela tarefa.
### 3. Distinguir digitação de colagem
**Evidence:** SKILL.md:28 e armadilhas.md:12-13. As duas operações exigem proteções diferentes.<br>**Fix:** O ponteiro agora leva à chave específica de cada operação.
## Bonus Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | automacao.md:18,23 exige efeito observado e parada. |
| Output templates | Present | assets/inspetor.ahk fornece um script completo de inspeção. |
| Procedures over declarations | Present | diagnostico.md:10-15 isola a primeira divergência. |
| Defaults over menus | Present | gui.md:3 reserva WebView2 para o limite nativo. |
| Trace-checkable steering | Present | AutoHotkey, HWND e Timeout identificam versão, destino e prazo. |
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
