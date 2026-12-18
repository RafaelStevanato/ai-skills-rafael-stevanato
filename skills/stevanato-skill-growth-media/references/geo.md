# GEO
- Sem ação nomeada, faça `Full GEO Audit` nesta resposta. Avalie a página pelos passos 1 a 6 (inclua 4.5). Na **Prova**, dê nota por `Pronto quando` (atendido, falta, não se aplica) e priorize o que falta.
- Apresente as alternativas no idioma do usuário. Ação nomeada pede só os passos indicados ou exigidos pelo pedido. Marque os demais como `não se aplica`.
- `Citation Rate Test Kit` -> 1 (50 prompts). `Terminology Optimizer` -> 2. `Roundup Page Builder` -> 3. `Community Signal Booster` -> 4. `FAQ + Schema Generator` -> 5. `FULL PACKAGE` -> auditoria + todas as ações, 1 subagente por ação se disponíveis.
- Execute o passo 1 uma única vez antes de editar ou delegar. Fora de categoria comparável, marque 3 e 4 como `não se aplica: <motivo>`.
- Para política de IA no `robots.txt`, leia a regra Crawler de IA em `references/guia-bots.md` antes de agir.

## 1. Linha de base (antes de qualquer edição)
- Monte de 50 a 100 prompts reais e teste cada um em ChatGPT, Google AI Overview, Perplexity e Grok.
- Métrica principal: taxa de citação = % das respostas de LLM que citam a marca ou o produto.
- LLM sem acesso: escreva `não verificado: <motivo>` no lugar da taxa e entregue os prompts como kit de teste; taxa estimada não tem lastro.
- Grave cada medição em `geo/citacao-<AAAA-MM-DD>.csv` (colunas `data,llm,prompt,citou`) no repo do site, ou na pasta que o usuário indicar: o passo 6 compara com esse arquivo.
- Pronto quando a taxa de citação de cada um dos 4 está no arquivo de medição, com data, ou o kit de teste está entregue.

## 2. Terminologia
- Mapeie como as pessoas perguntam de fato aos LLMs; padrão de palavra-chave do Google sozinho não basta. Sem dado de busca do dono, o mapa e os prompts do passo 1 saem marcados `não verificado: sem dado de busca`.
- Alinhe títulos, slugs, meta descriptions e headings à terminologia natural de LLM e escreva o texto deles aqui, com termos do mapa (voz do corpo da página: `stevanato-skill-prose-ptbr`). Exemplo: `AI dictation and speech-to-text software` no lugar de `AI dictation apps`.
- Pronto quando cada termo do mapa aponta a fonte (prompt do passo 1 ou dado de busca do dono) e cada título, slug, meta description e heading alterado usa um termo do mapa.

## 3. Formato e estrutura
- Recomende e crie o formato que o LLM mais valoriza: página roundup ou de comparação primeiro (ex.: `The best [category] in [year]`).
- Cada página otimizada traz 5 elementos: título na terminologia do passo 2 | 8 a 12 produtos com reviews autênticos da comunidade | tabela de comparação | schema FAQPage completo (passo 5) | seção `What the community is saying` (passo 4).
- Pronto quando a página traz os 5 elementos, cada review tem link para a fonte e a lista não é listicle só de autopromoção.

## 4. Sinais de comunidade
- Estimular review e discussão real no Product Hunt, no Reddit e no Quora é ação do dono: `Community Signal Booster` entrega a estratégia de cada plataforma, com onde e como pedir review real.
- Embuta ou cite o conteúdo da comunidade direto na página (Product Hunt e Reddit, na seção do passo 3).
- Pronto quando cada conteúdo de comunidade na página tem link para o post original | em `Community Signal Booster`, a entrega traz essa estratégia para cada plataforma.

## 4.5 Conteúdo para agentes
- Leia a abertura de `references/conteudo-agentes.md` para escolher os blocos.
- Pronto quando os blocos aplicáveis passam na prova daquele arquivo ou a entrega explica o pulo.

## 5. Dado estruturado e crawler
- Acrescente JSON-LD com schema FAQPage: copie `assets/jsonld-faqpage.json` | página que vende produto: acrescente também o schema Product, de `assets/jsonld-product.json`.
- Troque cada marcador `{{...}}` por dado que está na página | bloco sem lastro sai inteiro (`offers`, `aggregateRating`), nunca com número inventado.
- Prove: `python3 S/scripts/jsonld_check.py ARQUIVO` em lote (`ARQUIVO` = o `.json` preenchido ou o HTML da página; no HTML ele lê cada bloco `<script type="application/ld+json">`).
- Exit 0 sem `FALHA`. Exit 1, corrija os achados por linha inicial de documento ou bloco e repita. O resumo conta todos, mesmo após o corte em 40. Exit 2 indica uso ou arquivo ilegível.
- Armadilha (vista em ensaio): o script prova a forma, não o lastro: um `aggregateRating` com nota inventada e um `offers` com `price` vazio passaram com exit 0.
- Crawler: leia o `robots.txt` do site | recomende na entrega que ele não bloqueie crawler de IA de busca ou de resposta (Perplexity, ChatGPT e similares) | acuse como risco de citação `ai-input=no` e cada bloqueio a esses crawlers.
- Pronto quando a página traz o JSON-LD FAQPage (e o Product, em página que vende produto), `jsonld_check.py` sai com exit 0 em todo arquivo com JSON-LD e a entrega traz a leitura do `robots.txt`, a recomendação e os riscos de crawler.

## 6. Monitoramento
- Repita o teste do passo 1 toda semana ou depois de cada update de modelo: update de modelo muda o padrão de citação. Leia antes o arquivo de medição mais recente e grave a medição nova em arquivo novo.
- Modelo mudou: refaça os passos 2 (terminologia) e 4 (conteúdo de comunidade).
- Pronto quando a entrega traz a cadência (semanal ou pós-update) e o caminho do arquivo de medição do passo 1 | em repetição, a entrega põe a taxa nova ao lado da anterior, por LLM, lidas dos 2 arquivos.
