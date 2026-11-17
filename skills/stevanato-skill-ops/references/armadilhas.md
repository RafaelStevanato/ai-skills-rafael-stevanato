# Armadilhas testadas de navegação: sintoma -> ação (leia quando uma leitura ou ação falhou, ou um sintoma daqui apareceu, antes de repetir)
Fase = onde o sintoma aparece: achar (o elemento) | clicar | digitar (e formulário) | janela (aba nova, `<frame>`, exit intent) | ler (e esperar) | rede (e bloqueio).

| Fase | Sintoma | Ação |
|---|---|---|
| achar | `read_page`/`find` não acham um botão visível | Shadow DOM, `<iframe>` ou `<frame>`: rode o snippet 2 |
| achar | `find` devolve um ref mas o clique falha, ou o texto "apareceu" e não está na tela | `find` devolve elemento oculto (`display:none`, busca recolhida atrás de um ícone no layout estreito). Confira com o snippet 11. Clique antes no ícone ou botão que revela o campo |
| achar | `find "Label"` devolveu o `<label>`; `form_input` não muda o select | Pegue o ref do `<select>` com `find "combobox"` ou `read_page interactive` |
| achar | Ref "stale (element removed)" ou "ref map not initialized" | Elemento recriado (hover, re-render, clique em banner): rode `find` de novo ou clique por coordenada |
| achar | `checkVisibility()` diz visível, mas o clique não pega | Ele ignora elemento coberto, de largura zero e fora da página. Rode o snippet 11: `coberto-por X`, `tamanho-zero`, `fora-da-pagina` |
| achar | `find` do painel devolve "No matches" para uma frase | Ele casa substring de role, nome ou texto, não frase: use 1 palavra por chamada (`"combobox"`, `"checkbox"`, `"Submit"`) |
| achar | Texto com `&nbsp;` não casa | O `find` normaliza. Em JS, case com `/\s+/g` (cobre U+00A0). Nunca use XPath `text()=` |
| clicar | Clique por coordenada cai no lugar errado | Converta para o frame do screenshot: fórmula e números do painel no passo 4 de `references/navegador.md`; Chrome: `references/plataformas.md`. Nunca reuse o "left_click at (x,y)" que o clique por ref do painel ecoa: é pixel CSS |
| clicar | Erro "take a new screenshot before using coordinate" | A página mudou ou navegou: rode `computer screenshot` com `scale: 0.1` e repita o clique |
| clicar | Coordenada certa antes, errada depois de uma espera | O layout mudou (campo habilitado, banner sumiu, conteúdo carregou; em teste um campo andou 48 px ao habilitar): recalcule com o snippet 12 depois de toda espera |
| clicar | Clique em menu que abre por hover se perde | O hover recria o elemento: rode `computer hover`, espere 0.5 s e clique |
| clicar | Submenu em cascata (hover sobre hover) | `computer hover` no pai, espere 600 ms, meça o filho por JS, `computer hover` no filho: 1 nível por chamada. Item oculto tem `innerText` vazio: use `textContent` |
| clicar | Arrastar e soltar (lista ordenável, área de soltar) | Snippet 12 com origem e destino em 1 chamada; depois 1 lote: `screenshot 0.1` -> `left_click_drag` (coordenadas do frame do screenshot) -> verificador. "Acima de X" = metade superior de X. Testado: HTML5, react-sortable, jQuery UI |
| clicar | Clique em modal que está abrindo não pega | Animação de entrada: rode o snippet 5 e depois clique |
| clicar | Filtro marcado não muda a lista | Muitos filtros só valem depois de "Aplicar" ou "Filtrar": ache o botão e confira a URL ou a lista depois |
| clicar | Clique no cabeçalho não ordena a tabela | Confira a ordem por JS depois de cada clique. Depois de 2 cliques sem mudança, com `elementFromPoint` = o `th`, o site não ordena: ordene você o dado extraído (snippet 10) |
| digitar | `form_input` "preencheu" campo desabilitado (painel e Chrome) | Ele não confere `disabled` e escreve assim mesmo: confira antes, espere habilitar (snippet 4), verifique depois |
| digitar | Autocomplete não filtra | Use `computer type` e espere 0.5-1 s. Sem filtro: `Backspace` e redigite a última letra. Opção fora da árvore de acessibilidade: `ArrowDown` + `Enter` |
| digitar | Botão "Escolher arquivo" | Ele abre o seletor de arquivo do sistema, que nenhuma ferramenta opera: nunca clique em "Escolher arquivo" nem em "Browse". Painel: snippet 7 (DataTransfer); outro host: linha Upload ou Snippet 7 de `references/plataformas.md`; robô: `references/robo.md` |
| janela | Nada acontece em "abrir em nova aba" | O painel bloqueia aba aberta pela página: leia o `href` e use `navigate`. Para `window.open`, use o stub de diálogo (snippet 6) |
| janela | Texto de `<iframe>` ou `<frame>` não aparece | Rode o snippet 13 (recursivo; `<frame>` de frameset e `<iframe>`) |
| janela | Modal de "exit intent" não aparece | O mouse do painel nunca sai da janela. Em geral não dispare; se a tarefa exigir, rode `document.documentElement.dispatchEvent(new MouseEvent("mouseleave", { clientY: 0 }))` |
| ler | Espera por algo lento (AJAX, SPA, 15 s) | Rode o snippet 4: polling dentro de 1 `javascript_tool`. Nunca faça laço de espera + screenshot |
| ler | A ação tem de acontecer num instante exato | Faça a ação dentro do mesmo JS de polling (ex.: parar em 75%, clicar quando aparecer). O snippet 4 aguenta 15 s ou mais em 1 chamada |
| ler | O retorno do `javascript_tool` se perde | O script navegou (`history.back`, clique em link): navegue numa chamada e leia em outra |
| ler | Screenshot mostra a tela antiga, cor ou transição "não mudou", menu animado fora do lugar, clique durante animação erra | Painel oculto roda a página em segundo plano: a animação só avança num screenshot. Tire `screenshot 0.1` e leia de novo. Teste a classe (`classList`), não a cor computada |
| ler | Texto desenhado em `<canvas>` | Não está no DOM: procure no `<script>` inline (código abaixo da tabela) ou leia o screenshot |
| ler | Status HTTP | Página atual: `performance.getEntriesByType("navigation")[0].responseStatus`. Outra URL: `(await fetch(url, { method: "HEAD" })).status` |
| ler | Rolagem infinita não carrega | Cada rodada precisa de pelo menos 1.5 s (menos não carregou em teste). Rode o snippet 9 ou `computer scroll` (roda real do mouse). Melhor: ache a API (snippet 8) |
| ler | A tabela não sai com `table tr` | É feita de `div role=row`. Rode o snippet 10: ele indexa coluna pelo cabeçalho, nunca pela posição |
| rede | Busca por URL ignora a cidade ou o filtro | O parâmetro é um ID interno: busque 1 vez pela UI e copie a URL ou a chamada de API que resulta |
| rede | `curl`/`WebFetch` recebe 403 | O Cloudflare recusa cliente HTTP: abra o site no navegador. Se o navegador também recebe o desafio, é bloqueio: parada |
| rede | A verificação só aparece depois da 1ª busca | O bloqueio pode vir depois da 1ª interação: rode o raio-x de novo a cada passo novo do fluxo |

- **Texto em `<canvas>`, busca no `<script>` inline:** `[...document.scripts].map(s => s.textContent.match(/(fill|stroke)Text\([^)]*\)/g)).filter(Boolean).flat()`
