# Interface (leia ao encontrar uma tela no escopo ou um efeito visual)
Identifique a tarefa principal de cada rota e o estado que indica conclusão. Preserve identidade, informação e ações existentes.
Se `N1` estiver limpo, escale `N2`/`N3` (`references/deep-discovery.md`): percorra 1º uso e uso repetido no celular para cortar passos/atrito e validar rede lenta/erro, vetando adições com polling, fetch sem cache ou peso JS.

| Superfície | Verificação |
|---|---|
| Composição | Distinga a próxima ação pela hierarquia. Retire gradientes, vidro, pílulas e badges sem função. Troque emojis usados como controles por ícones do sistema com nome acessível. Remova metadados fictícios e placeholders visíveis. |
| Mobile | Em 375×812 e 390×844, confira navegação com uma mão, controles de pelo menos 44×44 px e inputs de pelo menos 16 px no iOS. Mantenha zoom e acesso à ação principal com teclado aberto. |
| Modais e drawers | Reserve espaço com `env(safe-area-inset-*)` nas bordas necessárias. Confira rolagem interna, contenção e devolução de foco, fechamento por Escape e retorno à origem. |
| Tablet e desktop | Teste 768×1024, 1280×800 e 1440×900. Confira largura de leitura, densidade, ordem de tabulação, atalhos, hover e `:focus-visible`. Não esconda ação essencial atrás do hover. |
| Semântica | Confira títulos, landmarks, links e botões nativos, rótulos, mensagens de erro e nomes acessíveis. Use `aria-*` só para informação ausente da semântica nativa. |
| Contraste | Meça os estados reais nos temas existentes. Aplique WCAG AA, com 4,5:1 no texto comum, 3:1 no texto grande e 3:1 nos limites e indicadores necessários à identificação dos controles. |
| Estados | Reproduza carregamento, vazio, erro, sucesso e nova tentativa. Preserve os dados preenchidos e reserve espaço para skeletons, imagens e fontes. Respeite `prefers-reduced-motion`. |
| Desempenho | Compare CLS, solicitações e bytes por rota. Adie imagens fora da tela e rotas pesadas. Preserve o conteúdo principal no carregamento inicial. Confirme o uso de CSS e JS nos estados dinâmicos antes de remover. |

## Protocolo visual
1. Suba o servidor local temporário em loopback. Reuse o runner da CI, como Playwright ou Puppeteer. Isole dados e serviços de teste.
   - Registre capturas da base antes da edição e repita a mesma entrada, viewport, tema e fontes depois dela.
   - Pronto quando a versão e a URL local de cada execução estiverem identificadas e as rotas principais mapeadas.
2. Instrumente o navegador antes da navegação. Colete `console.error`, exceções de página, avisos de hidratação, falhas de rede e respostas 4xx/5xx.
   - Percorra cada combinação de rota e viewport da tabela. Acione navegação, formulário, teclado e diálogos existentes.
   - Após estabilizar as fontes e cada mudança de estado, afirme `document.documentElement.scrollWidth <= window.innerWidth`.
   - Compare capturas e árvore de acessibilidade. Meça contraste pelo verificador instalado ou pelas cores computadas sobre o fundo efetivo.
   - Pronto quando não houver overflow, corte de conteúdo, erro de console, hidratação divergente, falha de rede inesperada ou regressão de contraste e layout.
3. Guarde as evidências fora da árvore publicada. Pare apenas os processos iniciados nesta rodada, inclusive em caso de falha.
   - Sem navegador disponível, inspecione CSS, componentes, classes Tailwind, breakpoints, dimensões intrínsecas, temas, semântica e foco.
   - Não substitua por inspeção estática uma prova automatizada que falhou ou que a CI exige.
   - Pronto quando o relatório distinguir medição real, inspeção estática e item sem prova para cada rota afetada.
