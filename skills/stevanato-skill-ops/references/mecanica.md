# Mecânica de skill: vocabulário e testes (leia no passo 2 de AVALIAR, antes do esqueleto em CRIAR e antes do corte em COMPRIMIR)
Use cada termo em negrito como está aqui: nunca redefina nem derive outro.
- **Previsibilidade** (virtude raiz): o agente segue o mesmo *processo* em toda execução, não produz a mesma saída. Skill de brainstorming diverge de forma previsível: os tokens variam, o comportamento não.
- Julgue cada critério como alavanca de previsibilidade: concisão, steering e poda são sintomas dela, nunca virtudes concorrentes.

## Invocação
- **Model-invoked** (padrão; sem o campo `disable-model-invocation`): o agente lê a `description` em todo turno.
  - Paga **custo de contexto** permanente: tokens e atenção em todo turno. Ganha disparo autônomo e alcance por outras skills.
- **User-invoked** (`disable-model-invocation: true`): a `description` sai do alcance do agente; só um humano que digita o nome da skill a dispara, e nenhuma outra skill a alcança.
  - Paga zero custo de contexto e paga **custo cognitivo**: o humano vira o índice de quais skills existem e de quando usar cada uma.
- Escolha model-invoked só quando o agente precisa alcançar a skill sozinho ou outra skill precisa alcançá-la. Skill que só dispara à mão é user-invoked, sem andaime de gatilho de sobra.
- **Skill roteadora**: 1 skill user-invoked que nomeia as outras e diz quando usar cada uma. Cura o custo cognitivo acumulado quando as user-invoked passam do que um humano lembra.
  - A correção é de portfólio: nunca pontue problema de portfólio; a avaliação pontua 1 skill.

## Hierarquia
- **Passos**: ações em ordem, cada uma fechada por um **critério de pronto**. **Referência**: definições, regras e fatos consultados sob demanda.
- Skill só de passos, só de referência ou mista vale igual: nunca acuse uma forma como defeito.
- **Hierarquia de informação**: material ordenado pela urgência com que o agente precisa dele: passo na skill > referência na skill > referência em arquivo ligado, atrás de um **ponteiro** (frase que manda ler outro arquivo e diz quando).
- **Ramo**: modo distinto de invocar a skill. O ramo é o teste de inline x ponteiro: material que todo ramo usa fica inline | material que só alguns ramos usam vai para trás de ponteiro.
- Julgue o ponteiro pela *redação*, não pelo alvo: a redação decide se o agente chega ao alvo e com que constância.
  - Alvo obrigatório atrás de redação fraca = bug de variância: afie a redação primeiro; traga o material de volta para inline só se isso falhar.
- **Co-locação**: definição, regras e ressalvas de um conceito sob 1 cabeçalho. Nunca espalhe: ler uma parte tem de trazer as vizinhas.

## Steering
- **Leading words**: conceitos compactos que o modelo já traz do treino (*tight*, *red*, *lesson*) e com que o agente pensa ao executar.
  - Repita cada uma sempre igual: a repetição recruta o que o modelo já sabe e ancora uma região de comportamento com o mínimo de tokens.
  - Prefira 1 leading word a um trecho de prosa que descreve a mesma qualidade.
  - No corpo ela ancora a execução: o mesmo comportamento dispara toda vez que o termo aparece. Na `description` ela ancora a invocação.
  - **Trace-checkable**: distintiva o bastante para que a presença dela no raciocínio do agente confirme que a skill moldou o comportamento.
- Exija critério de pronto *conferível* (o agente distingue pronto de não pronto) e, onde importa, *exaustivo*: escreva "todo X tem destino", nunca "produza uma lista".
- Acuse critério vago: ele convida `Premature completion`.
- Referência plana, sem passos, leva a mesma exigência de exaustividade: escreva "toda regra aplicada". A exigência puxa **legwork** minucioso sobre a lista de regras, como o critério afiado puxa sobre a ação.
- **Sem trilho rígido**: escreva procedimento que o agente adapta, não declaração de saída exata | padrão com alternativa breve, não menu exaustivo.

## Modos de falha
A defesa de cada modo vive só nesta tabela: outro arquivo cita o modo pelo nome, nunca reescreve a defesa.
| Mode | Evidência | Defesa |
|---|---|---|
| Premature completion | passo encerrado antes de estar pronto de verdade (a atenção escorrega para terminar, não para o trabalho): critério de pronto vago, com os passos seguintes ainda à vista | nesta ordem: 1. afie o critério de pronto (barato e local); 2. parta a sequência para esconder os passos seguintes, só se o critério é irredutivelmente vago *e* a pressa foi de fato observada |
| Weak steering | instrução presente que o agente não segue com constância | ache a causa: leading word fraca demais para vencer o padrão (conserto na linha No-ops), ou trecho prolixo que tenta fazer o papel de uma leading word (troque-o por ela) |
| Duplication | o mesmo significado em 2 ou mais lugares, inclusive entre `SKILL.md` e `references/`; custa manutenção e tokens e infla o peso daquele significado além do real | reduza a **fonte única**, por uma leading word onde der |
| Sediment | camadas velhas que se acumulam: referência desatualizada, instrução morta | toda skill sem disciplina de poda acumula **sedimento**: rode o eixo 4 (Pruning) em toda skill |
| Sprawl | skill longa demais, mesmo sem duplicata nem sedimento | ponha a referência atrás de ponteiros e parta por ramo ou por sequência: cada caminho carrega só o que usa |
| No-ops | linha que nada muda, porque o modelo já faz aquilo por padrão | **teste de deleção** frase a frase, nunca parágrafo a parágrafo: a frase muda o comportamento em relação ao padrão? Não muda: apague a frase inteira; nunca apare palavras dela. Leading word fraca é no-op (*be thorough*, se o agente já é mais ou menos minucioso): conserte com termo mais forte (*relentless*), não com outra técnica |
| Buried steps | referência no próprio arquivo tão pesada que encharca os passos abaixo dela: a atenção a esses passos vira cara ou coroa | *progressive disclosure*: empurre a referência para trás de um ponteiro |
- **Relevância x no-op**: 2 checagens separadas; rode as 2, nenhuma implica a outra. Relevância: a linha ainda toca a tarefa? No-op: a linha muda o comportamento? Linha relevante (assunto certo) ainda pode ser no-op (o modelo faria aquilo de qualquer jeito).
