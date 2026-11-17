# IMPLEMENT: implementar ou corrigir 1 check de descoberta e provar no scanner (leia no modo IMPLEMENT, antes de agir)

## 1. Ficha
- Para cada check da tarefa, rode `python3 S/scripts/scan.py --check CHAVE [--issue "TEXTO"]`: sai a ficha (`Check`, `Categoria`, `Critério`, `Guia`, `Status no scan`) e o molde de correção. `--issue` leva o `message` do check no scan; sem ele o campo fica `{issue}`.
- Não sabe a chave: `--check` sem chave lista as 25 com o nome (exit 2).
- Vários checks `fail` de um scan: implemente nesta ordem, do maior impacto para o menor: `robotsTxt` + `sitemap` (nível 1) -> `robotsTxtAiRules` + `contentSignals` (nível 2) -> `markdownNegotiation` + `linkHeaders` (rumo ao nível 3; os 2 pedem servidor ou borda, arquivo estático não basta) -> `mcpServerCard` + `agentSkills` (rumo ao nível 4) -> `oauthDiscovery` + `apiCatalog` (interoperabilidade completa com agentes) -> demais checks `fail`, na ordem do relatório.
- Pronto quando a ficha de cada check da tarefa saiu com exit 0.

## 2. Guia e correção
- Leia só o guia da linha `Guia`; nele, só o bloco que abre com a chave do check e as linhas gerais (rótulo em negrito que não é chave). Implemente o que `Critério`, `Fix` e essas regras pedem.
- Guia, molde e scanner divergem: vale o mais estrito. Cada bloco já traz a forma estrita do seu check.
- Pronto quando cada regra lida no guia tem destino: aplicada | não se aplica: <motivo> (ex.: sem lastro, o site não tem API protegida).

## 3. Prova (após cada correção publicada)
- Repita o scan (passos 1 e 2 de `references/scan.md`; vale só o que saiu com exit 0) e leia em `PASTA/<host>.json` o caminho da linha `Status no scan`: `checks.<categoria>.<chave>.status`.
- Aceite a correção só com o valor `"pass"`. Outro status: tabela Status de `references/scan.md`.
- `llmsTxt` e `llmsFullTxt` não têm status no scanner: faça GET no arquivo publicado e confira que ele é servido como o `Critério` descreve.
- `webBotAuth` é informativo: `neutral` não muda a pontuação | `personalAgentProtocol` é informativo: não muda nível nem pontuação.
- Armadilha (vista na evidência de um scan real): o scanner também aceita `/.well-known/mcp.json` e `/.well-known/mcp/server-cards.json` em `mcpServerCard` e `/.well-known/skills/index.json` em `agentSkills`, logo `"pass"` não prova a forma estrita: confira o caminho publicado contra o bloco do guia.
- Pronto quando cada check da tarefa tem `"pass"` no caminho ou o GET conferido.
