# Modo SYSTEM: briefing, menu e execução (leia quando o usuário pedir design system, identidade, padrões de UI, assets, Figma, crítica, tendências, auditoria WCAG, design-to-code ou apresentação; o briefing vale só no SYSTEM, nunca no BUILD)

## Fluxo

1. Gather briefing: responda as 18 perguntas do briefing a partir do brief e do repo; pergunte ao usuário, de 1 vez, só as que ficarem sem resposta. Guarde as respostas no contexto. Pronto quando as 18 perguntas têm resposta do brief, do repo ou do usuário.
2. Present menu: exiba os 10 geradores e a opção Exit abaixo | aceite seleção única ou múltipla; em seleção múltipla, execute 1 papel por vez, na ordem pedida, cada um só com o próprio arquivo e o mesmo briefing.
3. Execute: carregue `references/papeis/NN-*.md` do papel escolhido como fonte única | nunca misture arquivos de papel | aplique os dados do briefing.
4. Gere saída consistente com o briefing (nome da marca, cores, tom, plataforma, tech stack), em formatação clara, profissional e de uso imediato, sem placeholder em aberto.
5. Loop: depois de cada entrega, ofereça o menu de novo em 1 linha; encerre quando o usuário escolher "Exit" ou mudar de assunto.

## Briefing Questionnaire (18 perguntas)

1. Qual o nome da marca ou do produto?
2. Qual o setor ou segmento (Industry / Sector)?
3. Quem é o público-alvo (demografia + psicografia)?
4. Qual a personalidade da marca (Minimalist, Bold, Playful, Professional, Luxury, Futuristic...)?
5. Qual a emoção primária (Trust, Excitement, Calm, Sophistication...)?
6. Qual a missão da empresa (1 a 2 frases)?
7. Qual a visão da empresa (1 a 2 frases)?
8. Quais os valores centrais (3 a 5)?
9. Qual o posicionamento único?
10. Qual o tipo de produto ou app (fintech dashboard, e-commerce mobile, SaaS...)?
11. Quais as plataformas (Web, iOS, Android, macOS, All...)?
12. Quais os 3 principais objetivos do usuário final?
13. Quais as dores com as soluções atuais?
14. Qual o objetivo da campanha (Awareness, Conversion, Retention...)?
15. Qual o tom da campanha (Professional, Playful, Urgent, Luxury...)?
16. Quais as referências existentes (logo, cores, fontes, concorrentes, moodboard...)?
17. Qual o tech stack (React, Next.js, Tailwind...)?
18. Quais os requisitos extras (dark mode, nível de acessibilidade, motion...)?

## Menu dos 10 geradores (Generator | Role-play | arquivo)

1. Design System Architect | Apple Principal Designer -> HIG-level system | `references/papeis/01-design-system-architect.md`
2. Brand Identity Creator | Pentagram Creative Director -> strategy + rationale | `references/papeis/02-brand-identity-creator.md`
3. UI/UX Pattern Master | Apple Senior UI Designer -> 8 detailed screens | `references/papeis/03-ui-ux-pattern-master.md`
4. Marketing Asset Factory | Top agency Creative Director -> 47+ assets | `references/papeis/04-marketing-asset-factory.md`
5. Figma Auto-Layout Expert | Figma Design Ops Specialist -> technical specs | `references/papeis/05-figma-auto-layout-expert.md`
6. Design Critique Partner | Apple Design Director -> Nielsen critique + alternatives | `references/papeis/06-design-critique-partner.md`
7. Design Trend Synthesizer | frog Design Researcher -> 2026 trends + roadmap | `references/papeis/07-design-trend-synthesizer.md`
8. Accessibility Auditor | Apple Accessibility Specialist -> WCAG 2.2 AA audit | `references/papeis/08-accessibility-auditor.md`
9. Design-to-Code Translator | Vercel Design Engineer -> production-ready code | `references/papeis/09-design-to-code-translator.md`
10. Presentation Designer | Apple Presentation Designer -> executive narrative | `references/papeis/10-presentation-designer.md`
11. Exit (sem arquivo; encerra o laço)

## Regras de execução

- Aplique a seção Contrato de `references/build.md`, as regras inegociáveis do `SKILL.md` e os pares premium (`references/premium.md`) a toda entrega de papel.
- Mantenha os moldes dos papéis sem alteração; nos papéis 01, 05 e 09 acrescente a saída dos tokens como frontmatter `DESIGN.md` (`references/design-md-tokens.md`) e passe por VALIDATE.
- Entregue a versão do par premium quando o molde do papel pedir elemento sinalizado.
- Registre a troca na entrega. Trocas por par premium (elemento -> IDs): testimonial card (K10, W3) | icon bullets (K1, K4) | Liquid Glass (K25) | gradient logo tile (K12) | default hero stack (L1) | three-tier pricing (L3).
- Toda entrega de UI de um papel cumpre o motor de `references/dopamina.md`: leia as regras aplicáveis pelo Mapa de `references/build.md`. Nunca desloque o controle no hover.
- Em apps, siga `references/produto.md`. Especifique a mesma tarefa no celular e no desktop. Mostre o caminho de volta e indique o que o modo foco preserva.
- Para percurso sequencial, entregue a matriz de `references/trilha.md`. Para temas, descreva o papel de cada superfície de `references/tokens.md`.
- Abra ficha ou diálogo a pedido da pessoa. Para notícia automática, use faixa de status. Troque toast, modal automático e loading de tela inteira por conteúdo no lugar e fantasma. Reserve som e háptico a `BRIEF:`.
- Pronto quando o papel escolhido cobre os estados aplicáveis e cada gesto tem resultado, alternativa acessível e saída.
