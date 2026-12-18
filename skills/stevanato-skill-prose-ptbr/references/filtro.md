# FILTRO
Leia antes de gravar ou higienizar arquivo, se `--check` sai `1` sem causa visível ou há dúvida de cobertura.
- Se `S` não resolver, use `find ~ /mnt -maxdepth 7 -type d -name stevanato-skill-prose-ptbr 2>/dev/null | head`. Consulte `--help`.
- Antes de gravar, rode `grep -n turnitout_ptbr.py ~/.claude/settings.json` no Claude Code. Linha achada -> `## Gravação com hook ativo` de `references/hook.md`.
- **Armadilha do autor**. O filtro apagou o "Além disso, " isolado do autor e trocou o travessão que a guarda preservava.
- Marca humana ou trecho protegido em risco -> só `--check`. Corrija só suas frases, à mão. Hook ativo -> entregue fora de arquivo ou peça aprovação para `turnitout: off`.

## Passos
1. **Alcance**. Confirme extensão, proteção e exclusões abaixo. Pronto quando cada arquivo elegível tem uma chamada.
   - Arquivo inteiro pedido -> `--all`, inclusive linhas antigas do usuário. Auditoria ou só `--check` -> nunca grave, mesmo com `--all`.
   - Arquivo novo ou todo seu -> sem flag. Com texto antigo e rastreado -> sem flag, só linhas alteradas contra HEAD.
   - Com texto antigo, fora do git, sem rastreio ou sem HEAD -> nunca grave sem pedido de arquivo inteiro. Use `--check` e cópia de prova. Corrija só as suas linhas à mão.
2. **Laço**. Em auditoria, pule a gravação e execute só a checagem. Em edição autorizada, faça a cópia de prova, salvo se reler o arquivo todo. Confira as marcas banidas e preserve o sentido antes de filtrar.
   - `python3 "S/scripts/turnitout_ptbr.py" [--all] ARQUIVO...` grava e imprime `higienizado: <caminho>` por arquivo alterado. Sai `0` mesmo com mudança.
   - Rode `python3 "S/scripts/turnitout_ptbr.py" --check [--all] ARQUIVO...` com o mesmo alcance. Sem repetir `--all`, um arquivo rastreado sem mudanças sai `0` mesmo sujo.
   - Auditoria pronta em `0` ou `1`. Relate resultado, caminhos com achados e exclusões. Pare sem gravar, repetir ou corrigir. Se o pedido inclui revisão manual, relate também os itens do passo 4 sem alterar o original.
   - Edição autorizada com `1` -> filtre só os listados de novo, salvo restrição a `--check`. Persistiu -> inspecione o diff e corrija à mão, sem repetir o filtro às cegas.
   - `2` (uso inválido, `erro:`, pasta ou `arquivo não encontrado`) mascara `1` nos demais. Corrija caminho, opção ou instalação e revalide.
   - Edição pronta quando `--check` sai `0` ou a cópia de prova confirma que só restaram linhas do autor ou marcas protegidas.
3. **Releitura**. Confira cada linha do diff ou, sem cópia, o arquivo inteiro. Aplique `## Guarda de falso positivo` e `## Marcas humanas` de `references/diagnostico.md` nas mudanças de texto do autor.
   - Pronto quando nenhuma troca quebrou a relação lógica, a gramática ou a trava factual.
   - **Armadilha**. `O NPS caiu 12 pontos. Não obstante, a receita cresceu 8%.` saiu `O NPS caiu 12 pontos. A receita cresceu 8%.`. Restaure o contraste por PT3 ou PT10 de `references/padroes-ptbr.md`.
4. **Varredura manual**. Confira cada item de `## O que o filtro não alcança` nas suas linhas.
   - Pronto quando cada achado teve correção ou isenção conferida. Nunca use `0` como prova em arquivo excluído.

## Cópia de prova
- Defina `TMP` fora das exclusões. A prova cobre nome ou pasta excluídos, mas `turnitout: off` no conteúdo continua excluindo.
- Rode `cp ARQUIVO "TMP/prova-$(basename ARQUIVO)"` e `python3 "S/scripts/turnitout_ptbr.py" --all "TMP/prova-$(basename ARQUIVO)"`.
- Rode `diff ARQUIVO "TMP/prova-$(basename ARQUIVO)"`. Acrescente `| cat -A` para invisíveis.
- **Sem argumento**. O hook espera JSON no stdin até 2 s pelo 1º byte e 8 s pelo JSON inteiro, mesmo sem EOF. Sem JSON, avisa no stderr e sai `0` sem gravar.
- Payload após 2 s se perde, e `--check` acusa o resíduo. JSON incompleto aos 8 s -> `1`. Com flag sem ARQUIVO -> `2`.

