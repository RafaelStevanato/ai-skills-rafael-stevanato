---
name: stevanato-skill-autohotkey
description: >-
  AutoHotkey no Windows: criar, editar ou explicar .ahk, hotkey, hotstring e automação de janelas ou desktop, inclusive Office via COM e rotinas de bandeja.
  Instalar AHK sem administrador, ajustar automações a várias escalas de DPI, projetar GUI, depurar com Window Spy, migrar v1 para v2, compilar com Ahk2Exe ou iniciar no logon.
  Exclua site ou API sem dependência do desktop Windows.
---
# AutoHotkey no Windows
Use o primeiro mecanismo que confirma o efeito no alvo com permissão de usuário e permite parar a tempo.

## Pedido -> solução
Escolha o modo pela entrega e leia em `references/` só o arquivo indicado e as consultas acionadas.
| Pedido | Modo | Mecanismo | Leia |
|---|---|---|---|
| Atalho, expansão de texto ou rotina em segundo plano | AUTOMATIZAR | Hotkey, hotstring ou timer de bandeja | `automacao.md` |
| Controlar aplicativo, arquivo ou Office | AUTOMATIZAR | API nativa, COM ou janela por HWND | `automacao.md` |
| Formulário, seletor, painel ou progresso | INTERFACE | Eventos de GUI | `gui.md` |
| Instalar, trocar de PC ou validar o ambiente | PREPARAR | Interpretador v2 no perfil | `ambiente.md` |
| Identificar janela ou controle, depurar falha | DIAGNOSTICAR | Window Spy ou reprodução mínima | `diagnostico.md` |
| Converter script legado | MIGRAR | Equivalência de eventos e efeitos | `migracao.md` |
| Gerar executável ou iniciar com o Windows | DISTRIBUIR | Ahk2Exe ou atalho de logon | `distribuicao.md` |

## Decisão
- Antes de codar, identifique Gatilho -> Alvo -> Ação e Interface -> Trava de segurança.
- Se faltar um seletor, siga o passo 1 de `references/diagnostico.md` e suspenda só a ação que depende dele.
- Pergunte só o que ainda bloqueia a execução, em uma rodada curta e sem termos técnicos.
- AutoHotkey v2 = padrão; use v1 só em manutenção ou migração pedida de legado; motivo: o mesmo texto pode mudar de sentido entre versões.
- Para todo script v2, aplique Versão e Acentos de `references/armadilhas.md`. Para validar ou executar, siga o passo 2 de `references/ambiente.md`.
- Antes de atuar em outra janela, leia UAC e Foco em `references/armadilhas.md`. Para entrada sintética, consulte Texto ou Colagem. Para os demais mecanismos, busque pela chave.
- Se depender de posição, imagem ou DPI, leia `references/escala.md` antes de calcular coordenadas.

| Ordem | Use o primeiro degrau suficiente | Avance só se |
|---|---|---|
| 1 | Arquivo, CLI, registro, `ComObject` ou `DllCall` Win32 simples | A operação exige a janela |
| 2 | `WinExist`, HWND, `ControlClick`, `ControlSetText` ou mensagem Win32 | O controle não expõe a ação |
| 3 | UI Automation (UIA) | A árvore acessível não oferece a operação |
| 4 | Entrada sintética no alvo ativo | Só a posição ou a imagem distingue o alvo |
| 5 | Coordenadas relativas, `ImageSearch` ou `PixelGetColor` | Pare se a região não identificar um único alvo |

**Entrega.** Informe como executar, acionar, pausar e encerrar, onde ficam as preferências e quais janelas ou permissões limitam a rotina.
Indique o que não se aplica e separe o efeito observado do que depende da máquina do usuário.

## Fronteiras
- Para código, arquitetura ou testes fora de AutoHotkey, use `stevanato-skill-code`.
- Para design system, revisão estética avançada ou WCAG de web/app, use `stevanato-skill-ui-dopamine`.
- Para site ou dado público via navegador/API independente do desktop Windows, use `stevanato-skill-ops`.
