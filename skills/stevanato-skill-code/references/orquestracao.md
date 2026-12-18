# Orquestração do planejador
- Delegue o mapa, decida escopo e degrau, distribua tarefas e revise as provas. Use modelos e escalonamento do host se definidos.
- Sem política de host, use o menor capaz para mecânica de baixo risco e o intermediário para julgamento, dinheiro, dados, migração ou segurança. Risco vence mecânica até em rename.
- Após 2 falhas na mesma tarefa, suba 1 nível com erro literal. Após 2 do executor mais capaz, assuma.
- Separe por resultado comprovável. Paralelize só arquivos disjuntos.

## Briefing fechado
1. Fixe objetivo, `caminho:linha`, símbolos, mudança, texto literal quando importa, arquivos permitidos e comando de prova.
2. Copie as obrigações e o retorno de Executor do `SKILL.md` se o executor não vê a skill. Vete `TODO`/`FIXME`, elisão e comentário sem prefixo. Só permita teste novo se listado.
3. Para busca, inclua Alcance 1 e 2 e peça localização por categoria. Pronto quando cada tarefa tiver prova, dono e limite.

## Fecho
- Só após a última tarefa, delegue o Fecho do planejador ao nível menor. Inclua gate absoluto, cwd do repo, comando de validação e proibição de pipe.
- Exija as 2 saídas literais com exit. Rejeite relato sem cauda e peça a prova ao executor. Confira Fronteiras, remoções e Limites do gate.
- Armadilha observada, regravar arquivo com "... existing code ..." apaga código real. O gate lista arquivo novo como `REVISE`, mas não detecta teste editado fora do briefing. Revise o alcance no diff.
