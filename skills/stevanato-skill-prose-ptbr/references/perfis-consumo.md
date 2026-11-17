# Perfis de consumo: Assertivo, Enxuto e Resumo (leia quando o leitor precisa decidir, agir ou acompanhar: briefing, resposta técnica curta, status)
- Otimize a absorção rápida pelo leitor, não a voz de quem assina. Pergunta-guia: "O que o leitor precisa saber?" (em perfil autoral de `references/perfis-voz.md`, a pergunta é "Como o autor diria isso?").

## Seleção (o leitor precisa agir -> Enxuto | decidir -> Assertivo | acompanhar -> Resumo)
| Perfil | Público | Formato típico | Otimiza |
|---|---|---|---|
| Assertivo | tomador de decisão, leitor com atenção fragmentada | e-mail, Slack, briefing, resposta técnica | escaneabilidade: quem lê só o negrito entende |
| Enxuto | dev concentrado na tarefa, operador em troubleshooting | terminal, chat técnico, instrução | densidade máxima: 1 linha quando basta |
| Resumo | gestor, equipe em standup, stakeholder | status update, notas de reunião, sprint review | legibilidade: quadro de estado, não parágrafo |

## Assertivo
- **Quando:** resposta a pergunta objetiva em Slack, e-mail ou documento | briefing de decisão (o leitor quer a resposta, não o caminho até ela) | comunicação técnica para público com atenção fragmentada | pedido de "direto ao ponto", "sem enrolação" ou "resumo executivo".
- **Estrutura:** resposta completa na 1ª frase: quem lê só ela entende o essencial | parágrafos de 1 a 3 frases, 1 ideia por bloco | aviso e ressalva em linha própria, nunca enterrados | negrito funcional (regra em Corte e reposição).
- **Frase:** voz assertiva, para leitor que precisa da resposta, não de conversa | instrução vira ação: abra pelo verbo e pelo alvo (comando, caminho, arquivo), nunca pela justificativa | corte toda frase que não justifica o lugar que ocupa.
- **Trava no perfil:** corte elaboração, nunca aviso.
- **Sinal de IA:** negrito em toda palavra-chave (decoração, não hierarquia) | secura demais: direto não é grosseiro | explicação do que não foi perguntado | preâmbulo disfarçado, resumo final e ressalva genérica no lugar de risco concreto (tabela Corte sempre).
- **Preserve (não é sinal):** frases muito curtas em série, quando cada uma leva 1 ideia distinta | parágrafo de 1 linha: 1 ideia por bloco é a estrutura do perfil | franqueza sem rudeza: economia não é frieza.

## Enxuto
- **Quando:** o leitor está no meio de uma tarefa e precisa da resposta sem atrito: coding/debugging | instrução de terminal, comando e troubleshooting | pedido de "curto", "só o necessário" ou resposta com monossílabos.
- **Traços:** informação máxima, zero conforto: fato, não conversa | resposta completa na linha 1, em 1 sentença | sem calor, ressalva nem transição | imperativo quando cabe: "Use", "Rode", "Corte" | 1 ponto por linha quando 1 linha basta | número exato, nunca arredondado | risco ou incerteza em linha própria, direta.
- **Trava no perfil:** curto não elimina aviso.
- **Sinal de IA:** explicação não pedida ("Isso funciona porque...") | parágrafo onde cabe 1 linha | narração da própria ação, despedida, ressalva genérica sem risco concreto, dramatização de erro e idiomatismo (tabela Corte sempre).
- **Preserve (não é sinal):** imperativo seco: é o registro, não grosseria | ausência de "por favor" e "obrigado" em contexto técnico | comando sem explicação, quando ela não foi pedida.

