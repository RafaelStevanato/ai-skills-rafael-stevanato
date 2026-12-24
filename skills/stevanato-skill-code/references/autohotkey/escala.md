# Escala e posição (leia para GUI, imagens, coordenadas ou monitores com DPI diferente)
| Alvo | Decisão |
|---|---|
| Controle identificável | Use a ação do controle ou o padrão UIA. Dispense coordenadas mesmo se a escala atual for 100%. |
| GUI própria | Mantenha `+DPIScale` e use medidas lógicas em `Gui` e `GuiControl`. Redimensione com o evento `Size` e `Move`. Não multiplique de novo pelo DPI. |
| Controle que exige posição | Meça o retângulo atual por HWND com `ControlGetPos`. Calcule o ponto dentro da zona útil do controle em coordenadas do cliente. Evite bordas, barras e setas de botões divididos. |
| Tela desenhada pelo aplicativo | Procure uma âncora visual única na região do cliente. Meça o deslocamento a partir dela. Invalide a medida ao mudar monitor, tamanho, zoom, tema ou layout. |
| Imagem ou canvas proporcional | Meça o conteúdo sem moldura, barras ou faixas vazias. Use proporção apenas se o conteúdo inteiro escalou junto e uma segunda referência confirma a posição. |
| Imagem sem correspondência | Em `ImageSearch`, varie o tamanho do recorte com `*w` e `*h` conforme a escala medida. Use `*h-1` para preservar a proporção ao definir a largura. Recolha a amostra se a renderização mudou. |

## Medida
- Use 100% (96 DPI) como referência de projeto. Só converta uma medida lógica de 96 DPI por `Round(valor * dpi / 96)` quando o alvo realmente usar essa escala e o destino exigir pixels.
- Confira o caso crítico a 100% e na escala de destino. Inclua escala fracionária (125%, 150% ou 175%) quando disponível. Sem outro monitor, varie tamanho e proporção da janela sem alterar a configuração do usuário.
- Aplique Coordenadas de `armadilhas.md`. Para um botão simples de centro útil, meça de novo com o alvo ativo e o controle identificado.
  ```ahk
  WinGetClientPos(,, &largura, &altura, hwnd)
  ControlGetPos(&x, &y, &w, &h, controle, hwnd)
  cx := x + w // 2
  cy := y + h // 2
  if w <= 0 || h <= 0 || cx < 0 || cy < 0 || cx >= largura || cy >= altura
      throw TargetError("Centro fora do cliente")
  ```
- Confira visibilidade, habilitação, ausência de sobreposição e identidade no ponto antes da ação. Revalide o foco e o efeito. Se não puder distinguir o alvo, pare sem clicar.
- Para tela inteira, aceite origens negativas. Converta `Client` para `Screen` uma vez com a origem de `WinGetClientPos`. Mantenha leitura, busca e entrada no mesmo espaço.

## Monitores com DPI diferente
- Consulte `DllCall("GetDpiForWindow", "Ptr", hwnd, "UInt")` no Windows 10 1607 ou posterior. Descarte 0. [O retorno depende da janela](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-getdpiforwindow).
- Trate 96 como possível virtualização, o DPI do sistema como fixo em aplicativos antigos e o DPI do monitor como local em janelas com suporte por monitor. `A_ScreenDPI` sozinho não identifica o monitor do alvo.
- Se houver divergência por virtualização, use o [contexto por monitor do AHK](https://github.com/AutoHotkey/AutoHotkeyDocs/blob/v2/docs/misc/DPIScaling.htm) só no trecho que exige pixels físicos.
- Salve `anterior := DllCall("SetThreadDpiAwarenessContext", "Ptr", -3, "Ptr")`. Aborte se falhar ou retornar 0. Restaure com `DllCall("SetThreadDpiAwarenessContext", "Ptr", anterior, "Ptr")` em `finally`.
- Evite criar GUI, abrir diálogo ou esperar por outro evento dentro desse trecho. Se o contexto mudar entre medição e ação, descarte o ponto.

## Armadilhas
| Sinal | Causa observada | Prova de correção |
|---|---|---|
| Desvio de 3 vezes | A 300%, o mesmo Edit mediu 200 em `GuiControl.GetPos` e 600 em `ControlGetPos`. | Compare as duas medidas com `../../assets/autohotkey/compatibilidade.ahk` do passo 2 de `ambiente.md`. Use só uma unidade no cálculo. |
| Erro mesmo a 100% | Ao alargar o cliente de 640 para 1280, o centro do botão preso à direita passou de 580 para 1220. A proporção deu 1160, fora do botão. | Refaça a medição depois de redimensionar. Confira o centro sem emitir entrada. |
| DPI contraditório | Duas janelas de teste no mesmo monitor reportaram 96 e 288 com contextos diferentes. | Repita a leitura após mover a janela. Registre escala real, zoom e monitor testados. Separe dimensões simuladas de ensaio em monitor físico. |
