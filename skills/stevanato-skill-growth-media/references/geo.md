# GEO: menu de 7 ações e passos 1 a 6 (com 4.5) para a marca ser citada por LLM (leia no modo GEO, antes de agir)

## Menu (apresente no idioma do usuário; pedido sem ação nomeada -> siga na ação 1 na mesma resposta)
1. `Full GEO Audit` (padrão): analise a página atual pelos passos 1 a 6; entregue nota com o critério à vista (cada `Pronto quando` dos passos 1 a 6: atendido | falta | não se aplica) e roteiro priorizado pelos passos que faltam.
2. `Roundup Page Builder`: crie uma página de comparação otimizada para LLM (passo 3).
3. `Terminology Optimizer`: gere títulos, metas e headings novos, alinhados às buscas em LLM (passo 2).
4. `FAQ + Schema Generator`: crie um conjunto completo de FAQ com marcação de schema (passo 5).
5. `Community Signal Booster`: estruture uma estratégia para gerar reviews no Product Hunt e no Reddit (passo 4).
6. `Citation Rate Test Kit`: crie 50 prompts prontos para medir visibilidade (passo 1).
7. `FULL PACKAGE`: execute as ações 1 a 6 como 1 pacote de otimização; com subagentes, 1 por ação, todos depois do passo 1.
- Execute os passos que a ação pede (entre parênteses) ou que o pedido do usuário exige; o passo 1 vem antes de qualquer edição, em toda ação.
- Os passos 3 e 4 pressupõem produto em categoria comparável (roundup, Product Hunt, Reddit); fora disso, cada um sai como `não se aplica: <motivo>`.

## 1. Linha de base (antes de qualquer edição)
- Monte de 50 a 100 prompts reais e teste cada um em ChatGPT, Google AI Overview, Perplexity e Grok.
- Métrica principal: taxa de citação = % das respostas de LLM que citam a marca ou o produto.
- LLM sem acesso: escreva `não verificado: <motivo>` no lugar da taxa e entregue os prompts como kit de teste; taxa estimada não tem lastro.
- Grave cada medição em `geo/citacao-<AAAA-MM-DD>.csv` (colunas `data,llm,prompt,citou`) no repo do site, ou na pasta que o usuário indicar: o passo 6 compara com esse arquivo.
- Pronto quando a taxa de citação de cada um dos 4 está no arquivo de medição, com data, ou o kit de teste está entregue.

## 2. Terminologia
- Mapeie como as pessoas perguntam de fato aos LLMs; padrão de palavra-chave do Google sozinho não basta. Sem dado de busca do dono, o mapa e os prompts do passo 1 saem marcados `não verificado: sem dado de busca`.
- Alinhe títulos, meta descriptions e headings à terminologia natural de LLM e escreva o texto deles aqui, com termos do mapa (voz do corpo da página: `stevanato-skill-prose-ptbr`). Exemplo: `AI dictation and speech-to-text software` no lugar de `AI dictation apps`.
- Pronto quando cada termo do mapa aponta a fonte (prompt do passo 1 ou dado de busca do dono) e cada título, meta description e heading alterado usa um termo do mapa.

## 3. Formato e estrutura
- Recomende e crie o formato que o LLM mais valoriza: página roundup ou de comparação primeiro (ex.: `The best [category] in 2026`).
- Cada página otimizada traz 5 elementos: título na terminologia do passo 2 | 8 a 12 produtos com reviews autênticos da comunidade | tabela de comparação | schema FAQPage completo (passo 5) | seção `What the community is saying` (passo 4).
- Pronto quando a página traz os 5 elementos, cada review tem link para a fonte e a lista não é listicle só de autopromoção.

## 4. Sinais de comunidade
- Estimular review e discussão real no Product Hunt, no Reddit e no Quora é ação do dono: a ação 5 entrega a ele a estratégia de cada plataforma, com onde e como pedir review real.
- Embuta ou cite o conteúdo da comunidade direto na página (Product Hunt e Reddit, na seção do passo 3).
- Pronto quando cada conteúdo de comunidade na página tem link para o post original | na ação 5, a entrega traz essa estratégia para cada plataforma.

## 4.5 Conteúdo para agentes
- Site grande ou com conteúdo obsoleto no ar: aplique `references/conteudo-agentes.md`.
- Site fora dos 2 casos: pule o passo e escreva o motivo na entrega.
- Pronto quando a linha `Pronto quando` daquele arquivo vale, ou o motivo do pulo está na entrega.

## 5. Dado estruturado e crawler
- Acrescente JSON-LD com schema FAQPage: copie `assets/jsonld-faqpage.json` | página que vende produto: acrescente também o schema Product, de `assets/jsonld-product.json`.
- Troque cada marcador `{{...}}` por dado que está na página | bloco sem lastro sai inteiro (`offers`, `aggregateRating`), nunca com número inventado.
- Prove: `python3 S/scripts/jsonld_check.py ARQUIVO` (`ARQUIVO` = o `.json` preenchido ou o HTML da página; no HTML ele lê cada bloco `<script type="application/ld+json">`) | exit 0 = sem `FALHA` | exit 1 = corrija cada linha `FALHA` e rode de novo | exit 2 = uso ou arquivo ilegível.
- Armadilha (vista em ensaio): o script prova a forma, não o lastro: um `aggregateRating` com nota inventada e um `offers` com `price` vazio passaram com exit 0.
- Crawler: leia o `robots.txt` do site | recomende na entrega que ele não bloqueie crawler de IA de busca ou de resposta (Perplexity, ChatGPT e similares) | acuse como risco de citação `ai-input=no` e cada bloqueio a esses crawlers (ex.: a Perplexity já bloqueou algumas plataformas por um tempo) | política do `robots.txt`: regra Crawler de IA, `references/guia-bots.md`.
- Pronto quando a página traz o JSON-LD FAQPage (e o Product, em página que vende produto), `jsonld_check.py` sai com exit 0 em todo arquivo com JSON-LD e a entrega traz a leitura do `robots.txt`, a recomendação e os riscos de crawler.

## 6. Monitoramento
- Repita o teste do passo 1 toda semana ou depois de cada update de modelo: update de modelo muda o padrão de citação. Leia antes o arquivo de medição mais recente e grave a medição nova em arquivo novo.
- Modelo mudou: refaça os passos 2 (terminologia) e 4 (conteúdo de comunidade).
- Pronto quando a entrega traz a cadência (semanal ou pós-update) e o caminho do arquivo de medição do passo 1 | em repetição, a entrega põe a taxa nova ao lado da anterior, por LLM, lidas dos 2 arquivos.

**Prova:** cada `Pronto quando` dos passos que a ação tocou; passo fora da ação sai como `não se aplica`.
