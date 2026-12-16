# Regras do inglês: lista banida e regras só do inglês (leia quando o texto ou um segmento está em inglês)
- Texto multilíngue: aplique as regras de cada idioma ao seu segmento e preserve os demais.
- Todo o resto da skill vale também em inglês, salvo o que `## Regras só do inglês` muda.
- Use as listas daqui e de `references/palavras-banidas.md` para vocabulário. Aplique `references/cliches.md` à função de chamadas como "Remember that for later", "We'll come back to this" e "What nobody tells you".
- Texto que você gera (`modo_criacao` e toda frase nova): 0 ocorrência de B1 a B3; troque o item por alternativa concreta que o material sustenta ou reestruture a frase.
- Texto do autor: item isolado não é sinal (`## Guarda de falso positivo` de `references/diagnostico.md`).

## Lista banida
- **B1 Vocabulário (11):** Unleash | Unlock | Supercharge | Elevate | Seamless | Seamlessly | Leverage | Dive In | Tapestry | Next-generation | Next-level. Em interface (placeholder, título e descrição de feature) e na regra "mostre, não conte": `stevanato-skill-ui-dopamine`.
- **B2 Frases perdedoras (14):** "powerful analytics capabilities" | "a seamless user experience" | "significant growth" | "various blockchain networks" | "a rewarding journey" | "a major bank" | "research shows" | "As [role], I..." | "🧵" | "Thread:" | "as per the guidelines" | "is being done"
  - "was found to be" | "are considered to be".
  - destino: as 7 primeiras -> fato concreto do material | "As [role], I..." -> linha Credencial de `## Estrutura` em `references/escrita-limpa.md` | "🧵" e "Thread:" -> ES10 de `references/padroes-estilo.md`
  - "as per the guidelines" -> `## Aplicação silenciosa` e as 3 passivas -> linha Voz ativa de `## Limites por perfil`, as 2 em `references/escrita-limpa.md`.
- **B3 Marcadores (16):** delve | delve into | crucial | landscape | unlock | uncover insights | rich tapestry | a testament to | serves as a reminder | ever-evolving landscape | navigate | spearhead | seamless | game-changer | Furthermore | Moreover.
- Equivalente PT-BR de cada item: `## Equivalentes da lista inglesa` de `references/palavras-banidas.md`.

## Regras só do inglês
- Use contrações: "don't", não "do not" | "can't", não "cannot" | "it's", não "it is"; em perfil de voz formal, o registro preservado (`## Trava factual` do `SKILL.md`) vence a contração.
- Comece frase com "And" ou "But" só de vez em quando, e só se mantiver a relação lógica.
- Em dash (`U+2014`), en dash (`U+2013`) e ` -- ` de aparte: regra de `## Marcas banidas` do `SKILL.md`; em inglês, reescreva com vírgula, ponto ou parênteses.
- Nunca aplique ao inglês as convenções do PT-BR: sem vírgula de Oxford | ponto fora das aspas | título sem `Title Case` | aspas retas.
- Calque do inglês banido em PT-BR (seção 10, Calques do inglês, de `references/palavras-banidas.md`) não é item banido em inglês.
- Hipótese: marque com "suppose..." ou "imagine..."; nunca a apresente como fato nem abra o texto com "imagine...".
- Ancore o texto em momento real só quando o material o traz: "last Tuesday," | "at 2am," | "during the hackathon deadline."

- Pronto quando cada item de B1 a B3 achado tem destino: trocado, em frase que você gerou | mantido pela guarda, em texto do autor.
- **Armadilha (ensaio do filtro):** `--check` saiu `0` com "Furthermore", "Moreover", "seamless", "leverage", "Unleash", "rich tapestry", "ever-evolving landscape" e ` -- ` no texto.
  - Do inglês o filtro só troca "delve into", "pivotal role" e "testament to", e grava ` - ` no lugar do em dash. Varra B1 a B3 e reescreva o aparte à mão.
