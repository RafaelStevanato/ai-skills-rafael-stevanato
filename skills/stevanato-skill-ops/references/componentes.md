# Componentes comuns: como operar cada um (leia quando a página tem banner de cookie, select, combobox, date picker, slider, máscara, radio ou checkbox estilizado, editor rico, tooltip, modal, paginação ou fluxo de vários passos)
Todo `Enter` desta tabela segue a regra de `Enter` das Paradas de `references/navegador.md`.

| Componente | Como operar |
|---|---|
| Banner de cookie | Ignore se não bloqueia (`get_page_text` lê por baixo). Se bloqueia, clique em "Rejeitar", "Recusar", "Somente necessários" ou "Não aceito nenhum", às vezes dentro de "Saiba mais" ou "Configurar". Aceitar cookies ou termos: Parada de ação irreversível de `references/navegador.md` |
| react-select ou combobox customizado | Clique no campo, `type`, espere 0.5 s, `Enter`. A 1ª opção vem destacada: `ArrowDown` ×N seleciona a opção N+1. Múltipla escolha: o menu fica aberto; `type` + `Enter` por opção. Campo dependente habilita depois: rode `find` de novo |
| Date picker | `type=date`: `form_input` com `YYYY-MM-DD` (`type=time`: `HH:MM`). De biblioteca (react-datepicker etc.): clique, `ctrl+a`, digite no formato exibido (ex.: "February 15, 2003 2:30 PM"), `Enter`, verifique o `value` |
| Slider (`input type=range`) | Clique perto ou foque (Tab). `ArrowLeft`/`ArrowRight` até o valor. Verifique o `value` e o número exibido |
| Máscara (telefone, CEP) | Digite só os dígitos: a máscara formata. Verifique o valor |
| Radio ou checkbox estilizado | Clique por ref no input ou no label. Verifique `.checked` |
| Editor rico (TinyMCE, contenteditable em `<iframe>`) | Clique por coordenada no corpo do editor, `ctrl+a`, `type`. Verifique pelo `innerText` do `<iframe>` ou pela API do editor |
| Tooltip | `computer hover` no alvo, espere 0.5 s, leia `[role=tooltip]` ou o texto novo |
| Modal | O botão de fechar pode ser um `<p>`, um `<span>` ou "×": use `find "Fechar"` ou `find "Close"`. Prefira isso a `Escape`, que às vezes abre outra coisa (na Catho: a página de planos) |
| Paginação x rolagem infinita | Procure `aria-label` "Página N" ou "Próxima" antes de rolar. A API costuma ter `limit`, `offset` ou `page` |
| Fluxo de vários passos | Por passo do fluxo: mapeie (snippet 3) -> preencha -> `checkValidity()` -> avance -> espere o texto do passo seguinte (snippet 4). Modal do tipo "perguntas opcionais não respondidas" conta como passo do fluxo: ele aparece depois de "Continuar" |
