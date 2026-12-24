# Tauri (leia para integrar uma interface web ao app Windows)
| Decisão | Padrão |
|---|---|
| Cliente | Use Tauri 2 com o cliente existente. Para base nova, use React, TypeScript estrito e CSS local. |
| Janela | Faça a moldura seguir o tema do app: omita `theme` em `tauri.conf.json` e use `setTheme` na troca. Comece em 1120 × 760 e permita 360 × 560 se o fluxo couber. |
| IPC | Declare só os comandos necessários em `AppManifest::commands`. Conceda capacidades por janela local. Restrinja a CSP a recursos autorizados e bloqueie IPC remoto, shell e acesso genérico a arquivos. |
| Entrada | Valide o mesmo exemplo versionado no cliente e em Serde antes de agir. Rejeite campos desconhecidos. Entregue ao cliente IDs locais em vez de caminhos. Revalide o escopo de cada ID no Rust. |
| Saída | Envie códigos de erro traduzíveis e dados públicos. Mantenha credenciais, caminhos e detalhes internos no processo Rust. |
| Eventos | Assine antes de ler o estado. Retenha avisos durante a leitura. Aplique apenas os posteriores ao par `(epoch, seq)` da leitura. Reconsulte em lacuna ou mudança de sessão e descarte respostas antigas. |
| Progresso | Agrupe atualizações por tarefa até 4 vezes por segundo, sem perder mudanças de fase ou falhas. Remova listeners na desmontagem. |
| Distribuição | Prefira NSIS por usuário com ícone próprio. Confira a instalação do WebView2 em máquina limpa. Para atualização automática, valide a assinatura antes de instalar e mantenha chaves privadas fora do pacote. |
| Prova | No pacote do cliente com pnpm, rode `pnpm exec tauri build --no-bundle --ci`. Abra o executável release. Se o pedido incluir instalador, omita `--no-bundle` e confira a instalação como usuário comum. |

**IPC ativo** | Confirme que uma janela sem permissão não executa o comando e que o estado converge após perder um aviso. Não atribua essa prova a uma prévia aberta só no navegador.
