# Snippets: mapa, parâmetros, notas e saídas dos 14 blocos JS de `assets/snippets/` (leia no modo NAVEGADOR)
- **Rode:** cole o arquivo inteiro em `javascript_tool` com `action: "javascript_exec"` (Chrome: sempre `tabId`; painel: `tabId` só com mais de 1 aba aberta; prefira `navigate` na aba atual a abrir aba nova); a última expressão é o valor de retorno.
- **Troque** só o que a coluna Troque lista, e todo placeholder antes de rodar; o resto do código não muda.
- **Regra de JS:** todo JS, destes arquivos ou seu, segue o passo 4 de `references/navegador.md`; o snippet 7 é a 1ª exceção dela.
- **Testado:** painel (Chromium, 2026-10); snippets 6, 12 e 13 também no Chrome.

## Mapa
| N | Arquivo | Use quando | Troque |
|---|---|---|---|
| 1 | `01-raio-x.js` | logo depois de abrir a página (raio-x) | nada |
| 2 | `02-achar-alvo.js` | o alvo pode estar em shadow DOM, `<iframe>` ou `<frame>`: acha em qualquer lugar e devolve coordenada | `ALVO` (texto visível ou seletor CSS) e `FRAME_W` |
| 3 | `03-mapa-de-formulario.js` | há formulário: todos os campos em 1 chamada | nada |
| 4 | `04-esperar-condicao.js` | algo demora: espera a condição, no lugar de laço de espera + screenshot | a função da última linha (a condição); opcionais: `ms` (20000) e `passo` (250) |
| 5 | `05-parou-de-mover.js` | o elemento ainda se move (modal animado, menu que desliza) | o seletor `".modal"` |
| 6 | `06-stub-de-dialogo.js` | a ação pode abrir diálogo nativo (`alert`, `confirm`, `prompt`) ou aba nova (`window.open`) | `window.__resp` e `window.__aceitar` |
| 7 | `07-upload-sem-seletor.js` | upload de arquivo no painel, sem o seletor de arquivo do sistema | `URL-DO-ARQUIVO-ACESSIVEL-PELA-PAGINA` (ou o `fetch` inteiro por `new Blob(["conteúdo"])`); nome e tipo do arquivo (`"curriculo.pdf"`, `"application/pdf"`) |
| 8 | `08-achar-api.js` | procurar a API que a página usa, para pular a UI | nada |
| 9 | `09-rolagem-infinita.js` | a lista carrega ao rolar (rolagem infinita) | `SELETOR-DO-ITEM` |
| 10 | `10-tabela-como-dado.js` | extrair tabela ou lista como dado | nada; página com mais de 1 tabela: o seletor de linhas (Armadilhas) |
| 11 | `11-estado-visual.js` | saber o estado visual real do alvo (o que `checkVisibility` não vê) | `SELETOR` |
| 12 | `12-coordenada-de-seletor.js` | o seletor CSS é conhecido: caminho mais barato até a coordenada | `FRAME_W` e os seletores de `xy("#origem", "#destino")` |
| 13 | `13-texto-de-frames.js` | ler texto de `<iframe>` e de `<frame>` (recursivo) | nada |
| 14 | `14-repetir-ate-sucesso.js` | repetir uma ação até dar certo, dentro de 1 lote | `"#flash"` e as palavras da regex de sucesso |

