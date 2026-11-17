# Regressão: casos T1 a T8 do Modo REESCRITA (rode ao mudar regra desta skill)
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
- Reavalie a mudança se ela piorar qualquer caso T1 a T8.
- A trava factual vale nos casos: nenhuma saída esperada pode adicionar, retirar ou alterar conteúdo protegido. Prefira o resultado mais contido a uma versão mais vistosa que invente informação.
- T3: o texto-fonte não traz citação legal, então vale a voz neutra (corte de "É cediço que" e "no âmbito de" -> "em"); com "art.", "§" ou "REsp", o perfil Jurídico mantém "É cediço que" (`## Perfis` de `references/perfis-voz.md`).
