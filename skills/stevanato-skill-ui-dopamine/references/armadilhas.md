# Armadilhas de implementação: sintoma, causa e conserto (leia pelo sintoma)
| Sintoma | Causa | Conserto |
|---|---|---|
| visto aparece antes da barra cheia | o relógio da operação manda na confirmação | complete a barra ainda em `carga`, espere um quadro pintado, depois `feito` |
| botão muda de largura entre fases | rótulos de tamanhos diferentes | empilhe todos na mesma célula, com um invisível do maior texto |
| ícone longe do texto curto | ícone e texto empilhados em grupos separados | empilhe o par inteiro por fase |
| vermelho passa por bege até o verde | cor interpolada entre dois matizes | troque por opacidade de duas camadas ou corte |
| peça some em um quadro no fim da fase | regra que redeclara `transition` sem `display` | repita `display ... allow-discrete` ou use só opacidade |
| dezenas de camadas com a tela parada | animação infinita pausada em repouso | tire a peça do desenho em repouso |
| `Esc` fecha o `<dialog>` no meio do trabalho | o Chromium só deixa cancelar o primeiro | trate `Escape` no `keydown` em captura, com uma pilha de camadas |
| botão preso esperando arquivo | o seletor fechou sem escolha | ouça `cancel` no `input[type=file]` |
| segundo arquivo solto some | trava sem aviso | diga que ficou na fila ou por que foi recusado |
| linha pisca quando o fantasma vira dado | o fantasma sai opaco e a linha entra apagada | troque no lugar e acenda só o que é novo |
| vizinhos descem quando uma linha trava | o motivo ganha linha própria | caiba o motivo na altura mínima da linha. Trilho de opções não trava |
| página abre rolada e com foco em um botão | `id` do elemento igual ao `#destino` da URL | dê prefixo ao `id` do lugar e nunca repita a âncora |
| erro ao confirmar número com `Enter` | tirar o campo focado dispara `blur` e fecha de novo, e o mesmo `Enter` clica no botão que voltou | guarde que já fechou antes de remover e chame `preventDefault` |
| menu e balão fora do lugar com zoom | `getBoundingClientRect` vem em px da tela | divida pela escala antes de posicionar |
| discos de cor todos iguais | `--tom` calculado só na raiz é herdado pronto | declare os tons em `:root, [data-cor]` |
| lista aberta por baixo da ficha vizinha | desfoque cria contexto de empilhamento | suba a ficha com `:has([aria-expanded="true"])` |
| vidro perde o desfoque | máscara, opacidade ou filtro em um ancestral isola o fundo | dissolva a borda com uma faixa por cima, nunca com máscara na área que rola |
| clique perdido na troca de tema | a camada da transição cobre a tela | `::view-transition { pointer-events: none }` |
| capa treme sob o ponteiro | o alvo sobe junto e escapa do ponteiro | mova só a arte dentro do alvo |
| um item aceso pelo teclado e outro pelo ponteiro | dois estados independentes | leve o foco ao item sob o ponteiro |
| botão anda 3 px no celular | coluna de grade `auto` cede | `minmax(0, 1fr)` |
| tudo anda em X quando o conteúdo cresce | barra de rolagem aparece | `scrollbar-gutter: stable` no contêiner que rola |
| prova aprova estado que não rodou | amostra lenta ou só um tamanho | meça por quadro, no estreito e no largo, em cada estado |
| número fica no valor antigo no navegador sem janela | tempo virtual congela `requestAnimationFrame` | prove em tempo real |
| a sonda acusa repouso logo após o gesto | a volta do ponteiro ainda anima | espere as transições finitas e meça de novo |
