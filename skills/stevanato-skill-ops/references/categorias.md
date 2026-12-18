# Categorias de skill: 9 slugs e árvore de decisão (leia no passo 3 de AVALIAR e no passo 2 de CRIAR)
Dê à skill exatamente 1 categoria: faça as perguntas na ordem da tabela; se ela cabe em mais de 1, escolha a da **ação primária**: o que o usuário recebe ao invocar a skill.
Copie o slug byte a byte.
| # | Pergunta | Slug | Sinais |
|---|---|---|--- |
| 1 | Ensina sobretudo a **chamar uma API, CLI ou SDK**? | `library-and-api-reference` | docs de endpoint de API, referência de comandos de CLI, exemplos de código, padrões "como chamar X" |
| 2 | **Verifica** que algo funciona (teste, asserção, validação)? | `product-verification` | scripts de teste, padrões de asserção, fluxos Playwright/Cypress, instruções "verifique que X" |
| 3 | **Consulta dado** de monitoramento, analytics ou banco de dados? | `data-fetching-and-analysis` | consultas a banco, referências a dashboard, schemas de métrica/evento, padrões "como achar X nos nossos dados" |
| 4 | **Automatiza um processo repetitivo do time** (standup, relatório, ticket)? | `business-process-automation` | padrões "faça isto toda semana/todo dia", agrega de várias fontes, posta em Slack/canais, formata saída estruturada. Grave os resultados em log para consistência |
| 5 | **Gera código ou arquivo novo** a partir de templates? | `code-scaffolding-and-templates` | templates, geradores "novo X", estruturas de boilerplate, arquivos de asset para copiar |
| 6 | **Revisa, faz lint ou impõe qualidade** em código existente? | `code-quality-and-review` | regras de estilo, checklists de revisão, padrões de lint, lógica "rejeite se X", padrões de revisão adversarial |
| 7 | **Faz build, deploy ou entrega** de código em ambientes? | `ci-cd-and-deployment` | comandos de deploy, pipelines de build, gestão de PR, lógica de rollout/rollback, configs de ambiente |
| 8 | **Diagnostica problema**, do sintoma ao achado estruturado? | `runbooks` | fluxos sintoma -> ferramenta -> diagnóstico, árvores de decisão "se vir X, confira Y", moldes de relatório |
| 9 | Faz **manutenção ou limpeza de infraestrutura** com travas de segurança? | `infrastructure-operations` | detecção de limpeza/órfãos, investigação de custo, aprovação de dependência, confirmação antes de ação destrutiva |