## Notas e saídas (só o que decide a ação)
- **1 `bloqueio`:** sinais de bloqueio anti-bot achados na página, entre 10 valores: `cloudflare/turnstile` | `recaptcha-visivel` | `hcaptcha-visivel` | `datadome` | `perimeterx` | `imperva` | `akamai` | `google-sorry` (página "unusual traffic" do Google) | `muro-de-login` | `texto-verificacao`.
- **1 `protecaoNoEnvio`:** `true` = o HTML traz script de reCAPTCHA, hCaptcha ou Turnstile (CAPTCHA invisível no envio). Este campo e `bloqueio` não vazio têm tratamento nas Paradas de `references/navegador.md`.
- **1 `cookies`:** texto de botão ou link visível que casa `cookie` ou um radical: `aceit`, `rejeit`, `recus`, `não aceito`, `necess`, `configur`, `prosseguir`, `concordo`. Os radicais são só de português: `rejeit` não casa "reject".
- **1, outros campos:** `titulo` (título da página) | `frameK` (lembrete da fórmula de coordenada) | `modais` | `formularios` (contagem de campos por formulário) | `shadowHosts` (tags com shadow DOM: passo 3 de `references/navegador.md`).
- **1 `iframes`:** `mesma-origem` = `<iframe>` ou `<frame>` que os snippets 2 e 13 leem | `outra-origem` = JS não lê.
- **Outra origem** (`outra-origem` no snippet 1 | `iframeOutraOrigem` no snippet 2 | `texto: null` no snippet 13): `<iframe>` de anúncio, pagamento, reCAPTCHA ou outro CAPTCHA: leia pelo screenshot e clique por coordenada. No snippet 2 o campo sai em toda chamada, com ou sem acerto de `ALVO`.
- **2 `via`:** caminho até o elemento: `doc`, depois `>shadow:<tag>`, `>iframe` ou `>frame`.
- **2 `x`, `y`:** centro do elemento, já no frame do screenshot: clique com `computer left_click` e `coordinate: [x, y]` (página mudou: antes, `screenshot` com `scale: 0.1`).
- **2, fora da tela** (`y` negativo ou maior que a altura do frame, mesmo com `visivel: true`): role com `computer scroll` ou `el.scrollIntoView({ block: "center", behavior: "instant" })` e rode de novo. Sempre `behavior: "instant"`: com `scroll-behavior: smooth` a medida sai no meio da rolagem.
- **3:** 1 linha por campo: `rótulo | tipo | nome * (desab) = valor [opções]`; ` *` = obrigatório; `(desab)` = desabilitado: ainda depende de outro campo; radios do mesmo grupo repetem `nome`.
- **3, react-select:** aparece como `text`, rótulo "Select ...", valor vazio. Leia o valor escolhido com `[...document.querySelectorAll("[class*=singleValue],[class*=multiValue]")].map(e => e.innerText)`.
- **3, validar sem enviar:** `form.checkValidity()`; campos inválidos: `[...form.querySelectorAll(":invalid")].map(e => e.name || e.id)`.
- **4:** `ate` devolve o valor da condição, ou `null` no timeout.
- **6:** ajuste `window.__resp` (resposta do `prompt`) e `window.__aceitar` (resultado do `confirm`), clique e leia `window.__log`: `{ k, msg }` para `alert`, `confirm` e `prompt` | `{ k: "open", url }` para `window.open`. `alert` de clique direito (`computer right_click`) também cai ali.
- **6 `__aceitar`:** o arquivo sai com `false` (o `confirm` cancela). `__aceitar = true` só quando aceitar é o resultado que o usuário quer (ex.: "tem certeza que quer sair?" em fluxo autorizado); na dúvida, `false`.
- **6, aba nova:** leia a URL no `__log` e depois use `navigate`.
- **8:** teste o endpoint achado primeiro com `fetch` dentro da página (`javascript_tool`: mesma origem e cookies).
- **10:** o seletor cobre `<table>` e tabela de `div` com `role=row`. Cartões: `[...document.querySelectorAll("SELETOR-DO-CARTAO")].map(c => ({ titulo: c.querySelector("h2,h3")?.innerText, link: c.querySelector("a")?.href }))`.
- **11:** 7 estados: `fora-do-DOM` (nulo ou fora do documento) | `oculto-css` | `tamanho-zero` | `fora-da-pagina` | `fora-da-viewport (role até ele)` | `ok` (visível e recebe o clique) | `coberto-por <tag>#<id>`: o clique ali cai no elemento citado (overlay, modal, banner); feche-o antes.
- **12:** lote: `screenshot` (scale 0.1) -> `left_click` na coordenada -> verificador.
- **13:** `<frame>` de frameset não é `<iframe>`: `querySelectorAll("iframe")` vem vazio ali. Texto de shadow DOM não é caso deste snippet: a ordem de leitura do passo 3 de `references/navegador.md` já o devolve.
- **14:** lote: `[screenshot 0.1, left_click (x,y), snippet 14] × N`. Erro "SUCESSO: ..." = sucesso; lote que termina sem ele não teve sucesso. Mantenha o screenshot em cada rodada: clique que navega exige um novo.
- **`FRAME_W` (snippets 2 e 12):** largura do frame do screenshot: confira o texto "coordinate frame" do último screenshot antes de ajustar. Valor por host: passo 4 de `references/navegador.md` (painel) | linha Coordenada de `references/plataformas.md` (Chrome, Codex, Gemini).

## Armadilhas (vistas no ensaio dos 14 snippets em Chrome headless, 2026-11-15)
| N | Visto | Faça |
|---|---|---|
| 1 | `cookies` listou o botão de 31 px de altura e deixou fora os de 21 px e de 30 px (o filtro exige mais de 30 px); "Reject all" e "Accept all" de 40 px também ficaram fora | Trate `cookies` vazio como "não detectado", nunca como "sem banner" |
| 2 | `ALVO` por texto casa substring, sem diferenciar maiúscula: `"Pagar"` devolveu o botão "Apagar" | Confira `texto` e `via` de cada resultado antes de clicar; alvo ambíguo: passe seletor CSS |
| 6 | Em página `data:` ou `about:blank`, `window.open` com URL relativa lançou `TypeError: Failed to construct 'URL': Invalid URL` e não entrou no `__log` (URL absoluta entrou) | Página de teste local: painel = sirva a pasta com `python3 -m http.server PORTA --bind 127.0.0.1`, abra `http://127.0.0.1:PORTA/` por `navigate` e pare o servidor no fecho (aba `file://` no painel recusa toda ferramenta de página: "page tools can't act on it here") \| Chrome e robô: `file://` ou `http://127.0.0.1` |
| 7 | URL de outra origem sem CORS: `TypeError: Failed to fetch`, nenhum arquivo anexado | Use URL da mesma origem da página, URL com CORS ou `new Blob([...])` |
| 8 | Ficaram fora: endpoint de `<script>` inline e de script de outra origem sem CORS | Lista vazia não prova que não há API: veja o campo `apis` do raio-x (chamada já feita) ou `read_network_requests` |
| 9 | Devolve só a contagem: parou em 160 de 1000 itens (teto de 15 rodadas) e em 20 de 40 quando cada lote levou 3.5 s (2 rodadas sem item novo encerram) | Rode de novo e compare: contagem maior = a lista não tinha acabado |
| 10 | Página com `<table>` e tabela de `div`: as linhas das 2 saíram juntas, sob o cabeçalho da 1ª | Restrinja o seletor de linhas à tabela alvo (ex.: `#id tr`) |
