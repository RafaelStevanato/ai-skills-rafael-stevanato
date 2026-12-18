# VIDEO: anúncio motion-graphics de 15 s, da página de destino ao MP4 (leia quando o modo é VIDEO: anúncio novo, corte 9:16 ou 1:1, master 2x ou re-render)
- **Entrega:** 1 MP4 H.264 de 15 s, 4:5, 1080x1350, sem áudio e legível sem som. O anúncio é 1 página HTML com 1 timeline GSAP pausada: cada frame sai por seek, nunca playback gravado.
- **Base:** `assets/template.html` é um anúncio pronto de 15 s em 4:5, não um esqueleto. Parta dele, reescreva os beats e mantenha marca e produto só em `CONFIG`; nunca edite o template no lugar nem monte timeline do zero.
- **Pastas:** `W` = pasta do vídeo, sempre fora de `S`. Os scripts ficam em `S` e nunca são copiados. Rode os passos 2 a 6 de dentro de `W`: os scripts leem `index.html` e gravam a saída na pasta atual.
- **Licença:** template, mapa e scripts de vídeo derivam de motion-ad, de danny.md (`https://www.danny.md/skills/motion-ad`), sob CC-BY-NC-4.0 (`https://creativecommons.org/licenses/by-nc/4.0/`): uso e remix livres, venda não.
- Avise 1 vez na entrega: uso comercial (anúncio pago) depende da decisão do usuário sobre a licença.
- **Prova** dos passos 5 e 6 com contact sheet e saída do `ffprobe`. Anúncio novo exige 0 a 6 e Formatos se sair de 4:5. Re-render na mesma pasta exige 0, Formatos, Inegociáveis e 5 a 6. Leia Armadilhas em ambos. Mudou fonte ou afirmação, refaça 1.
## Inegociáveis (lastro no vídeo)
1. Toda afirmação na tela existe na página de destino (rótulo de interface, como botão e tag `Antes`/`Depois`, não é afirmação): leia a página antes de escrever headline e confira nela preço, contagem, velocidade, garantia e "grátis".
   - Se o texto pedido contradiz a página, escreva, acuse a diferença 1 vez e nunca entregue calado.
2. Só asset real: imagem do usuário ou baixada do site dele por `scripts/fetch-images.cjs`. Cliente, review, nota e resultado sem lastro saem do vídeo (campo nulo no passo 4), nunca como enfeite.
3. Nunca fabrique pessoa: se o beat pede mais fotos de alguém do que existem, recorte ou espelhe foto real e avise o usuário.
4. A marca vence o padrão do template: cores (`primary`, `accent`, `page`), fonte, logo e tom de voz vêm do produto; sem hype, exclamação nem emoji, salvo se a marca usa.
## 0. Preflight (1 vez por sessão; cada shell novo redefine `S`, `W`, `CH` e o `export` do ramo escolhido)
- Após instalação da skill ou mudança em scripts ou dados de vídeo, rode `python3 -B S/scripts/test_video.py`. Exija `ok N`, exit 0 e nenhum `AVISO` no stderr. O aviso indica checagem pulada por falta de node ou Pillow. Pare até resolver.
```bash
S="<pasta do SKILL.md>" && W="<scratchpad>/video" && mkdir -p "$W"/a && CH=""
test -f "$S"/assets/template.html && test -f "$S"/scripts/render.cjs || echo "S is wrong"
node -v && ffmpeg -version | head -1 && python3 -c 'import PIL; print("pillow ok")'
test -d "$S"/scripts/node_modules/gsap && test -d "$S"/scripts/node_modules/playwright-core || echo "sem node_modules"
google-chrome --version            # os 2 scripts dirigem o Chrome instalado: channel: 'chrome' é o padrão
```
- `sem node_modules`: o `npm install` baixa gsap e playwright-core (nenhum browser) e pede o "sim" do usuário; com ele, rode `(cd "$S"/scripts && npm install)`.
- Sem `google-chrome`, rode `(cd "$S"/scripts && npx --no-install playwright-core install --dry-run chromium-headless-shell)`. A 1ª linha `Install location` aponta a revisão do lock (Chrome Headless Shell). A 2ª é do ffmpeg.
  - Pasta presente -> `CH="--channel chromium-headless-shell"` sem download.
  - Pasta ausente com revisão diferente da do lock em `~/.cache/ms-playwright/` (`chromium_headless_shell-<rev>`) -> mantenha `CH="--channel chromium-headless-shell"` sem download.
    - Rode `mkdir -p "$W"/browsers && ln -s <pasta existente> "$W"/browsers/<nome da pasta do dry-run>` e `export PLAYWRIGHT_BROWSERS_PATH="$W"/browsers`.
  - Nenhuma revisão local: baixar pede o "sim" do usuário; com ele, rode 1 vez `(cd "$S"/scripts && npx --no-install playwright-core install chromium-headless-shell)` e use o mesmo `CH`. Sem o "sim", pare.
