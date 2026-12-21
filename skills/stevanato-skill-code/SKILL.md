---
name: stevanato-skill-code
description: >-
  Código: corrigir, revisar, refatorar, testar ou delegar. Arquitetura, dependência, ponytail e instruções locais (CLAUDE.md, AGENTS.md, GEMINI.md).
license: MIT
---
# Código com prova
- Aplique Ponytail, Fronteiras e Caveman Ultra do kernel. Sem Ponytail no contexto, leia essas seções em `references/kernel.md` instalado ou em `../../kernel/AGENTS.md` no repo das skills.
- **Executor de briefing:** faça só o listado. Não redelegue nem rode o gate do lote. Só a tarefa explícita de fecho executa o gate pelo planejador.
- Pare a parte que depende de arquitetura, nome público, contrato, dependência ou corte de escopo. Conclua o resto. Devolva pergunta, arquivos, cauda literal da prova, exit e pendências.
- **Revisor:** use Alcance, Ponytail e Prova como critérios. Sem escrita, pare nos achados com `caminho:linha`, risco e prova proposta.
- **Rodada de melhoria:** a partir do estado atual (`git log` recente e fluxos críticos), escale além da superfície para simplificação por subtração, falhas parciais e invariantes sem tipo.
- **4 travas de melhoria:** vete mudança que enfraqueça cibersegurança, eleve consumo de franquia Cloudflare/runtime, degrade operação ou infle contexto a longo prazo (`zero-bloat`); sem ganho líquido, pare sem editar.
- **Planejador:** antes de delegar (inclusive busca), leia `references/orquestracao.md`. Sem subagente, planeje, execute e prove na sessão.
- **Curto:** bug local com causa conhecida, um componente, sem mudar contrato, dependência ou documentação. Use só este fluxo e a prova focal. Se o mapa ampliar o alcance, abra as referências acionadas.

## Alcance
1. Antes de editar, rode `git status --short` em Git e o teste existente do alvo. Separe sujeira e falhas prévias.
2. Mapeie na raiz com `rg -nw '<símbolo>'` ou `rg -nF '<texto>'`, inclusive docs, caminhos e comandos.
   - Resultado vazio ou suspeito por `.gitignore`, repita com `rg -uu`. Nome dinâmico, rota, env, template ou reflexão, busque também literal parcial.
   - Identifique risco de exposição, destruição ou quebra de caller. Pronto quando cada ocorrência tiver destino e motivo.
3. **`ultra`** por padrão. Sem contestação, siga. Se houver excesso, proponha a versão menor uma vez em 1 linha antes de editar e aguarde. Só retire pedido explícito com "sim".
   - Sem canal, cumpra o pedido e conteste no fecho. Só o usuário desliga ou troca para `full` (sem contestar) ou `lite` (execute e ofereça a opção menor no fecho).
   - Interprete "be lazy", "simplest solution", "yagni" e queixa de over-engineering ou código inchado como pedido de simplicidade, nunca de corte de requisito.
   - Pedido vago ("faça um X"), após esclarecer, faça o menor núcleo suficiente.
   - Aplique a escada do kernel. Reuso que exige flag ou parâmetro novo não conta. Justifique o primeiro degrau suficiente. Nomeie o corte não pedido.
4. Use nome único literal, nunca monte símbolo, rota, chave ou evento por reflexão ou concatenação. Mantenha código junto do uso, sem novo `utils`, `helpers` ou `common`.
   - Remova o que a mudança matou (código desativado, flag desligada, export, arquivo ou dependência sem uso). Antes de cortar export externo, pergunte. Sem canal, mantenha e cite.
   - Nunca apague ou encurte comentário existente sem pedido, exceto código desativado. Corrija docs tornados falsos. Só se tocar docs ou instruções locais, leia `references/repositorio.md`.

## Prova
- Para lógica não trivial, prove cada mudança de comportamento pela interface pública, não cada ramo. Bug exige o caso que falhava antes e passa depois.
- Script ou app novo não trivial, faça só 1 smoke test ou self-check com `assert` no total.
- Zero teste novo para refatoração sem mudança de comportamento, garantia de tipo ou código de terceiro. Use runner e fixtures da casa, nunca framework novo, teste interno ou mock do alvo.
- Mudança pedida quebrou asserção antiga, atualize para o valor exato. Nunca apague, pule (`skip`) nem afrouxe para passar.
- Pronto quando os casos aplicáveis passam. Rode sem pipe ou com `set -o pipefail`. `comando | tail; echo $?` mascara falha.

## Fecho do planejador
1. Antes da validação do lote, rode `python3 S/scripts/diff_gate.py` (`S` absoluto entre aspas, fora de git passe arquivos). Só repita após corrigir `FALHA` própria (exit 1). Em exit 2 leia stderr. Corrija ou explique cada `REVISE` (stderr se não há falhas).
2. **Limites do gate:** cobre o diff contra HEAD, inclusive sujeira anterior. Revise à mão `sem leitura:` e remoções sem elisão via `git diff --stat` e `git diff -U0 <arquivo>`.
3. Sem lint ou typecheck, rode teste existente ou código alterado, nunca crie teste só para isso. Após 2 falhas iguais sem progresso, escale com erro e pendência. Nunca declare sucesso sem prova.
4. Pronto sem falha própria e com validação exit 0 ou só falha alheia em arquivo intocado. Cite-a sem tocar nele.
- Separe por ` | ` só campos presentes. Inclua resultado, resumo literal do gate, cortes, questão aberta, não verificado, achado alheio com localização, risco e `REVISE` mantido com motivo.
- Para diff pedido, resposta extensa, aviso de risco ou dúvida do usuário, leia `references/chat.md`.
