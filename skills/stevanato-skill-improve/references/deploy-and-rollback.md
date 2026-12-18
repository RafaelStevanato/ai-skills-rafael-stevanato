# Entrega e recuperação (leia antes da primeira escrita)
Trate o SHA aprovado, a árvore Git e o identificador do deploy como provas distintas. Nunca publique a árvore local do usuário por inferência.

## Pré-voo
1. Registre `git status --porcelain=v1 -uall`, branch, `git rev-parse HEAD`, upstream e estado do índice. Inspecione os dois diffs sem copiar conteúdo sensível.
   - Confira remoto, branch de produção, proteção, automações por push e comandos da CI. Identifique versão ativa, URL, conta, projeto e mecanismo de rollback.
   - Confirme o destino do push e do deploy. Se o projeto roda localmente, identifique o comando de inicialização e a URL do serviço.
   - Pronto quando o estado original e os limites de publicação estiverem identificados.
2. Use a `main` existente. Em `--dry-run`, apenas leia o estado atual.
   - Se outro checkout já estiver na `main`, localize-o com `git worktree list` e use a raiz dele. Caso contrário, use `git switch main` só se preservar o trabalho local.
   - Registre `BASE` com `git rev-parse HEAD` antes de editar. Use esse SHA para comparação e recuperação, sem criar referências auxiliares.
   - Com edições locais, trabalhe no mesmo diretório. Preserve o índice e inclua só os arquivos e trechos autorizados. Nunca descarte mudanças para limpar a árvore.
   - Se houver edições alheias, valide só o commit da `main` em pasta temporária. Em subshell, exporte `GIT_DIR` absoluto do projeto, `GIT_WORK_TREE` para a pasta vazia e `GIT_INDEX_FILE` para um arquivo novo fora dela.
   - Nesse caso, entre na pasta, execute `git read-tree HEAD` e `git checkout-index -a` e rode ali o gate com as dependências do projeto. Faça o push na raiz original após conferir o SHA.
   - Pronto quando `git branch --show-current` devolver `main` e as mudanças anteriores estiverem identificadas.

### Descoberta de comandos
| Evidência | Como decidir |
|---|---|
| `package.json` | Cruze `packageManager`, lockfile e workspaces. Leia `scripts` e dependências para identificar framework, bundler e runner. Confira scripts `pre` e `post` antes do build. |
| `pyproject.toml`, `requirements*.txt` | Confira ambiente, lockfile, backend de build, configuração de testes, tipos e lint. Use o interpretador do ambiente do projeto. |
| `go.mod`, `Cargo.toml`, `pom.xml`, `gradlew` ou solução .NET | Localize módulos, versão do compilador, wrappers e perfis usados pela CI. Preserve o alvo de produção. |
| Outra stack ou vários serviços | Parta dos jobs de CI, comandos do repositório e imagens de build. Siga o encadeamento até cada serviço e separe validação de publicação. |

## 3. Execute uma alteração atômica por vez
- Execute as ondas na ordem planejada. Preserve contratos públicos e dados. Não apague dados de produção, exponha segredos ou execute migrações destrutivas.
- Inclua o teste do contrato no mesmo lote. Rode a prova focal, confira o diff e prepare o commit pelo protocolo de entrega.
- Nas fases 3 a 5, valide cada onda antes de avançar. Em falha, compare com a base, diagnostique a causa e faça até 3 tentativas de correção com a mesma prova.
- Se persistir, desfaça só a alteração responsável, revalide e continue com as independentes.
- Corrija a causa de falhas do projeto no escopo. Trate avisos de estilo e de tamanho recomendado como diagnóstico e mantenha as provas funcionais.
- Pronto quando cada mudança retida tiver ganho, diff e prova, e cada recuo tiver causa e resultado.
## 4. Verifique a interface
- Execute `references/audit-ui-desktop-mobile.md` se a interface ou o efeito visual estiver no escopo.
- Pronto quando cada rota e viewport tiver resultado ou limitação explícita.
## 5. Valide o lote
- Execute o Gate do lote abaixo com `scripts/verify_gate.sh`. Repita as métricas no mesmo alvo e nas mesmas condições do baseline.
- Pronto quando os testes obrigatórios, a verificação de segredos e o build aplicável passarem no mesmo SHA. Explique o delta.
## 6. Entregue
- Siga Publicação abaixo só se restar diff útil verificado.
- Pronto quando o último estado remoto autorizado estiver confirmado ou o bloqueio, a falha ou a recuperação tiver evidência.

## Commit atômico e recuo
1. Prepare apenas os caminhos da alteração com `git add --`. Confira `git diff --cached --check`, nomes, conteúdo e arquivos binários.
   - Rode `bash "$S/scripts/verify_gate.sh" --scan` antes de cada commit. Use-o também como verificação local de pré-commit sob demanda, sem instalar hooks permanentes.
   - O scan procura padrões de credenciais, chaves privadas e arquivos sensíveis no índice. Execute também o scanner de segredos da CI quando configurado.
   - Com mudanças alheias já no índice, use um índice temporário iniciado em `HEAD` para preparar e verificar só os trechos da rodada. Preserve o índice original e sincronize nele apenas os trechos publicados.
2. Faça um commit por mudança, com Conventional Commits ou padrão do projeto. Registre o SHA, a prova e a relação com a onda.
   - Se uma correção falhar antes do commit, retire só seus hunks do índice e desfaça apenas esses hunks.
   - Após commit, use `git revert --no-edit` só no SHA da alteração responsável. Nunca envie um histórico que contenha segredos, mesmo após revertê-los.
   - Pronto quando a série contiver apenas mudanças comprovadas, sem arquivos alheios ou segredos em qualquer revisão.

