# Estudo: trilha, prévia, modo foco e questões (leia ao criar percurso retomável, prova ou simulado)
## Trilha
| Dado real | Marco | Ação |
|---|---|---|
| Concluído | visto, em tom de apoio | rever |
| Atual | maior, em tinta cheia, com o único anel | retomar direto ou ver a ficha |
| Futuro acessível | translúcido, com o símbolo do assunto | explorar sem alterar o progresso |
| Bloqueado | cadeado e o requisito escrito | dizer como libera |
| Fim | chegada e resultado | revisar ou seguir ao próximo destino |
- O palco da jornada é a etapa atual: nome, o que falta e "Retomar". A trilha vem embaixo ou ao lado.
- Calcule o estado pelo progresso salvo. Rolagem, visita, ponteiro e ficha aberta nunca contam como conclusão.
- Abra perto do marco atual. Fora da tela, ofereça um atalho com seta na direção certa. Ao voltar, recupere o ponto consultado.
- Medidas de partida: coluna até 468, passo de 100 a 120, centros em 50, 67, 74, 67, 50, 33, 26 e 33%. Marco de 76 por 62, atual de 84 por 70.
- Ligue os marcos por uma curva fina atrás deles. Mantenha a ordem vertical no DOM, no teclado e no desenho.
- Arte e personagem usam os vãos laterais e saem antes de espremer marco, título ou prévia.
## Prévia do marco
- Uma prévia por vez, ancorada no marco, com número, estado, nome e assunto. Os links e as ações ficam na ficha.
- Use `aria-current="step"` no atual, `aria-describedby` para a prévia e `aria-haspopup="dialog"` se a ação abre ficha.

| Entrada | Resultado |
|---|---|
| Ponteiro | entrar mostra, mover até a prévia mantém, sair ou `Esc` fecha, clique abre a ficha |
| Primeiro toque | mostra a prévia e fica na trilha |
| Novo toque no mesmo marco | abre a ficha, sem cronômetro |
| Toque em outro marco ou fora | troca ou fecha a prévia. Nunca abre a ficha anterior |
| Arraste | rola a página, sem abrir nada |
| Teclado | foco mostra, setas percorrem, Home e End vão aos extremos, `Enter` abre direto |
- Fechar a ficha devolve foco e rolagem. Só marco com prévia usa dois toques: aba, link e ação direta usam um.
- No toque, `pointerleave` vem antes do `click`. Leia `pointerType` no `pointerdown` e decida no `click`.
## Modo foco
- Abra a tarefa em rota própria. Recolha navegação, resumo, arte, sons e recompensa. Mantenha saída, progresso e ferramentas em lugar fixo.
- Mantenha o original: ordem, numeração, recuo, enunciado, apoio, tabela, imagem, fórmula, letra e disposição das alternativas. Reaproveite o renderizador fiel já existente.
- Isole o caderno e a folha de respostas dos estilos globais: botão, vidro, raio e fonte do app não entram neles.
- No celular, permita zoom e role só o conteúdo largo. Preserve a relação entre figura, legenda e opção.
- Compare fonte, versão anterior e nova lado a lado. Sem original acessível, preserve a versão atual e declare a comparação pendente.
## Questões
- Alternativa em repouso já parece clicável. Marque a escolha na hora com contorno forte e indicador que dispensa cor.
- Em resposta única, mantenha uma marcada. Preserve a escolha ao navegar e reabrir, e exponha-a ao leitor de tela.
- Separe escolher de corrigir. Em prova e simulado, o gabarito só aparece após a entrega. Na prática, após confirmar.
- Na correção, certa = `melhora` com visto e palavra. Fora daqui, `melhora` marca só ganho. Errada escolhida = vermelho com xis e palavra. Em branco é um terceiro estado. Mostre a escolha e o gabarito mesmo quando coincidem.
- Reserve o lugar dos indicadores. O significado é igual na lista, na grade e na revisão.
- Entregar a prova é ação que conclui: barra, confirmação e resultado. Avise das questões em branco antes, na mesma folha.
- Pronto quando escolher, trocar, navegar, acertar, errar e deixar em branco se distinguem sem cor, nos dois temas.
