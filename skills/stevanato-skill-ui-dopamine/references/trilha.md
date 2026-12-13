# Trilha e prévia local (leia ao criar progresso sequencial ou detalhes pelo primeiro toque)
| Dado real | Representação | Ação |
|---|---|---|
| Concluído | Visto e cor de conclusão | Consultar ou rever |
| Atual | Marco maior, símbolo próprio e único aro de destaque | Ver ficha. Atalho "Iniciar" ou "Retomar" entra direto |
| Futuro acessível | Relevo mais discreto e símbolo do assunto | Explorar sem alterar progresso |
| Bloqueio real | Cadeado e requisito por escrito | Explicar como liberar |
| Percurso completo | Chegada e resultado | Revisar ou seguir para o destino real |

## 1. Monte o caminho
- Ordene uma lista semântica por identidade estável. Calcule o estado pelo progresso salvo. Rolagem, visita, hover e abertura da ficha nunca contam como conclusão.
- Abra perto do marco atual. Ao voltar, recupere o ponto consultado. Quando o atual sair da tela, ofereça um atalho com seta na direção correta. Oculte-o também da ordem de foco quando dispensável.
- Alterne as posições de forma contínua. Ligue centros com curvas discretas atrás dos marcos. Preserve a ordem vertical no DOM, no teclado e no desenho.
- Referência do Exams em CSS px, ajustável pelo conteúdo. Coluna até 468, passo entre 100 e 120, centros em 50%, 67%, 74%, 67%, 50%, 33%, 26%, 33%. Marco de 76 × 62 e atual de 84 × 70 no celular.
- Desenhe face, reflexo curto e base inferior mais escura. Reduza a base ao pressionar. Deixe a caixa de toque fixa. Mantenha um pictograma legível no centro.
- Reserve os vãos laterais para uma pose 3D contextual a cada trecho. Comece com uma a cada quatro etapas. Retire a pose antes de sacrificar espaço do marco, do título ou da prévia.
- Pronto quando a pessoa distingue passado, presente e futuro sem ler um cabeçalho, inclusive com uma só etapa ou todas concluídas.

## 2. Reaproveite o mesmo balão
- Mostre número e estado, nome curto em destaque e categoria. Use uma fonte de dados para o balão e a ficha. Exemplo de leitura em três linhas, "Unidade 1 · Atual", "Interpretação", "Língua Portuguesa".
- Ancore a ponta no marco. Prefira o lado com mais espaço. Em coluna estreita, centralize na coluna acima ou abaixo do alvo. Recalcule na rolagem e preserve as margens do topo e da barra inferior.
- Deixe título longo quebrar linha. Mantenha o alvo de origem visível. Evite que tocar no balão ative outro marco por baixo.
- Identifique o botão pelo número e nome completo. Use `aria-current="step"` no atual, `aria-describedby` para o `role="tooltip"` e `aria-haspopup="dialog"` se a ação abrir ficha.
- Reserve links e ações para a ficha. Exiba nela o nome completo, contexto, progresso real e ação adequada. "Retomar" e "Ver etapas" têm destinos distintos.
- Pronto quando há no máximo uma prévia, a mesma informação chega por todos os meios e a simples consulta não muda de tela.

## 3. Resolva cada gesto
| Entrada | Resultado |
|---|---|
| Mouse ou caneta com hover | Entrar mostra o balão. Mover até ele mantém a leitura. Sair da região ou usar Escape fecha. Clique abre a ficha. |
| Toque em marco sem prévia | O primeiro toque concluído mostra o balão e permanece na trilha. |
| Novo toque no mesmo marco | Com a prévia ainda aberta, feche-a e abra a ficha. Sem cronômetro nem gesto de duplo clique. |
| Toque em outro marco ou fora | Troque a prévia pelo novo alvo ou dispense-a. Nunca abra a ficha anterior. |
| Arraste e cancelamento | Preserve a rolagem nativa. Não abra a ficha nem dispare uma ação de progresso. |
| Teclado | Foco visível mostra a prévia. Setas percorrem etapas, Home e End vão aos extremos. Enter ou Espaço abre direto. Escape fecha a camada ativa. |
| Fechar ficha | Restaure o foco no gatilho e preserve a rolagem. |
- Use essa sequência de dois toques apenas em marcos com prévia. Abas, ações diretas, links e atalhos continuam com uma ativação.
- Detecte a modalidade do gesto por `pointerType`. Identifique o primeiro toque em `pointerdown` e decida a ação no `click`. Respeite ativação sem ponteiro por teclado ou tecnologia assistiva.
- Pronto quando um toque em A, outro em B e um novo toque em B abrem só a ficha B, e o mesmo resultado é alcançável por foco e uma ativação.

## Armadilhas observadas no Exams
- O `pointerleave` do toque pode ocorrer antes do `click`. Ignore essa saída para toque ou o segundo toque perde o estado da prévia.
- Um título fixo que muda ao rolar identifica o trecho visível, mesmo que a pessoa esteja consultando outro marco. Vincule o nome ao próprio alvo.
- A ficha no primeiro toque elimina a leitura rápida. Confira as duas etapas com entrada de toque, pois reduzir a largura de uma janela com mouse não reproduz o gesto.
