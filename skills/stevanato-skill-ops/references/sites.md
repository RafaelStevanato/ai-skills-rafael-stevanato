# Notas de site: APIs públicas BR, job boards, ATS e outros sites, testado em 2026-10 (leia antes de abrir o navegador para dado público ou para site desta lista)
- **Formato de cada nota:** o que funciona | onde bloqueia | atalho. Site mudou: lição nova pelo passo 6 de `references/navegador.md`.
- **Troque antes de usar:** `X` e `TERMO` = termo de busca | `{14 dígitos}` = CNPJ de 14 dígitos | `AAAA` = ano com 4 dígitos | `{cargo-slug}` = slug do cargo | `{cidade-uf}` e `Cidade, UF` = cidade e sigla do estado | `{uf}` e `{cidade}` = sigla do estado e cidade | `Nome` = título do artigo.

## APIs públicas que dispensam o navegador
| Dado | Chamada | Campos |
|---|---|---|
| Empresa por CNPJ (o formulário da Receita Federal tem CAPTCHA) | `https://brasilapi.com.br/api/cnpj/v1/{14 dígitos}` | `razao_social`, `descricao_situacao_cadastral`, `data_situacao_cadastral` |
| Título exato de artigo da Wikipedia (evita 404 por chute) | `https://pt.wikipedia.org/w/api.php?action=opensearch&search=TERMO&limit=3&format=json` | 2º item: títulos; 4º: URLs |
| Vagas da Gupy | `https://portal.gupy.io/api/job-search/jobs?jobName=X&limit=12&offset=0&workplaceType=remote` | `name` (cargo), `careerPageName` (empresa; `companyName` não existe), `jobUrl`, `workplaceType`, `city`, `state` |
| Vagas remotas (agregador) | `https://api.remotar.com.br/jobs?search=X` | `externalLink` (ATS da empresa) |
| Dólar PTAX (Banco Central) | `https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial='MM-DD-AAAA'&@dataFinalCotacao='MM-DD-AAAA'&$orderby=dataHoraCotacao%20desc&$top=1&$format=json` | `cotacaoVenda`, `cotacaoCompra`, `dataHoraCotacao` (1 fechamento por dia; publicado por volta das 13:00 de Brasília; sem `tipoBoletim`) |

## Job boards (Brasil)
| Site | Busca | Candidatura | Bloqueio | Atalho |
|---|---|---|---|---|
| Gupy (`portal.gupy.io`, `*.gupy.io`) | API pública: tabela "APIs públicas" acima; UI paginada; filtro da UI só vale depois de "Aplicar" | Conta logada; etapas "Vamos continuar", "Dados adicionais", "Perguntas criadas pela empresa", "Finalizar candidatura" | Nenhum quando logado | Banner: "Rejeitar Todos"; reprovação aparece na URL `/curriculum/reproved` |
| Catho | SSR `catho.com.br/vagas/{cargo-slug}/{cidade-uf}/`; deslogado vê só 5; cartão `article.offer`; sem resultado mostra "Ops! não encontramos nenhuma vaga" | "Quero me candidatar" (`data-apply`); logado abre modais por fetch: `/apply/modal/kq` (perguntas eliminatórias; pode pedir CPF), `checkresume`, `cvsent` | Sem CAPTCHA no fluxo | Deslogado redireciona para `/cadastro-candidato/`; `Escape` no modal de boas-vindas abre planos: navegue por URL |
| InfoJobs | `empregos.aspx?palabra=X&poblacion=ID` (Bauru = 5210599; `provincia=` é ignorado); total no `h1`: "N Vagas de Emprego de X em Cidade - UF" | "Candidatar-me" exige login (Google, Microsoft, LinkedIn, e-mail) | Sem CAPTCHA no login | Banner: "Saiba mais" > "Não aceito nenhum"; o autocomplete "Onde?" só filtra com tecla real |
| BNE | URL amigável `/vagas-de-emprego-para-X-em-cidade-uf` (às vezes redireciona para a home: compare `location.href`) | Login | **Turnstile na busca** (URL direta ou depois de busca pela UI) | Nunca automatize |
| Vagas.com.br | `/vagas-de-X-em-cidade` | Login | reCAPTCHA na página | Poucos resultados no interior |
| Indeed | `br.indeed.com/jobs?q=X&l=Cidade, UF` | Login | 403 para cliente HTTP; navegador normal lê | Só leitura |
| LinkedIn | `linkedin.com/jobs/search?keywords=X&location=Cidade` abre sem login para leitura; `jobs-guest` é público | Easy Apply exige login | 429 frequente em pedidos em sequência | Pausa de 6-12 s |
| Remotar | API pública: tabela "APIs públicas" acima (só vagas remotas) | `externalLink` leva ao ATS da empresa | Nenhum | Contagem de ATS nos links: InHire > Gupy > Sólides > Greenhouse > Workable > Lever |

## ATS de empresa
| ATS | Formulário | Proteção | Resultado |
|---|---|---|---|
| InHire (`*.inhire.app`) | Sem login; LinkedIn obrigatório, PDF, perguntas | reCAPTCHA Enterprise no envio | Só modo assistido |
| Greenhouse (`job-boards.greenhouse.io`) | Longo, LinkedIn obrigatório | reCAPTCHA invisível | Só modo assistido |
| Workable (`apply.workable.com`) | Sem login | Turnstile | Só modo assistido |
| Lever (`jobs.lever.co/.../apply`) | Obrigatórios: `name`, `email`, `phone`, `location`, `org`, `urls[LinkedIn]`, mais `cards[...]` | hCaptcha | Só modo assistido |
| TOTVS (`atracaodetalentos.totvs.app`) | "Enviar candidatura" é um link para `centraldocandidato.totvs.app` | Login | Leia o `href` antes do clique |
| Sólides (`*.vagas.solides.com.br`) | API `vagas.solides.com.br/api/vacancies` com `killerQuestions` | Login | Avaliado e não usado |

- ATS público sem login quase sempre tem CAPTCHA no envio.
- Automatize o fluxo completo só em plataforma onde o usuário está logado.

## Outros sites
| Site | Nota |
|---|---|
| Mercado Livre | A lista abre `/gz/account-verification` com "Para continuar, acesse sua conta": muro anti-robô. Pare. Use a API oficial ou peça ao usuário para fazer login |
| g1 | O banner só tem "Prosseguir": ignore. `get_page_text` lê a matéria inteira |
| Wikipedia | Com 1024 px de largura, a busca fica recolhida atrás de um ícone; `find` devolve o input oculto. Clique antes no ícone ou botão de busca. Artigo conhecido: `navigate` direto para `pt.wikipedia.org/wiki/Nome` |
| IBGE Cidades | SPA: `cidades.ibge.gov.br/brasil/{uf}/{cidade}/panorama`; espere o número com o snippet 4 (`references/snippets.md`) |
| Gmail | Para ler e organizar, use IMAP ou o conector do Gmail, não a UI |
