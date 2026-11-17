# Conteúdo para agentes: arquitetura de site grande para leitura por agente (leia no passo 4.5 do GEO e no IMPLEMENT de `llmsTxt`, `llmsFullTxt` ou `markdownNegotiation` em site grande)
Os 4 primeiros blocos estendem os checks `llmsTxt`, `llmsFullTxt` e `markdownNegotiation` em site grande (site que ainda não cumpre esses 3: aplique antes os blocos deles em `references/guia-descoberta.md`). O scanner não confere nenhum bloco deste arquivo; motivo para aplicá-los: na documentação da Cloudflare, eles deram 31% menos tokens e respostas 66% mais rápidas.
- **Sharding do `llms.txt`:** crie 1 `llms.txt` por seção, como `/docs/llms.txt` e `/blog/llms.txt`, e aponte o `llms.txt` da raiz para os arquivos de seção: 1 arquivo gigante estoura a janela de contexto e força o agente ao `grep loop` (busca por palavra-chave, perde o contexto amplo e a precisão, gasta mais tokens e responde mais devagar).
  - Cada entrada leva nome semântico, URL que casa com o nome e descrição de alto valor | remova página de listagem de diretório que não agrega valor semântico.
- **Fallback `/index.md`:** toda página responde em Markdown em `/index.md`, relativo à URL da página.
  - Implemente com 1 regra de reescrita de URL que remove `/index.md` + 1 transformação de header que define `Accept: text/markdown`.
  - Linke as URLs `/index.md` no `llms.txt`.
- **Cobertura de markdown:** sirva markdown limpo pelo bloco `markdownNegotiation` do guia de descoberta, para mirar 80% menos tokens com a negociação de markdown.
  - O fallback `/index.md` cobre o agente que não envia `Accept: text/markdown` (na lista da origem, de 2026, só Claude Code, OpenCode e Cursor enviam por padrão).
- **Frontmatter:** dê a cada página nome semântico e frontmatter descritivo (título, descrição, estrutura de URL): o agente escolhe a página a buscar sem carregar todas.
- **Crawler de treino de IA** (vale com conteúdo obsoleto ou descontinuado no ar): identifique os crawlers de treino (`GPTBot`, `Google-Extended` etc.; nomes de bot no bloco `robotsTxtAiRules` de `references/guia-bots.md`) e redirecione-os do conteúdo obsoleto para a versão atual.
  - Mantenha o acervo antigo aberto: a pessoa segue acessando e o LLM só vê conteúdo correto, o que evita recomendação desatualizada em resposta de IA.
  - Redirecionar não é bloquear: regra Crawler de IA, `references/guia-bots.md`.
- **Pronto quando:** cada `llms.txt` cabe em 1 janela de contexto | cada página listada no `llms.txt` traz título e descrição no frontmatter | GET em `<URL da página>/index.md` devolve markdown | GET em URL de conteúdo obsoleto com `User-Agent: GPTBot` devolve redirecionamento para a versão atual, e o mesmo GET com `User-Agent` de navegador ainda devolve a página antiga | bloco não aplicado sai com `não se aplica: <motivo>`.
