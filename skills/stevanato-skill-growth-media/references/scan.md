# SCAN
## 1. Domínio
- Envie ao scanner externo `isitagentready.com` apenas URLs públicas dos domínios fornecidos pelo usuário.
- Remova dados privados do caminho, da consulta e do fragmento antes do envio.
- Corrija os alvos indicados pela posição se o script recusar o lote com `exit 2` por credenciais, domínio ou porta inválida.

## 2. Scan
- Rode `python3 "S/scripts/scan.py" https://DOMINIO/ --dir "PASTA"` com todas as URLs no mesmo lote. Guarde `PASTA/<host>.json` cru e `PASTA/<host>.md`. Sem `--dir` sai só o relatório no stdout.
- O script grava cada alvo ao chegar, espera 2 s entre requisições e usa `timeout=90`. Em scan por URL, exit 1 apaga o par antigo do alvo que falhou. Repita só o alvo afetado.
- MCP conectado ou pedido de markdown da API (`--agent`) -> leia Transporte antes de rodar. Exit 2, aviso ou resposta inesperada -> leia Contrato.
- Pronto quando o script sai com exit 0 e há 1 relatório por alvo.

## 3. Prova
- Entregue o relatório integral em inglês gerado pelo script, no caminho pedido. Nunca monte, edite ou substitua por resumo. Ponha a Prova na mensagem, nunca no arquivo.
- Exija exit 0 sem `AVISO contrato`. Com `--dir`, o script relê o relatório e confere 5 categorias em `{passed}/{total}`, `## Next Level` e 1 prompt por `fail` ou `neutral`.
- Sem `--dir`, confira também esses itens. Compare `grep -cE '^- (❌|⬜) '` e `grep -c '^#### '` na saída salva. O formato `--agent` tem contrato próprio.
- Se a tarefa inclui corrigir, leve só os `fail` a `references/implement.md`. Diante de `unableToCheck`, siga Status antes de corrigir.

## Transporte
- MCP `https://isitagentready.com/mcp` conectado (Streamable HTTP) -> chame `scan_site` com `{"url": "https://DOMINIO"}`.
- Salve só o objeto JSON com `checks` na raiz. Markdown ou envelope `{"content": [...]}` causaram exit 1. Rode `python3 "S/scripts/scan.py" --json "ARQUIVO" --dir "PASTA"` sem rede.
- Só sob pedido de markdown direto da API, use `--agent`. Prove a entrega sem alteração (`PASTA/<host>.agent.md` com `--dir`), com `Score: <n>/5 (<levelName>)` e cada falha com descrição e correção ou a confirmação de que todos passam.

## Níveis
| `level` | `levelName` | Requisito |
|---|---|---|
| 0 | `Not Ready` | menos de 2 de `robotsTxt`, `sitemap`, `linkHeaders` |
| 1 | `Basic Web Presence` | 2 de 3 de cima |
| 2 | `Bot-Aware` | nível 1 + `robotsTxtAiRules` e `contentSignals` |
| 3 | `Agent-Readable` | nível 2 + `markdownNegotiation` |
| 4 | `Agent-Integrated` | nível 3 + 1 de 4, `mcpServerCard`, `a2aAgentCard`, `agentSkills` ou `apiCatalog` |
| 5 | `Agent-Native` | nível 4 + 2 de 3, `webBotAuth`, todas as integrações, metadados de auth (OAuth ou `authMd`) |

## Status
- `neutral` é informativo ou não aplicável. Há prompt, sem correção exigida.
- `unableToCheck` indica falha de rede ou versão principal sem suporte. Sem ícone ou prompt, consulte a evidência disponível e refaça o scan antes de qualquer correção.

## Contrato
- `POST https://isitagentready.com/api/scan` com `Content-Type: application/json`. A Cloudflare exige `User-Agent` inteiro, `Referer` e `Origin` em toda requisição (valores em `scripts/scan.py`).
- Corpo com `url` HTTP ou HTTPS obrigatória. Opcionais, `enabledChecks` (23 por padrão ou `--checks c1,c2`) e `format` (`"json"` por padrão, `"format": "agent"` com `--agent`).
- Exit `1` por rede, HTTP ou JSON inválido em pelo menos 1 alvo. Os demais seguem. Exit `2` por uso.
- `AVISO contrato: ...` no stderr não altera o exit. Confira categoria, check ou status novo, chave sem resposta, campo ausente ou relatório divergente em `https://isitagentready.com/llms-full.txt` e relate o aviso junto do relatório.
- Leia `evidence` e `details` no JSON salvo. Para a estrutura, busque o campo com `grep -n` em `assets/scan-exemplo.json`, nunca leia o arquivo inteiro.
- 23 checks em `checks`, por categoria (4 + 1 + 3 + 10 + 5), cada um com `status` e `message`. Para `isCommerce` e `commerceSignals`, leia `references/guia-comercio.md`.
- O script imprime `<host>: Level <n> - <levelName> | <caminho do .md>`. O cabeçalho traz domínio, `level` (0 a 5), `levelName`, `scannedAt` e `https://isitagentready.com/{domain}`.
- Ordem do relatório em `scripts/scan.py`, função `relatorio`. A API só fornece o prompt de `nextLevel`. O script gera os outros com `#### <ícone do status> <nome>` (`Goal`, `Issue`, `Fix`, `Skill` exceto `ap2`, `Docs`).
- Para o próximo nível, consulte `nextLevel.target`, `nextLevel.name` e `nextLevel.requirements[].description`.
