# COMPRIMIR: doc de instrução abaixo do teto, com todo literal intacto (leia antes de comprimir skill ou `.md` de instrução)
Leia `references/governanca.md` antes do passo 1: Limites diz se você edita o alvo ou uma cópia de trabalho; Camadas e Gate servem aos passos 2 e 4.
1. **Inventário de literais e de regras.** Antes da 1ª edição, fora da pasta da skill (dentro, ele segue para espelho e instalação), tudo por shell (Armadilhas de `references/governanca.md`):
   - Literais: `python3 "S/scripts/doc_gate.py" --literais ORIGEM... > inventario.txt`.
   - Acrescente cada número com unidade e limiar fora de crase que o comando não extraiu | tire literal de 1 ou 2 caracteres (casa em qualquer texto, não prova nada).
   - Regras: `regras.txt` com 1 linha por regra da origem, literal ou não (sintoma, evidência de ensaio, modalidade: nunca, prefira, em geral).
   - Pronto quando cada comando, caminho, flag, limiar, número e string da origem é 1 linha de `inventario.txt` e cada regra é 1 linha de `regras.txt`.
2. **Corte de prosa.** Leia `references/mecanica.md` antes do 1º corte e aplique as defesas de `No-ops`, `Duplication` e `Sediment` (seção Modos de falha). Regra que não é da camada do arquivo desce para a camada dela e deixa ponteiro que diz quando ler.
   - Pronto quando cada linha de `regras.txt` tem destino no relato (`mantida <arquivo:linha>` | `fundida em <arquivo:linha>` | `cortada: <motivo>`) com a modalidade idêntica, e toda regra que desceu tem ponteiro no arquivo de onde saiu.
3. **Pipes e operadores.** Separe condições pesquisáveis por título. Use pipe só para opções curtas, sem achatar parágrafos. Operadores: `->` (leva a, vira) e `>` (vence) | `##` com 1 ou 2 linhas vira bullet com chave em negrito.
   - `description` longa no frontmatter: escalar dobrado `>-` partido em linhas, com o valor conferido igual ao de antes.
   - Pronto quando nenhum `##` cobre menos de 3 linhas e `grep -rnE --include='*.md' --exclude-dir=assets '^[^|].{300}' DESTINO` não imprime nada (fora de tabela, nenhuma linha acima de 300 caracteres).
4. **Gate.** `python3 "S/scripts/doc_gate.py" [--kernel] --invariantes inventario.txt DESTINO...` confere teto, bytes e invariantes de 1 vez (`DESTINO...` = todo arquivo ou pasta que recebeu texto da origem; `--kernel`: o alvo é kernel, em chamada própria). Trate cada `FALHA`:
   - Inclua `--largura` na mesma chamada. Após 2 correções sem progresso no mesmo achado, pare e relate o bloqueio. Nunca aprove falha.
   - teto -> volte ao passo 2; não bastou: fatie por ramo ou mova dado bruto para `assets/`. Nunca corte literal para caber.
   - caractere proibido -> troque pelo que o kernel manda.
   - invariante ausente -> devolva o literal idêntico; saiu de propósito: tire a linha do inventário e anote o motivo no relato, nunca no doc.
   - Pronto quando o gate sai 0 e cada literal tirado do inventário tem motivo anotado.
- **Fecho:** relate a 1ª linha do gate, literal, e as linhas antes -> depois de cada arquivo (`wc -l`) | fonte de skill: siga Fonte e cópias em `references/governanca.md`.
  - Pronto quando o relato traz `doc_gate: N arquivos | FALHA 0`, o `wc -l` antes -> depois de cada arquivo tocado e a simulação do instalador ou, para espelho legado autorizado, o diff vazio.
- **Armadilha, largura:** pipe demais troca teto de linhas por linha longa, e o gate só mede com `--largura`. Linhas de até 475 caracteres custaram nota de concisão (78) a uma skill da casa que cumpria o teto: por isso o limiar do passo 3 é 300.
- **Armadilha, literal com caractere proibido** (ensaio: 8 de 93 literais de um molde de origem): depois da troca no destino, o gate acusa `invariante ausente` na linha velha. Faça a mesma troca na linha do inventário e anote.
