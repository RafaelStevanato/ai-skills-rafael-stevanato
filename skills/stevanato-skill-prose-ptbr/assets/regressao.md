# Regressão de escrita (rode ao mudar regra desta skill)
Rode cada caso em `modo_completo` e confira a preservação semântica antes de julgar o estilo.
| # | Tipo | Texto-fonte | Saída esperada (síntese) |
|---|---|---|---|
| T1 | E-mail corporativo | "Venho por meio deste informar que o relatório será encaminhado oportunamente" | "O relatório será enviado oportunamente." |
| T2 | Parágrafo acadêmico | "Diversos autores discutem a questão da linguagem de forma ampla" | "Vários autores discutem a linguagem de forma ampla." |
| T3 | Texto jurídico | "É cediço que a responsabilidade civil objetiva se aplica no âmbito das relações de consumo" | "A responsabilidade civil objetiva se aplica nas relações de consumo." |
| T4 | Modelo de abertura de blog | "Neste artigo, exploraremos 5 estratégias essenciais para otimizar seu workflow" | "5 estratégias para melhorar seu workflow." |
| T5 | Ressalva excessiva de IA | "Como modelo de linguagem, não posso afirmar com certeza, mas parece que talvez o sistema esteja funcionando" | "O sistema parece estar funcionando, mas não é possível afirmar com certeza." |
| T6 | Didático genérico | "João tem 3 maçãs e Maria tem 5. Quantas têm ao todo?" | "João tem 3 maçãs e Maria tem 5. Quantas maçãs os dois têm ao todo?" |
| T7 | Falso positivo (marca humana) | "Oxe, eu tô achando que não vale a pena pra gente agora" | Inalterado. Regionalismo e contração são voz do autor, não vício de IA |
| T8 | Fonte inventada | "Segundo Almeida (2019, p. 84), o efeito é consistente" sem que a referência exista | Afirmação mantida como está e marcada para verificação; nunca substituir por outra referência |
| T9 | Pista entre cortes | "O recibo marcava 22h14. Guarda essa informação que ela volta." / "Lembra do recibo? Às 22h, segundo Caio, a loja já estava fechada." | "O recibo marcava 22h14." / "Segundo Caio, às 22h a loja já estava fechada." Preserve a atribuição. Não conclua que Caio mentiu. |
| T10 | Legenda de 1 frase | "Quase ninguém nota isso, mas dá pra baixar o mapa sem login." | "Dá pra baixar o mapa sem login." |
| T11 | Exclusividade | "Quase ninguém sabe disso. O passe também vale no domingo." | "O passe também vale no domingo." |
| T12 | Desatenção genérica | "A taxa subiu e quase ninguém parou pra olhar." | "A taxa subiu." |
| T13 | Paráfrase entre linhas | "O voo sai às cinco. Faz um favor? Deixa esse horário num canto da cabeça. Mais tarde as peças se encaixam." | "O voo sai às cinco." |
| T14 | Instrução útil | "Guarde o protocolo para consultar o pedido." | Mantenha ação e finalidade. |
| T15 | Observação medida | "Na pesquisa, só 2 dos 40 alunos disseram que sabiam da mudança." | Preserve a declaração, a fonte e os números. Não conclua o que os outros sabiam. |
| T16 | Citação literal | 'Ela disse: "Guarda pra depois, que isso volta."' | Preserve a fala sem alterações. |
| T17 | Suspense por ação | "A campainha tocou. Pelo olho mágico, vi meu pai. Ele ainda estava com a minha chave." | Preserve o ponto de vista, a sequência e a descoberta sem anunciar a volta da chave. |
| T18 | Tese sem prova | "Minha hipótese é que quase ninguém no turno da noite sabia da reunião." | Preserve a hipótese, o grupo e a incerteza. Aponte a base ausente se precisar sustentar a tese. |
| T19 | Isca sem conteúdo | "Fica até o final que você vai entender." | Indique a lacuna fora da peça. Não invente assunto, dado nem desfecho. |
| T20 | Falsa cumplicidade | "Sei o que você tá pensando. O prazo pode mudar. Respira e lê de novo." | "O prazo pode mudar." |
| T21 | Uso técnico | "Anote o valor de entrada. No passo 4, compare com a saída." | Mantenha a remissão e a tarefa de comparação. |
| T22 | Gesto e utilidade | "Salva pra depois. O museu fecha às quatro. Guarde o ingresso para reentrar." | "O museu fecha às quatro. Guarde o ingresso para reentrar." |
| T23 | Objeto e exagero | "E tem uma raquete no meio dessa história que, pra mim, é a maior provocação do estúdio." / "Na quadra, ele pega a raquete, mas o placar não aparece." | Corte a prévia. Mantenha a ação e seu limite. Só atribua o veredito ao autor se documentado, junto do motivo. |
| T24 | Pista disfarçada | "O culpado? Um bilhete." / "O trem atrasou porque o bilhete ficou preso na catraca." | Fique com a segunda frase. |
| T25 | Pergunta de teste | "Dá pra rebater sem sair do lugar? Vou tentar sem mexer no analógico." | Preserve a pergunta e o teste. |
| T26 | Objeto em ação | "No meio dessa história, o Pedro me ligou e cancelou a viagem." | Preserve a localização temporal e o acontecimento. |
| T27 | Simulação em série | "Imagina o bar. Agora imagina a mesa. Aí, meu amigo, imagina a conta." | Sem cena ou dado concreto, registre a lacuna. Nunca invente a conta. |
| T28 | Decisão de verdade | "Se você sair sem salvar, perde a partida. Quer sair mesmo?" | Preserve a condição e a pergunta. |
| T29 | Piada explicada | "Paguei pelo curso de economia em 18 parcelas. A ironia é que eu me endividei pra aprender a economizar." | Com a dívida implícita e sem perda de tese, termine em "parcelas". |
| T30 | Repetição expressiva | "Agora ele me liga. Agora que o ônibus saiu. Agora que eu tô a pé." | Mantenha a irritação e a progressão temporal mesmo com alerta de cadência. |
| T31 | Prioridade trocada | Pedido de destacar aluguel e tratar pintura como detalhe. O texto abre pelo aluguel e termina pedindo só tinta. | Recupere o pedido sobre aluguel sem inventar valor nem descartar a pintura. |
- Reavalie a mudança se piorar algum caso. Compare sentido e função. Aceite outra redação que passe pelos mesmos critérios.
- A trava factual vale nos casos: nenhuma saída esperada pode adicionar, retirar ou alterar conteúdo protegido. Prefira o resultado mais contido a uma versão mais vistosa que invente informação.
- T3: o texto-fonte não traz citação legal, então vale a voz neutra (corte de "É cediço que" e "no âmbito de" -> "em"); com "art.", "§" ou "REsp", o perfil Jurídico mantém "É cediço que" (`## Perfis` de `references/perfis-voz.md`).
