# Modo FILTRO: alcance, trocas, proteções e limites do filtro (leia quando: Modo FILTRO | `--check` sai `1` sem causa visível | arquivo fora do git com linha antiga do usuário | texto que não vai para arquivo)
- `S` sem resolução: `find ~ /mnt -maxdepth 7 -type d -name stevanato-skill-prose-ptbr 2>/dev/null | head` | `--help`: ajuda em português.
- **Cópia de prova** (mostra o que o filtro muda sem tocar o arquivo; também confere arquivo sob pasta excluída ou de nome excluído, mas `turnitout: off` no conteúdo segue excluindo): `cp ARQUIVO "TMP/prova-$(basename ARQUIVO)"` -> `python3 "S/scripts/turnitout_ptbr.py" --all "TMP/prova-$(basename ARQUIVO)"` -> `diff ARQUIVO "TMP/prova-$(basename ARQUIVO)"`. `TMP` = pasta temporária fora das exclusões; caractere invisível só aparece com `| cat -A` no fim do `diff`.

## Passos
1. **Alcance** (padrão: o filtro só reescreve linha sua):
   - O usuário pede o arquivo inteiro (higienizar ou auditar um arquivo que já existe) -> `--all`: trata tudo, inclusive linha antiga dele.
   - Arquivo novo ou todo seu -> sem flag.
   - Arquivo rastreado no git com linha antiga do usuário -> sem flag: o filtro trata só as linhas alteradas contra o HEAD.
   - Arquivo com linha antiga do usuário fora do git, sem rastreio ou em repositório sem HEAD -> nunca grave, porque ali o filtro trata o arquivo inteiro: `--check` diz se mudaria, a cópia de prova diz onde, e você conserta à mão só as suas linhas.
   - Pronto quando cada arquivo tem 1 chamada escolhida: `--all` | sem flag | só `--check`.
2. **Laço:** faça a cópia de prova (o `diff` dela é a lista do passo 3; dispensa quando você relê o arquivo inteiro no passo 3) e rode o laço de `## Fecho` do `SKILL.md` com a chamada do passo 1.
   - Repita no `--check` o `--all` do passo 1: sem ele, arquivo rastreado sem mudança contra o HEAD sai `0` mesmo sujo.
   - Sem `--check` a saída é `0` mesmo quando o filtro gravou: só a linha `higienizado: <caminho>` diz que mudou.
   - Arquivo inexistente ou pasta sai `2` com `arquivo não encontrado` no stderr, e esse `2` esconde o `1` dos outros caminhos da chamada.
   - Sem nenhum argumento o script não confere nada: é a chamada do hook (`references/hook.md`); espera JSON no stdin (até 2 s pelo 1º byte e até 8 s pelo JSON inteiro, mesmo sem fim do stdin) e, sem JSON, avisa no stderr e sai `0` sem gravar; payload que chega depois dos 2 s se perde, e o `--check` do `## Fecho` do `SKILL.md` o acusa. JSON incompleto aos 8 s: `1`. Com flag e sem ARQUIVO: `2`.
   - Pronto quando o `--check` do passo 1 sai `0`; no caso só `--check`, quando a cópia de prova só acusa linha do usuário.
3. **Releitura** (regra no `## Fecho` do `SKILL.md`): as linhas do `diff`; sem cópia de prova, o arquivo inteiro.
   - Pronto quando cada linha gravada foi relida e a frase torta, reescrita.
4. **Varredura manual:** confira as suas linhas contra `## O que o filtro não alcança`.
   - Pronto quando cada item daquela seção foi conferido.

## O que o filtro troca
- **Extensões:** prosa (texto inteiro): `.md` `.txt` `.tex` `.rst` `.adoc` | código (só comentário): `.py` `.js` `.ts` `.tsx` `.jsx` `.go` `.rs` `.c` `.cpp` `.h` `.hpp` `.java` `.php` `.sh` `.rb` `.sql` | outra extensão: o filtro ignora e sai `0`.
- **Abertura proibida** (`strip_starters` de `scripts/rules_ptbr.json`): sai só em início de frase (início de linha, com ou sem marcador `-`, `*`, `+`, `>`, `#`, `//`, `--`, `/*`; ou depois de `.`, `!`, `?` ou reticências e espaço) e só seguida de letra, dígito ou trecho protegido | com ou sem vírgula | aberturas empilhadas saem juntas | a letra seguinte vira maiúscula.
- **Troca** (`lexical_replacements`): vale em qualquer ponto da frase; a 1ª letra da troca segue a caixa do trecho trocado; trecho todo em maiúscula sai todo em maiúscula (`ALAVANCAR` -> `USAR`). Abertura e troca não diferenciam caixa.
- **Travessão** (`U+2014`) com texto dos 2 lados na mesma linha vira ` - ` | **meia-risca** (`U+2013`) só entre espaços vira ` - `.
- **Invisíveis:** `U+00A0` vira espaço | saem, em prosa até de trecho protegido, `U+200B`, `U+200C`, `U+200E`, `U+200F`, `U+202A` a `U+202E`, `U+2060` a `U+206F`, `U+FEFF` e `U+00AD` | `U+200D` fica só entre emojis.

