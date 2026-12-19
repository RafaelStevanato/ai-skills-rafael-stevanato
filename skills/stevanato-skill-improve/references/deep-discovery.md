# Descoberta profunda entre rodadas (leia na fase 1 antes de fechar os achados)
Pense a partir do estado real do repositório, nunca a partir de checklist genérico. Quando os sinais superficiais estiverem limpos, escale de profundidade em vez de parar cedo ou inventar cosmética.

## 1. Leitura do estado atual (sem inflar o repositório)
1. Inspecione o histórico recente (`git log -n 15 --oneline`, quando houver Git) e a estrutura ativa para mapear o que rodadas anteriores já resolveram.
   - Nunca reabra, desfaça ou oscile decisão consolidada recentemente sem defeito novo comprovado.
   - Nunca crie arquivos de "log de melhoria", histórico paralelo ou docs cumulativos no repositório para lembrar rodadas passadas; use o próprio Git e o código vivo como memória.
   - Pronto quando os 3 fluxos mais críticos do estado atual da frente (jornada principal, rota/query mais quente, fronteira de confiança ou tarefa mais cara do agente) estiverem nomeados.

## 2. Escada de profundidade (`N1 -> N2 -> N3`)
Percorra os níveis na ordem. Se o nível atual retornar 0 achados relevantes, **escale obrigatoriamente** ao próximo nível antes de encerrar a auditoria.

| Nível | Foco | Pergunta-guia no estado atual |
|---|---|---|
| `N1` Superfície | Defeitos estáticos, código morto, headers ausentes, configs erradas, teto de docs | O que os scripts (`baseline_metrics.py`, `audit_sec_cf.py`, `check_doc_budget.py`) e inspeção direta acusam? |
| `N2` Fluxos e acoplamento | Rastreamento ponta a ponta (`entrada -> borda -> handler -> dados/cache -> resposta -> tela`) | Onde existe trabalho redundante por request, estado frágil sob latência/erro real, atrito na jornada ou acoplamento que força editar vários pontos para 1 mudança? |
| `N3` Sistêmico e adversarial | 2ª ordem: carga real (10x), atacante real, falha parcial, evolução em 6 meses e simplificação por subtração | Como este sistema quebra sob abuso ou pico? Que camada inteira pode ser **apagada** ou movida para build/estático mantendo 100% do valor? |

- Pronto quando a frente ativa tiver sido analisada até o nível em que surgirem candidatas de alto impacto ou até `N3` ser esgotado com evidência explícita.

## 3. Portão das 4 Travas (toda candidata precisa passar antes do plano)
Rejeite ou reprojete qualquer melhoria que viole uma trava abaixo.

| Trava | Critério obrigatório de aprovação |
|---|---|
| 1. Cibersegurança | Zero relaxamento de auth, validação, CSP/CORS, isolamento de tenant ou higiene de segredos; nenhuma nova superfície de ataque. |
| 2. Franquia Cloudflare | Em projetos com Cloudflare, zero aumento líquido de invocações de Worker/Function, polling, D1 `rows_read`, `KV.put`, R2 Class A/B ou tráfego não cacheável. |
| 3. Operação e qualidade | Preserva contratos públicos, reversibilidade, acessibilidade, cobertura de prova e orçamento de bundle/latência. |
| 4. Contexto (`zero-bloat`) | Saldo líquido neutro ou negativo de complexidade e ruído: prefira **cortar, fundir ou substituir** a empilhar wrappers, flags, comentários óbvios ou docs extras. |

- Pronto quando cada candidata aprovada registrar nível (`N1`/`N2`/`N3`), evidência concreta e aprovação nas 4 travas.

## 4. Teto honesto (`honest-stop`)
- Se `N1 -> N2 -> N3` com inspeção real de fluxos não produzir nenhuma mudança que supere as 4 travas com ganho verificável, encerre sem editar (`0` commits) e entregue o diagnóstico de teto na fase 7: quais fluxos `N2`/`N3` foram auditados e por que novas edições gerariam churn ou risco.
- Pronto quando a decisão de editar ou parar estiver lastreada nos fluxos inspecionados, nunca em silêncio de scanner `N1`.

## Armadilhas
- **Saturação falsa em N1**: encerrar só porque linters e `audit_sec_cf.py` zeraram oculta gargalos de fluxo (`N2`) e falhas adversariais ou de carga (`N3`).
- **Melhoria local que agride outra frente**: polling curto de UI para "tempo real" esgota 100k req/dia no Cloudflare Free; `Cache-Control: public` em rota autenticada gera Web Cache Deception; adicionar doc/resumo a cada rodada infla o contexto futuro dos agentes.
- **Oscilação entre rodadas**: extrair abstração numa rodada e desfazer na seguinte gera diff sem valor; ler `git log -n 15` evita retrabalho.
