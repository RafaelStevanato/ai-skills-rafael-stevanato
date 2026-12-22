# Conteúdo (leia ao criar catálogos, predefinições, coleções ou pacotes)
| Mudança prevista | Como manter |
|---|---|
| Item editorial distribuído com o app | Use um catálogo local tipado e recursos por ID, como no Chimera. Inclua os dados na compilação. Gere lista, busca e detalhe da mesma coleção. |
| Atualização sem recompilar | Leia um manifesto de dados versionado, como nos pacotes do Editor. Separe a base embarcada dos acréscimos do usuário. Aplique as escolhas pessoais por ID, mesmo após renomear ou reordenar. |
| Cadastro pelo usuário | Reutilize o modelo para incluir, editar, ordenar e remover no fluxo pedido. Mostre o impacto da remoção em referências existentes e ofereça recuperação. |
| Coleção grande | Indexe metadados primeiro. Carregue mídia só no trecho visível e limite o cache em bytes. Introduza banco apenas com aprovação e necessidade de consulta ou transação. |

## Contrato
- Use um ID estável independente do título, do caminho e da posição. Mantenha metadados e referências aos recursos no tipo do domínio.
- Exemplo de coleção editável em JSON com Serde, quando o formato ainda estiver aberto.
```json
{"version":1,"items":[{"id":"leitura","title":"Leitura","minutes":25},{"id":"revisao","title":"Revisão","minutes":10}]}
```
- Valide tamanho antes de ler, versão, limites dos campos, IDs únicos e referências antes de substituir a coleção ativa.
- Aceite só dados. Recuse comandos, recursos externos não autorizados e caminhos que escapem da raiz. Identifique o item e o campo inválido na mensagem.
- Migre uma cópia de versão antiga. Preserve versões futuras intactas e indique a versão mínima do app. Use a gravação segura de [Windows](windows.md) ao persistir.
- Registre junto ao catálogo onde editar, como validar e como recarregar. Indique se exige recompilação.
- Pronto quando incluir, alterar e retirar um item de exemplo muda todas as vistas sem editar a UI, mantém os demais IDs e uma atualização inválida conserva a última coleção válida.