## Proteções e exclusões
- **Proteções em prosa** (o filtro não toca): front matter YAML no topo do arquivo | bloco de código (cerca de 3 ou mais crases ou tis) | código entre crases | alvo de link `](...)` | URL | trecho entre aspas retas duplas, curvas ou francesas na mesma linha.
- **Proteções de LaTeX:** fórmula `$...$` e `$$...$$` | ambientes `equation`, `align`, `gather`, `lstlisting`, `verbatim` | comandos `\cite`, `\ref`, `\eqref`, `\label`, `\includegraphics`, `\usepackage`, `\input`, `\include`.
- **Linha de tabela** (começa por `|`): sem troca de travessão nem de meia-risca; a troca de `lexical_replacements` segue valendo.
- **Em código:** só o comentário muda; string, docstring e AST ficam | diretiva preservada: comentário que começa por `@ts-`, `eslint`, `prettier-`, `nolint`, `noinspection`, `pragma`, `type:`, `noqa`, `pylint:`, `fmt:`, `!`, `go:`, `+build`, `<reference`, `biome-ignore`, `istanbul`, `c8 `, `jshint` ou `shellcheck`.
- **Exclusões** (o filtro não lê o arquivo e o `--check` sai `0`): pasta `.claude`, `.codex`, `.gemini` ou `.agents` em qualquer nível do caminho | arquivo `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` ou `SKILL.md` | todo arquivo sob pasta que contém `SKILL.md` (pasta de skill).
- **Exclusões pelo conteúdo** (mesmo efeito): `turnitout: off` em qualquer ponto do arquivo, até dentro de crases | arquivo acima de 2.000.000 bytes | arquivo que não é UTF-8.
- Menção literal de frase banida em arquivo que o filtro lê: entre aspas duplas ou crases, abertas e fechadas na mesma linha.

## O que o filtro não alcança (confira à mão)
- **Pontuação:** meia-risca colada (`1`, `U+2013`, `2`) | travessão ou meia-risca em início ou fim de linha | ` -- ` de aparte | travessão e meia-risca em linha de tabela | travessões seguidos: colados (`a`, 2 `U+2014`, `b`) saem em 1 passada como `a -  - b`, com `--check` em `0` | separados por espaço, 1 passada deixa 1 (o `--check` acusa) e o laço fecha em ` - - ` | 2 meias-riscas coladas ficam, com `--check` em `0`. Reescreva a frase à mão.
- **Abertura proibida que fica:** em início de célula de tabela | depois de `:`, `(`, `**`, `1)` ou `- [ ]` | seguida de pontuação.
- **Forma fora do JSON:** "alavanca", "empodera", "empoderamento", "desempenhou um papel fundamental", "mergulhou fundo" | "holístico" e "sinergia" soltos | os 6 cortes manuais de `## Marcas banidas` do `SKILL.md` | todo item de `references/palavras-banidas.md` que o JSON não traz.
- **Proteção:** aspas simples não protegem (`'alavancar'` vira `'usar'`) | aspa dupla sem par desloca a proteção do resto da linha | `U+00A0` dentro de trecho protegido fica | front matter fora do topo e comando LaTeX fora da lista são tratados como texto.
- **Código:** comentário em `.py` com erro de sintaxe fica como está.
- **Troca mecânica:** 4 trocas na mesma frase deram "Uma combinação de dados, integralmente, num contexto atual e mudança técnica." | o texto do link muda, o alvo não.
- **Texto que não vai para arquivo:** o filtro só lê arquivo. Commit e PR -> passo 4 de `references/tecnico.md` | entregável no chat ou mensagem -> `## Marcas banidas` do `SKILL.md`.
