# AVALIAR: scorecard de 1 skill com nota por script (leia antes de avaliar, auditar, dar nota, comparar ou travar skill em CI)
## Parâmetros
- `target`: pasta da skill ou `SKILL.md` a avaliar | padrão: pergunte ao usuário.
- Use `output` como caminho do scorecard. Se o usuário omitir o caminho, grave `<nome-da-skill>.EVALUATION.md` em `docs/avaliacoes/` deste repositório.
  - Em outros projetos, prefira a pasta `avaliacoes/` irmã da raiz das skills. Se faltar, grave o arquivo ao lado da pasta da skill.
  - Nunca dentro da pasta da skill (motivo: dentro, o scorecard vira doc de instrução acima do teto e segue para espelho e instalação).
- `compare`: 2ª skill, para comparação lado a lado | padrão: nenhum.
- **CI (sem supervisão):** aponte `target` para as skills alteradas no PR | trave com `python3 "S/scripts/score.py" --fail-below 60 ...` (`60` = limiar da origem para CI; skill da casa: 80, fecho de `references/criar.md`): exit diferente de 0 reprova o check.
  - Reprovação por nota = stderr começa por `FAIL: overall`; exit 1 sem essa linha = chamada inválida: leia o stderr (passo 8).
  - Chame por `python3`, nunca por `./scripts/score.py` (o arquivo não tem bit de execução).
## Passos
1. **Leia a skill alvo:** `SKILL.md`, o frontmatter (confira `disable-model-invocation`) e todo arquivo da pasta.
   - Pronto quando todo arquivo foi lido (a contagem, `LICENSE` incluso, vai ao campo `Files` do molde) e a invocação está anotada (campo `Invocation`): model-invoked ou user-invoked.
2. **Leia `references/mecanica.md` inteiro** (obrigatório): os eixos 1, 3 e 4 usam o vocabulário e os testes dele; o critério 4 usa o teste da redação de ponteiro.
   - Pronto quando o arquivo foi lido nesta sessão, antes da 1ª nota.
3. **Classifique a skill** pela árvore de `references/categorias.md`.
   - Pronto quando 1 slug está escolhido (campo `Category` do molde).
4. **Pontue cada critério aplicável** de `references/criterios.md` sob **cite-or-cut**: dê a nota só depois de a justificativa citar evidência específica (arquivo, seção ou linha); sem citação, sem nota.
   - Pronto quando cada critério aplicável tem nota e citação, e cada N/A tem motivo.
5. **Trigger eval:** siga o 1º ramo que vale.
   - Skill user-invoked (sem `description` para testar) -> a seção sai `N/A`, com a frase do molde.
   - Sem ferramenta para abrir sessão de subagente (CI sem acesso a agente, host sem subagente, ou você já é subagente sem essa ferramenta) -> escreva no scorecard `trigger eval: skipped (no agent access)`.
   - Senão (skill model-invoked, host com subagente) -> siga `references/trigger-eval.md`.
   - Ramo `skipped`: as tabelas Prompts tested e Results saem; os 10 prompts, se gerados, ficam em Observations como conjunto de regressão.
   - Pronto quando a seção Trigger Eval tem 1 destes 3 conteúdos: contagens brutas | `N/A` | a linha `skipped`.
6. **Diagnostique os modos de falha** pela seção Modos de falha de `references/mecanica.md`: nomeie o modo, cite a evidência e prescreva a defesa que a seção dá; nunca entregue lista genérica de melhorias.
   - Depois da tabela Failure Modes Detected, escreva a seção Prioritized Actions: as 3-5 ações de maior impacto, tiradas dos modos detectados, cada uma com a sua evidência.
   - Context overload (skills model-invoked demais disputando atenção no mesmo ambiente) é problema de portfólio (regra: seção Invocação de `references/mecanica.md`). Registre o custo de contexto da `description` quando for notável.
   - Pronto quando cada modo da seção foi conferido contra a skill e saiu citado (`arquivo:linha`) ou dispensado.
7. **Avalie os 5 bônus** pela seção Bônus de `references/criterios.md`.
   - Pronto quando cada um dos 5 tem estado e detalhe (colunas `Status` e `Notes` do molde).
8. **Calcule a nota ponderada:** rode `python3 "S/scripts/score.py"` com 1 tripla `criterion:score:weight` por critério (ex.: `1:80:2 2:65:2 15:NA:1`); `NA` no lugar da nota exclui o critério.
   - Passe 1 tripla por critério de 1 a 18, sem repetir, com peso 1 ou 2 da tabela e nota e peso como número puro (`2`, não `2x`; `80`, não `80%`): o script quebra com valor não numérico e aceita calado repetição, peso negativo e lista parcial.
   - Nunca faça essa conta à mão: o script imprime as 2 somas, o overall e a grade.
   - Pronto quando o número de `applicable criteria` mais os itens de `N/A` impressos somam 18 e `Overall Score` e `Grade` do molde saem da linha `overall = N  ->  grade X` impressa pelo script.
9. **Escreva o scorecard** em `output`: leia `assets/evaluation-notas.md` e `assets/evaluation-diagnostico.md` e emita exatamente essa estrutura, nessa ordem; com `compare`, leia também `assets/evaluation-comparacao.md` e acrescente a estrutura dele.
   - Grave pela armadilha Hook do turnitout de `references/governanca.md`: o scorecard fica fora de pasta de skill.
   - Rótulos do molde ficam em inglês (idioma da origem); notas e justificativas, no idioma do usuário | literal com `|` dentro de célula: cite-o fora da tabela e aponte da célula.
   - Pronto quando o scorecard tem toda seção dos moldes lidos, na ordem, sem placeholder `{...}`, linha `...` por preencher, linha de instrução entre parênteses do molde nem número de exemplo do molde.
## Armadilhas
- Skill minúscula (menos de ~50 linhas) enche o scorecard de N/A: pontue o que existe; skill pequena e afiada chega à grade A com poucos critérios.
- Viés de autoavaliação: se você escreveu a skill, aplique o teste de deleção com ceticismo redobrado.
- Reescrita nova ainda carrega `Duplication`: `Sediment` precisa de tempo, `Duplication` não.
