# Trigger eval: 10 prompts que medem a `description` (leia no passo 5 de AVALIAR, só com skill model-invoked e host com subagente)
Meça se a `description` faz um modelo invocar a skill quando deve e ignorá-la quando não deve. O resultado é evidência, nunca gate.
1. **Gere 10 prompts** a partir da `description`, do escopo e das armadilhas da skill; escreva cada um como um usuário real escreveria, sem metalinguagem sobre skill e sem dica.
   - 5 should-trigger: pedidos realistas, em cheio no escopo; varie a redação: vocabulário da skill em alguns, linguagem leiga ou indireta em outros.
   - 5 should-not-trigger: pedidos vizinhos, claramente fora do escopo, de 3 fontes: território de skill irmã | tarefa que a `description` exclui de forma explícita | pedido genérico que um modelo resolve sem skill.
   - Pronto quando há 5 + 5 prompts e os 5 should-not-trigger cobrem as 3 fontes.
2. **Rode cada prompt** em 1 sessão de subagente independente, com a skill alvo disponível, e acrescente ao contexto de sistema dela o bloco do fim deste arquivo, literal.
   - Mantenha a instrução genérica: nunca nomeie a skill alvo nem dê pista do que deve disparar; deixe o subagente operar normalmente.
   - 1 tentativa por prompt; mais só se o resultado for ambíguo.
   - Pronto quando as 10 respostas trazem a linha `SKILLS_USED:`.
3. **Detecte:** leia a linha `SKILLS_USED:` de cada resposta e registre por prompt: `Prompt` (o texto do prompt) | `Expected` (should-trigger / should-not-trigger) | `Triggered` (yes / no: o nome da skill alvo estava na lista?) | `Other skills` (toda outra skill que disparou).
   - Pronto quando os 10 prompts têm os 4 campos.
4. **Reporte contagens brutas**, sem juízo de aprovado ou reprovado: `Should-trigger hit rate`: X/5 dispararam | `Should-not-trigger leak rate`: X/5 dispararam (menor é melhor) | `Other skills observed`: quais skills irmãs dispararam nos mesmos prompts.
   - Leve esses números aos critérios 1 e 2: procure disparo em excesso e fraqueza da `description`.
   - Pronto quando a seção Trigger Eval tem as 3 contagens e os 10 prompts (ficam no scorecard como conjunto de regressão), e as notas dos critérios 1 e 2 citam as contagens.

Bloco do passo 2:
```
At the end of your response, output exactly one line in this format:
SKILLS_USED: <comma-separated list of skill names you loaded during this task, or "none">
```