## Resumo
- **Quando:** standup, status update e notas de reunião | relatório de progresso e sprint review | o leitor pergunta "como está X?" | pedido de "resumo de status", "update rápido" ou "onde estamos".
- Escreva quadro de status para escanear, não parágrafo para ler: o que mudou, o que está travado, o que precisa de decisão. Otimize a legibilidade, não a brevidade.
- **Molde:** ao redigir, copie a estrutura de `assets/perfil-resumo.md`. 4 regras: o TL;DR, em 1 linha com resultado e bloqueio principal, se sustenta sozinho | 1 item por linha, com o assunto em negrito e 1 emoji de estado | o bloqueio vai sempre em linha própria, com 🔴 | "Sua vez" traz opções numeradas, para o leitor escolher pelo número.
- **Traços:** linhas curtas, 1 ideia cada; nunca parede de texto | feche com ação clara ou escolha única | prazo em unidade concreta quando o material traz: "3 dias úteis", "até 4ª", "~2 semanas".
- **Trava no perfil:** nunca invente status: quadro inventado é pior que quadro incompleto | estado desconhecido -> marque ❔ e diga o que resolveria | prazo ausente nunca vira estimativa (prazo inventado é status inventado): sem prazo no material, marque o item ❔.
- **Sinal de IA:** item de status que não estava no material | parágrafo corrido onde cabia o quadro | emoji decorativo (🚀💡🎯) sem função de estado | "Conforme alinhado" ou "dando seguimento" como enchimento.
- **Preserve (não é sinal):** repetição em "Sua vez" de item que já apareceu no status: a redundância é de propósito (ver -> decidir) | estrutura de quadro mesmo quando o canal de origem era texto corrido.

## Regras comuns (valem para os 3 perfis; nunca para perfil autoral)
- **4 restrições do leitor:** o que não está na tela foi esquecido: nunca escreva "tendo em vista o que foi dito acima" | entender não é executar: texto que explica bem e não diz o que fazer falhou | começar é o passo caro: faça da 1ª ação algo pequeno e óbvio | prazo vago não registra: "em breve" e "algumas semanas" chegam iguais.
- Dúvida sobre uma escolha de forma -> decida pelo que reduz o custo de agir.
- **Escape:** o usuário pede profundidade ("explica de verdade", "por quê", "detalha") -> desligue a compressão e entregue o contexto inteiro, sem preâmbulo nem fecho cortês, com o corpo do tamanho que o assunto exige.
- Seguem valendo (leia o padrão quando o sinal aparece): CP5 Conclusão sinalizada e CP2 Metáfora morta, em `references/padroes-composicao.md` | TO2, autorreferência ("Como assistente de IA..."), em `references/padroes-tom.md` | LI1, vocabulário genérico ("impacto", "contexto", "solução" sem especificidade), em `references/padroes-linguagem.md`.
- Ressalva vazia ("É importante considerar" sem dizer o quê) também segue valendo: TO4 em `references/padroes-tom.md` e PT5 em `references/padroes-ptbr.md`.

## Corte e reposição
- **Regra mestre:** se omitir o trecho faz o leitor agir errado, mantenha o trecho, mesmo que quebre a brevidade | trecho protegido pela trava factual x brevidade -> a brevidade cede.
- **Compressão:** comprima a forma, nunca o conteúdo: N proposições no texto-fonte -> as mesmas N na candidata, em menos palavras (menos proposições = corte, não compressão) | corte moldura, transição e enchimento | comprima ou corte elaboração e exemplo | preserve toda proposição, toda relação causal e os 6 itens de Nunca corte.
- **Nunca corte (6):** aviso (integral: a omissão pode causar erro do leitor) | número exato ("~30s" não é "alguns segundos") | condição de escopo (completa: "Apenas para workspaces < 14 dias" não vira "para workspaces") | modalidade ("Pode causar" não vira "causa") | fonte citada ou atribuição (quem disse ou de onde veio) | exceção mencionada (a restrição faz parte do fato).

