---
name: stevanato-skill-rust-windows
description: >-
  Rust no Windows 11. Crie um app desktop com janela, utilitário de bandeja ou launcher em Rust, egui ou Tauri para Windows.
  Use também para um novo app Windows no padrão Kovir Speak, Chimera ou Editor, mesmo sem citar Rust.
  Exclua CLI isolada, serviço, site, automação de outros apps e correção pontual.
---
# Apps Rust para Windows 11
Entregue a primeira janela funcional no padrão visual de `stevanato-skill-ui-dopamine`: fundo vivo, régua, palco e fichas de vidro, com uma ação principal por tela.

1. **Escolha a base uma vez.** Use Rust 2024 com MSVC x64. Preserve a base se o projeto já definiu uma.
   - Para um app novo, siga [egui](references/egui.md). A pintura nativa dispensa um runtime web.
   - Siga [Tauri](references/tauri.md) só por pedido ou para reaproveitar uma interface web ou cliente multiplataforma já definido.
   - Antes de decidir, avalie manutenção, gestão de conteúdo, compatibilidade e consumo. Entre soluções equivalentes, escolha a mais leve e com menos dependências.
   - Comece com um binário. Separe por responsabilidade em módulos. Extraia uma crate ao compartilhar uma operação com outro binário ou isolar uma dependência pesada.
   - Mantenha regras e tipos do domínio independentes de UI e Win32. Faça a tela e os atalhos chamarem a mesma operação com erro tipado.
   - Pronto quando cada regra está em um só módulo e cada dependência atende a um recurso em uso. Confira as features efetivas com `cargo tree -e features` na raiz Rust.
2. **Monte o fluxo UI-first.** Aplique [Acabamento](references/glass.md) em toda janela, inclusive no painel de um utilitário de bandeja.
   - Comece pelo gesto central no palco. Ponha cada ajuste na própria linha, ao lado do trabalho que ele muda. Ligue entrada, operação, resultado e recuperação a um estado local. Separe foco, rascunho e animação do documento.
   - Para conteúdo recorrente, siga [Conteúdo](references/conteudo.md) desde a primeira amostra. Para texto fixo, use os recursos locais do app.
   - Pronto quando a pessoa conclui o fluxo, corrige uma falha e repete a ação sem perder a entrada nem duplicar o efeito.
3. **Integre o Windows.** Antes de conectar recursos reais autorizados, leia em [Windows](references/windows.md) só as linhas dos recursos presentes.
   - Pronto quando cada recurso responde sem bloquear a janela, comunica falha e libera seu estado ao sair.
4. **Confira o executável.** Siga o comando da base escolhida. Abra o app como usuário comum, reduza a janela ao mínimo e percorra o fluxo pelo teclado.
   - Confira a versão mínima do Windows 11 definida para o app, a escala de 100% e uma escala maior. Observe o recorte do vidro, o foco sobre o trecho mais claro e o acesso aos controles.
   - Meça tamanho da distribuição, tempo até a primeira interação, memória e CPU em repouso, em uso e minimizado. Inclua processos filhos. Compare releases no mesmo hardware e investigue regressões.
   - Revise a próxima mudança típica. Se trocar um item, tema ou atalho exigir editar regras alheias, corrija a dependência antes de fechar.
   - Pronto quando o fluxo continua legível e acionável, o app encerra sem órfãos e a prova separa medições e configurações verificadas de hardware, versões e escalas pendentes.

Para corrigir código isolado, use `stevanato-skill-code`. Para avaliar o design ou revisar só uma tela, use `stevanato-skill-ui-dopamine`.
