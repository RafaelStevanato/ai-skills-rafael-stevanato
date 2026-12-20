# Botões: família de ação, cor, ícone, vão e exclusão (leia quando criar ou mudar botão: cor, ícone, estado que não vale, ação de linha ou exclusão)
Separe ações que executam trabalho, controles de navegação e marcos de progresso. Use `references/dopamina.md` para o hover compartilhado e `references/fases.md` para operações.
- Ação principal com verbo específico, preenchimento intenso e relevo. Comece com altura de 48 px, borda de 2 px e raio de `references/tokens.md` em telas táteis.
- Ação secundária com superfície mais calma e contorno legível. Ícone sem texto exige nome acessível. Link de rota mantém semântica de link.
- Em marcos, o símbolo e a cor mostram estado, conforme `references/trilha.md`. Não trate etapa futura consultável como ação indisponível.

## 1. Cor por contexto
- Declare a ação no componente compartilhado. Use uma propriedade tipada ou `data-acao` no HTML. Nunca deduza a cor pelo texto, posição ou prioridade.
- Aplique a tabela antes de escolher a família genérica. Use os tons de referência do Financeiro como ponto de partida.
| Ação | Efeito real | Fundo | Gesto do ícone |
|---|---|---|---|
| `entrar` | iniciar sessão | verde `#07624f` | atravesse a porta para dentro |
| `sair` | encerrar sessão | vermelho `#ff7979` | atravesse a porta para fora |
| `excluir` | apagar ou remover item | vermelho `#ff5c5f` | incline a lixeira |
| `download` | baixar ou exportar para o aparelho | azul `#69baff` | desça a seta até a bandeja |
| `visualizar` | abrir ou pré-visualizar documento | branco `#fff` | abra a página |
| `upload` | enviar ou anexar arquivo ao sistema | amarelo `#ffda52` | eleve a seta da bandeja |
- Preserve a cor em repouso, hover, foco, pressão, preenchimento e confirmação. Varie a luminosidade e o relevo. Mostre sucesso com visto e resultado, sem trocar a cor por verde.
- Sinalize qualquer erro em vermelho com X e motivo. Restaure a cor da ação ao voltar. Distinga saída, exclusão e falha pelo símbolo e pelo nome.
- Diferencie fechar uma janela de sair da conta. Separe visualizar de baixar mesmo quando ambos abrem o mesmo arquivo.
- Mantenha a prévia local imediata. A cor do botão não cria uma espera.
- Em fundo claro, delimite branco e amarelo com contorno escuro. Exija contraste de 4,5:1 para texto e ícone e 3:1 para limites e foco.
- Em painéis ERP, use azul para criar ou iniciar, ameixa para registrar sob demanda, ardósia para editar e verde para concluir. Dê precedência às ações da tabela.
- Para as demais famílias, defina um token e um gesto próprios por função. Reutilize-os em telas, menus, diálogos e botões só de ícone.
| Família | Ações | Gesto do ícone |
|---|---|---|
| gravar | salvar, criar, confirmar, editar | abra o sinal de mais ao criar |
| ler | consultar, copiar, abrir menu | desloque a folha da frente ao copiar |
| andar | avançar, voltar, fechar, cancelar, desfazer | deslize no sentido do movimento |
- Compare os fundos renderizados com `families` em cada tema e fase aplicável. Registre a ação, a cor e o contraste. Reprove divergências mesmo se a sonda passar.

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
