# RUST WINDOWS: app desktop, de bandeja ou launcher para Windows 11 (leia quando a Rota do `SKILL.md` apontar)
**Correção em app existente:** pule os passos 1 e 2. Leia só a linha do recurso afetado em [Windows](windows.md) e a de Repouso em [Acabamento](glass.md) se a janela estiver oculta. Preserve o visual do app e prove o caso.

**App ou janela nova:** entregue a primeira janela funcional no padrão visual de `stevanato-skill-ui-dopamine`: fundo vivo, régua, palco e fichas de vidro, com uma ação principal por tela.

1. **Escolha a base uma vez.** Use Rust 2024 com MSVC x64. Preserve a base se o projeto já definiu uma.
   - Para um app novo, siga [egui](egui.md). A pintura nativa dispensa um runtime web.
   - Siga [Tauri](tauri.md) só por pedido ou para reaproveitar uma interface web ou cliente multiplataforma já definido.
   - Comece com um binário. Separe por responsabilidade em módulos. Extraia uma crate ao compartilhar uma operação com outro binário ou isolar uma dependência pesada.
   - Mantenha regras e tipos do domínio independentes de UI e Win32. Faça a tela e os atalhos chamarem a mesma operação com erro tipado.
   - Pronto quando cada regra está em um só módulo e cada dependência atende a um recurso em uso. Confira as features efetivas com `cargo tree -e features` na raiz Rust.
2. **Monte o fluxo UI-first.** Aplique [Acabamento](glass.md) em toda janela nova, inclusive no painel de um utilitário de bandeja.
   - Comece pelo gesto central no palco. Ponha cada ajuste na própria linha, ao lado do trabalho que ele muda. Ligue entrada, operação, resultado e recuperação a um estado local. Separe foco, rascunho e animação do documento.
   - Para conteúdo recorrente, siga [Conteúdo](conteudo.md) desde a primeira amostra. Para texto fixo, use os recursos locais do app.
   - Pronto quando a pessoa conclui o fluxo, corrige uma falha e repete a ação sem perder a entrada nem duplicar o efeito.
3. **Integre o Windows.** Antes de conectar recursos reais autorizados, leia em [Windows](windows.md) só as linhas dos recursos presentes.
   - Pronto quando cada recurso responde sem bloquear a janela, comunica falha e libera seu estado ao sair.
4. **Confira o executável.** Siga o comando da base escolhida. Abra o app como usuário comum, reduza a janela ao mínimo e percorra o fluxo pelo teclado.
   - Confira a versão mínima do Windows 11 definida para o app, a escala de 100% e uma escala maior. Observe o recorte do vidro, o foco sobre o trecho mais claro e o acesso aos controles.
   - Meça tamanho da distribuição, tempo até a primeira interação, memória e CPU em repouso, em uso e minimizado. Inclua processos filhos. Compare releases no mesmo hardware e investigue regressões.
   - Revise a próxima mudança típica. Se trocar um item, tema ou atalho exigir editar regras alheias, corrija a dependência antes de fechar.
   - Pronto quando o fluxo continua legível e acionável, o app encerra sem órfãos e a prova separa medições e configurações verificadas de hardware, versões e escalas pendentes.
