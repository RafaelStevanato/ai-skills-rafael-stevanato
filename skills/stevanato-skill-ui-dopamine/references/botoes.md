# Botões: família de ação, cor, ícone, vão e exclusão (leia quando criar ou mudar botão: cor, ícone, estado que não vale, ação de linha ou exclusão)
Botão de ação = `<button>` que faz algo na tela (grava, lê, baixa, copia, abre superfície): é cheio, colorido e vivo. Link que só navega (`<a>`) segue `references/visual.md`. Estados e animação: `references/fases.md`.

## 1. Família de ação (ação diferente = cor e ícone diferentes)
| Família | Ações (exemplos) | Gesto do ícone no hover |
|---|---|---|
| gravar | salvar, anexar, criar, confirmar, enviar, editar | cresce a `scale(1.1)` |
| arquivo | baixar, exportar, imprimir | desce 2 px |
| ler | ver, copiar, abrir | cresce a `scale(1.1)` |
| andar | avançar, voltar, fechar, cancelar, desfazer | desliza 2 px no sentido do movimento |
| excluir | apagar, tirar, remover | gira -12 graus |
- 1 token de cor por família, em fundo cheio. Texto e ícone com contraste >= 4.5:1 sobre a cor da família, sobre a cor de feito e sobre a cor de erro: meça os 3.
- 2 famílias nunca dividem cor. Família nova só para função nova, com cor e gesto que nenhuma outra usa (ex.: processo de IA).
- A cor de feito é estado: nenhum botão em repouso a veste. O vermelho é só da família excluir e do estado de erro.
- O gesto move só o ícone, só em repouso; no clique o ícone vira o aro das fases.

## 2. Nenhum botão apagado
- Bana em botão de ação: cinza | `ghost` | `link` | `opacity` abaixo de 1 | `disabled` nativo | ação que só aparece no hover.
- Ação que não vale agora fica no vão, em contorno da cor da própria família (borda e texto na cor, fundo da superfície). Atributo e resposta ao clique: `references/fases.md`, seção 4.
- Hierarquia sem apagar ninguém: o próximo passo do operador ganha 1 halo que pulsa (no máximo 1 por tela) e os outros botões seguem cheios. Tamanho e lugar fazem o resto.
- Ação de linha: até 3 botões por linha, em vãos de coluna fixa (mesma ordem em toda linha), cada um com a cor e o ícone da família; da 4ª em diante, 1 menu `⋯`.
- Gatilho `⋯`: botão cheio da família ler, sempre visível, `aria-label` "Mais ações"; fica em `espera` com o menu aberto.
- Item do menu: cor e ícone da própria família. O item excluir abre o card de atrito da seção 3.

## 3. Exclusão
- Botão da família excluir + 1 card de atrito antes de executar: o operador digita para confirmar. O texto ou a senha do atrito vem do brief; sem brief, o nome do item.
- Atrito não é segurança: nunca descreva o card como proteção de dado.
- Fases do card: `references/fases.md`, seção 3 (abre superfície). A linha excluída apaga enquanto o card fecha.
- Entrada errada: frase de erro no card + `nega` no botão. Nada fecha.
- Pronto quando todo botão de ação da tela tem família no campo `families` do PRE-FLIGHT e nenhum par de famílias divide cor.
