# Contexto, ergonomia e instruções (leia nas ondas de IA ou documentos)
Aplique só as linhas do eixo selecionado. Use uma tarefa real do módulo para medir o custo de localizar a regra e validar a edição.
Se `N1` estiver limpo, escale `N2`/`N3` (`references/deep-discovery.md`): meça quantas leituras um agente novo gasta para achar fonte canônica e prova, e pode docs ou ruído acumulados em vez de acrescentar prosa.

| Eixo | Prova e ação |
|---|---|
| Contexto de busca | Busque o contrato principal com `rg` e conte resultados gerados, duplicados ou obsoletos. Compare a mesma consulta após a mudança. |
| Exclusões | Identifique o consumidor de `.aiignore`, `.cursorignore` ou `.claudeignore` antes de alterar o arquivo correspondente. Exclua do contexto automático builds, caches, binários, fixtures gerados e lockfiles grandes que causam ruído. |
| Limite do Git | Preserve o rastreamento de lockfiles e fixtures usados em testes. Reserve `.gitignore` para artefatos realmente locais. Verifique o efeito com `git check-ignore -v` e a busca do indexador. |
| Ruído | Remova logs de depuração e comentários que repetem a sintaxe. Preserve evidência de auditoria, motivos, invariantes, licenças e diretivas de ferramentas. |
| Localização | Siga o fluxo da rota ao schema, tipos, constantes, implementação e teste. Torne a fonte canônica fácil de achar. Remova ciclos de barrels sem quebrar imports públicos. |
| Geração | Localize o gerador e o comando de regeneração. Corrija a fonte e confira a saída reproduzível. Separe artefatos gerados de arquivos editáveis. |
| Feedback | Reuse o comando mais curto da CI em `package.json`, `Makefile` ou `justfile`. Exponha `check` só se faltar entrada única para verificações já existentes. Exija execução não interativa e saída diferente de zero na falha. |
| Diagnóstico | Faça schemas e mensagens apontarem campo, formato esperado e próximo passo. Teste com entrada recusada e confirme que a saída omite valores sensíveis. |

## Documentos de instrução
1. Rode `python3 -B "$S/scripts/check_doc_budget.py" "$ALVO"` antes da reescrita.
   - Confira `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `COPILOT.md`, `SKILL.md`, instruções do Copilot, `.cursor/rules/*` e cada `README.md` operacional.
   - Passe o caminho de um `.md` para verificar esse arquivo mesmo que o nome ou as seções escapem à busca por pasta.
   - Pronto quando cada documento do escopo tiver dono, finalidade, contagem e comandos validados ou pendentes.
2. Preserve o domínio, a stack, os comandos exatos, o mapa de arquitetura e as restrições específicas do projeto.
   - Aponte para `docs/` com condição de leitura quando o detalhe servir a uma só tarefa. Confira o caminho relativo e a regra de precedência do agente.
   - Centralize cada regra em uma fonte. Substitua duplicatas por ponteiros e mantenha no arquivo consumidor só as instruções específicas dele.
   - Pronto quando cada regra original tiver destino e cada comando levar ao alvo correto sem reproduzir diretrizes globais.
3. Mantenha cada instrução em até 99 linhas físicas, incluindo cabeçalho e última linha sem quebra final.
   - Preserve documentos curtos. Não acrescente texto só para atingir uma contagem. Corrija documentos vazios e distribua guias longos em referências sob demanda.
   - Pronto quando o script retornar 0 em todos os alvos. Saída 1 indica contagem inválida e 2 indica erro de leitura ou uso.

## Limite da descoberta
- No Git, os scripts inspecionam arquivos rastreados e novos não ignorados. Passe um arquivo ignorado explicitamente para medi-lo.
- Fora do Git, confira as exclusões de cache e build em `check_doc_budget.py`. Audite submódulos como repositórios separados só se incluídos no escopo.
- Não siga links para editar instruções externas. Registre destinos não verificados.
