# Copy de interface: rótulo, CTA, erro, estado vazio e microcopy (leia quando escrever qualquer texto visível)
Texto corrido, copy longa de landing e roteiro vão para a skill de prosa PT-BR da sessão (`stevanato-skill-prose-ptbr`, quando instalada). As palavras banidas e o travessão estão no Contrato de `references/build.md`.
- Apague subtítulo que repete o título ("Settings" + "Manage your settings", "Equipe" + "Gerencie os membros da sua equipe"). Subtítulo só fica quando acrescenta fato que o título não tem: escopo, consequência, contagem real.
- Nunca ponha linha de descrição sob toda seção ou card.
- CTA = verbo + objeto ("Create invoice", "Invite member", "Exportar CSV"). Nunca "Get started", "Learn more", "Submit", "Click here", "Sign up", "Saiba mais", "Começar", "Enviar".
- O rótulo do botão casa com o título da tela que ele abre.
- Rótulo de botão enxuto: verbo + objeto em até 2 palavras no vão fixo (`Baixar recibo`); o complemento vai no `title` ou em texto só de leitor de tela.
- Rótulo de fase: 1 palavra por fase, na voz do repouso: `espera` = o que falta do operador (`Escolhendo`, `Confirmando`) | `carga` = gerúndio da ação (`Guardando`) | `feito` = o resultado, curto (`Guardei`) | `erro` = `Falhou`.
- A causa do erro e a frase do resultado vão na faixa de status, nunca no botão. Botão de dispensa (Cancelar, Fechar, Voltar) não tem rótulo de fase: a superfície que fecha é a resposta.
- Nunca invente métrica ou prova social ("10x faster", "99.9% uptime", "Trusted by 10,000+ teams"): use dado real ou omita.
- Erro = causa + conserto ("Card declined. Use another card or contact your bank.").
- Microcopy: diga o que houve e o que fazer; zero graça em erro, perda ou dinheiro.
- Caixa de frase em rótulo, botão e título. Nunca Title Case Em Toda Palavra. Nunca rótulo em CAIXA ALTA.
- Estado vazio = 1 linha + 1 ação.
- Fim de fluxo nomeia o resultado e oferece a próxima ação ("Invoice #1042 sent to Ana · View invoice"). Nunca um "Success!" seco.

## Densidade de texto e metadado (rótulo pequeno e metadado pseudo-técnico que fingem riqueza são o maior tell)
- Bana metadado decorativo, o "data exhaust" (W3, S7): coordenada inventada (`47.6062°N`), timestamp e data, tag de versão, edição ou volume (`VOL. 04`, `ISSUE 02`), nome de edição, tempo de leitura (`READING: 41 MIN`), contagem de página ou item (`248 PAGES`),
  contagem de fonte (`LIVE · 11 SOURCES`), índice de prancha, figura ou seção (`PLATE 01`, `00 / SIGNATURE`), caminho de arquivo e anotação ornamental parecida. Só entra dado real, funcional e necessário.
- Bana micro-rótulo monoespaçado em caixa alta (T4, T5) em cabeçalho, rodapé, canto, borda de imagem e quebra de seção.
- Orçamento de rótulo (W2) para todo rótulo, legenda, tag e linha de microcopy. Teste de remoção: tire o texto; se nenhuma informação real se perde, apague. Prefira poucos elementos grandes e com sentido a muitos pequenos.
- Bana rótulo redundante: tag `LOGO` no logo, tag `HERO` no hero, ou a mesma identidade (nome, edição, local) repetida em vários lugares.
- Pontuação final decorativa em título, heading e wordmark (ponto, bolinha, bullet, quadradinho, inclusive gigante, colorido ou feito em HTML, pseudo-elemento CSS ou gráfico): termine o texto limpo. Pontuação só fica quando faz parte de um nome fornecido ou do sentido.
- Mostre, não conte (K7, K16): troque ícone abstrato + parágrafo por trecho real da UI, bloco de código ou tabela de dado que demonstra a feature. Só UI, código ou dado real e populado; nunca chamada de SDK de brinquedo em janela com semáforo (K16) nem janela de mock vazia (K7).
