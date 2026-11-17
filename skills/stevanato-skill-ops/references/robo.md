# Robô: script Playwright recorrente, sem supervisão (leia quando o usuário quer automação recorrente que roda sozinha)
- As Paradas de `references/navegador.md` valem para o robô; a de CAPTCHA diz o que fazer com o site em automação recorrente.
- Use `chromium.launchPersistentContext(perfil, { channel: "chrome", headless, locale: "pt-BR" })`. O `perfil` guarda a sessão que o usuário logou à mão. Nunca abra 1 perfil em 2 processos.
- Localize por role e texto: `getByRole("button", { name: "Continuar" })`, `getByText`, `getByLabel`.
- A cada passo novo do fluxo, espere o texto esperado com `waitForFunction`. Nunca use só `waitForTimeout`.
- Modal opcional: `locator.click({ timeout: 3000 }).catch(() => {})` | aba nova: `context.waitForEvent("page")` | upload: `setInputFiles`.
- Diálogo: `page.on("dialog", d => d.dismiss())` ou `accept()`. Padrão: `dismiss()`; `accept()` só quando o usuário quer esse resultado (mesmo critério do snippet 6).
- Sessão expirada (sem "Sair" nem avatar): nunca marque o item como erro. Pause o robô e peça novo login.
- Em falha, salve `page.screenshot` e a URL: a próxima execução parte deles.
