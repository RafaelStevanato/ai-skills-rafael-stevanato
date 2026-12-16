# SCAN: auditar domínio no scanner e entregar o relatório (leia no modo SCAN, antes de agir, e para interpretar o status ou o nível de um scan)

## 1. Domínio
- Envie ao scanner externo `isitagentready.com` apenas URLs públicas dos domínios fornecidos pelo usuário.
- Remova dados privados do caminho, da consulta e do fragmento antes do envio.
- Corrija os alvos indicados pela posição se o script recusar o lote com `exit 2` por credenciais, domínio ou porta inválida.

## 2. Scan
- Rode `python3 "S/scripts/scan.py" https://DOMINIO/ --dir "PASTA"` para salvar a resposta em `PASTA/<host>.json` e o relatório em `PASTA/<host>.md`.
- Confira a linha `<host>: Level <n> - <levelName> | <caminho do .md>`. Omita `--dir` para imprimir o relatório sem salvar arquivos.
- Vários domínios: passe todas as URLs no mesmo comando. O script espera 2 s entre requisições, usa `timeout=90` em cada uma e grava cada resposta ao chegar: nada se perde se o lote parar no meio.
- Entrega padrão: o relatório do passo 3 | `--agent` (Contrato) só quando o usuário quer o markdown da própria API para passar direto a um LLM.
- Se a sessão usar o servidor MCP `https://isitagentready.com/mcp` (Streamable HTTP), chame `scan_site` com `{"url": "https://DOMINIO"}`.
- Salve só o objeto JSON com `checks` na raiz, fora do envelope `{"content": [...]}` da ferramenta.
- Rode `python3 "S/scripts/scan.py" --json "ARQUIVO" --dir "PASTA"` para gerar o mesmo relatório sem rede.
- Armadilha (vista em ensaio): arquivo com o envelope da ferramenta ou com markdown sai com exit 1.
- Pronto quando o script saiu com exit 0 e existe 1 relatório por alvo (exit 1 apaga o par antigo do alvo que falhou: repita só ele).

## 3. Relatório e entrega
- O relatório é a saída do script, em inglês: nunca monte nem edite à mão. A API só devolve o prompt de `nextLevel`; o script monta os demais com os moldes de correção.
- Seções, nesta ordem: cabeçalho (domínio, `level`, `levelName`, `scannedAt`, link `https://isitagentready.com/{domain}`) | `## Summary` (placar por categoria) | `## Details` (por check: ícone do status, nome, `message`) | `## 🔧 How to Implement - Agent Prompts` | `## Next Level` (`nextLevel.target`, `nextLevel.name`, `nextLevel.requirements[].description`).
- Cada prompt (título `#### <ícone do status> <nome>`) serve para colar em um agente de código e traz `Goal`, `Issue` (o `message` do check), `Fix`, `Skill` (URL remota com o detalhe; `ap2` não tem) e `Docs`.
- Entregue o relatório inteiro; salve no caminho que o usuário pedir. A Prova vai na mensagem de entrega, nunca dentro do `.md` do script.
- Pronto quando a seção Prova passa e o texto entregue é o do script, sem corte e sem resumo no lugar dele.

## Níveis
| `level` | `levelName` | Requisito |
|---|---|---|
| 0 | `Not Ready` | menos de 2 de: `robotsTxt`, `sitemap`, `linkHeaders` |
| 1 | `Basic Web Presence` | 2 de 3: `robotsTxt`, `sitemap`, `linkHeaders` |
| 2 | `Bot-Aware` | nível 1 + os 2: `robotsTxtAiRules` e `contentSignals` |
| 3 | `Agent-Readable` | nível 2 + `markdownNegotiation` |
| 4 | `Agent-Integrated` | nível 3 + 1 de 4: `mcpServerCard`, `a2aAgentCard`, `agentSkills`, `apiCatalog` |
| 5 | `Agent-Native` | nível 4 + 2 de 3: `webBotAuth`, todas as integrações, metadados de auth (OAuth ou `authMd`) |

## Status
| `status` | Ícone | Significado | Ação |
|---|---|---|---|
| `pass` | ✅ | o check passou | nenhuma |
| `fail` | ❌ | ação necessária | corrigir; o relatório traz 1 prompt |
| `neutral` | ⬜ | não se aplica ou é informativo | nenhuma exigida; o relatório traz 1 prompt |
| `unableToCheck` | nenhum definido (em Details sai `` `unableToCheck` `` no lugar do ícone) | falha de rede ou versão principal sem suporte; a evidência de descoberta disponível fica na resposta | re-scan antes de qualquer correção; o relatório não traz prompt |

## Contrato (API do scanner e `scan.py`; leia para interpretar a resposta, o exit ou um `AVISO contrato`)
- Requisição: `POST https://isitagentready.com/api/scan` com `Content-Type: application/json` e os headers `User-Agent`, `Referer` e `Origin`: a proteção da Cloudflare exige os 3 em toda requisição, com o `User-Agent` inteiro (valores em `scripts/scan.py`).
- Corpo: `url` (obrigatório; URL HTTP ou HTTPS válida) | `enabledChecks` (todo check é opcional: o script envia os 23 e `--checks c1,c2` envia só os listados) | `format` (opcional: `"json"`, o padrão, devolve dado estruturado; `"agent"` devolve markdown).
- `--agent` envia `"format": "agent"` e devolve o markdown da API sem tocar (com `--dir`: `PASTA/<host>.agent.md`): a nota atual do site (linha `Score: <n>/5 (<levelName>)`) e cada check que falhou com descrição e instrução de correção, ou a confirmação de que todos passam.
- Resposta: `level` (inteiro de 0 a 5, prontidão geral) | `levelName` | `checks` (5 categorias; cada check com `status` e `message`) | `nextLevel` (o que o próximo nível exige) | `isCommerce` e `commerceSignals` (detecção de e-commerce; a regra de pontuação está em `references/guia-comercio.md`).
- Campo que o relatório não mostra (`evidence`, `details`): leia em `PASTA/<host>.json`; a estrutura completa está em `assets/scan-exemplo.json` (resposta real de 1083 linhas: busque o campo com `grep -n`, nunca leia o arquivo inteiro).
- 23 checks pontuados = 4 + 1 + 3 + 10 + 5, na ordem `discoverability`, `contentAccessibility`, `botAccessControl`, `discovery`, `commerce`.
- Exit: `0` | `1` = rede, HTTP ou JSON inválido em pelo menos 1 alvo (os demais seguem) | `2` = uso.
- `AVISO contrato: ...` no stderr = a resposta fugiu de `assets/checks.json` (categoria, check ou status novo; chave habilitada sem resposta; campo ausente): o conjunto de checks do scanner muda entre versões. O exit não muda. Confira em `https://isitagentready.com/llms-full.txt` e relate o aviso junto do relatório.

## Endpoints do próprio scanner (base `https://isitagentready.com`)
| Endpoint | Conteúdo |
|---|---|
| `/llms-full.txt` | documentação completa: referência canônica dos 23 checks, dos critérios de pass e do sistema de níveis (leia quando o contrato mudar) |
| `/mcp` | servidor MCP Streamable HTTP com a ferramenta `scan_site` |

## Prova
- `scan.py` saiu com exit 0 e sem linha `AVISO contrato`.
- O relatório traz as 5 categorias em `{passed}/{total}` e o bloco `## Next Level`.
- O relatório traz 1 prompt por check `fail` ou `neutral`: em `PASTA/<host>.md`, `grep -cE '^- (❌|⬜) '` e `grep -c '^#### '` dão o mesmo número.
