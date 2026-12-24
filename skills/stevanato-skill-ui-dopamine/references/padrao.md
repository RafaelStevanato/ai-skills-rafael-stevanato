# Padrão da casa: lugares, ficha, listas, camadas, cor e medidas (leia antes de criar ou refazer uma tela)
Referência que abre com dois cliques, em `S/assets/kit/`: `index.html` (app), `painel.html` (lista densa) e `pagina.html` (landing). Molde: `references/build.md`, passo 3. Botão, movimento, aviso e som: `references/acao.md`.
```yaml
fonte: { família: Geist ou a da marca, reserva: Segoe UI Variable, pesos: [450, 650] }   # Geist tem licença OFL: sirva-a do projeto, nunca de CDN
escala: { palco: [48, 36, 28], folha: 22, item: 20, campo: 19, ficha: 16, corpo: 15, controle: 14, apoio: 13, miúdo: 12 }   # 12 só em eixo, régua de tempo e destino no celular
espaço: [4, 8, 16, 20, 28, 36]      # entre fichas 16, palco e coluna 28, margem da página 32 (16 no celular)
raio: { folha: 24, ficha: 22, menu: 18, imagem: 14, controle: metade da altura }
alvo: { ponteiro: 44, toque: 48, linha: 50, pílula: 52, navegação: 78 }   # área de toque. O desenho pode ser menor: ferramenta 36, cápsula 40
largura: { larga: 1100, média: 760, ficha: 420, leitura: 65ch }
```
## Lugares
- Comece a navegação com a marca do produto, sem repetir o nome (landing page: `references/produtos.md`). Ponha até seis destinos no alto, com ícone, nome à vista e ordem fixa. Marque o atual com tinta, peso e um traço de 30 por 3.
- Abaixo de 760, desça os destinos para uma barra inferior e deixe no alto a marca e a busca. Mais de seis destinos ou painel denso: lateral, conforme `references/produtos.md`.
- Dê um destino a cada tarefa, nunca a cada tipo de ajuste. Cada destino tem URL própria e guarda busca, filtro, rolagem e ficha aberta.
- Faça da primeira tela o palco: título, uma linha de fato, uma ação principal e o que mais se muda à mão. A peça focal vem do produto e sangra pela borda.
- Deixe o ajuste do trabalho ao lado do trabalho e o ajuste do app em Ajustes, o último destino, em uma página de fichas sem abas.
- Reserve a ponta direita ao que está em curso e à busca. Clicar no que está em curso leva ao trabalho e nunca cancela.
- No detalhe, ponha uma seta à esquerda do título. Seta, `Esc` e clique no destino atual voltam à lista no mesmo ponto. Com mais de dois níveis, escreva o caminho.
## Ficha de vidro
- Junte em uma ficha os ajustes de um assunto, com ícone na cor escolhida e nome de uma ou duas palavras.
- Mude o valor na própria linha e aplique na hora. Nunca abra outra tela para trocar um valor.

| Valor | Linha |
|---|---|
| Liga ou desliga | chave de 46 por 26 à direita. A linha inteira é o alvo |
| Até quatro opções com palavras, ou sete de até quatro letras | trilho com todas à vista. A escolhida leva tinta a 18%, fio de 50% e peso. Não coube, o trilho desce para baixo do nome |
| Mais opções ou nomes longos | lista que abre no lugar, sobre as linhas de baixo, sem empurrar |
| Número contínuo | faixa com o número à direita. O rastro nasce no valor de fábrica. Clicar no número edita e dois cliques na faixa voltam ao de fábrica. No toque, tocar no número volta, com Desfazer |
| Ação ou folha | seta, lápis ou ícone à direita |
| Fato só para ler | sem sinal, em tom de detalhe |
- Mostre até cinco linhas. Guarde o resto na mesma ficha, sob "Mais", que abre no lugar. Separe linhas com um fio.
- Ficha com assunto demais recolhe: fechada, mostra o nome e o resumo do que vale. Inspetor de item selecionado é uma placa só, com assuntos em linhas de 44 e um aberto por vez.
- Nunca ponha ficha dentro de ficha nem dentro de folha. Fixe a coluna de cada ficha, a mais usada primeiro: três colunas a partir de 1100, duas de 760 a 1100, uma abaixo.
- Explique termo técnico em dica no nome, no ponteiro e no foco, ligada por `aria-describedby`. No toque, em apoio sob o nome.
- Ofereça a ficha **Aparência**: tema (Escuro, Claro, Sistema), dez cores, sons, animar fundo e tamanho. Salve e aplique antes da primeira pintura. Em site de marca, só o tema.
## Lista e estante
- Mostre coisas (pessoas, arquivos, etapas) em lista sem caixa: ícone, nome, detalhe e um dado à direita. A ação rara fica no "..." sempre visível.
- Mostre obras (vídeos, livros, projetos) em estante de capas. Sem imagem, a capa traz o título.
- Na capa, a ação é um disco translúcido que aparece no ponteiro e no foco. Repita-a no clique direito e no toque longo. Sem ponteiro, ela fica à vista.
- Ordene a barra: filtro, campo Filtrar, modo de ver e, à direita, criar. Lista vazia diz o que falta e como começar. Busca vazia oferece limpar o filtro.
- Dissolva no chão os últimos 24 px da área que rola: a borda nunca corta uma linha a seco.
## Central, folhas e menu
- Abra a Central com `Ctrl+K` ou pela busca, sobre qualquer tela. Ela acha ajustes, coisas e ações, nesta ordem, e mostra o próprio controle, que a pessoa muda ali.
- Aceite sinônimo e nome antigo. Vazia, mostre os últimos ajustes ou os quatro mais comuns. Dispense a Central se tudo cabe em uma página.
- Abra camada só por gesto da pessoa, uma por vez, e devolva o foco à origem.

