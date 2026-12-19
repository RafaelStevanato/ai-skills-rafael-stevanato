# Botões: família de ação, cor, ícone, vão e exclusão (leia quando criar ou mudar botão: cor, ícone, estado que não vale, ação de linha ou exclusão)
Separe ações que executam trabalho, controles de navegação e marcos de progresso. Use `references/dopamina.md` para o hover compartilhado e `references/fases.md` para operações.
- Ação principal com verbo específico, preenchimento intenso e relevo. Comece com altura de 48 px, borda de 2 px e raio de `references/tokens.md` em telas táteis.
- Ação secundária com superfície mais calma e contorno legível. Ícone sem texto exige nome acessível. Link de rota mantém semântica de link.
- Em marcos, o símbolo e a cor mostram estado, conforme `references/trilha.md`. Não trate etapa futura consultável como ação indisponível.

## 1. Família de ação (ação diferente = cor e ícone diferentes)
| Família | Ações (exemplos) | Gesto do ícone no hover |
|---|---|---|
| gravar | salvar, anexar, criar, confirmar, enviar, editar | abra o sinal de mais ao criar ou incline o avião ao enviar |
| arquivo | baixar, exportar, imprimir | desce 2 px |
| ler | ver, copiar, abrir | desloque a folha da frente ao copiar ou abra a pasta ao consultar |
| andar | avançar, voltar, fechar, cancelar, desfazer | desliza 2 px no sentido do movimento |
| excluir | apagar, tirar, remover | gira -12 graus |
- Use um token por família de operação. Meça contraste de texto e ícone >= 4.5:1 nos três fundos (família, feito e erro).
- 2 famílias nunca dividem cor. Família nova só para função nova, com cor e gesto que nenhuma outra usa (ex.: processo de IA).
- A cor de feito é estado: nenhum botão em repouso a veste. O vermelho é só da família excluir e do estado de erro.
- Mova apenas o ícone em repouso. Ao iniciar trabalho, ceda esse espaço ao aro das fases.
- Compare os tokens de `families` do PRE-FLIGHT aos fundos renderizados. A sonda não verifica a paleta.

## 2. Nenhum botão apagado
- Bana em botão de ação: cinza | `ghost` | `link` | `opacity` abaixo de 1 | `disabled` nativo | ação que só aparece no hover.
- Ação que não vale agora fica no vão, em contorno da cor da própria família (borda e texto na cor, fundo da superfície). Atributo e resposta ao clique: `references/fases.md`, seção 4.
- Destaque apenas o próximo passo. Use o halo só se ajudar a localizar a ação. Mantenha as demais legíveis e estáveis.
- Ação de linha: até 3 botões por linha, em vãos de coluna fixa (mesma ordem em toda linha), cada um com a cor e o ícone da família; da 4ª em diante, 1 menu `⋯`.
- Gatilho `⋯`: botão cheio da família ler, sempre visível, `aria-label` "Mais ações"; fica em `espera` com o menu aberto.
- Item do menu: cor e ícone da própria família. O item excluir abre o card de atrito da seção 3.

## 3. Exclusão
- Botão da família excluir + 1 card de atrito antes de executar: o operador digita para confirmar. O texto ou a senha do atrito vem do brief; sem brief, o nome do item.
- Atrito não é segurança: nunca descreva o card como proteção de dado.
- Fases do card: `references/fases.md`, seção 3 (abre superfície). A linha excluída apaga enquanto o card fecha.
- Entrada errada: frase de erro no card + `nega` no botão. Nada fecha.
- Pronto quando `families` distingue ações, navegação e marcos, e cada família de operação tem cor e gesto consistentes.
