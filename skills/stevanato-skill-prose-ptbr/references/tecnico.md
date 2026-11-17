# Modo TÉCNICO: doc, README, commit, PR e comentário de código (leia quando o roteador do `SKILL.md` der Modo TÉCNICO)
- **Postura:** precisão pura, sem performar voz: nenhuma regra de `references/autoral.md` vale neste Modo.

## 1. Matéria
- Abra o material antes de redigir: diff (commit e PR) | código atual (comentário e doc) | log ou medição (toda afirmação de efeito) | fala do usuário (intenção e decisão).
- Marque o que entra literal, sempre em crases ou bloco: código | equação | comando | citação | identificador | saída de programa | valor de opção.
- Pronto quando cada afirmação do rascunho aponta para 1 fato do material (a que não aponta sai ou vira lacuna nomeada, `## Trava factual` do `SKILL.md`) e, em commit e PR, cada recusa ou adiamento traz o motivo do material.
- **Armadilha (ensaio):** a paráfrase da docstring `instead of estimating` ganhou "de cabeça" no README e no commit; paráfrase de docstring, mensagem ou log não ganha modo, causa nem qualificador.

## 2. Forma por tipo (commit e PR não têm forma própria aqui: siga ao passo 3)
- **Comentário de código:** quando comentar, formato de 1 linha e prefixo -> `stevanato-skill-code`; aqui, só a prosa do comentário.
  - Porquês típicos: decisão de arquitetura | restrição de concorrência | contorno de bug de terceiro | complexidade de algoritmo.
- **Doc, README e texto de referência:** descreva o comportamento atual; o contraste com um passado que o leitor não conhece transforma o texto em changelog. Padrão **Documentação da versão anterior** (vale também para comentário de código):
  - gatilhos: "Diferentemente da versão anterior..." | "Substitui o antigo método X, que..." | "Antes era necessário Y; agora basta Z" fora de guia de migração.
  - sinal: texto que explica o que o sistema não faz mais antes de dizer o que ele faz | menção a implementação antiga que não aparece em nenhum outro lugar da documentação | comentário de código que narra a história do arquivo em vez do estado atual.
  - conserto: reescreva a partir do comportamento atual, sem referência ao anterior.
  - exceções: documento que é sobre mudança mantém o histórico (changelog, nota de versão, guia de migração, post-mortem, ADR) | o contraste que explica uma decisão que o leitor precisa entender para não repetir o erro não se apaga: mova-o para uma nota separada.
- Pronto quando nenhuma frase de doc ou de comentário cita o comportamento anterior fora das 2 exceções.

## 3. Textura real
- Antes de redigir, leia só o que a condição pede:
  - leitor leigo (manual de produto, FAQ, texto institucional) -> `references/portugues-simplificado.md` | tutorial -> perfil Didático em `references/perfis-voz.md` | texto que o leitor usa para decidir, agir ou acompanhar (briefing, resposta técnica curta, status) -> `references/perfis-consumo.md`.
  - README, guia ou relatório -> leia também `references/palavras-banidas.md` e `references/escrita-limpa.md`.
  - commit, PR, comentário de código e demais textos do Modo -> não leia esses 2 catálogos (cerca de 18 mil caracteres); use só `## Lista curta` abaixo.
  - skill, kernel global e briefing de skill -> `stevanato-skill-ops`; `CLAUDE.md` ou `AGENTS.md` de repositório -> `stevanato-skill-code`.
- Troque o termo genérico pelo dado do material: nome do arquivo ou do símbolo | comando | valor medido com unidade | linha de erro literal.
- Pronto quando cada parágrafo ou item de lista traz ao menos 1 dado do material.

## Lista curta (commit, PR, comentário de código e demais textos do Modo fora de README, guia e relatório)
- Início de frase: nenhuma abertura proibida (lista completa em `## Marcas banidas` do `SKILL.md`): "Vale ressaltar que" | "É importante destacar que" | "Nesse sentido" | "Diante disso" | "Além disso" | "Ademais" | "Em suma" | "Em resumo" -> comece pelo fato.
- Vocabulário inflado: "crucial", "fundamental", "essencial", "robusto", "inovador", "poderoso" | "alavancar", "potencializar", "impulsionar", "otimizar", "viabilizar", "endereçar" | "solução" para qualquer produto, "de ponta", "sem fricção" -> o dado, o nome do recurso ou o verbo simples.
- Intensificador sem número: "extremamente", "significativamente", "altamente" -> corte ou dê o número medido.
- Verbo de ligação inflado: "configura-se como", "constitui", "representa", "serve como", "atua como" -> o verbo simples.
- Fórmula: "Não é X, é Y" | gerúndio final ("..., garantindo / contribuindo para") -> frase nova com sujeito.
- Fecho de chatbot: "Espero ter ajudado", "Fique à vontade", "Se quiser, posso", "Aqui está", "Segue abaixo" -> corte e entregue.
- Cortes sem substituto, travessão (`U+2014`), meia-risca (`U+2013`) e invisíveis: `## Marcas banidas` do `SKILL.md`.
- Troca por item e item fora desta lista: `references/palavras-banidas.md`, só em caso de dúvida.
- Pronto quando nenhuma frase do rascunho traz item desta lista; o item 13 de `## Verificação` de `references/entrega.md` vale para ela.

## 4. Fecho
- Texto em arquivo (doc, README, comentário): laço de `## Fecho` do `SKILL.md`.
- Commit e PR: grave a mensagem em `.txt` ou `.md` temporário fora do repositório, rode nele o mesmo laço e use o arquivo: `git commit -F <arquivo>` | `gh pr create --body-file <arquivo>`. Nunca ponha o temporário em pasta excluída (`## Proteções e exclusões` de `references/filtro.md`): no ensaio, `.claude/msg.txt` sujo passou em `0`.
- Candidata que falha num Pronto quando = 1 tentativa; teto do `## Roteador` do `SKILL.md` esgotado -> `## Tentativas` de `references/entrega.md`.
- Pronto quando o laço fechou com `--check` em `0` no arquivo ou no temporário.
