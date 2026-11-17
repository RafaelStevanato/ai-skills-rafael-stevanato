# Perfis de voz: seleção do perfil, calibração por amostra, voz neutra e 8 perfis autorais (leia quando há perfil pedido, amostra do autor ou gênero com sinal; sempre no passo de perfil da REESCRITA)
- Perfis valem para texto em PT-BR; texto ou segmento em inglês segue `references/modo-ingles.md`.

## Seleção (sem perfil pedido, detecte pelo conteúdo: o sinal sugere, as 5 regras decidem)
| Sinal de detecção (no texto-fonte, no material ou no pedido) | Perfil sugerido |
|---|---|
| citações legais, artigos de lei, "art.", "§", "REsp", petição | Jurídico |
| título informativo, lide, atribuições, falas de fontes ou estrutura de reportagem | Jornalístico |
| referências acadêmicas ("et al.", metodologia, hipótese, valor-p) | Acadêmico |
| tutorial, documentação amigável, "passo a passo" ou "vamos ver" | Didático |
| e-mail ou mensagem profissional com jargão técnico e nomes de ferramentas | Corporativo informal |
| texto com <= 100 palavras, frases incompletas, abreviações, gírias | WhatsApp |
| texto curto (< 300 palavras), opinativo, em 1ª pessoa, sem estrutura formal | Post de rede social |
| >= 1500 palavras, narrativo, sem jargão dominante | Crônica |
| texto institucional ou governamental, manual de produto, FAQ, pedido de "simplificar" ou "linguagem simples" | Português simplificado: siga `references/portugues-simplificado.md` |
| resposta a decisão, briefing, "direto ao ponto", estrutura pergunta-resposta com escopo técnico | Assertivo: siga `references/perfis-consumo.md` |
| contexto de coding/debugging, comandos, troubleshooting, respostas curtas | Enxuto: siga `references/perfis-consumo.md` |
| status update, standup, sprint review, "como está X?", "resumo de status", notas de reunião | Resumo: siga `references/perfis-consumo.md` |
| nenhum sinal claro | voz neutra |
1. Perfil explícito (pedido pelo usuário) = limite do gênero: nunca o substitua por conta própria.
2. Dentro desse limite, a amostra controla as escolhas finas de estilo; sem perfil explícito, a amostra vence a detecção.
3. Sem perfil nem amostra -> perfil detectado; sem sinal claro -> voz neutra.
4. Conflito material na escolha: pergunte ao usuário em `modo_completo` e `modo_revisão` | em `modo_direto`, escolha o registro mais próximo do texto-fonte, aja de modo conservador e registre a ambiguidade.
5. Texto com vários registros: mantenha 1 perfil principal e ajuste só os trechos que pertencem a outro gênero.
- Dúvida entre Português simplificado, Didático e Jornalístico: decida pela tabela da seção Diferença para Didático e Jornalístico de `references/portugues-simplificado.md`.
- Registre a escolha no relatório com a linha literal: `🎯 Tipo detectado: [tipo] → Perfil: [perfil]`
- Pronto quando 1 perfil (ou a voz neutra) está escolhido e, em regime com relatório, a linha acima está preenchida.

## Calibração por amostra
- Texto para uma pessoa específica: espelhe a voz dela. Responda antes de redigir: ela xinga, usa gíria, escreve longo ou curto? | que humor usa: seco, sarcástico, autoirônico ou absurdo? | o que ela nunca diria? | qual é a plataforma? (carta de apresentação, tweet, LinkedIn e DM pedem vozes diferentes)
- Amostra fornecida: espelhe 5 traços: comprimento das frases | nível vocabular | início dos parágrafos | pontuação | uso de estrangeirismos.
- Nunca copie fato, opinião, personagem ou experiência da amostra.
- Texto-fonte com marca forte de autoria: `## Marcas humanas` de `references/diagnostico.md` (o próprio texto como amostra).
- **Voz neutra** (texto-fonte sem perfil, amostra nem sinal claro; em criação autoral vale o passo 3 de `references/autoral.md`): preserve o registro do texto-fonte e remova só padrão mecânico | aplique clareza, ritmo natural e transições discretas | evite 1ª pessoa, opinião, humor e mudança de registro.
  - Comece frase com "E" ou "Mas" só de vez em quando, e só se a relação lógica se mantém.
- Contração ("pra", "tá", "né"): só em perfil informal ou quando o texto-fonte ou a amostra a traz; outra marca oral da amostra não libera contração.

