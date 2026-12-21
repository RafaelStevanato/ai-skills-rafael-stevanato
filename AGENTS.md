# Stevanato AI Agents Skills
- Ao receber um pedido para instalar ou atualizar este pacote, siga `como-instalar.md` na raiz. A instalação padrão inclui as skills e o arquivo global da plataforma.
- Use Python 3.9+ e a biblioteca padrão. No Windows, substitua `python3` por `python`.
- Edite as fontes em `skills/` e `kernel/`. Não edite cópias instaladas.
- Ao mudar as regras comuns, sincronize o trecho anterior à última seção de cada arquivo em `kernel/`. Preserve a seção específica da plataforma.
- Para verificar os globais, rode `python3 -B skills/stevanato-skill-ops/scripts/doc_gate.py --kernel --largura kernel`.
- Para verificar a instalação em uma pasta temporária, rode `python3 -B scripts/test_instalar.py`.
