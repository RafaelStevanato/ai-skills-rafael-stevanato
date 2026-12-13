# Entrega e recuperação (leia antes da primeira escrita)
Trate o SHA aprovado, a árvore Git e o identificador do deploy como provas distintas. Nunca publique a árvore local do usuário por inferência.

## Pré-voo
1. Registre `git status --porcelain=v1 -uall`, branch, `git rev-parse HEAD`, upstream e estado do índice. Inspecione os dois diffs sem copiar conteúdo sensível.
   - Confira remoto, branch de produção, proteção, automações por push e comandos da CI. Identifique versão ativa, URL, conta, projeto e mecanismo de rollback.
   - Se faltar Git, HEAD ou isolamento seguro, limite-se à auditoria. Sem destino confiável, prossiga localmente e bloqueie a operação externa.
   - Pronto quando o estado original e os limites de publicação estiverem identificados.
2. Defina `BASE` como o SHA inicial e `ID` como timestamp UTC único. Crie `git tag "pre-improve/$ID" "$BASE"` e confira o SHA da tag.
   - Em árvore suja, crie `git worktree add -b "improve/$ID" "$TEMPORARIO" "$BASE"` em caminho novo fora do projeto. Redefina `R` e trabalhe ali.
   - Preserve índice, arquivos novos e edições originais. Se a correção depender de trabalho não commitado, registre o conflito e isole as ondas independentes.
   - Em árvore limpa, use uma branch local de trabalho a partir de `BASE`. Não misture commits anteriores ainda não publicados com a rodada.
   - Pronto quando o snapshot resolver para `BASE` e o alvo de escrita estiver limpo e isolado do trabalho anterior.

### Descoberta de comandos
| Evidência | Como decidir |
|---|---|
| `package.json` | Cruze `packageManager`, lockfile e workspaces. Leia `scripts` e dependências para identificar framework, bundler e runner. Confira scripts `pre` e `post` antes do build. |
| `pyproject.toml`, `requirements*.txt` | Confira ambiente, lockfile, backend de build, configuração de testes, tipos e lint. Use o interpretador do ambiente do projeto. |
| `go.mod`, `Cargo.toml`, `pom.xml`, `gradlew` ou solução .NET | Localize módulos, versão do compilador, wrappers e perfis usados pela CI. Preserve o alvo de produção. |
| Outra stack ou vários serviços | Parta dos jobs de CI, comandos do repositório e imagens de build. Siga o encadeamento até cada serviço e separe validação de publicação. |

## Commit atômico e recuo
1. Prepare apenas os caminhos da alteração com `git add --`. Confira `git diff --cached --check`, nomes, conteúdo e arquivos binários.
   - Rode `bash "$S/scripts/verify_gate.sh" --scan` antes de cada commit. Use-o também como verificação local de pré-commit sob demanda, sem instalar hooks permanentes.
   - O scan procura padrões de credenciais, chaves privadas e arquivos sensíveis no índice. Execute também o scanner de segredos da CI quando configurado.
   - Pronto quando só o patch revisado estiver no índice e todos os scanners passarem.
2. Faça um commit por mudança, com Conventional Commits ou padrão do projeto. Registre o SHA, a prova e a relação com a onda.
   - Se uma correção falhar antes do commit, retire só seus hunks do índice e desfaça apenas esses hunks.
   - Após commit, use `git revert --no-edit` no SHA isolado. Se houver segredo no histórico, não envie nem o revert. Reconstrua a série limpa em branch nova desde `BASE`.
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
   - Em `--no-deploy`, use uma branch sem gatilho de produção. Se nenhuma for comprovadamente segura, encerre no commit local.
   - Com proteção, siga o fluxo autorizado de branch e PR. Respeite revisões, checks e aprovações externas. Registre o estado pendente se não puder avançar.
   - Antes de qualquer gatilho de produção, exija versão anterior saudável identificada e caminho de recuperação autorizado.
   - Use `git push "$REMOTO" "$SHA:refs/heads/$BRANCH"` sem força e sem enviar tags de backup. Confira o SHA remoto.
   - Pronto quando a referência remota tiver o SHA verificado ou o relatório registrar o bloqueio.
2. Acompanhe o pipeline do SHA até o estado terminal. Se o push já disparou entrega, não dispare outra.
   - Localize o provedor por workflows, arquivos de projeto e scripts. Identifique Vercel, Cloudflare, Fly.io, Railway, Netlify, GitHub Actions, Docker ou pipeline próprio.
   - Em deploy manual, use o mecanismo configurado, como `vercel --prod`, `wrangler deploy`, `fly deploy`, `gh workflow run` ou script `deploy`, só após confirmar ambiente e versão.
   - Em biblioteca sem produção configurada, encerre no push verificado. Se a publicação falhar, passe direto à recuperação.
   - Pronto quando a plataforma confirmar que a versão ativa corresponde ao SHA esperado.
3. Meça status e tempo da URL final com `curl -fsSL --max-time 20 -o /dev/null -w '%{http_code} %{time_total}' "$URL"`.
   - Confirme HTTP 200, marcador do conteúdo ou contrato da API, assets principais e fluxo crítico somente de leitura. Verifique erros 5xx e tela vazia no navegador quando aplicável.
   - Pronto quando a versão correta responder dentro do orçamento do projeto e o fluxo funcionar. Em falha, inicie a recuperação imediatamente.

## Recuperação
1. Confira a versão ativa. Se a anterior continuar saudável, preserve-a. Se outra publicação tiver assumido, não a sobrescreva.
   - Se a versão defeituosa desta rodada estiver ativa, restaure o deploy saudável anterior pelo mecanismo do provedor.
   - Na falta dele, só republique o snapshot `pre-improve/<timestamp>` se coincidir com a produção saudável registrada. Em fluxo Git, reverta apenas commits da rodada em ordem inversa e valide antes do push corretivo.
   - Pronto quando a versão saudável estiver ativa ou houver bloqueio explícito com identificador e causa.
2. Repita o smoke test na versão restaurada. Preserve evidências e referência de recuperação. Não use push forçado, reset destrutivo ou reversão de dados.
   - Pronto quando houver prova de recuperação ou alerta de incidente ainda aberto, com causa confirmada ou hipótese identificada.
