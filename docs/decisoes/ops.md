<!-- turnitout: off -->
# Histórico de decisões que só o usuário toma (padrão conservador aplicado pelo integrador, 2026-11-17)
- Para o layout atual, siga [como instalar](../../como-instalar.md). As escolhas de diretórios abaixo pertencem à implantação anterior.

regra de JS do navegador | 1 regra com 3 exceções nomeadas (upload do snippet 7 no painel, mouseleave de exit intent, ação em instante exato no polling do snippet 4) | 2 exceções e tirar a ação em instante exato (perde HB:154)
instalação Codex | só em ~/.codex/skills (mesmo nome em ~/.agents/skills vira 2 entradas) | instalar em ~/.agents/skills
instalação Gemini | só staging em R/Gemini | instalar em ~/.gemini/config/skills
hook do doc_gate.py | documentado em references/hooks.md, não instalado | instalar no settings.json
trigger eval | fica para o nó avaliador (padrão do DESIGN: pulado com motivo, 10 prompts no scorecard) | rodar com subagentes depois de implantar o kernel
agy: quem faz o login, flag de modelo, unidade de --print-timeout | não escrito (a origem CL:39-52 não diz) | o usuário informa e entra em references/agy.md
saída padrão do scorecard de AVALIAR | pasta avaliacoes/ irmã de <raiz> quando existe, senão ao lado da pasta da skill (avaliar.md:4) | só ao lado da pasta da skill, ou <target>/EVALUATION.md da origem
escopo de 3 domínios (navegador, skill, agy) em 1 skill | mantido pelo plano (SKILLS-PLAN.md seção 2.5), motivo no NOTICE | partir em 2 ou 3 skills
