# TEMPLATE-RECEITAS: mapa 4/4 de `assets/template.html`, 7 edições de marcação, CSS e timeline (leia quando a tarefa pede uma delas: cortar ou adicionar beat, 9:16, 1:1, master 2x, fonte, logo no end card)
- A flag `--size` de cada formato e a escolha que cabe ao usuário estão em `references/video.md`; consulte no fim as demais flags.
- Valor atual de cada posição citada: `assets/template-geometria.md`.

## Cortar um beat
- Mantenha a marcação: os `gsap.set` do bloco de estados iniciais e os guards continuam resolvendo. Apague só as chamadas `tl.*()` do beat.
1. Apague as chamadas `tl` da janela do beat (tabela de `assets/template-timeline.md`).
2. Retemporize todo `at` seguinte, até os beats que ficaram fecharem o vão.
3. Atualize `window.DURATION` e mova o guard de duração `tl.to({}, { duration: 0.01 }, 15)` para o novo fim.
4. Elemento que não pode aparecer: `gsap.set('#el', { display: 'none' })` no bloco de estados iniciais.
- Nunca apague chamada sem retemporizar: o vídeo segura um frame parado pelo tempo do beat removido (sem o telefone, o próximo ainda começa em 2.55s).

## Adicionar um beat
1. Crie o bloco de DOM dentro de `#stage` e o CSS dele no `<style>`.
2. Defina o estado inicial no bloco de estados iniciais (`gsap.set('#newEl', { autoAlpha: 0, ... })`).
3. Ponha as chamadas `tl` no segundo escolhido e desloque tudo que vem depois.
4. Campo de `CONFIG` que pode remover o elemento: envolva os tweens dele em `if (has('#newEl'))` e some o elemento às 2 listas `.filter(has)` (`assets/template-timeline.md`).

## Re-layout 9:16
- Mantenha toda posição horizontal. O palco cresce na vertical: `html,body` e `#stage` passam a 1080 x 1920.
- Desça: `top` de `.hl` | `top` de `#phone` (e `height`, ou mantenha a altura e comece mais baixo) | `HERO.y` | `top` de cada `PILL_POS` | `top` de `#sub3`, `#car`, `#showChip` e `#proof`.
- Desça o end card inteiro (`#endLogo`, `#endHl`, `#endChip`, `#endBtn`, `#endFoot`: espalhe na proporção) | `y` de cada `orbData`, para nenhum orb ficar atrás da headline.
- Mova `CONFIG.tap` com o telefone | a saída do telefone (`y: 1150`) cresce até ele deixar o palco | no alvo do hero ao encolher, `675` vira 960, a metade da nova altura.
- Mova o anel `#tap` (`top: 870`) junto com o `#endBtn` | `#topFade` cresce até esconder a parede atrás da headline e do `#sub3`.
- Só descer falhou no ensaio. O topo do telefone ficou à vista na base do quadro até o wipe | os tiles da parede passaram por trás do chip do beat C | o hero voou para cima da célula central | o anel caiu fora do botão.
- Os 2 últimos só aparecem em still extra: some `6.2` e `14` à lista de stills.
- `#wipe` não muda: o círculo de 3400px cobre também o palco de 1920.
- Confira os stills depois de reespaçar: headline e card colidem, e o end card é onde o espaço vertical acaba.

## Re-layout 1:1
- `html,body` e `#stage` passam a 1080 x 1080.
- 1080x1080 tem menos altura que o 4:5: reescale o telefone (cerca de 0.55x) e encolha o `#screenImg` junto, ou troque o beat A por uma abertura no card do hero.
- Comprima tudo que fica abaixo do telefone: `HERO`, `PILL_POS`, `#car`, o end card.
- Os números que a receita 9:16 manda mover junto dependem da altura do palco: revise cada um.

## Master 2x
- Some as 2 regras ao fim do `<style>`; as 2 são obrigatórias:
```css
#stage { transform: scale(2); transform-origin: top left; }
html, body { width: 2160px; height: 2700px; }
```
- Sem a 2ª regra, o `body` de 1080x1350 corta o palco: só o quarto superior esquerdo do anúncio aparece.
- O texto escala com o palco e o layout não muda. Pronto quando 1 still do master preenche o quadro de 2160x2700.

## Receitas curtas
- **Trocar a fonte:** atualize a URL do `<link>` do Google Fonts (`family=Inter:wght@500;600;700;800&display=block`) e a variável `--font:'Inter'`.
  - Mantenha `display=block` na query: sem ele o navegador pinta a fonte de fallback e troca depois, e a fonte pisca no 1º segundo do vídeo.
- **Logo no end card:** o template usa `logoOnDark` quando existe; sem ele, inverte `logo` com `filter:brightness(0) invert(1)`. A inversão só serve para marca escura sobre transparente: logo colorido vira silhueta branca. Forneça `logoOnDark` para todo logo colorido e na dúvida.

## Flags (consulte só para mudar padrões, scripts sem `--help`)
- `render.cjs` aceita `--stills <t1,t2>` (grava `still-<t>.jpg`). Padrões `--out out.mp4`, `--size 1080x1350`, `--fps 30`, `--page index.html` e `--channel chrome`.
- `fetch-images.cjs` exige `--url`. Padrões `--out a/web`, `--min 240` (largura mínima em px), `--limit 40` e `--channel chrome`.
- `contact-sheet.py` aceita `images <pasta>` (padrão `a`) ou `stills`.
