<!-- turnitout: off (cita frase banida) -->
# Decisões que só o usuário toma (questão | padrão aplicado | alternativa)
- Integração Jev de anti-ai-slop-escrita-ptbr (plano, seção 4, Skill 3) | descartada; registrada no NOTICE | manter fatiada em referência própria
- "explorar a fundo" no filtro (E3) | `scripts/rules_ptbr.json` grava "analisar" (o kernel vence o JSON; instrução 6 do integrador); asserção de origem atualizada | manter "examinar" da origem do turnitout
- "um testemunho de" e "mergulhar fundo em" no catálogo LI1 | troca do kernel: "É uma prova de/da" e "analisar" | LI1 da origem: declarar o fato / "explorar", "ver de perto", "entrar em"
- "desempenha um papel crucial / fundamental / vital" em `palavras-banidas.md` | "é central" (kernel) | "X causa Y", "X faz Y" (catálogo)
- "no que tange a" em `palavras-banidas.md` e `portugues-simplificado.md` | "quanto a" (kernel e JSON) | "em", "sobre" / "sobre", "em relação a"
- "holístico" em `portugues-simplificado.md` | corte e diga o que cobre (kernel: corte sem substituto) | "completo / abrangente"
- Escopo da seta de resultado nos perfis de consumo | Assertivo, Enxuto e Resumo (regra de Formatação da origem, igual a `perfis-consumo.md` e `diagnostico.md`) | só Assertivo (lista de padrões suspensos da origem)
- LI9 "no final do dia" | só o corte do kernel (`AGENTS.md:80`), sem substituto (correção r1) | manter as 3 trocas da origem ou "na prática"
- ES3, teste da citação (redação ambígua da origem) | redação literal da origem | reescrever o teste
- PT12 ("Realizou-se a migração" -> "A migração foi realizada") x PT13 ("Concluiu-se o relatório" em vez de "O relatório foi concluído") | troca de PT12 cortada; vale PT13 (passiva sintética), sem inventar agente (correção r1) | manter as 2 trocas opostas
- Modo hook com payload vazio e marcador de turno presente varre o git do diretório atual | não varre: sai `0` com o aviso (defeito provado: rodar o script sem argumento reescrevia arquivo do usuário; correção r1) | comportamento da origem
- Hook vivo de `~/.claude/settings.json` aponta para a pasta legada | não reapontado (ação pós 5/5, com aprovação) | reapontar com `install_hooks.py`
- Indicadores (`entrega.md` x `diagnostico.md` e `reescrita.md`, divergência da origem) | só quando o usuário pede; sem ferramenta confiável, `não medido` | calcular sem pedido quando há ferramenta
- "jornada" no corte do kernel | só o sentido figurativo (jornada de trabalho e de viagem ficam) | cortar toda ocorrência
- Leitura de `palavras-banidas.md` no TÉCNICO | todo texto do Modo, commit, PR e doc incluídos (origem: "qualquer texto") | só README, guia ou relatório
- Teto de frase | acima de 32 palavras, quebre, salvo trecho protegido ou isenção por perfil (faixa do kernel lida como limite) | 32 só como faixa de reflexão, sem teto
- Comentário de código "só 4 tipos de porquê" (turnitout) x kernel (`motivo:`, `invariante:`, `custo:`, `contorno:`) | o kernel vence; os 4 tipos ficam como exemplos e a regra aponta para `stevanato-skill-code` | manter os 4 tipos como lista fechada
- Licença declarada no frontmatter do `SKILL.md` (correção r2) | Apache-2.0 só na parte derivada de anti-ai-slop-escrita-ptbr; turnitout-ptbr sem licença declarada, como no NOTICE | Apache-2.0 sobre a obra inteira
- "sinergia", "holístico" e "virada de chave" em `palavras-banidas.md` (correção r2) | corte sem substituto (kernel, `AGENTS.md:80`) | trocas da origem ("o efeito concreto", "diga o que cobre", "o que mudou e quanto")
- Leitura de `escrita-limpa.md` no TÉCNICO (correção r2) | todo texto do Modo (origem: "todo texto que você escrever ou reescrever") | só README, guia ou relatório
- T4 da regressão (redação ambígua da origem) | confere só a preservação; cortar o molde não conta como piora | saída esperada como oráculo literal, molde incluso
- Leitura de `palavras-banidas.md` e `escrita-limpa.md` no TÉCNICO (troca das decisões 17 e 22, poda pós-avaliação 4) | só README, guia ou relatório; commit, PR e comentário usam `## Lista curta` de `references/tecnico.md` (custo evitado: cerca de 31 mil caracteres por commit) | todo texto do
  Modo, como na origem

## Histórico editorial transferido do NOTICE
- Poda pós-avaliação 4 (sem mudança em scripts/): o Modo TÉCNICO lê só `## Lista curta` de references/tecnico.md em commit, PR e comentário de código; references/palavras-banidas.md e references/escrita-limpa.md (cerca de 18 mil caracteres) ficam para README, guia e relatório. Motivo: a
  leitura inteira custava cerca de 31 mil caracteres por commit.
- Troca de "outrossim", "destarte", "no âmbito de", "no que tange a", "otimizar", "viabilizar" e "holístico" fica só em references/palavras-banidas.md (references/padroes-ptbr.md e references/portugues-simplificado.md apontam para lá; "por intermédio de" saiu da lista de marcadores de
  references/portugues-simplificado.md, onde repetia a lista de locuções); o checklist final fica só em `## Verificação` de references/entrega.md, e os "Pronto quando" de references/autoral.md, references/escrita-limpa.md e references/palavras-banidas.md apontam para ele.
- assets/regressao.md: saída esperada de T3 e T4 reescrita pela regra atual (PT12 e palavras-banidas.md); a linha de remendo de T4 saiu e entrou uma nota de T3 sobre o perfil Jurídico.
- Caminho curto para texto curto (menos de 200 palavras, o limite de `## Indicadores` de references/entrega.md, definido em `## Roteador` do SKILL.md): diagnóstico só por acúmulo em references/reescrita.md e verificação só dos itens 1, 2, 10 e 13 em references/entrega.md; os 5 ângulos de
  references/autoral.md valem só em conceito, gancho, título, nome, metáfora ou abertura.
- Quatro frases sem efeito saíram (references/autoral.md, references/perfis-voz.md, references/perfis-consumo.md e a frase de quebra de frase longa, que repetia a cadência do SKILL.md); o item 12 de `## Verificação` e o "Pronto quando" de references/escrita-limpa.md trocaram "soa natural" e
  "cara de ChatGPT" por "nenhuma linha de `## Sinais` com ✓ depois da guarda"; SKILL.md ficou sem linha acima de 300 caracteres.
- Correções da revisão cruzada: o Modo AUTORAL deixou de cobrir direção visual e motion (references/autoral.md e a linha AUTORAL do `## Roteador` do SKILL.md; direção visual de tela é da ui e motion-ad é da growth, como a `## Fronteiras` já dizia); o texto curto lê só
  references/palavras-banidas.md e pula references/escrita-limpa.md (references/autoral.md `## 3. Rascunho` e references/reescrita.md); references/tecnico.md roteia skill, kernel e briefing para ops e `CLAUDE.md` ou `AGENTS.md` de repositório para code; assets/regressao.md: saída esperada de
  T2 e de T5 sem o "ainda" que a regra de modalidade proíbe.