- Pronto quando `node >=20` e `ffmpeg` imprimem versão, Pillow imprime `pillow ok`, `sem node_modules` não aparece e `CH` está definido: vazio com `google-chrome` presente, ou pelo ramo acima que valeu. Sem `ffmpeg`: pare e avise, nada adiante funciona.
- Todo comando de `render.cjs` e `fetch-images.cjs` leva `$CH`: sem ele e sem Chrome, o script cai com `Chromium distribution 'chrome' is not found`. Para consultar valores padrão, leia Flags em `assets/template-receitas.md`.
## 1. Pesquisa
- Defina produto, URL de destino, público e formato: 4:5 para feed (padrão) | 9:16 para stories e reels | 1:1 para feed quadrado. Pergunte só o que não dá para inferir; a URL de destino é a única entrada obrigatória.
- Leia a página de destino e a home ou a página de preço, no repo atual ou publicada (extração de dado exato e captura `screen` do beat A: `stevanato-skill-ops`). Anote: promessa da headline | preços | nota e contagem de reviews | afirmações de velocidade | grátis x pago.
- Página só local (repo, `file://`): sirva por HTTP em `127.0.0.1`, numa porta livre, e passe essa URL ao `fetch-images.cjs` (ele só aceita `http(s)`: com `file://` baixa 0 imagens, sem erro); encerre o servidor no fim do passo 2.
- Tire cor primária e de acento, família da fonte e logo do CSS ou do design system do site; o `fetch-images.cjs` descarta `.svg` e imagem abaixo de `--min`, então o logo vem do `src` no HTML ou CSS ou do usuário. O que o site não mostra, pergunte ao usuário.
- Defina o ponto de vista antes do layout: escreva-o em 1 frase e ancore em 1 referência visual de fora do nicho.
- Pronto quando `"$W"/briefing.md` traz URL, formato, ponto de vista com a referência e a lista de afirmações, cada uma com a página de onde saiu.
## 2. Pasta e assets
```bash
cd "$W"
cp "$S"/assets/template.html index.html
cp "$S"/scripts/node_modules/gsap/dist/gsap.min.js .
node "$S"/scripts/fetch-images.cjs --url <destination-url> $CH   # -> a/web/NN.<ext> + a/web/images.json
python3 "$S"/scripts/contact-sheet.py images a/web           # -> images.jpg
```
- Leia `images.jpg` e escolha os assets. Peça ao usuário imagens específicas e prefira as dele às baixadas.
- Em `a/`: logo para fundo claro e, se existir, versão branca para o end card. Par do hero (antes e depois): a transformação mais clara; em SaaS, captura de "entrada bagunçada -> saída pronta" costuma vencer foto. Hero e cards do showcase em retrato (cerca de 4:5).
- Galeria: 12 ou mais imagens distintas. Com menos a parede repete imagem à vista; aceite só como escolha deliberada (mecanismo em `assets/template-config.md`).
- Pronto quando `a/` tem o(s) logo(s) e imagens distintas para o par do hero, a parede e os 3 cards do showcase, cada arquivo que vai a `CONFIG` está nomeado e o `N` de `wrote images.jpg (N images)` é o mesmo do `downloaded N` do `fetch-images.cjs`.
## 3. Storyboard e copy (4 a 5 beats em 15 s, 1 headline curta por beat)
| Beat | Na tela | Campos de `CONFIG` | Linhas de headline |
|---|---|---|---|
| A | gancho: headline, o telefone rola uma captura de tela, o dedo toca o campo | `hook`, `screen`, `screenScroll`, `tap` | até 2 |
| B | o card tocado cresce e vira o hero; o feixe de scan revela antes -> depois; pills de benefício | `reveal`, `before`, `after`, `beforeLabel`, `afterLabel`, `benefits` | até 2 |
| C | o hero encolhe para dentro de uma parede 3D inclinada de saídas | `scale`, `scaleChip`, `gallery` | 1 |
| D | carrossel do showcase (3 cards, inset de "antes" opcional) + linha de prova | `proofHl`, `showcase`, `showChip`, `proof` | até 2 |
| E | wipe circular na cor da marca -> logo, headline do CTA, chip, toque no botão | `cta.headline`, `cta.chip`, `cta.button`, `cta.foot` | até 2; 3 sem chip |
- Janela e call sites de cada beat (leia para retemporizar): `assets/template-timeline.md`. O gancho é a headline `hook` do beat A (0-2.2s no template): fica legível antes de 2 s.
- Headline: cerca de 20 caracteres por linha a 82px, na caixa de 960px, com a quebra fixada por `\n` | acima do orçamento (caracteres ou a coluna Linhas, medida no 4:5), corte o texto; nunca reduza a fonte abaixo de 64px.
- Voz e redação da copy: `stevanato-skill-prose-ptbr`. Beat que não serve ao produto: troque ou corte na timeline (receita Cortar um beat em `assets/template-receitas.md`), nunca force. Ferramenta só de desktop abre no card do hero, não no telefone.
- Pronto quando cada beat tem a copy final e cada afirmação aponta para uma página lida no passo 1.
## 4. `CONFIG` e timeline (antes da 1ª edição de `index.html`, leia `assets/template-config.md`)
- Preencha `brand`, `logo`, `logoOnDark`, `colors` e os campos de cada beat, sem deixar padrão do template: `proof` (o padrão `**4.8** · 1,000 reviews` é fictício) e `cta.chip` recebem valor com lastro ou `null`. Fonte da marca: receita Trocar a fonte, em `assets/template-receitas.md`.
- Mantenha o contrato de render (`window.seek`, `window.DURATION`, `window.ready` e o guard `?render`): `render.cjs` depende dos 4. Antes de mexer na timeline ou no fim do script, leia `assets/template-timeline.md`.
- Padrão que sobrou: `grep -nE "Acme|one photo|Get the \*result|Benefit (one|two|three)|any scale|Supporting line|Real \*results|Real customers|1,000 reviews|Try it|Get started|yourdomain" index.html` lista cada linha; só fica a que é texto real da página de destino.
- Pronto quando: `grep -cE 'window\.(seek|DURATION|ready) = |/render/\.test\(location\.search\)' index.html` imprime `4` | o grep de padrões não lista sobra | `node "$S"/scripts/render.cjs --stills 0.3 $CH` gera um frame com copy real, imagens reais e as cores da marca.
## 5. Stills
```bash
node "$S"/scripts/render.cjs --stills 0.3,1.9,2.7,3.8,4.9,6.6,9.8,11.5,13.6 $CH
node "$S"/scripts/render.cjs --stills 1.64 $CH  # dot do toque
python3 "$S"/scripts/contact-sheet.py stills    # -> stills.jpg, 10 frames
```
- Leia `stills.jpg` e procure: placeholder que sobrou | texto sobre os orbs do end card | vão vazio | rótulo que contradiz a imagem ao lado | a mesma imagem lado a lado na parede | no still `1.64`, dot do toque fora de um alvo com sentido.
- Pronto quando cada still mostra o conteúdo planejado, nada se sobrepõe e cada texto (headline, pill, chip, botão) se lê na miniatura do contact sheet: o anúncio é visto nesse tamanho, mudo, no celular.
## 6. Render e entrega
```bash
node "$S"/scripts/render.cjs --out ad-4x5.mp4 $CH   # 450 frames: de 1 a 2 min
ffprobe -v error -show_entries format=duration:stream=width,height,nb_frames -of csv=p=0 ad-4x5.mp4
mkdir -p ~/Downloads && mv ad-4x5.mp4 ~/Downloads/<brand>-<topic>-ad-4x5-vN.mp4
```
- O `render.cjs` codifica em `libx264` com `-crf 15`, a 30 fps: 15 s = 450 frames. O `ffprobe` tem de imprimir `1080,1350,450` e `15.000000`.
- Extraia do MP4 com `ffmpeg -v error -y -ss <t> -i <mp4> -frames:v 1 -update 1 f-<t>.png`. Confira slides (`10.05` e `10.95`), wipe circular (`11.7`) e fim (`DURATION` menos 0.1 s). Se mudou os beats, confira os tempos na timeline.
- Still esconde ease ruim. Cauda congelada indica timeline mais curta que `DURATION`.
- Na entrega, informe: caminho do arquivo | copy beat a beat | toda ressalva (fonte de baixa resolução, recorte e espelhamento, placeholder mantido, copy diferente da página de destino).
- Pronto quando o MP4 está em `~/Downloads/` (ou na pasta que o usuário pediu) com nome versionado (nunca sobrescreva versão anterior: suba `vN`), o `ffprobe` imprime `<largura>,<altura>,450` do `--size` e `15.000000`, os 4 frames extraídos estão conferidos e as ressalvas estão na mensagem.
## Formatos (`--size` muda só o quadro: aplique antes a receita, em `assets/template-receitas.md`, e passe o mesmo `--size` nos passos 4 a 6)
- Re-render: edite só `CONFIG` na mesma `W` e refaça os passos 5 e 6, com `vN+1` | outro formato: copie `W` para outra pasta antes, e cada formato guarda o próprio `CONFIG`.
- 9:16: receita Re-layout 9:16 + `--size 1080x1920`. Só a flag: anúncio em cima e faixa vazia embaixo.
- 1:1 exige receita Re-layout 1:1 e `--size 1080x1080`. Só a flag corta os 270px de baixo.
  - O telefone de 520x1100 não cabe no quadrado. Deixe o usuário escolher entre reescalar e trocar o beat do gancho, nunca só reespace. Se o formato for livre, ofereça 4:5 ou 9:16.