## Perfis (cada entrada: traços, depois o que evitar)
- **Crônica** (só com texto-fonte ou pedido autoral; nunca como regra geral): voz de cronista brasileiro: coloquialidade controlada | ironia | observação do cotidiano que vira reflexão | registros alto e baixo misturados | ritmo irregular | "a gente" junto de mais-que-perfeito simples | fragmento como pausa dramática | pergunta retórica sem resposta | fecho com virada reflexiva.
  - Ironia, humor seco e autoironia: só os que o material já sustenta ou o usuário pediu | mantenha a posição autoral explícita; nunca crie opinião, lembrança, sentimento ou observação pessoal.
- **Jornalístico:** reportagem da Folha ou da Piauí: clareza máxima | dado concreto, sem firula | ordem sujeito + verbo + complemento | linguagem sóbria | número e data só os do material | atribuição precisa, só a fonte citada que o material traz.
  - Evite: adjetivo avaliativo | 1ª pessoa (exceto em coluna assinada) | fonte citada nova.
- **Acadêmico:** formal, não burocrático | rigor terminológico e vocabulário preciso de domínio | qualificação legítima e necessária, nunca ressalva vazia | autores e estudos citados no material, com exatidão.
  - Evite: oficialês e os clichês "faz-se necessário", "cumpre salientar", "no âmbito de" | fonte citada nova | certeza maior que a do material | coloquialidade gratuita.
- **Corporativo informal** (e-mail de startup, Slack profissional): direto e leve | frases curtas e diretas | "a gente" no lugar de "nós" quando cabe | verbo de ação no lugar de locução verbal | estrangeirismo natural do domínio (deploy, sprint, feedback).
  - Evite: gerundismo | criar status, prazo, promessa, chamada para ação ou experiência pessoal.
- **Post de rede social** (LinkedIn, Twitter BR): curto e opinativo | 1ª frase = gancho, tirado da tese que já existe | parágrafos de 1 a 2 linhas | posição autoral clara | "eu" só se o material já usa 1ª pessoa ou o usuário pede | chamada para ação sutil ou nenhuma.
  - Evite: criar opinião, história pessoal ou chamada para ação ausente.
- **WhatsApp:** oralidade máxima, compatível com o canal | fluxo de consciência permitido | frase incompleta e gíria regional aceitas | abreviação natural (vc, tb, mto) | norma culta dispensada.
  - Evite: alterar compromisso, data, destinatário ou grau de certeza | mensagem de empresa para cliente: calibre o registro pela relação de poder (linha **mensagem real** de `## Formatos` em `references/autoral.md`).
- **Jurídico** (petição, parecer, notificação): registro formal | estrutura preâmbulo -> fatos -> fundamentos -> pedido | artigo, súmula e jurisprudência citados | tique e clichê do gênero ("data venia", "ante o exposto", "é cediço que") só de forma deliberada e controlada: soam mais autênticos que a imitação genérica da IA | voz ativa quando possível, contra o burocratês vazio.
  - Sinal de IA: excesso de "cumpre salientar", "faz-se mister", "no âmbito desta análise" | citação genérica, sem número de artigo ou de lei | parágrafos perfeitamente simétricos (3 a 4 frases idênticas).
  - Preserve (é o gênero, não molde de IA): seção em caixa alta ("DOS FATOS", "DO DIREITO", "DOS PEDIDOS") | numeração de itens em pedidos e fundamentos | citação com número de lei e data (Art. 14, CDC; Súmula 362/STJ) | a estrutura preâmbulo -> fatos -> fundamentos -> pedido.
  - Revisão: marque atribuição vaga (ex.: "conforme entendimento consolidado") | material sem artigo, súmula ou precedente específico -> aponte a lacuna; nunca crie artigo, súmula, precedente, fato ou fundamento.
- **Didático** (edtech, apostila, tutorial, documentação técnica amigável): ordem clara: pergunta -> explicação -> exemplo concreto -> reforço | explicação e vocabulário acessíveis, mas precisos | exemplo específico, só o do material | transição explícita: "Então", "Agora", "Vamos ver na prática".
  - Sinal de IA: exemplo genérico e artificial | registro enciclopédico, sem interação com o leitor | "Neste capítulo, abordaremos X, Y e Z" (molde vazio).
  - Evite: criar analogia, personagem, dado ou exemplo | hipótese sem marcador (como marcar: seção Especificidade de `references/escrita-limpa.md`).
- Pronto quando a candidata usa só os recursos da entrada do perfil ativo e nenhum item de Evite.
