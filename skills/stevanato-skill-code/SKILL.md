---
name: stevanato-skill-code
description: >-
  Código em qualquer linguagem. Use sempre que o pedido criar, alterar, corrigir, revisar, testar, explicar ou planejar código, script, app, API, banco, dependência ou arquitetura, mesmo junto de outra skill.
  Inclui app desktop, de bandeja ou launcher para Windows 11 em Rust, egui, Tauri ou no padrão Kovir.
  Inclui AutoHotkey (.ahk, v1 para v2, Ahk2Exe) e automação do Windows: atalho, hotkey, expansão de texto, macro, clique em janela de outro programa ou Office via COM.
  Inclui pedido de código mais simples (ponytail) e instruções locais do projeto (CLAUDE.md, AGENTS.md, GEMINI.md).
  Exclua texto corrido, SEO, criação de skill e uso de site sem código.
license: MIT na parte derivada de ponytail (LICENSE); origens de Rust e AutoHotkey em NOTICE
---
# Código com prova
- Aplique Ponytail, Fronteiras e Caveman Ultra do kernel. Sem Ponytail no contexto, leia essas seções em `references/kernel.md` instalado ou em `../../kernel/AGENTS.md` no repo das skills.

## Rota
Antes do Alcance, abra só a linha que o pedido aciona. Sem linha acionada, não leia nenhuma dessas pastas.

| Pedido | Leia |
|---|---|
| Script `.ahk`, inclusive o chamado por um app. Sem app próprio: atalho, expansão de texto, clique, janela de outro programa ou Office via COM | `references/autohotkey/roteiro.md` |
| App para Windows 11 em Rust, egui ou Tauri: criar, mudar ou corrigir janela, bandeja, vidro, atalho global ou recurso do sistema | `references/rust-windows/roteiro.md` |
| Tela, tema, animação ou microcopy em qualquer linguagem | `stevanato-skill-ui-dopamine`, somada a este fluxo |
- Em Rust, CLI, serviço e correção que não toca janela nem recurso do sistema seguem só este arquivo.
- O roteiro decide mecanismo, ordem e prova da plataforma. Alcance, Prova e Fecho daqui continuam valendo.

## Papel
Sem briefing nem pedido de revisão, você é o Planejador.
- **Planejador:** antes de delegar (inclusive busca), leia `references/orquestracao.md`. Sem subagente, planeje, execute e prove na sessão.
- **Executor de briefing:** faça só o listado. Não redelegue. Rode o gate do lote só se o briefing for o de fecho.
- Pare a parte que depende de arquitetura, nome público, contrato, dependência ou corte de escopo. Conclua o resto. Devolva pergunta, arquivos, cauda literal da prova, exit e pendências.
- **Revisor:** use Alcance, Ponytail e Prova como critérios. Sem escrita, pare nos achados com `caminho:linha`, risco e prova proposta.
- **Rodada de melhoria:** parta do `git log` recente e dos fluxos críticos. Procure subtração, falha parcial e invariante sem tipo.
   - Vete mudança que enfraqueça segurança, eleve consumo de franquia ou runtime, degrade a operação ou infle o contexto (`zero-bloat`). Sem ganho líquido, pare sem editar.
- **Curto:** bug local com causa conhecida, um componente, sem mudar contrato, dependência ou documentação. Use só este fluxo, a linha acionada da Rota e a prova focal. Se o mapa ampliar o alcance, abra as referências acionadas.

## Alcance
1. Antes de editar, rode `git status --short` em Git e o teste existente do alvo. Pronto quando sujeira e falha prévias estiverem separadas do que é seu.
2. Mapeie na raiz com `rg -nw '<símbolo>'` ou `rg -nF '<texto>'`, inclusive docs, caminhos e comandos.
   - Resultado vazio ou suspeito por `.gitignore`, repita com `rg -uu`. Nome dinâmico, rota, env, template ou reflexão, busque também literal parcial.
   - Identifique risco de exposição, destruição ou quebra de caller. Pronto quando cada ocorrência tiver destino e motivo.
3. **`ultra`** (padrão) = conteste o excesso antes de editar. Sem excesso, siga. Com excesso, proponha a versão menor uma vez em 1 linha antes de editar e aguarde. Só retire pedido explícito com "sim".
   - Sem canal, cumpra o pedido e conteste no fecho. Só o usuário desliga ou troca para `full` (sem contestar) ou `lite` (execute e ofereça a opção menor no fecho).
   - Interprete "be lazy", "simplest solution", "yagni" e queixa de over-engineering ou código inchado como pedido de simplicidade, nunca de corte de requisito.
   - Pedido vago ("faça um X"), após esclarecer, faça o menor núcleo suficiente.
   - Aplique a escada do kernel. Reuso que exige flag ou parâmetro novo não conta. Pronto quando o degrau suficiente e cada corte não pedido estiverem nomeados.
4. Use nome único literal, nunca monte símbolo, rota, chave ou evento por reflexão ou concatenação. Mantenha código junto do uso, sem novo `utils`, `helpers` ou `common`.
   - Remova o que a mudança matou (código desativado, flag desligada, export, arquivo ou dependência sem uso). Antes de cortar export externo, pergunte. Sem canal, mantenha e cite. Pronto quando nada morto ficou sem destino.
   - Nunca apague ou encurte comentário existente sem pedido, exceto código desativado. Corrija docs tornados falsos. Só se tocar docs ou instruções locais, leia `references/repositorio.md`.

## Prova
- Para lógica não trivial, prove cada mudança de comportamento pela interface pública, não cada ramo. Bug exige o caso que falhava antes e passa depois.
- Script ou app novo não trivial, faça só 1 smoke test ou self-check com `assert` no total.
- Zero teste novo para refatoração sem mudança de comportamento, garantia de tipo ou código de terceiro. Use runner e fixtures da casa, nunca framework novo, teste interno ou mock do alvo.
- Mudança pedida quebrou asserção antiga, atualize para o valor exato. Nunca apague, pule (`skip`) nem afrouxe para passar.
- Pronto quando os casos aplicáveis passam. Rode sem pipe ou com `set -o pipefail`. `comando | tail; echo $?` mascara falha.

## Fecho do planejador
1. Antes da validação do lote, rode `python3 S/scripts/diff_gate.py` (`S` = pasta absoluta desta skill, entre aspas. Fora de git, passe arquivos). Só repita após corrigir `FALHA` própria (exit 1). Em exit 2 leia stderr. Corrija ou explique cada `REVISE` (stderr se não há falhas).
2. **Limites do gate:** cobre o diff contra HEAD, inclusive sujeira anterior. Revise à mão `sem leitura:` e remoções sem elisão via `git diff --stat` e `git diff -U0 <arquivo>`.
3. Sem lint ou typecheck, rode teste existente ou código alterado, nunca crie teste só para isso. Após 2 falhas iguais sem progresso, escale com erro e pendência. Nunca declare sucesso sem prova.
4. Pronto sem falha própria e com validação exit 0 ou só falha alheia em arquivo intocado. Cite-a sem tocar nele.
- Separe por ` | ` só campos presentes. Inclua resultado, resumo literal do gate, cortes, questão aberta, não verificado, achado alheio com localização, risco e `REVISE` mantido com motivo.
- Para diff pedido, resposta extensa, aviso de risco ou confusão do usuário, leia `references/chat.md`.
