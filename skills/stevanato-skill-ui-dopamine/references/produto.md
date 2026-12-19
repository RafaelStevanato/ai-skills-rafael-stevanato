# Produto mobile-first (leia antes de desenhar a navegação ou refazer uma interface de aplicativo)
| Intenção dominante | Estrutura inicial | O que fica em evidência |
|---|---|---|
| Retomar um percurso com ordem útil | Trilha vertical, `references/trilha.md` | Etapa atual entre as concluídas e as próximas |
| Encontrar ou comparar algo | Lista com busca ou tabela, `references/interacao.md` | Valor que diferencia os itens, seleção e ação de cada linha |
| Executar uma tarefa de precisão | Modo foco, `references/interacao.md` | Original, ferramenta em uso, posição e saída |
| Consultar o resultado | Resumo com detalhe sob demanda | Mudança confirmada, pendências e uma ação de retorno |

## 1. Parta da tarefa
- Percorra a versão existente no celular até voltar à origem. Identifique o dado que determina a próxima ação e a fonte de cada estado.
- Registre o que tem de sobreviver ao redesign. Inclua rotas salvas, histórico, atalhos, escolha, filtros e qualquer documento usado como referência.
- Adote do Duolingo a leitura imediata do caminho, a resposta tátil e a continuidade. Derive formas, personagem, voz e paleta da marca do produto.
- Pronto quando cada tela tem uma intenção dominante e o percurso de ida e volta conserva os dados necessários.

## 2. Componha primeiro para o polegar
- Topo compacto com contexto e poucos indicadores reais. Abra o detalhe pelo próprio indicador. Remova o painel fixo que troca de título durante a rolagem.
- Centro com uma coluna para a tarefa. Dê o primeiro plano ao que a pessoa pode fazer agora. Mostre o benefício de retomar com uma ação concreta, como "Retomar leitura".
- Barra inferior persistente com 3 a 5 destinos essenciais, ícone próprio e rótulo curto. Diferencie o atual por forma e cor. Reserve "Mais" para destinos secundários quando necessário.
- Preserve `env(safe-area-inset-bottom)`, espaço real da barra e área do teclado virtual. O último item deve rolar por inteiro para fora dessas áreas.
- Abra o detalhe solicitado em ficha inferior no celular e diálogo central em tela larga. Dê título, contexto, progresso, ação e saída. Aceite fechar por botão e Escape, mesmo se houver gesto de arrastar.
- No desktop, disponha os destinos na lateral esquerda. Preserve ordem, URL e seleção ao redimensionar.
- Quando houver lateral, ofereça recolher e expandir por botão de 44 px com nome acessível, `aria-controls`, `aria-expanded` e foco visível.
- Parta de 248 px aberta e 84 px recolhida. Ajuste ao conteúdo. Recolha em 360 ms com `cubic-bezier(.22, 1, .36, 1)` e devolva o espaço ao painel.
- Ao recolher, deixe só os ícones centrados, nomes acessíveis e indicação da seleção. Preserve acesso por teclado, identificação por foco e mensagens de erro.
- Salve a escolha localmente e leia antes da primeira pintura. Se o armazenamento falhar, mantenha a escolha em memória.
- No celular, preserve os rótulos e a navegação móvel. Não sobrescreva a preferência do desktop.
- Mantenha uma navegação global ativa por vez. Use a largura onde o conteúdo deixa de caber como ponto de troca. No Exams, a troca ocorre em 960 px.
- Pronto quando a próxima ação cabe na primeira tela, a última fica alcançável e nenhum controle concorre com uma cópia em outra barra.

## 3. Construa uma linguagem visual contínua
- Use a mesma família de formas, raios, traços, luz e resposta nos controles de entrada, navegação, listas, progresso, ajustes e resultados.
- Reserve a maior saturação e o relevo mais forte ao que conduz a tarefa. Dê contraste aos demais controles com superfície, texto, contorno e ícone. Consulte `references/visual.md`.
- Crie ícones de destino reconhecíveis por silhueta. Use faces coloridas, cantos macios e luz do mesmo lado. Reserve ícones lineares para utilidades como fechar, voltar e trocar tema.
- Use tipografia arredondada com pesos fortes em títulos curtos e ações. Confira acentos e números em português. Dê à leitura longa uma família confortável e ao documento a sua tipografia original.
- Use um personagem ou objeto 3D próprio para comunicar estudo, pausa, conclusão ou uma próxima ação. Varie pose e expressão. Preserve material, escala, direção de luz e sombra de contato.
- Reaproveite ativos adequados antes de criar outros. Reserve as dimensões desde o primeiro quadro. Oculte a arte redundante de leitores de tela. Dê equivalente textual a toda informação exclusiva da arte.
- Use `references/tokens.md` para calibrar os dois temas. A hierarquia deve sobreviver à retirada de cor, de movimento e de ilustração.
- Pronto quando o destino, a seleção e o estado atual são reconhecíveis em todos os fluxos, inclusive em modo foco.

## 4. Confira o percurso
- Em 390 × 844, entre, consulte uma etapa ou item, execute a ação e volte. Repita em tela larga. Use 320 px para conferir nome longo, zoom e sobreposição junto às bordas.
- Alterne tema e orientação com uma seleção feita. Recarregue nas duas posições e confira o retorno sem piscar.
- Teste teclado, armazenamento bloqueado e ida ao celular e volta ao desktop com a lateral recolhida.
- Pronto quando posição, escolha, foco e progresso permanecem coerentes, sem esconder o último item, perder o contexto ou acrescentar uma espera à navegação.
