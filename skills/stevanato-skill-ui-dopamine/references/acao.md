# Ação: botão, barra de conclusão, erro, aviso, movimento e som (leia ao criar ou alterar qualquer gesto)
## Botão
- Ação principal: pílula de 52, peso 650, tinta cheia, cetim `linear-gradient(transparent, rgb(0 0 0 / .12))` e sombra neutra `0 5px 16px`. Uma por vez.
- Folha com ação principal: a pílula do pé tem 44, e a principal da tela recua para translúcida até a folha fechar.
- As demais: pílula ou disco translúcido (tinta a 9%, fio de 7%), ao lado dela. A mesma ação tem o mesmo ícone e o mesmo lugar em toda tela.
- Vermelho só em sair, parar, remover e falha, com palavra ou ícone. Entrar, salvar, baixar e enviar seguem a regra da principal, sem cor própria.
- No ponteiro e no foco, um anel de 2 px corre do alto até embaixo em 520 ms, por fora da pílula. O fundo da translúcida vai a 15%.
- No toque, o anel corre só na principal e só durante a pressão. Desfaça todo estado de ponteiro em `@media (hover: none)`: nada fica aceso depois do dedo.
- Na pressão, comprima a `.985` por 120 ms. Nunca desloque, gire, aumente ou engrosse o controle.
- Rótulo = verbo e objeto, curto e no vocabulário da pessoa. Ícone sem nome à vista leva `aria-label` e dica.
- Rota é link com `aria-current`, não aba. Grupo de opções é uma parada de `Tab`: as setas laterais escolhem.
## Barra de conclusão
Use em ação que conclui trabalho: entrar, salvar, enviar, exportar, pagar. Navegação, seleção, tema, prévia e dispensa respondem na hora, sem barra.

| Fase (`data-fase`) | O botão mostra | Fica |
|---|---|---|
| repouso, sem atributo | ícone e verbo | |
| `carga`, `aria-busy="true"` | o próprio botão enche da esquerda à direita, com gerúndio e percentual | 1 s ou até o resultado, o que demorar mais |
| `feito` | visto e resultado ("Enviado") | 1 s, depois volta ao repouso ou segue |
| `erro` | xis e "Falhou", em vermelho | 1,8 s. A causa fica escrita embaixo até resolver |
- Confira o que foi digitado antes da carga. Campo com erro leva o foco a ele, e o botão nem entra em `carga`.
- Mostre número só com andamento medido. Sem ele, encha até 90% sem número e espere o resultado ali.
- Complete a barra e pinte um quadro cheio antes de confirmar. Na falha, não complete nem mostre visto.
- Reserve a largura do maior rótulo: empilhe os textos na mesma célula e troque a opacidade.
- Ignore clique repetido em `carga` e `feito`. Não trave a tela: a pessoa pode sair, e o andamento vai para uma cápsula na navegação que leva de volta.
- Em linha de ficha, use um fio de 2 px na base e o texto do andamento no detalhe.
- Só mostre `feito` com a resposta real. O que o sistema não vê, como a folha sair da impressora, não recebe visto: diga "Enviado à impressora".
## Carga, erro e controle travado
- Dado que falta nasce como fantasma parado, com a altura final. Dado já visto fica na tela enquanto atualiza. Nunca use tela inteira de espera.
- Em ação reversível, mude na hora e confirme depois. Falhou: volte ao valor anterior e diga por quê no mesmo lugar.
- Escreva o erro embaixo do que falhou, com causa e conserto, até resolver. Nunca apague o que a pessoa digitou.
- Controle que não vale agora fica no lugar com `aria-disabled="true"`, texto em detalhe e o motivo na linha. A principal travada perde a tinta cheia e fica translúcida. Nunca `disabled` nativo nem opacidade reduzida.
- Reserve o espaço do motivo e do erro. Se não couber, prefira uma linha que não trava.
## Aviso, confirmação e desfazer
- O aviso responde a um gesto ou informa que uma tarefa da pessoa acabou longe dela. Fica no alto, sob a navegação, e no celular logo acima da barra inferior. Não rouba o foco. Um por vez.
- Dura 4 s, ou 8 s com ação. Para no ponteiro e no foco. Falha fica até a pessoa fechar.
- Se tem volta, faça na hora e ofereça "Desfazer", também por `Ctrl+Z` enquanto o aviso estiver à vista. Se não tem, confirme em folha no centro, com o verbo inteiro no botão ("Apagar a cópia").
- Exija digitar o nome só em perda grande e definitiva. Isso é atrito, não segurança.
- Nunca use `alert`, `confirm`, modal automático ou aviso de novidade sobre a tarefa.
## Movimento
```yaml
curva: cubic-bezier(.16, 1, .3, 1)   # chega sem passar do alvo
ms: { toque: 120, menu: 200, chave: 300, folha: 420, navegação: 460, anel: 520, tema: 600 }
```
- Anime `opacity`, `transform`, cor e máscara. Nunca altura, margem ou `all`. Largura, só na lateral que recolhe e na pastilha do trilho, que é absoluta. Nunca `ease-in` na entrada.
- Na navegação, o traço corre até o destino e o conteúdo chega de 14 px, na direção certa, já legível e clicável. Voltar vem do lado oposto.
- Na estante, a capa sobe 4 px dentro do alvo parado e ganha o anel. O alvo não se move.
- Troque tema e cor com dissolução da tela inteira, sem bloquear o clique.
- Interrompa e reverta do ponto atual. Mude estado, URL e foco no primeiro quadro. Busca, filtro e atalho não esperam animação.
- Em movimento reduzido, troque o deslocamento por corte ou dissolução curta e pare o fundo. A barra de conclusão continua, pois informa.
- Vete laço decorativo, revelação por rolagem, quique, inclinação no ponteiro e brilho de neon. Só status vivo se move sozinho.
## Som
- Responda com o som do gesto: mover, escolher, ligar, desligar, aba, voltar, abrir, confirmar, concluir e erro. Copie as receitas de `Kit.som`, em `S/assets/kit/kit.js`.
- Toque só o mais forte de cada gesto, curto e baixo. Todos pertencem à mesma escala. Som nunca é o único sinal.
- Cale enquanto o produto grava, narra ou reproduz. Nada soa sozinho.
- Em app, a chave **Sons da interface** nasce ligada. Em site aberto a visitantes, nasce desligada. No celular, siga o modo silencioso.
## Teclado
- App de desktop: `Ctrl+1` em diante e `Ctrl+Tab` trocam de destino, e `Ctrl+,` abre Ajustes. Na web, os dois primeiros são do navegador: use `Alt+número`. `Ctrl+K` abre a Central nos dois.
- Tecla sem modificador cala em campo de texto e com folha aberta. Mostre o atalho no controle ou na dica.
- O foco nunca cai no vazio: item que sai passa o foco ao vizinho, e destino novo recebe o foco ao abrir.
- Menu e lista: setas andam, `Enter` escolhe, `Esc` fecha e devolve o foco. Ponteiro e teclado acendem o mesmo item.
