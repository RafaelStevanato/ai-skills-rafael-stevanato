# NEWSLETTER: post de Substack, da formatação à conversão de grátis para pago (leia no modo NEWSLETTER, antes de agir)
- **Parâmetros (resolva no passo 1):** `topic` = assunto ou rascunho a trabalhar (padrão: infira da conversa) | `goal` = `format`, `seo`, `growth` ou `monetize` (padrão: `format` + `seo`) | `language` = idioma da saída (padrão: o idioma da mensagem do usuário).
- **Passos por `goal`:** `format` -> 2 | `seo` -> 3 | `growth` -> 5 | `monetize` -> 6 | o passo 1 vale sempre | o passo 4 vale quando o post vai à lista por e-mail.

## 1. Escopo
- Identifique os `goal` que valem e confirme o `topic`.
- Pronto quando `topic`, `goal` e `language` têm valor, vindo do usuário ou do padrão.

## 2. Formatação
- Hierarquia: estruture com `Heading 1`, `Heading 2` e `Heading 3` | parágrafo com no máximo 3 a 5 frases | confira a leitura na visão de e-mail e na visão web.
- Citação: `Block Quote` atribui trecho longo de fonte externa | `Pull Quote` destaca frase-chave ou estatística: sai centralizado e cria uma quebra visual.
- Mídia: insira imagem, GIF ou gráfico em trecho de texto pesado | largura da imagem pelo peso visual necessário: `standard`, `wide` ou `full` | toda imagem leva `caption` e `alt text` (regra do alt: passo 3).
- Engajamento: todo post leva pelo menos 1 elemento nativo, em ponto de quebra natural: botão nativo (`Subscribe`, `Share your post`, `Leave a comment`) | botão personalizado, com qualquer URL, para 1 ação específica do leitor (download, pesquisa, link externo) | poll | convite a comentar.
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
- E-mail de boas-vindas: personalize o e-mail automático: apresente o autor, alinhe a cadência de publicação e linke os 3 melhores artigos já publicados | nunca deixe o padrão da plataforma | post que abre publicação nova: recomende essa personalização mesmo sem `goal` `monetize`.
- Taxonomia da página inicial: agrupe os posts em `Tags` e ponha as `Tags` na barra de navegação por `Website Themes`.
- Pronto quando a entrega marca o ponto do paywall, depois de uma frase completa, nomeia o bônus que fica atrás dele e dá destino a abordagem VIP, e-mail de boas-vindas e taxonomia: aplicado | não se aplica: <motivo>.

## Armadilhas
- Contagem de cabeça erra: 2 meta descriptions escritas para o limite saíram com 137 e com 148 caracteres, e a de 137 foi entregue como dentro do limite. Vale só o número que o comando do bloco Prova imprime.
- Aspas duplas do shell mudam o texto antes da contagem: `"Plano de R$29 por mês"` chegou como `Plano de R9 por mês` e contou 19, não 21 (o shell expandiu `$2`) | crase executa comando e aspas internas somem | por isso o comando do bloco Prova usa aspas simples; apóstrofo no texto sai como `'\''` | o comando ecoa o texto: confira que ele não mudou.
- A poll é exclusiva de assinante pago: só conta como o elemento de engajamento em conteúdo para assinante pago; no resto, use botão ou convite a comentar.
- O editor minimalista do Substack não tem botão de centralizar texto comum de corpo: para centralizar, selecione o texto, clique em `Insert Quote` e escolha `Pull Quote`.

## Prova (8 itens; item fora dos `goal` da tarefa sai como `não se aplica`)
- Conte por comando e mostre a saída na entrega: `python3 -c 'import sys; [print(len(a), a) for a in sys.argv[1:]]' '<título>' '<meta>' '<assunto>'`.
- SEO: título | slug | meta description | alt em toda imagem.
- Post: assunto de e-mail | pelo menos 1 elemento nativo de engajamento | paywall na posição do `Tease & Convert` | personalização do e-mail de boas-vindas recomendada em post que abre publicação nova.
