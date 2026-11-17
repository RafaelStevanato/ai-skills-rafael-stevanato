# TEMPLATE-TIMELINE: mapa 3/4 de `assets/template.html`, contrato de render, janelas exatas, guards e helpers (leia antes de mexer na timeline ou no fim do script: cortar, adicionar ou retemporizar beat)
- Ordem do script, com cada bloco marcado por comentário de mesmo nome: `CONFIG` -> `helpers` -> `build DOM` -> `geometry` -> `timeline` (`initial states`, depois `Beat A` a `Beat E`) -> `Render contract`.

## Contrato de render (as 4 declarações que fecham o script; `scripts/render.cjs` depende das 4: mantenha depois de toda edição)
| Declaração | Por que existe |
|---|---|
| `window.seek = t => { tl.seek(t, false); return true }` | o `render.cjs` chama 1 vez por frame e por still. O `false` desliga `suppressEvents`: callback posto na timeline dispara também no seek |
| `window.DURATION = 15` | fonte única do total de frames: `Math.round(duration * FPS)`. O `render.cjs` nunca lê a duração da timeline |
| `window.ready = Promise.all([document.fonts.ready, ...$$('img').map(i => i.decode().catch(() => {}))])` | o `render.cjs` espera por ela: nenhum frame sai antes de fonte e imagem chegarem |
| `if (!/render/.test(location.search)) { tl.play(); tl.eventCallback('onComplete', () => setTimeout(() => tl.restart(), 800)) }` | o `render.cjs` abre a página com `?render`; sem o guard, o autoplay disputa com o laço de seek e cada frame vira sorteio. Sem `?render` (preview no navegador) a timeline toca e reinicia 800 ms depois do fim |
- Depois de `window.ready`, o `render.cjs` espera 500 ms (`page.waitForTimeout(500)`): troca de fonte ou decode de imagem pode cair 1 frame depois. Nunca encurte essa espera; flash de fonte de fallback nos primeiros frames = espera curta demais.
- Toda duração é segundo fixo no código, nunca derivada de `DURATION`. O guard de duração `tl.to({}, { duration: 0.01 }, 15)` garante que a timeline não acaba antes de 15 s; o `tl.duration()` do template é 15.5, porque os orbs flutuam até lá. Para encurtar a timeline: receita Cortar um beat, em `assets/template-receitas.md`.

## Janelas exatas e call sites (toda chamada passa o segundo absoluto: para retemporizar, mude estes números, nunca as durações)
| Janela | Beat | Call sites |
|---|---|---|
| 0.00-2.18 | A: marca e pontos do fundo, hook, subida do telefone, rolagem da captura, dot e ring do toque, tela escurece | `0`, `0.05`, `0.25`, `1.5`, `1.56`, `1.64`, `1.8` |
| 2.15-5.45 | B: hero cresce do toque, palavras do A saem e as do B entram, tag de antes entra e sai, feixe de scan de 3.4 a 4.4, tag de depois, pulsos do hero, pills entram e flutuam | `2.15`, `2.18`, `2.2`, `2.55`, `2.95`, `3.1`, `3.35`, `3.4`, `3.6`, `4.3`, `4.35`, `4.4`, `4.42`, `4.45`, `4.8` |
| 5.45-8.55 | C: pills saem, hero encolhe e gira para dentro da parede, tiles voam de `z: -900` em stagger de grade, do centro para fora, parede deriva, fades entram, palavras trocam | `5.45`, `5.5`, `5.55`, `5.6`, `5.95`, `6.3`, `6.45`, `6.55` |
| 8.50-11.75 | D: parede some em escala, carrossel entra com `rotateY`, cards `#sc1` e `#sc2` escurecem, chip, estrelas, prova, 2 chamadas de `slide()` | `8.5`, `8.55`, `8.9`, `8.95`, `9.0`, `9.2`, `9.3`, `9.35`, `9.4`, `9.45`, `9.7`, `10.05`, `10.95` |
| 11.70-15.00 | E: wipe circular, end card entra, logo, palavras, chip, botão, orbs entram e flutuam, rodapé, anel do toque, botão afunda e assenta com elástico, seta, guard de duração | `11.7`, `11.75`, `12.3`, `12.35`, `12.45 + i * 0.07`, `12.5`, `12.95`, `13.1`, `13.35`, `13.85`, `14.05`, `14.12`, `14.17`, `14.3`, `15` |
- `wordsIn(sel, at, stagger, dur)` sobe as palavras de baixo, com leve rotação (padrões `stagger = 0.06` e `dur = 0.7`); `wordsOut(sel, at)` leva as palavras para cima e para fora. Use os 2; nunca refaça à mão os transforms da máscara.
- `slide(i, at)` leva o `#track` a `carTo(i)`, acende o card `i` e apaga o anterior; por dentro usa `at`, `at + 0.1` e `at + 0.35`.

## Elementos opcionais e guards
- Anime elemento opcional só quando ele existe: `const has = sel => document.querySelector(sel) !== null`.
- Guardados por `if (has(...))`: `.pill` (sem `benefits`, sem pills) | `#proof` (`proof: null` remove o elemento) | `#stars i` (`stars: false`) | `#endChip .chip` (`cta.chip: null` remove `#endChip`) | `#sc0 .bef` e o `.bef` de cada `slide()` (card sem `inset`).
- A remoção acontece no build (`$('#proof').remove()`, `$('#endChip').remove()`); o guard impede que o campo `null` quebre a timeline.
- `benefits: []` deixa a marcação vazia e os tweens guardados são pulados sem erro.
- `showcase` passa por `slice(0, 3)`, e `slide(1, 10.05)` e `slide(2, 10.95)` valem para exatamente 3 cards. Com menos cards, remova a chamada de `slide()` do card que falta, senão o `#track` desliza para o vazio.
- 2 chamadas recebem lista com `.filter(has)` no lugar de 1 seletor: o estado inicial `gsap.set(['#topFade', '#botFade', '#sub3', '#car', '#showChip', '#proof'].filter(has), { autoAlpha: 0 })` e a saída para o end card, que move `['#car', '#showChip', '#proof', '#brand'].filter(has)` em `11.7`.
- Todo elemento opcional novo entra nessas 2 listas.

## Helpers
| Função | Papel |
|---|---|
| `words(str)` | marcação da headline (estrutura em `assets/template-geometria.md`) |
| `bold(str)` | `**texto**` -> `<b>`; só `proof.text` usa |
| `ph(label, i, w, h)` | SVG de placeholder rotulado, como data URI; o matiz varia com `i` |
| `setImg(el, src, label, i, w, h)` | define o `src`; no erro, troca pelo placeholder 1 única vez (`el.onerror = null` vem antes: placeholder que falha não entra em laço) |
| `imgTag(src, label, i, w, h)` | `<img data-src data-label data-i data-w data-h>` para imagem criada por `innerHTML` |
| `hydrate(root)` | aplica `setImg` a todo `img[data-label]` sob `root`; grade de imagens nova tem de ser hidratada |
| `brandMark(src, dark)` | `<img>` ou wordmark; inverte para branco quando `dark` e não há `logoOnDark` |