| Corte sempre (10) | Exemplo | Motivo |
|---|---|---|
| preâmbulo | "Para responder à sua pergunta..."; "Para responder isso, precisamos considerar..." | atrasa a resposta |
| reafirmação da pergunta | "Você perguntou sobre bancos de dados..." | redundante |
| abertura de enchimento | "Ótima pergunta!", "Com certeza!", "Na verdade" | zero informação |
| resumo final | "Em resumo, PostgreSQL é a melhor opção" | repete o que já foi dito |
| narração de ação | "Vou agora verificar o arquivo..." | faça, não narre |
| transição mecânica | "Além disso", "Por outro lado", "Nesse sentido" | enchimento |
| ressalva genérica | "É importante considerar diversos fatores" | não diz nada |
| despedida | "Espero que isso ajude!" e toda forma de "espero que ajude" | enchimento |
| dramatização de erro | "Ops", "Infelizmente", "Parece que algo deu errado" | erro se descreve por causa e correção, nada mais |
| idiomatismo onde cabe a ação literal (só Enxuto) | "colocar em pauta", "alinhar expectativas", "dar um norte" | custa 1 passo de decodificação que o leitor não tem |

| Reposicione, nunca corte (4) | Faça |
|---|---|
| 2 ou mais ações executáveis em prosa corrida (sinal de IA nestes perfis) | lista numerada, 1 ação por item, sem "e então" 2 vezes no mesmo item |
| algo em aberto ao final | a última linha nomeia 1 ação concreta que o leitor faz agora; nunca recapitulação: recapitular é ruído, apontar o próximo passo é a entrega |
| nada em aberto ao final | o texto termina na última informação, sem fecho |
| 2º assunto no meio do 1º | termine o 1º; depois o 2º em bloco próprio ou em pergunta ao final; nunca em parêntese, "vale mencionar" ou digressão: a regra é de posição, não de corte |
- **Negrito** = hierarquia de escaneabilidade: quem lê só o negrito entende a resposta completa, a decisão principal e todo aviso. Teste: tirar o negrito não atrapalha a compreensão rápida -> ele é decorativo: remova (regra geral: ES5 em `references/padroes-estilo.md`).
  - Funcional: abertura de item (`**Use PostgreSQL.** App social é...`) | termo-chave de decisão (`...correto para **~90% de apps**`) | número crítico (`Timeout de **30s**`) | aviso (`**Armadilha comum:**`). Decorativo: substantivo comum (`A **plataforma** oferece **integração**...`) | toda palavra importante (`**PostgreSQL** é **bom** para **apps**`).
- **Marcadores:** `→` só para resultado, consequência ou próximo passo (`→ Resultado: deploy bem-sucedido`) | `-` para lista comum, sem hierarquia (`- Item 1`) | `*` com negrito para ênfase em lista (`* **Ponto crítico:** descrição`) | nunca misture `→` e `-` no mesmo bloco.
- **Emojis de estado** (só no Resumo; notação funcional: cada um indica 1 status): ✅ feito | 🟡 em andamento | ⬜ não iniciado | ❔ desconhecido | 🔴 bloqueio ou risco. Emoji decorativo (🚀💡🎯✨): em nenhum perfil (ES8 em `references/padroes-estilo.md`).

## Verificação de brevidade (marque ✓, ✗ ou N/A na candidata, contra o texto-fonte ou, em criação, contra o material; o que fazer com ✗: `## Verificação` de `references/entrega.md`)
| # | Verificação |
|---|---|
| A | Toda proposição do texto-fonte permanece, ainda que compactada? |
| B | Nenhum aviso foi removido? |
| C | Nenhuma condição de escopo foi generalizada? |
| D | Modalidade preservada? ("pode" não virou afirmação) |
| E | Números e limiares permanecem exatos? |
| F | Reposição aplicada: passo a passo numerado, fecho em ação (não recapitulação), assunto secundário fora do meio? |
- Pronto quando cada linha tem ✓ ou N/A e cada regra da seção do perfil ativo vale na candidata.
- **Armadilha (fato novo):** candidata comprimida tende a ganhar o que fecha a resposta e não está no texto-fonte: instrução ("reinicie o server"), número ("~90%"), prazo ("janela de ~5 dias"), opção de "Sua vez" que ninguém propôs. Confira cada um contra o texto-fonte.
- **Armadilha (certeza):** a 1ª frase assertiva tende a decidir pelo autor: "a escolha depende das suas necessidades" virou "Use PostgreSQL."; "parece estar relacionado" virou "Falta". Sem posição no texto-fonte, a 1ª frase entrega a condição com a modalidade do texto-fonte (linha D), nunca uma ordem.
