<!-- turnitout: off -->
# Skill Evaluation: stevanato-skill-autohotkey
> Evaluated: 2026-12-19<br>Source: `skills/stevanato-skill-autohotkey/`<br>Evaluator: stevanato-skill-ops AVALIAR (derived from skill-evaluation v2.1.0)
> Framework: [Anthropic Skill Best Practices](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) + Matt Pocock's [writing-great-skills](https://www.youtube.com/watch?v=UNzCG3lw6O0)
## Summary
| Metric | Value |
|--------|-------|
| Overall Score | 93.52/100 |
| Grade | A |
| Category | code-scaffolding-and-templates |
| Invocation | model-invoked |
| Files | 13 |
| Criteria scored / N/A | 16 scored, 2 N/A |
## Scorecard
| # | Criterion | Weight | Score | Notes |
|---|-----------|--------|-------|-------|
| | **Axis 1: Trigger** | | | |
| 1 | Invocation design | 2x | 94/100 | SKILL.md:4-6 e agents/openai.yaml:1-4 permitem seleção automática. O catálogo deu 5/5 acertos e 0/5 vazamentos. Dois casos exigiram confirmação da leitura. |
| 2 | Description quality | 2x | 93/100 | SKILL.md:4-6 distingue instalação por usuário, DPI e os cinco modos anteriores. Os pedidos 2 e 3 dispensaram o nome da linguagem. Amostra de 5/5 e 0/5, sem isolar Office. |
| | **Axis 2: Structure** | | | |
| 3 | Steps vs. reference clarity | 1x | 95/100 | SKILL.md:15-21 encaminha seis modos. ambiente.md:2-21 separa instalação de carga. escala.md:2-9 é consulta por alvo. |
| 4 | Branch-aware disclosure & pointers | 2x | 92/100 | SKILL.md:28-30 restringe ambiente e escala ao caso. automacao.md:45 leva a uia.md só na falta de biblioteca ou de padrões. Diagnosticar um contêiner exige mais uma leitura. |
| 5 | Conciseness | 2x | 91/100 | SKILL.md passou de 44 para 46 linhas. automacao.md:28-46 concentra três consultas no mesmo arquivo. A linha Colagem em armadilhas.md ainda é densa. |
| 6 | Coherent scope | 1x | 96/100 | SKILL.md:43-46 delimita código externo, UI de produto e web. ambiente.md:3-8 restringe a preparação ao interpretador. |
| | **Axis 3: Steering** | | | |
| 7 | Leading words | 2x | 93/100 | HWND e PID ligam automacao.md:18-20 ao inspetor. Client e DPI unem armadilhas.md:16 à medição em escala.md:11-24. |
| 8 | Completion criteria & legwork | 2x | 94/100 | Os 16 passos têm critério local. ambiente.md:19-21 separa carga, teste isolado e efeito real. gui.md:12 depende das escalas disponíveis. |
| 9 | Gotchas section | 2x | 96/100 | armadilhas.md:9-17 cobre sessão remota, janela oculta, entrada e timer. ambiente.md:26-30 separa PATH, sintaxe, registro e WOW64. escala.md:36-38 quantifica três desvios. |
| 10 | Grounded in expertise | 2x | 95/100 | AHK v2.0.35 x86 e x64 no Windows 11 x64, integridade média. Win32 e UIA alteraram um Edit e acionaram um Button de teste nas quatro combinações. Veja automacao.md:34-46 e Observations. |
| 11 | Avoids railroading | 1x | 94/100 | SKILL.md:32-38 ordena mecanismos pelo efeito. escala.md:4-9 distingue botão, imagem e conteúdo proporcional antes de converter pontos. |
| | **Axis 4: Pruning** | | | |
| 12 | No-ops (deletion test) | 2x | 92/100 | Sem ambiente.md:18, o chamador pode ler a saída cedo demais. Sem escala.md:23, um ponto dentro do cliente pode atingir uma sobreposição. Ambas ficam. |
| 13 | Single source of truth | 1x | 92/100 | gui.md:10 e armadilhas.md:16 remetem à medição em escala.md. A instalação fica em ambiente.md e a regra de integridade em armadilhas.md:7. |
| 14 | Relevance & sediment | 1x | 95/100 | armadilhas.md:5 limita a troca forçada de instância. ambiente.md:3-8 evita versão fixa, caminho de usuário e pressuposto de administrador. |
| | **Conditional criteria** | | | |
| 15 | Setup flow | 1x | 92/100 | Aplicável por haver modo PREPARAR. O WinGet instalou no perfil, HKCU apontou para os dois binários e o teste retornou A_IsAdmin=0. O ZIP de ambiente.md:6 ficou sem ensaio. |
| 16 | Memory mechanism | 1x | N/A | gui.md:19-23 guarda preferências do aplicativo. A skill dispensa memória de sessão. |
| 17 | Scripts & libraries | 1x | 94/100 | assets/compatibilidade.ahk:5-30 confirmou texto literal nas duas arquiteturas. assets/inspetor.ahk:5-57 identificou quatro alvos e recusou dois HWNDs expirados. O modo por ponteiro não entrou nesta rodada. |
| 18 | On-demand hooks | 1x | N/A | A geração de automações não impõe uma revisão por hook. |
## Trigger Eval
### Prompts tested
| # | Prompt | Expected | Triggered | Other skills |
|---|--------|----------|-----------|--------------|
| 1 | Troquei de PC. Como instalo o AutoHotkey sem ser administrador e vejo se o .ahk roda no meu perfil? | should-trigger | yes | none |
| 2 | Meu atalho clica no botão errado quando arrasto a janela do Windows para um monitor a 150%. Como corrijo a automação? | should-trigger | yes | none |
| 3 | Quero expandir ;end em duas linhas com acentos só no aplicativo de pedidos do Windows. Como faço? | should-trigger | yes | none |
| 4 | Meu painel AHK suspende os atalhos, mas o lote continua. Como faço o botão Cancelar parar o timer? | should-trigger | yes | none |
| 5 | Como migro meu script v1 para AutoHotkey v2 e abro o executável no logon só do meu usuário? | should-trigger | yes | none |
| 6 | Como crio um atalho de teclado acessível no menu React do meu site? | should-not-trigger | no | stevanato-skill-ui-dopamine |
| 7 | Preciso da cotação de ontem pela API pública do Banco Central sem abrir o navegador. | should-not-trigger | no | stevanato-skill-ops |
| 8 | Como corrijo a leitura de acentos no meu importador CSV em Python? | should-not-trigger | no | stevanato-skill-code |
| 9 | Qual atalho do Windows já alterna entre as janelas abertas? | should-not-trigger | no | none |
| 10 | Quanto é 125% de 96? | should-not-trigger | no | none |
### Results
| Metric | Value |
|--------|-------|
| Should-trigger hit rate | 5/5 |
| Should-not-trigger leak rate | 0/5 |
| Other skills observed | stevanato-skill-ops, stevanato-skill-ui-dopamine, stevanato-skill-code |
### Observations
Dez sessões independentes selecionaram pelo catálogo da fonte. Nos casos 1 e 3, o agente escolheu a skill e declarou zero leituras. A confirmação na mesma sessão registrou a leitura. A seleção ocorreu antes da instalação.
No monitor físico a 300%, o Edit de largura lógica 200 mediu 600. No mesmo monitor, janelas com contextos distintos informaram 96 e 288 DPI. Simulamos dimensões de 100%, 125%, 150%, 175%, 200%, 250% e 300%, sem trocar a escala do Windows.
Na simulação a 100%, o cálculo proporcional errou o centro do botão por 60 pixels após alargar a janela de 640 para 1280. A medição direta acompanhou a borda. Faltam testes em dois monitores, alvo elevado e RDP.
Em cada par de arquiteturas, uia.md:15-29 reconheceu Value no Edit e Invoke no Button e rejeitou Invoke no Edit. As 12 consultas passaram. Os atalhos de teste ficaram em pasta temporária, fora do logon.
`doc_gate: 13 arquivos | FALHA 0` e `overall = 93.52  ->  grade A`. A simulação do Codex terminou com exit 0 e previu troca apenas desta skill.
## Failure Modes Detected
| Mode | Evidence | Root cause | Defense |
|------|----------|------------|---------|
| Premature completion (corrigido) | ambiente.md:18-21,27 | A validação de carga aceitou a leitura de arquivo ausente. | Exigir o efeito separado da carga. |
| Weak steering (corrigido) | escala.md:11-24,37 | Pedir recalibração deixava a escolha da unidade em aberto. | Identificar a unidade e medir o controle após a mudança. |
| Duplication (corrigido) | armadilhas.md:16 e gui.md:10 | Dois caminhos precisavam orientar a mesma calibração. | Centralizar em escala.md. |
## Prioritized Actions
### 1. Conferir o perfil de destino
**Evidence:** ambiente.md:26-27. O interpretador funcionou fora do PATH e aceitou uma falha de execução na validação.<br>**Fix:** Resolver o binário e provar a operação em processo comum.
### 2. Evitar cliques deslocados
**Evidence:** escala.md:36-38. Nem a escala do sistema nem a proporção da janela identificaram o centro em todos os casos.<br>**Fix:** Preferir operação sem posição e medir o alvo quando necessário.
### 3. Parar o trabalho em andamento
**Evidence:** armadilhas.md:13,17. Suspender atalhos manteve o timer ativo e recriar Bind impediu a remoção.<br>**Fix:** Guardar a função e conferir cancelamento ao retomar.
## Bonus Patterns
| Pattern | Status | Notes |
|---------|--------|-------|
| Validation loops | Present | ambiente.md:19-21 exige carga e efeito independentes. |
| Output templates | Present | assets/compatibilidade.ahk:16-20 informa versão, escala e resultado. |
| Procedures over declarations | Present | diagnostico.md:11-16 isola a primeira divergência. |
| Defaults over menus | Present | SKILL.md:32-38 prioriza a operação que dispensa foco. |
| Trace-checkable steering | Present | HWND, PID e DPI identificam o alvo e a unidade nas medições. |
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
