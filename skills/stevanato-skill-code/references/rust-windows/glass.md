# Acabamento (leia antes de compor a primeira janela)
A aparência segue o padrão da casa. Leia `references/padrao.md`, `references/acao.md` e a seção da base em `references/plataformas.md` de `stevanato-skill-ui-dopamine`. Lá ficam lugares, ficha, cor, movimento, avisos e sons. Sem essa skill, use as medidas da tabela abaixo.

| Elemento | Só no Windows |
|---|---|
| Medida mínima sem a outra skill | Régua de 78 no alto com até seis destinos, ficha com raio 22 e fio de 7%, linha de 50, pílula de 52 em tinta cheia para a única ação principal, alvo de 44, corpo 15 com pesos 450 e 650. |
| Cor sem a outra skill | Fundo do `#3a2216` ao preto, ficha `#1a1310`, texto `#f7f7f8`, apoio `#cec5c1`, detalhe `#aa9f9a`, ícone e progresso `#c78b6d`, erro `#ff8886`. Centralize no tema. |
| Fonte | Geist local licenciada. Se faltar, Segoe UI Variable do sistema. Confira acentos, números tabulares e reserva de glifos. |
| Cena | Fundo vivo desenhado ou a arte do conteúdo como panorama. Uma cena por janela, contínua atrás de todas as fichas. |
| Acesso | No egui, exponha tipo, nome e estado com `widget_info` e AccessKit. Foco à vista sem esperar a animação. |
| Repouso | Sem foco, reduza a frequência. Na bandeja ou minimizado, pare a decoração. Em repouso, redesenhe só por evento. |
| Alternativa opaca | Em alto contraste, use as cores do sistema. Sem transparência, arte ou filtro, use ficha sólida, fio e foco nítido. Preserve toda ação. |

## egui
- Com arte em PNG, incorpore [glass.rs](../../assets/rust-windows/glass.rs) ao módulo visual. Carregue `Glass::from_png` uma vez por arte com o contexto egui e os bytes. Trate erro com a alternativa opaca.
- Pinte `background` com o painter da área inteira e `pane` com as mesmas coordenadas antes do conteúdo de cada ficha. Recorte os filhos na área interna. O módulo amostra arte estática.
- O véu de `pane` nasce grafite e o aro nasce branco, com fio de 7% e luz de 17% no alto. Troque o véu pela ficha do tema a 62%. No tema claro, use a tinta escura no aro, com o mesmo alfa, e preto a 12% na sombra.
- Abra em 1120 × 760 com mínimo de 360 × 460. Abaixo de 760, leve os destinos à base. Para edição densa, parta de 1180 × 780 com mínimo de 840 × 560 e desloque inspetores para abas antes de encolher a ferramenta.

## Tauri
- Copie o kit web de `stevanato-skill-ui-dopamine` (`assets/kit/`) e porte as peças em uso ao cliente. Mantenha a cena única atrás das fichas.
- Mantenha texto e controles fora da camada filtrada. Confira que nenhum ancestral recorta o foco ou intercepta o ponteiro.

**Prova do material** | Atravesse uma faixa clara da arte com o limite da ficha. A faixa deve continuar no mesmo lugar, suavizada sob o vidro, com luz no alto. Se o fundo recomeçar dentro de cada ficha, corrija as coordenadas.

**Armadilha no egui** | Uma textura de 2560 × 1600 interrompeu o ensaio em debug com limite de 2048. Ao trocar o carregador, preserve o ajuste ao `max_texture_side` antes do upload.