- Master 2x: receita Master 2x (`#stage` em `scale(2)`) + `--size 2160x2700`. Só a flag: anúncio 1x no canto superior esquerdo, porque o CSS é fixo em 1080x1350 e o `render.cjs` usa `deviceScaleFactor: 1`.
## Armadilhas
- Caminho de imagem errado: `setImg` troca por um SVG rotulado no `onerror`; erro de digitação, de caixa ou arquivo ausente rende um MP4 válido cheio de placeholder em gradiente. Use os nomes de `images.json` e confira o contact sheet toda vez.
- Tile vazio com `<arquivo> unreadable` no `images.jpg`: o Pillow não abre o formato (visto com `.avif` em Pillow sem AVIF); o Chrome do render abre. Para ver, converta fora de `a/web`: `ffmpeg -v error -y -i a/web/NN.avif NN-ver.png`.
- Para evitar estouro por `top` fixo, use o orçamento do passo 3. Se o texto invadir o telefone (`top:392`), o chip, o carrossel ou o end card no still, consulte `assets/template-geometria.md` para reespaçar.
- Toque no branco: `screenScroll` tira o alvo de baixo do ponto fixo `tap` (cálculo do ponto em `assets/template-config.md`). Still em 1.5s não mostra dot nem ring.
- Em shell que aborta ao não casar padrões (ex.: `zsh`), `rm still-*.jpg` em pasta limpa causa `no matches found`. Só para limpar os stills de `W`, use `find . -maxdepth 1 -name 'still-*.jpg' -delete`.
- `Cannot find module 'playwright-core'`: script copiado para `W`; ele resolve as dependências só em `S/scripts/node_modules` (fora do git por `scripts/.gitignore`).
- Imagem hospedada em site costuma ser pequena. Hero ou card do carrossel sem nitidez: avise e ofereça trocar por original de maior resolução em `a/`, com o mesmo nome; nunca re-renderize em tamanho que a fonte não sustenta.
