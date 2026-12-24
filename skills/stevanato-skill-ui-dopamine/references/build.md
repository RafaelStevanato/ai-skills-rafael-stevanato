# BUILD: método, kit e prova (leia antes de criar, alterar ou revisar tela)
## 1. Antes de editar
- Curto (um componente, sem mudar fluxo nem token): leia o trecho da regra, edite na raiz compartilhada e vá à prova.
- Completo (tela nova, revisão, redesign): percorra a versão atual no estreito e no largo. Registre rotas, atalhos, filtros, histórico e documento que têm de sobreviver.
- Decida e anote para você: a tarefa da tela | a ação principal | as duas ou três mudanças mais frequentes | os destinos | a peça focal do palco | o que fica no "Mais" | o momento em que o avanço se confirma.
- Leia os tokens e componentes do projeto e estenda-os. Nunca crie conjunto paralelo.
- Abra mais uma referência só pelo assunto da tela:

| Se a tela tem | Leia |
|---|---|
| Landing page, ERP, lateral ou primeira tela por tipo de produto | `references/produtos.md` |
| Trilha, prévia por toque, modo foco, prova ou simulado | `references/estudo.md` |
| Tabela, formulário, entrada formatada ou estado de carga | `references/dados.md` |
| egui, Tauri, Android ou outro nativo | `references/plataformas.md` |
| Tailwind, shadcn/ui, cor de marca ou `globals.css` | `references/tokens.md` |
| Texto visível novo | `references/copy.md` |
| Salto, piscada, foco perdido ou botão preso | `references/armadilhas.md`, por sintoma |
## 2. Mock primeiro (tela nova)
- Faça o fluxo completo com dado verossímil do domínio em um arquivo de fixtures no formato previsto da API. Nunca `Lorem ipsum`, `John Doe` ou `Item 1`.
- Inclua nome de 60 caracteres, zero, número de sete dígitos, campo ausente, vazio, carga, falha e sucesso.
- Não crie esquema, migração, endpoint ou chamada real antes de o usuário aprovar a tela.
## 3. Kit web
- Peças, em `S/assets/kit/`: `kit.css` (tons e visual) e `kit.js` (comportamento). Leia do exemplo só o que vai compor:

| Tela | Exemplo inventado | Estrutura |
|---|---|---|
| App, acervo, ajustes, trabalho demorado | `index.html` e `demo.js` | `.app`: a janela fica parada e cada `.lugar` rola |
| Lista densa, registro, formulário | `painel.html` e `painel.js` | `.app` |
| Landing page, preço, artigo | `pagina.html` | `.pagina`: rola inteira, sem JS além do fundo |
- Projeto web sem design system: copie os dois arquivos e carregue `kit.js` no `<head>` sem `defer`. No `<html>`, ponha em `data-chave` o nome do produto, que separa as preferências salvas, e em `data-cor` a cor inicial. Em site, some `data-sons="nao"`. Nunca entregue o exemplo.
- Projeto com framework: porte só as peças em uso para componentes da casa, com os mesmos papéis, medidas e fases. Mantenha nomes, pastas e estilo do projeto.
- Projeto com design system: mantenha as peças e corrija lugares, ação, estados e acesso. Leve os tons por `references/tokens.md`.

| Peça | Chamada |
|---|---|
| Preferência salva | `Kit.valor`, `Kit.muda`, `Kit.ouve` |
| Linha, ficha, colunas, Aparência | `Kit.linha`, `Kit.ficha`, `Kit.grade`, `Kit.aparencia`. Para editar um registro, passe `le` e `grava` no lugar de `chave` |
| Números que filtram, tabela | classes `.numeros` e `.tabela` |
| Campo com rótulo e erro | `Kit.entrada({ nome, ajuda, confere })` e `Kit.valida(...entradas)` |
| Lista redesenhada sem perder o foco | `Kit.redesenha(caixa, ...filhos)`, com `data-ancora` em cada controle |
| Navegação e Central | `Kit.destinos`, `Kit.central` |
| Folha, menu, aviso | `Kit.folha`, `Kit.menu`, `Kit.aviso` |
| Botão que vira barra | `Kit.acao(botao, { icone, nome, indo, feito, antes, trabalho, aoFim, aoErro })`. `antes` valida e pode barrar. `trabalho` recebe `avanca(0 a 1)` |
| Som e fundo | `Kit.som`, `Kit.calar`, `Kit.fundo`. Ponha `data-calma` no bloco de texto seu, e a onda se apaga atrás dele |
- Escreva o estreito e o largo juntos. Use grade com `minmax(0, 1fr)` e consulta de contêiner no conteúdo.
- Nomeie componente pelo domínio (`LinhaDeFatura`), nunca pela forma (`FeatureCard`).
## 4. Melhoria de tela existente
- Corrija nesta ordem: passos e lugares, ações, estados frágeis (rede lenta, erro, vazio), alinhamento, cor, texto, movimento.
- Vete ajuste visual que traga chamada repetida, busca sem cache, risco de XSS ou CSP, dependência nova ou código sem uso. Sem ganho real, pare sem editar.
## 5. Prova (todo turno com edição de tela)
- Rode `python3 "S/scripts/slop_scan.py"` no fecho: sem argumento lê as linhas novas do git, com arquivo ou pasta lê tudo. Passe `.js` e `.ts` de tela pelo nome.
- Corrija toda `FALHA`. Corrija cada `REVISE` ou justifique na linha com `motivo:`. O gate não vê hierarquia, excesso nem salto em execução.
- Com navegador, fotografe 390, 640, 960 e 1120 nos temas escuro e claro. Emule `prefers-reduced-transparency: no-preference`, pois o ajuste do sistema deixa a ficha opaca, e faça uma foto com `reduce`. Abra as fotos e compare com o kit: respiro, letra, alinhamento, uma ação principal.
- Pergunte a cada tela nova: sem a marca, daria para saber de que produto é? Trocaria estas peças para outro produto sem ninguém notar? Se sim na segunda, volte à peça focal.
- Percorra a tela só com o teclado: ordem, foco visível, `Esc`, retorno do foco. Repita o gesto principal por toque.
- Injete `S/scripts/anchor_probe.js`, rode `__ancora.foto()`, passe o ponteiro, clique, falhe e conclua na mesma rolagem, rode `__ancora.confere()`. Exija `FALHA 0`. Botões de mesmo nome levam `data-ancora` único. `sumiu` só passa quando a ação daquela linha acabou de fato.
- Com barra de conclusão, injete `S/scripts/fase_probe.js`, rode `__fase.grava()`, faça um ciclo certo e um com falha, espere o repouso e rode `__fase.confere()`. Exija `FALHA 0`.
- Meça contraste em cada tema. Ligue movimento reduzido e confira que nada some. Aumente a letra a 130% e confira que nada corta.
- Repita só a prova afetada pela correção. Após duas tentativas sem avanço, pare e informe a pendência.
- Declare o que não foi provado: sem navegador, escreva "âncora, fases e teclado não verificados".
- Avaliação com nota é outro modo: `references/avaliacao.md`, só a pedido.
## Manutenção da skill
- Rode `python3 -B "S/scripts/test_slop_scan.py"` (`ok N`), `tons.py` (`tons: ok`) e abra `anchor_probe.test.html` e `fase_probe.test.html`: o título mostra `ok N`.
- Mudou medida, tom ou tempo: mude em `padrao.md` ou `acao.md` e no kit. O teste compara a tabela de tons e os tempos com o kit.