| Conteúdo | Camada |
|---|---|
| Acompanha a tela ou edita um item | folha à direita, sem escurecer. A tela cede a largura dela, e nenhum controle fica coberto. Abaixo de 900, ela prende o foco. No celular, sobe de baixo |
| Decisão ou perda sem volta | folha no centro, com o verbo inteiro no botão |
| Ajuste rápido ou ação rara | menu junto do botão ou do ponteiro |
- `Esc` fecha uma camada: lista, número em edição, folha, seleção, detalhe. `Esc` nunca troca de destino.
## Cor
- Calcule cada tom em OKLCH: claridade fixa, croma da cor vezes o fator, matiz da cor. Rode `python3 "S/scripts/tons.py" cobre` ou `tons.py MATIZ CROMA` para obter os tons em hex e o contraste.

| Tom | Uso | Escuro: claridade, fator | Claro: claridade, fator |
|---|---|---|---|
| céu / chão | fundo, do alto à base | 0.28, 0.5 / preto | 0.94, 0.2 / 0.975, 0.03 |
| ficha | folha e menu cheios; ficha a 62% sobre o fundo vivo | 0.196, 0.16 | 0.992, 0.01 |
| tinta | texto e ação principal | `#f7f7f8` | 0.22, 0.2 |
| apoio / detalhe | texto secundário / metadado | 0.83, 0.13 / 0.71, 0.17 | 0.4, 0.2 / 0.47, 0.2 |
| chama | ícone de ficha, chave ligada, rastro e progresso. Nunca texto | 0.69, 1 | 0.47, 1.1 |
| onda / sobre | fitas do fundo / texto sobre a tinta | 0.8, 0.5 / 0.163, 0.3 | 0.62, 0.9 / 0.985, 0.02 |
| vermelho / âmbar / melhora | sair, parar, remover, gravando e erro / pausa e atenção / ganho | `#ff8886` / 0.8 .095 78 / 0.8 .095 158 | 0.49 .17 25 / 0.48 .1 70 / 0.45 .095 158 |
- Mostre a cor escolhida em pouco: ela marca estado e avanço, não decora. Cor de estado vem sempre com palavra ou ícone.
- Dez cores (matiz, croma): Rubi 20 .095, Cobre 48 .085, Dourado 84 .08, Oliva 120 .065, Verde 158 .07, Turquesa 222 .076, Azul 256 .085, Violeta 296 .085, Rosa 352 .085, Grafite 250 .012.
- Mantenha o croma em `.095` ou menos: acima vira neon. No escuro, a chama de Rubi é `oklch(.64 .14 20)`, para não se confundir com erro. Imagem em edição fica sobre base neutra `oklch(.16 0 0)`.
## Fundo e vidro
- Desça do céu ao chão. Desenhe duas fitas finas e poucas fagulhas no terço inferior, ligadas a um sinal real do produto. Apague-as atrás de texto solto e de lista. Pare sem foco, em trabalho pesado e em movimento reduzido.
- Use vidro só sobre fundo vivo ou imagem: desfoque 24, fio de 7% da tinta em volta e linha de luz a 17% no alto. Sem desfoque, use 80% da ficha. Vidro sobre fundo liso é tell (K25).
- No escuro, dissolva a base da arte no chão. No claro, mostre-a inteira em moldura de raio 14: escuro sobre branco vira mancha. Com arte de tela cheia, o palco fica escuro nos dois temas.
- Nunca ponha selo nem rótulo pequeno em caixa alta sobre o título (K2, L5).
- No celular, some `env(safe-area-inset-*)` à barra e à folha, e use `interactive-widget=resizes-content` para o teclado não cobrir o campo.
- Prove 390, 640, 960 e 1120 de largura, com a mesma letra e o mesmo respiro.
