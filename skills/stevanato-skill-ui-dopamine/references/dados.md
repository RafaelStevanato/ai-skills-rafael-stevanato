# Dados: tabela, formulário, carga e lista viva (leia quando a tela mostra ou recebe dado)
## Tabela e lista
- Mostre só a coluna que muda a decisão, três ou quatro por padrão. O resto vai para o detalhe à direita.
- Número à direita com `tabular-nums`, texto à esquerda. Se a lista passa de uma tela, fixe o cabeçalho sobre uma placa de ficha. Separe por fio, sem borda vertical e sem linha zebrada.
- Deixe a ação da linha em coluna fixa, na mesma ordem. O valor pode ser o controle: clique no código para copiar, na data para mudar.
- No estreito, a linha vira bloco: nome e valor no alto, detalhe embaixo, "..." à direita. Nunca role a página de lado.
- Lista viva: o botão pertence ao lugar, não ao item. Dado novo espera em "3 novos" quando a pessoa está lendo.
- Ordene pelo que vence ou pelo mais recente e diga qual é a ordem. Guarde ordem, filtro e rolagem.
- Gráfico mostra eixo, unidade e comparação. O eixo é a exceção que aceita letra de 12.
## Formulário
- Peça só o que não dá para derivar: endereço vem do CEP, moeda e data do idioma, e a última escolha volta marcada.
- Aceite entrada solta: tire espaço, traço, ponto e símbolo na leitura. Guarde o valor puro e formate ao sair do campo.
- Nunca bloqueie digitação, colagem, preenchimento automático ou cursor com máscara rígida. Use `type`, `inputmode` e `autocomplete` em todo campo.
- Fatie valor longo: `(11) 98765-4321`, `01310-100`, `123.456.789-09`, `4242 4242 4242 4242`.
- Ponha o rótulo à vista em cima do campo e o erro embaixo, no lugar reservado. Exemplo não substitui rótulo.
- Valide ao sair do campo e ao enviar. No envio com falha, leve o foco ao primeiro erro e mantenha tudo digitado.
- Use uma página. Divida em passos só quando o próximo depende da resposta anterior, com "Etapa 2 de 4" e rascunho salvo.
- Em ajuste, não há botão salvar: aplique na hora. Em registro com vários campos, há um só, no fim da leitura.
## Carga e rede
- Fantasma tem a caixa do maior estado, inclusive o de erro. Cada parte entra quando chega. Nada em volta se desloca.
- Dado antigo fica à vista com "Atualizado há 5 min" enquanto o novo chega. Só o que falta vira fantasma.
- Passou de 10 s: diga o que está acontecendo e deixe sair. Sem rede: mostre o que há, guarde a mudança e diga que será enviada.
- Falha parcial mostra a parte boa e o conserto da outra. Tentar de novo repete só o que falhou, sem duplicar o registro.
- Nunca mostre carga e vazio como a mesma tela. Vazio tem uma linha e uma ação.
## Lugar fixo
- Reserve largura para rótulo que muda e altura para mensagem que chega. Defina `width` e `height` na mídia.
- Use `scrollbar-gutter: stable` no contêiner que rola e reserva de fonte com métrica parecida.
- Número que muda por gesto anda até o valor novo. Número parado não conta desde zero ao abrir.
