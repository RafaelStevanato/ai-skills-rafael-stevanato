# Plataformas: diferenças do Chrome e nome de ferramenta no Codex e no Gemini (leia quando a sessão não roda no painel: Chrome, Codex ou Gemini)

## Chrome (testado em 2026-10-20)
As ferramentas `mcp__claude-in-chrome__*` rodam no Chrome real do usuário, com os logins dele. Diferenças para o painel:

| Assunto | No Chrome |
|---|---|
| Extensão desconectada (`navigate` "did not respond within 8s", `tabs_context_mcp` "not connected") | Rode `list_connected_browsers` 1 vez. Lista vazia: pare e peça ao usuário para abrir o Chrome com a extensão Claude na mesma conta. Nunca troque para o painel sem perguntar |
| Início | `navigate` sem `tabId` cria o grupo de abas. Depois toda ação do lote leva `tabId`. Feche as abas que você abriu (`tabs_close_mcp`) antes de terminar |
| Diálogo nativo (`alert`/`confirm`/`prompt`) | Congela a aba: o clique expira em 30 s ("renderer may be frozen"), `Escape` falha, o JS para. Evite pela regra do stub de diálogo (passo 4 de `references/navegador.md`). Congelou: feche a aba e abra outra |
| Aba nova (`target=_blank`, `window.open`) | Abre de verdade e entra no grupo: `tabs_context_mcp` mostra o `tabId` novo. Leia, feche, volte |
| Fechou aba dentro de um lote | O contexto de abas envelhece ("not in the same group"): rode `tabs_context_mcp` fora do lote |
| Coordenada | O frame do screenshot é o viewport CSS (ex.: 1280×529): nos snippets 2 e 12, ponha `FRAME_W = innerWidth` (fator 1) |
| `find` | Aceita linguagem natural. Também devolve elemento oculto. Também é cego dentro de `<frame>` e `<iframe>` (use os snippets 2 e 13) |
| Upload | `file_upload` com o `ref` do input e um caminho que a sessão lê. Verifique `input.files[0].name` |
| Site só em `http://` | Página de erro (`chrome-error://chromewebdata`, "Frame with ID 0 is showing error page"): o Chrome força HTTPS. Use a versão `https://` ou o painel |

## Codex e Gemini (mapeamento ainda não testado em campo)
| Painel | Codex (`tab.playwright`, `tab.ax`, `tab.cua`) | Gemini (subagente `/browser`) |
|---|---|---|
| `navigate` | `tab.goto(url)`; nunca `goto` na URL que a aba já mostra: use `tab.reload()`; confira `await tab.url()` | `new_page`, `navigate_page`, `list_pages`, `select_page`, `close_page` |
| `get_page_text` | `tab.playwright.locator("body").innerText()`; várias páginas: `browser.tabs.content({ urls, contentType: "text" })` | Página estática (HTTP puro, sem JavaScript, sem login): `read_url_content`; no navegador: `take_snapshot` |
| `find`, `read_page` | `getByRole`, `getByLabel`, `getByText`, `locator(css)` (furam shadow DOM aberto); `frameLocator` em `<iframe>`; depois `tab.ax.write()` e `tab.playwright.domSnapshot()` | `take_snapshot` devolve o uid de cada elemento; o uid envelhece a cada re-render: tire snapshot novo |
| `javascript_tool` (snippet) | Envolva o snippet em função com `return` e passe a `tab.playwright.evaluate(fn, arg)`: escopo só leitura (lê, mede e espera; não clica, não digita, não rola). Imprima com `nodeRepl.write(JSON.stringify(result, null, 1))` | `evaluate_script(function)`: envolva o snippet em expressão de função (`() => { ... }` ou `async () => { ... }`) com `return`; pede aprovação do usuário por padrão: junte as leituras em 1 chamada |
| `computer left_click` | `.click()` do locator; `tab.cua.*` só em canvas, `<iframe>` de outra origem ou depois de o locator falhar | `click(uid)`; `click_at(x, y)` exige a flag experimentalVision: sem ela, entregue o passo ao usuário |
| `form_input`, `computer type` | `fill` em campo simples (campo desabilitado: `fill` expira; espere `isEnabled()`); `pressSequentially` quando o site reage a tecla; `selectOption`; `check()` ou `setChecked()` | `fill(uid, value)`; `fill_form` para vários campos; `type_text` ou `press_key` quando o site reage a tecla |
| `computer hover`, `left_click_drag`, `scroll` | `tab.cua.move`, `tab.cua.drag({ path: [from, to] })`, `tab.cua.scroll` (o snippet 9 rola por ele, em laço no REPL) | `hover(uid)`, `drag(from_uid, to_uid)`; rolagem por JS |
| Snippet 4 (espera) | `locator.waitFor({ state: "visible" })` ou `waitForURL`; senão laço no REPL com `tab.playwright.waitForTimeout(passo)` (ação em instante exato: aja na mesma iteração) | `wait_for(text: [...])` quando texto visível marca a condição; senão o snippet 4 |
| Snippet 6 (stub de diálogo) | `tab.getJsDialog()`: `dismiss()` por padrão; ação travou: confira `getJsDialog()` antes de repetir | `handle_dialog` com `action: "dismiss"` por padrão; em script seu, `dialogAction` do `evaluate_script` |
| Snippet 7 (upload) | `tab.playwright.waitForEvent("filechooser", { timeoutMs: 10000 })` antes do clique, depois `chooser.setFiles([...])` com caminho absoluto | `upload_file(uid, filePaths)` |
| `read_network_requests`, snippet 8 | Campo `apis` do raio-x; vazio: liste os `src` dos scripts e procure neles com `curl` + `grep` no shell | `list_network_requests` com `resourceTypes: ["fetch", "xhr"]`, depois `get_network_request` |
| Aba nova | `browser.tabs.list()`: leia, feche, volte; ou leia o `href` e `goto` na aba atual | `list_pages`, `select_page`, `close_page`; ou leia o `href` e navegue |
| `browser_batch` + snippet 14 | Laço limitado no REPL; pare cedo em bloqueio ou diálogo | Laço limitado: `click(uid)` + função de checagem; pare em sucesso, bloqueio ou diálogo |
| Coordenada (snippets 2 e 12) | `tab.cua` usa coordenada de screenshot: role antes por `tab.cua.scroll` (o `evaluate` não rola), ponha em `FRAME_W` a largura do screenshot e confirme o alvo com `tab.playwright.elementInfo({ x, y })` | Aja pelo uid; coordenada só em `click_at` (pixel CSS: `FRAME_W = innerWidth`) |
| Status HTTP de outra URL | `curl -sI <url>` | `curl -sI <url>` |

- **Codex:** o plugin Browser ou Chrome é dono do preparo, da escolha do navegador e da política de confirmação: siga o plugin; as Paradas vencem onde são mais estritas.
  - Leitura que falha no escopo só leitura: leia o mesmo dado com `domSnapshot()` ou método de locator. O `evaluate` não dispara o `mouseleave` de exit intent.
- **Gemini, sem `/browser`:** o subagente `/browser` (Chrome DevTools MCP) só roda quando o usuário invoca `/browser`. Sem isso: faça o que der sem navegador, diga o que o passo de navegador faria e peça ao usuário para rodar `/browser` com essa tarefa.
- **Gemini, delegação:** o subagente não vê esta skill e roda quase toda ferramenta sem perguntar: a mensagem leva objetivo, condição de fim (campos, screenshot ou URL final), as Paradas, o ciclo por página (passos 2 a 5 de `references/navegador.md`) e as armadilhas e notas de site que valem.