## Gate do lote
1. Derive os comandos do manifesto e da CI para a stack detectada. Use o lockfile e o gerenciador declarado, sem baixar ferramentas por conveniência.
   - Para monorepo, use o runner da raiz ou repita as etapas por pacote com os argumentos de workspace da casa.
   - Use formatter em modo de checagem, lint, tipos estritos, testes unitários, integração, E2E e build limpo de produção, nessa ordem.
   - Repita a opção de etapa para vários comandos. Passe os argumentos separados, sem `eval`. Para etapa inexistente use `N/A "motivo"`. Ferramenta ausente para etapa exigida é falha.
   - Use `--docs "$ALVO"` no modo completo, em IA, docs, pasta ou alteração de instrução. Use `--no-docs` só fora desses casos.
   - Passe `--bundle CAMINHO LIMITE_EM_BYTES` quando houver artefato mensurável. Use o limite do projeto ou os bytes do baseline. Omita a opção se não houver bundle.
   - Pronto quando toda etapa tiver comando revisado ou ausência comprovada e a saída antiga de build estiver isolada.
2. Rode na raiz com índice limpo. Adapte o exemplo ao projeto, preservando a ordem das opções.
   ```bash
   bash "$S/scripts/verify_gate.sh" --base "$BASE" --docs "$ALVO" --bundle dist "$BYTES_ANTES" \
     --lint npm run format:check --lint npm run lint --typecheck npm run typecheck \
     --test npm test --test npm run test:integration --test npm run test:e2e --build npm run build
   ```
   - Exija saída 0 e a linha `gate: OK`. Compare o SHA e a árvore impressos com `git rev-parse HEAD HEAD^{tree}` e confira `git status --porcelain` vazio.
   - O gate examina cada commit desde `BASE` e o índice. Qualquer mudança posterior invalida o resultado. Repita a validação na nova revisão.
   - Para medir o delta use `git diff --name-status "$BASE" HEAD` e o JSON final. Passe a última medida `build_segundos` a `--build-seconds` e mantenha o mesmo caminho de bundle.
   - Pronto quando os artefatos corresponderem ao SHA aprovado e os limites de tamanho e qualidade estiverem satisfeitos.

### Armadilhas verificadas
- Na instalação, rode `python3 -B "$S/scripts/test_improve.py"`. Exija `ok 1` no repositório temporário sem remoto.
- O ensaio insere um marcador e o remove em 2 commits. Examinar só o diff final perde a ocorrência. Passe sempre o SHA anterior à rodada em `--base`.
- O ensaio de build devolve 7. Preserve esse código ao capturar logs e use `set -euo pipefail` em pipelines Bash.

## Publicação
1. Confirme a ponta remota com `git ls-remote`. Exija a mesma base aprovada, autenticação válida, destino autorizado e avanço direto.
   - Em `--no-deploy`, faça push apenas quando a `main` não acionar produção. Se o push publicar, mantenha o commit local.
   - Respeite as proteções do remoto. Se a ponta avançar, integre as mudanças sem perder trabalho e valide o novo SHA antes de repetir o push.
   - Registre a versão anterior quando disponível. Se o serviço estiver parado, preserve os artefatos e os dados necessários para restaurar o estado inicial.
   - Execute `git push "$REMOTO" "${SHA}:refs/heads/main"` sem força. Confira o SHA com `git ls-remote "$REMOTO" refs/heads/main`.
   - Pronto quando a referência remota tiver o SHA verificado ou o relatório registrar o bloqueio.
2. Acompanhe o pipeline do SHA até o estado terminal. Se o push já disparou entrega, não dispare outra.
   - Localize o provedor por workflows, arquivos de projeto e scripts. Identifique Vercel, Cloudflare, Fly.io, Railway, Netlify, GitHub Actions, Docker ou pipeline próprio.
   - Em deploy manual, use o mecanismo configurado, como `vercel --prod`, `wrangler deploy`, `fly deploy`, `gh workflow run` ou script `deploy`, só após confirmar ambiente e versão.
   - Para serviço local, use o comando do projeto e confira a API e os hashes dos artefatos servidos. Preserve os agendamentos e não publique conteúdo de usuários durante o teste.
   - Em biblioteca sem produção configurada, encerre no push verificado. Se a publicação falhar, passe direto à recuperação.
   - Pronto quando a plataforma confirmar que a versão ativa corresponde ao SHA esperado.
3. Meça status e tempo da URL final com `curl -fsSL --max-time 20 -o /dev/null -w '%{http_code} %{time_total}' "$URL"`.
   - Confirme HTTP 200, marcador do conteúdo ou contrato da API, assets principais e fluxo crítico somente de leitura. Verifique erros 5xx e tela vazia no navegador quando aplicável.
   - Pronto quando a versão correta responder dentro do orçamento do projeto e o fluxo funcionar. Em falha, inicie a recuperação imediatamente.

## Recuperação
1. Confira a versão ativa. Se a anterior continuar saudável, preserve-a. Se outra publicação tiver assumido, não a sobrescreva.
   - Se a versão defeituosa desta rodada estiver ativa, restaure o deploy saudável anterior pelo mecanismo do provedor.
   - Sem recuperação pelo provedor, restaure os artefatos anteriores ou republique `BASE` se coincidir com a versão saudável registrada. Em fluxo Git, reverta só commits da rodada em ordem inversa e valide antes do push corretivo.
   - Pronto quando a versão saudável estiver ativa ou houver bloqueio explícito com identificador e causa.
2. Repita o smoke test na versão restaurada. Preserve evidências e referência de recuperação. Não use push forçado, reset destrutivo ou reversão de dados.
   - Pronto quando houver prova de recuperação ou alerta de incidente ainda aberto, com causa confirmada ou hipótese identificada.
