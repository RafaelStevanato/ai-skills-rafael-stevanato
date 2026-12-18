# CRIAR: skill nova ou reescrita, da origem à instalação (leia antes de criar ou reescrever skill)
Leia Fonte e cópias, Camadas e Limites em `references/governanca.md` antes de gravar o primeiro arquivo.
Edite só a fonte da skill (`<fonte>`). Guarde o inventário e o rascunho fora dela.
Ramos: skill nova ou reescrita -> passos 1 a 8 | correção vinda de scorecard (Prioritized Actions) -> só o passo que a ação toca, depois os passos 7 e 8.
1. **Origem e alcance.** Leia por inteiro cada origem (`SKILL.md`, scripts, referências) e tire o inventário de literais delas (passo 1 de `references/comprimir.md`).
   - Dê 1 destino a cada regra: arquivo da skill nova | ponteiro para a skill dona, pelo nome | corte com motivo. Conflito entre origens: funda em 1 regra única e registre a escolha no `NOTICE`.
   - Skill sem origem: anote só o alcance (o que é dela; o que é do kernel ou de outra skill).
   - Pronto quando toda regra de toda origem tem destino anotado e nenhuma repete o kernel nem outra skill.
2. **Invocação e categoria.** Leia agora `references/mecanica.md`, `references/categorias.md` e `references/criterios.md`. Escolha model-invoked ou user-invoked (seção Invocação) e 1 categoria (árvore); os condicionais que ela liga: seção Condicionais de `references/criterios.md`.
   - Pronto quando a skill tem a invocação escolhida, com motivo, 1 slug e a lista dos condicionais que valem.
3. **`description`.** Escreva contra o critério 2; em model-invoked, a leading word vem na frente.
   - Limite do Codex (validador `~/.codex/skills/.system/skill-creator/scripts/quick_validate.py`): `name` casa `^[a-z0-9-]+$` com até 64 caracteres | `description` com até 1024 caracteres, sem `<` nem `>`.
   - Pronto quando a `description` passa em cada exigência do critério 2 e nos 2 limites do Codex.
4. **Esqueleto.** Grave o `SKILL.md` primeiro, mesmo provisório (meta <= 80 linhas; motivo: com `SKILL.md` na pasta, o hook do turnitout deixa os arquivos seguintes intactos: Armadilhas de `references/governanca.md`).
   - Conteúdo: frontmatter (`name`, `description`) + tese em 1 linha que une os modos + roteador (1 modo por tarefa) + regra de todo ramo + mapa com condição de leitura.
   - Padrão: 1 arquivo de procedimento por modo em `references/`. Skill de 1 modo que cabe no teto: passos no próprio `SKILL.md` (motivo: 1 leitura a menos).
   - Licença de cada origem em texto literal + `NOTICE` com origem, mudanças e decisões.
   - Pronto quando cada modo tem 1 lugar de procedimento e cada arquivo de `references/`, `assets/` e `scripts/` é alcançado por ponteiro que diz quando ler.
5. **Passos e steering.** Escreva contra os critérios 7 a 11, na forma da casa; forma da linha: passo 3 de `references/comprimir.md`.
   - Arquivo de modo: linha 1 `# MODO: o que entrega (leia antes de ...)` + passos numerados, cada um fechado por `Pronto quando <critério conferível e exaustivo>` | arquivo de consulta: linha 1 `# Assunto (leia quando ...)` + tabela com a chave de busca na 1ª coluna.
   - Decisão que pede julgamento: padrão, exceção e motivo (`X = padrão; Y só se ...; motivo: ...`) | armadilha: só falha observada (origem ou ensaio), com o mecanismo e o número medido.
   - Pronto quando todo passo fecha com `Pronto quando` e toda armadilha descreve 1 falha observada.
6. **Scripts.** De origem: `cp` com o mesmo nome (nunca pelo `Write`), final de linha LF, comando sem caminho absoluto (na skill nova, 1 nome de pasta definido 1 vez no `SKILL.md` dela); mude código só onde um defeito provado exige. Novo: `stevanato-skill-code` rege o código.
   - Pronto quando o teste imprime `ok N`, 1 caso real de cada script devolveu a saída esperada e a fonte não tem `__pycache__` (teste que importa módulo da skill roda com `python3 -B`).
7. **Poda.** Aplique à skill inteira as defesas de `No-ops`, `Duplication` e `Sediment` (seção Modos de falha de `references/mecanica.md`).
   - Pronto quando o relato lista cada no-op, duplicata e sedimento achado com o destino (`apagado` | `fundido em <arquivo:linha>` | `NOTICE`) e o `NOTICE` preserva as atribuições, licenças e mudanças exigidas. Registre histórico editorial em `docs/decisoes/` quando houver.
8. **Fecho.** Nesta ordem: gate -> nota -> cópias.
   - Gate: `python3 "S/scripts/doc_gate.py" [--invariantes inventario.txt] <fonte>` com `--largura` até exit 0. Para cada `FALHA`, siga o passo 4 de `references/comprimir.md` e seu limite de tentativas.
   - Nota: AVALIAR (`references/avaliar.md`), com `--fail-below 80` no `score.py` do passo 8 dele; corrija as Prioritized Actions e reavalie até sair 0. Sem avanço em 2 rodadas, devolva evidências e pare sem aprovar.
   - Confira a distribuição conforme Fonte e cópias em `references/governanca.md`.
   - Pronto quando o relato traz, literais, a 1ª linha do gate com `FALHA 0` e a linha `overall` do `score.py` com 80 ou mais, e a simulação ou a prova do espelho autorizado conferiu.
## Armadilhas
- `SKILL.md` que resume regra de referência, ou checklist final que repete os passos, é `Duplication`: valeu nota 62 no critério 13 a uma skill da casa.
- Gatilho que depende de memória que a sessão não guarda ("No 1º uso em cada projeto") é `Weak steering`: o agente não sabe se já rodou (conserto aceito: "antes da 1ª edição de UI da sessão, em cada raiz de projeto").
- Sedimento copiado junto da origem (lista com versão e hash datados, créditos, aviso de skill que já não existe) é `Sediment`: valeu nota 72 no critério 14 a uma skill da casa.
- Origem em CRLF (ensaio: 1 script e 1 molde `.md` de origem); o gate não acusa CR. Depois do `cp`: `sed -i 's/\r$//' ARQUIVO`; `grep -c $'\r' ARQUIVO` tem de dar 0.