## O que o filtro troca
- **Extensões:** prosa (texto inteiro): `.md` `.txt` `.tex` `.rst` `.adoc` | código (só comentário): `.py` `.js` `.ts` `.tsx` `.jsx` `.go` `.rs` `.c` `.cpp` `.h` `.hpp` `.java` `.php` `.sh` `.rb` `.sql` | outra extensão: o filtro ignora e sai `0`.
- **Abertura proibida** (`strip_starters` de `scripts/rules_ptbr.json`): sai só em início de frase (início de linha, com ou sem marcador `-`, `*`, `+`, `>`, `#`, `//`, `--`, `/*`; ou depois de `.`, `!`, `?` ou reticências e espaço) e só seguida de letra, dígito ou trecho protegido
  - com ou sem vírgula | aberturas empilhadas saem juntas | a letra seguinte vira maiúscula.
- **Troca** (`lexical_replacements`): vale em qualquer ponto da frase; a 1ª letra da troca segue a caixa do trecho trocado; trecho todo em maiúscula sai todo em maiúscula (`ALAVANCAR` -> `USAR`). Abertura e troca não diferenciam caixa.
- **Travessão** (`U+2014`) com texto dos 2 lados na mesma linha vira ` - ` | **meia-risca** (`U+2013`) só entre espaços vira ` - `.
- **Invisíveis:** `U+00A0` vira espaço | saem, em prosa até de trecho protegido, `U+200B`, `U+200C`, `U+200E`, `U+200F`, `U+202A` a `U+202E`, `U+2060` a `U+206F`, `U+FEFF` e `U+00AD` | `U+200D` fica só entre emojis.

## Proteções e exclusões
- **Proteções em prosa** (o filtro não toca): front matter YAML no topo do arquivo | bloco de código (cerca de 3 ou mais crases ou tis) | código entre crases | alvo de link `](...)` | URL | trecho entre aspas retas duplas, curvas ou francesas na mesma linha.
- **Proteções de LaTeX:** fórmula `$...$` e `$$...$$` | ambientes `equation`, `align`, `gather`, `lstlisting`, `verbatim` | comandos `\cite`, `\ref`, `\eqref`, `\label`, `\includegraphics`, `\usepackage`, `\input`, `\include`.
- **Linha de tabela** (começa por `|`): sem troca de travessão nem de meia-risca; a troca de `lexical_replacements` segue valendo.
- **Em código:** só o comentário muda; string, docstring e AST ficam | diretiva preservada:
  comentário que começa por `@ts-`, `eslint`, `prettier-`, `nolint`, `noinspection`, `pragma`, `type:`, `noqa`, `pylint:`, `fmt:`, `!`, `go:`, `+build`, `<reference`, `biome-ignore`, `istanbul`, `c8 `, `jshint` ou `shellcheck`.
- **Exclusões** (o filtro não lê o arquivo e o `--check` sai `0`): pasta `.claude`, `.codex`, `.gemini` ou `.agents` em qualquer nível do caminho | arquivo `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` ou `SKILL.md` | todo arquivo sob pasta que contém `SKILL.md` (pasta de skill).
- **Exclusões pelo conteúdo** (mesmo efeito): `turnitout: off` em qualquer ponto do arquivo, até dentro de crases | arquivo acima de 2.000.000 bytes | arquivo que não é UTF-8.
- Menção literal de frase banida em arquivo que o filtro lê: entre aspas duplas ou crases, abertas e fechadas na mesma linha.

## O que o filtro não alcança (confira à mão)
- **Clichês de IA**. O script não interpreta a função da frase. Aplique a seção do `SKILL.md` mesmo com saída `0`. Separe achados editoriais das trocas do filtro. Só reescreva o texto do autor se o pedido incluir edição.
- **Pontuação:** meia-risca colada (`1`, `U+2013`, `2`) | travessão ou meia-risca em início ou fim de linha | ` -- ` de aparte | travessão e meia-risca em linha de tabela
  - travessões seguidos: colados (`a`, 2 `U+2014`, `b`) saem em 1 passada como `a -  - b`, com `--check` em `0` | separados por espaço, 1 passada deixa 1 (o `--check` acusa) e o laço fecha em ` - - ` | 2 meias-riscas coladas ficam, com `--check` em `0`. Reescreva a frase à mão.
- **Abertura proibida que fica:** em início de célula de tabela | depois de `:`, `(`, `**`, `1)` ou `- [ ]` | seguida de pontuação.
- **Forma fora do JSON:** "alavanca", "empodera", "empoderamento", "desempenhou um papel fundamental", "mergulhou fundo" | "holístico" e "sinergia" soltos | os 6 cortes manuais de `references/palavras-banidas.md` | todo item de `references/palavras-banidas.md` que o JSON não traz.
- **Proteção:** aspas simples não protegem (`'alavancar'` vira `'usar'`) | aspa dupla sem par desloca a proteção do resto da linha | `U+00A0` dentro de trecho protegido fica | front matter fora do topo e comando LaTeX fora da lista são tratados como texto.
- **Código:** comentário em `.py` com erro de sintaxe fica como está.
- **Troca mecânica:** 4 trocas na mesma frase deram "Uma combinação de dados, integralmente, num contexto atual e mudança técnica." | o texto do link muda, o alvo não.
- **Texto que não vai para arquivo:** o filtro só lê arquivo. Commit e PR -> passo 4 de `references/tecnico.md` | entregável no chat ou mensagem -> `## Fecho` do `SKILL.md`.
