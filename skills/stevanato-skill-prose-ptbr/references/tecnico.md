# Modo TÉCNICO: doc, README, commit, PR e comentário de código (leia quando o roteador do `SKILL.md` der Modo TÉCNICO)
- Use o vocabulário do projeto. Aplique `## Clichês de IA` do `SKILL.md` também na lista curta. Preserve remissões que ajudam a executar ou conferir uma etapa.

## 1. Matéria
- Abra o material antes de redigir: diff (commit e PR) | código atual (comentário e doc) | log ou medição (toda afirmação de efeito) | fala do usuário (intenção e decisão).
- Marque o que entra literal, sempre em crases ou bloco: código | equação | comando | citação | identificador | saída de programa | valor de opção.
- Pronto quando cada afirmação do rascunho aponta para 1 fato do material (a que não aponta sai ou vira lacuna nomeada, `## Trava factual` do `SKILL.md`) e, em commit e PR, cada recusa ou adiamento traz o motivo do material.
- **Armadilha (ensaio):** a paráfrase da docstring `instead of estimating` ganhou "de cabeça" no README e no commit; paráfrase de docstring, mensagem ou log não ganha modo, causa nem qualificador.

## 2. Forma por tipo
- **Comentário de código:** quando comentar, formato de 1 linha e prefixo -> kernel e `stevanato-skill-code`; aqui, só a prosa do comentário.
- **Commit e PR**. Nomeie a mudança pelo efeito que o diff comprova. No corpo, explique o motivo se ele não couber no título. Informe só verificações executadas.
- **Doc, README e texto de referência:** descreva o comportamento atual; o contraste com um passado que o leitor não conhece transforma o texto em changelog. Padrão **Documentação da versão anterior** (vale também para comentário de código):
  - gatilhos: "Diferentemente da versão anterior..." | "Substitui o antigo método X, que..." | "Antes era necessário Y; agora basta Z" fora de guia de migração.
  - sinal: texto que explica o que o sistema não faz mais antes de dizer o que ele faz | menção a implementação antiga que não aparece em nenhum outro lugar da documentação | comentário de código que narra a história do arquivo em vez do estado atual.
  - conserto: reescreva a partir do comportamento atual, sem referência ao anterior.
  - exceções: documento que é sobre mudança mantém o histórico (changelog, nota de versão, guia de migração, post-mortem, ADR) | o contraste que explica uma decisão que o leitor precisa entender para não repetir o erro não se apaga: mova-o para uma nota separada.
- Pronto quando nenhuma frase de doc ou de comentário cita o comportamento anterior fora das 2 exceções.

## 3. Precisão
- Antes de redigir, leia só o que a condição pede:
  - leitor leigo (manual de produto, FAQ, texto institucional) -> `references/portugues-simplificado.md` | tutorial -> perfil Didático em `references/perfis-voz.md` | texto que o leitor usa para decidir, agir ou acompanhar (briefing, resposta técnica curta, status) -> `references/perfis-consumo.md`.
  - README, guia ou relatório -> leia `references/escrita-limpa.md`. Use o catálogo completo via `## Fecho` do `SKILL.md`.
  - commit, PR, comentário de código e demais textos do Modo -> não abra os catálogos inteiros; use só `## Lista curta` abaixo.
  - Para skill, kernel global ou briefing de skill, use `stevanato-skill-ops`. Para `AGENTS.md`, `CLAUDE.md` ou `GEMINI.md` de repositório, use `stevanato-skill-code`.
- Troque o termo genérico pelo dado do material: nome do arquivo ou do símbolo | comando | valor medido com unidade | linha de erro literal.
- Pronto quando cada parágrafo ou item de lista traz ao menos 1 dado do material.

## Lista curta
- Em commit, PR, comentário e demais textos fora de README, guia e relatório, aplique só as aberturas e trocas de `scripts/rules_ptbr.json`, cortes sem substituto e itens em negrito de `references/palavras-banidas.md`.
- Confira `## Marcas banidas` do `SKILL.md` para pontuação, invisíveis e cadência. Use `--catalogo` no fecho. Leia só linhas sinalizadas. Sem Python, busque `**"` e `corte sem substituto` na tabela.
- Pronto quando nenhuma frase gerada contém item ativo (item 13 de `## Verificação` de `references/entrega.md`).

## 4. Fecho
- Em arquivo, siga `## Fecho` do `SKILL.md`. Em código, rode a cadência e o catálogo sobre a cópia dos comentários gerados, sem as strings ou o código.
- Em commit e PR, grave `.txt` ou `.md` temporário fora do repo e rode nele o mesmo laço. Se autorizado, use `git commit -F <arquivo>` ou `gh pr create --body-file <arquivo>`.
  - Nunca ponha o temporário em pasta excluída (`## Proteções e exclusões` de `references/filtro.md`): no ensaio, `.claude/msg.txt` sujo passou em `0`.
- Candidata que falha num Pronto quando = 1 tentativa; teto do `## Roteador` do `SKILL.md` esgotado -> `## Tentativas` de `references/entrega.md`.
- Pronto quando `--check` sai `0` no arquivo ou temporário, salvo as isenções do passo 2 de `references/filtro.md`.
