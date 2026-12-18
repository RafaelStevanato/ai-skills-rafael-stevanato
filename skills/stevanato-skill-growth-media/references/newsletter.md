# NEWSLETTER: post de Substack, da formatação à conversão de grátis para pago (leia no modo NEWSLETTER, antes de agir)
- **Parâmetros (resolva no passo 1):** `topic` = assunto ou rascunho a trabalhar (padrão: infira da conversa) | `goal` = `format`, `seo`, `growth` ou `monetize` (padrão: `format` + `seo`) | `language` = idioma da saída (padrão: o idioma da mensagem do usuário).
- **Leia por `goal`**. Sempre 1 e Prova. `format` -> 2 e alt de 3. `seo` -> 3. E-mail à lista -> 4. `growth` -> 5. `monetize` -> 6. Nova publicação -> inclua a recomendação de boas-vindas de 6.

## 1. Escopo
- Confirme o `topic` por contexto. Publicar, enviar à lista e contatar assinantes exigem autorização explícita.
- Pronto quando `topic`, `goal` e `language` têm valor, vindo do usuário ou do padrão.

## 2. Formatação
- Restrinja parágrafos a 3 a 5 frases no máximo. Confira a prévia no e-mail e na web.
- Use `Heading 1`, `Heading 2` e `Heading 3`. Atribua citações externas longas com `Block Quote`. Para destacar frase ou estatística centralizada, use `Insert Quote` e `Pull Quote`. O editor não centraliza corpo comum.
- Mídia: insira imagem, GIF ou gráfico em trecho de texto pesado | largura da imagem pelo peso visual necessário: `standard`, `wide` ou `full` | toda imagem leva `caption` e `alt text` (regra do alt: passo 3).
- Engajamento: todo post leva pelo menos 1 elemento nativo, em ponto de quebra natural: botão nativo (`Subscribe`, `Share your post`, `Leave a comment`) | botão personalizado, com qualquer URL, para 1 ação específica do leitor (download, pesquisa, link externo) | poll | convite a comentar.
- Use poll só em conteúdo para assinante pago. No resto, escolha botão ou convite a comentar.
- Pronto quando o esboço ou o post marca o `Heading` de cada título, cada `Block Quote` e `Pull Quote`, a largura, o `caption` e o `alt text` de cada imagem e o ponto de cada elemento de engajamento.

## 3. SEO do post (4 campos)
- **Título:** 40 a 60 caracteres | inclua a palavra-chave principal | use modificador claro, palavras-chave e sinal de autoridade (ex.: `Tested`, `Complete Guide`).
- **Slug:** só 3 a 5 palavras-chave principais | sem número nem data, nem os que a plataforma gera sozinha: o post não fica datado | exemplo: `/substack-seo-strategy`.
- **Meta description:** 155 a 160 caracteres | inclua a palavra-chave principal e 1 chamada para ação implícita.
- **Alt de imagem:** em toda imagem | descreva a imagem e incorpore palavra-chave do artigo de forma orgânica.
- Pronto quando os 4 campos estão escritos e a contagem do bloco Prova confirma título e meta description.

## 4. Assunto de e-mail
- Menos de 50 caracteres (`< 50`), para o celular não truncar.
- Proibido: tudo em caixa alta | exclamação em excesso | frase-gatilho de spam, como `Buy Now` ou `Act Now`.
- Confira o spam score antes do envio à lista inteira; sem ferramenta para medir, entregue o item como `não verificado: <motivo>`.
- Pronto quando a contagem do bloco Prova confirma o assunto e nenhum dos 3 padrões proibidos aparece nele.

## 5. Crescimento
- `Notes`: publique trechos curtos derivados do post logo após publicar | comentário autêntico em publicações relacionadas é rotina do autor.
- Recomendações: revise o `Analytics` 1 vez por mês e veja qual newsletter parceira traz tráfego | troque os parceiros recomendados a cada 30 a 60 dias.
- Pronto quando a entrega traz o texto de cada trecho para `Notes` e a rotina do autor: comentários em publicações relacionadas e recomendações com as 2 cadências.

## 6. Monetização (de grátis para pago)
- `Tease & Convert`: publique o artigo central aberto | ponha atrás do paywall um bônus útil (modelo pronto, planilha, conjunto de prompts, áudio) | prove valor antes de pedir pagamento | o paywall nunca corta frase ao meio.
- Abordagem VIP: no `Dashboard`, filtre os assinantes por nota de engajamento (4 a 5 estrelas) e envie mensagem direta com preço especial ou convite exclusivo para o plano pago.
- E-mail de boas-vindas: personalize o e-mail automático: apresente o autor, alinhe a cadência de publicação e linke os 3 melhores artigos já publicados | nunca deixe o padrão da plataforma. Em post que abre publicação nova, recomende essa personalização mesmo sem `goal` `monetize`.
- Taxonomia da página inicial: agrupe os posts em `Tags` e ponha as `Tags` na barra de navegação por `Website Themes`.
- Pronto quando a entrega marca o ponto do paywall, depois de uma frase completa, nomeia o bônus que fica atrás dele e dá destino a abordagem VIP, e-mail de boas-vindas e taxonomia: aplicado | não se aplica: <motivo>.

## Prova
- Mostre a saída de `python3 -c 'import sys; [print(len(a), a) for a in sys.argv[1:]]' '<título>' '<meta>' '<assunto>'` com os campos pedidos, em lote. Confira o texto ecoado.
- A **armadilha** da contagem de cabeça deixou passar metas com 137 e 148 caracteres. Em Bash, `"Plano de R$29 por mês"` chegou como `Plano de R9 por mês` e contou 19, não 21. O shell expandiu `$2`.
- Mantenha as aspas simples. Escape apóstrofo em Bash com `'\''`. Aspas duplas deixam a crase executar comando e as aspas internas somem.
- Confirme os `Pronto quando` aplicáveis. Nos 8 itens dos passos 2 (engajamento), 3 (4 campos), 4 (assunto) e 6 (paywall e boas-vindas), marque o que ficar fora dos `goal` como `não se aplica`.
