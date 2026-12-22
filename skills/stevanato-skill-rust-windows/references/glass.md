# Premium Glass (leia antes de compor a primeira janela)
| Elemento | Parâmetro |
|---|---|
| Cena | Use uma arte contínua em modo cover. No padrão Speak, desenhe lâminas curvas de vidro fumê em fundo grafite 16:10. Concentre os reflexos finos de champanhe e prata no terço inferior e à direita. Deixe o centro e o alto à esquerda escuros. |
| Conteúdo visual | Se a tarefa gira em torno de uma capa, use a própria capa autorizada como panorama, como no Chimera. Escureça a área do texto. Evite cobrir a imagem com uma segunda ilustração. |
| Superfícies | Use fundo `#0b0c0e`, painel sólido `#212226`, barra `#17181c`, texto `#f7f7f8` e secundário `#c2c4cc`. Centralize os valores no tema. |
| Acentos | Reserve `#ffda55` à ação principal, foco e seleção. Use tinta grafite sobre ouro. Combine sucesso `#68e8ab` e falha `#ff8886` com ícone e texto. |
| Tipografia | Use Geist local licenciada, corpo 15 com peso 450 e ações 650. Se faltar, use Segoe UI do sistema ou a fonte local disponível. Confira acentos, números tabulares e fallback de glifos. |
| Geometria | Use passo de 8, campos com raio 12, painéis com raio 24 a 26 e barra de 60. Reserve vidro a superfícies que flutuam sobre a cena. Agrupe itens afins no mesmo plano. |
| Controles | Reserve 44 × 44 pontos lógicos ou pixels CSS para o alvo principal. Use ícones de traço consistente, rótulo acessível e foco externo de 3. No egui, exponha tipo, nome e estado com `widget_info` e AccessKit. |
| Resposta | Mostre a pressão de imediato. Use 180 a 200 ms para mudar estado e até 520 ms para o reflexo de hover ou foco. Mantenha o foco visível sem esperar a animação. |
| Ação | Mostre espera no próprio controle, bloqueie repetição e preserve a largura. Mostre porcentagem só com progresso mensurável. Confirme sucesso apenas quando a operação terminar. |
| Movimento | Com movimento reduzido, retire deslocamentos e animação ambiente. Sem foco, reduza a frequência. Pause a decoração na bandeja ou minimizado. Em repouso estático, redesenhe só por evento. |
| Alternativa opaca | Em alto contraste, respeite as cores do sistema. Sem transparência, arte ou filtro, use painel sólido, separador e foco nítido. Preserve o acesso e o significado de cada ação. |

## egui
- Para PNG embarcado, incorpore [glass.rs](../assets/glass.rs) ao módulo visual. Carregue `Glass::from_png` uma vez por arte com o contexto egui e os bytes. Trate erro com a alternativa opaca.
- Pinte `background` com o painter da área inteira. Pinte `pane` com o mesmo sistema de coordenadas antes do conteúdo de cada painel. Recorte os filhos na área interna. O módulo amostra a arte estática.
- Para ferramentas como o Speak, abra em 1080 × 680 com mínimo de 360 × 460. A partir de 900, use lateral de 264 se houver navegação. Abaixo de 900, recolha para 44. Abaixo de 580, leve os controles à base e preserve o centro para a tarefa.
- Para edição densa, parta de 1180 × 780 com mínimo de 840 × 560 se a área útil permitir. Preserve precisão no canvas. Desloque inspetores para abas antes de encolher a ferramenta.

## Tauri
- Aplique ao painel fumê `background: #191a1fcc` com `backdrop-filter: blur(26px) saturate(135%)` sobre a cena única.
- Dê relevo com `box-shadow: inset 0 1px 1px #ffffff29, inset 0 -1px 1px #b6bed214, 0 10px 32px #05060728` e borda de 1 px em `#ffffff17`.
- Na navegação flutuante, use raio 32 e marque a rota ativa com filete dourado de 3 px. Em janela estreita, compacte os rótulos sem esconder a ação principal.
- Mantenha texto e controles fora da camada filtrada de fundo. Confira que nenhum ancestral recorta o foco ou intercepta o ponteiro.

**Prova do material** | Atravesse uma faixa clara da arte com o limite do painel. A faixa deve continuar no mesmo lugar, suavizada sob o vidro, com luz direcional na borda. Se o fundo recomeçar dentro de cada painel, corrija as coordenadas.

**Armadilha no egui** | Uma textura de 2560 × 1600 interrompeu o ensaio em debug com limite de 2048. Ao trocar o carregador, preserve o ajuste ao `max_texture_side` antes do upload.
