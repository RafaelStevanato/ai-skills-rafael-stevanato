# Código e contratos (leia antes de auditar código ou alterar comportamento)
Use a tabela por pacote. Vincule cada remoção a uma busca reproduzível e cada risco a um contrato observável.
Se `N1` estiver limpo, escale `N2`/`N3` (`references/deep-discovery.md`): trace fluxos reais buscando falhas parciais, idempotência/timeouts ausentes, invariantes sem tipo e simplificações que apagam camadas inteiras.

| Sinal | Investigação e decisão |
|---|---|
| Arquivo órfão, import duplicado ou export sem uso | Busque símbolo e caminho em consumidores, testes, exemplos e configuração. Confira registro dinâmico, rotas por convenção, reflexão e API publicada antes de cortar. |
| Flag antiga | Consulte valores padrão, CI, matriz de ambientes e comportamento no desligamento. Preserve a alternativa se algum consumidor ainda depender dela. |
| Dependência candidata | Confira imports, comandos, plugins, geração de código, pares e workspaces. Remova pelo gerenciador do lockfile no pacote correto e confira mudanças transitivas. |
| Arquivo acima de 300 linhas | Localize as funções com mais decisões, aninhamento e motivos diferentes de mudança. Extraia só uma fronteira coesa com entradas e saídas conhecidas. |
| Camadas, wrappers e cópias | Remova delegação sem decisão. Una regras que mudam juntas. Preserve diferenças de autorização, erro, concorrência e efeito colateral. |
| `any`, cast ou entrada externa | Rastreie a entrada até o primeiro efeito. Valide formato, tamanho e autorização na fronteira. Preserve a resposta de erro do contrato. |
| XSS, injeção, auth, headers ou credencial | Fonte única em `references/audit-security.md`. Em `--scope=code`, corrija se tocado pela mudança ou registre o risco no relato. |
| Erro silencioso, corrida ou vazamento | Rastreie falha, cancelamento, repetição e resposta fora de ordem. Garanta liberação de conexão, timer e listener no encerramento. |
| N+1, renderização repetida ou asset pesado | Reproduza com a mesma entrada. Conte consultas, renders, bytes e latência antes e depois. Rejeite o ganho que quebre cache, ordenação ou acessibilidade. |
| API, rota, evento ou dado persistido | Compare assinatura, status, cabeçalhos, schema, efeitos e leitores antigos. Mantenha retrocompatibilidade e migrações aditivas, idempotentes e reversíveis. |

## Prova do contrato
1. Localize o teste mais próximo pelo consumidor público. Pronto quando houver entrada realista e resultado externo esperado para cada comportamento afetado.
2. Reproduza o defeito antes da correção. Em refatoração, fixe o comportamento atual com uma asserção se faltar cobertura. Pronto quando a prova distinguir a regressão sem depender da implementação.
3. Exercite o fluxo alterado pelo runner do projeto. Inclua rejeição de entrada ou repetição se isso proteger dados ou dinheiro. Pronto quando o teste focal passar e a diferença relevante estiver medida.

## Leitura das métricas
- Conte como LOC as linhas físicas não vazias das extensões de código reconhecidas, inclusive comentários. Compare arquivos extensos pelo total de linhas físicas.
- Use a estimativa de complexidade da AST Python para triagem. Consulte o analisador da stack para funções individuais e outras linguagens.
- Trate `candidatas_sem_uso` como hipóteses no alvo. O script cruza referências estáticas de JavaScript, TypeScript e Python no conjunto analisado.
- Confira `package.json`, `pyproject.toml` (`tomllib` no Python 3.11+) e `manifestos_indisponiveis`. Meça outras stacks pelos comandos nativos.
- Em monorepo, repita o levantamento por pacote para separar usos de pacotes vizinhos. Não corte dependência apenas porque o nome da distribuição difere do import.
