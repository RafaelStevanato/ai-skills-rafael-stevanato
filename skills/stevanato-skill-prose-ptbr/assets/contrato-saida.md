# Contrato de saída: YAML de resultado, estados e próxima entrada (use em pipeline ou em pedido de saída estruturada)
Campo x termo desta skill: `modo` = regime | `pontuacao` = nota ("pontuação ativa" nos comentários = nota ativa, `## Nota` de `references/entrega.md`) | `tentativas.maximas` = teto do regime | `relatorio` = relatório no nível do regime (`## Regimes` de `references/reescrita.md`).
```yaml
estado: concluida
texto: "texto final ou texto-fonte seguro"
modo: modo_completo  # ou modo_direto, modo_revisão, modo_criacao
perfil_de_voz: voz_neutra
limiar: null  # 80 ou valor solicitado apenas com pontuação ativa
pontuacao: null  # nota editorial somente se solicitada
convergiu: null  # true/false somente com pontuação ativa
trava_factual:
  estado: intacta
  violacoes: []
tentativas:
  usadas: 2
  maximas: 3
relatorio: {}
```
- Sem nota ativa: `concluida` indica que a candidata passou pela auditoria e pela avaliação qualitativa; `limiar`, `pontuacao` e `convergiu` ficam `null`.
- Com nota ativa, preencha pelo estado final (`## Tentativas` de `references/entrega.md`):

| `estado` | `convergiu` | `pontuacao` | `texto` |
|---|---|---|---|
| `concluida` | `true` | número ≥ limiar | candidata segura aprovada |
| `melhor_resultado` | `false` | melhor número abaixo do limiar | melhor candidata segura |
| `reprovada_trava_factual` | `false` | `null` | `texto_fonte` |
| `entrada_invalida` | `false` | `null` | entrada sem reescrita |
- `entrada_invalida` cobre recusa na triagem de `references/reescrita.md` e ausência de conteúdo após retirar uma isca (item 13 de `references/entrega.md`). Explique a lacuna em `relatorio`.
## Ciclo externo
- 1ª chamada: use o texto recebido como `texto_fonte` e como `texto_atual`.
- Chamadas seguintes: mantenha `texto_fonte` inalterado e realimente só o campo `texto` como `texto_atual`:
```yaml
proxima_entrada:
  texto_fonte: "original imutável"
  texto_atual: "saída.texto"
  perfil_de_voz: "mesmo perfil"
  adicoes_aprovadas: []
  limiar: null  # preservar valor solicitado se houver
```
- Nunca realimente relatório, nota ou o envelope inteiro como se fossem parte do texto.
- Compare toda chamada com o `texto_fonte` da 1ª chamada e com as adições aprovadas, com proveniência. Em criação, preserve o material aprovado entre chamadas.
