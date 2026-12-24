#!/usr/bin/env python3
"""Gate de UI: acusa tell de slop, paleta crua e controle que se move, sem reler o design.

Uso: slop_scan.py [ARQUIVO|PASTA...] | slop_scan.py --hook
  sem argumento: linhas adicionadas contra o HEAD e arquivos novos (git)
  com argumento: o arquivo inteiro; em PASTA, todo arquivo de UI dentro dela (sem .js e .ts, salvo *variants|styles|theme|classes.[jt]s)
  e tailwind.config.*
Saida: resumo no stdout. Achados: stdout se FALHA, stderr se apenas REVISE.
  corta em 40 achados e fecha com `+N achados`.
Exit: 0 sem FALHA | 1 com FALHA | 2 em erro de uso, de git ou inesperado.
Exclusao: comentario `BRIEF:` isenta a linha; comentario `motivo:` isenta tudo menos `controle se move`, `botao apagado` e `disabled nativo`,
  que so passam com `BRIEF:`. `spinner solto` aceita os 2; em tag de varias linhas o comentario vai na linha do `<button`.
Recorte de `botao apagado`: `<button`/`<Button` com `opacity-N` ou `grayscale` sem condicao de estado. O disco da capa passa: `opacity-0` com `group-hover:opacity-100` e par de foco.
Recorte de `travado sem motivo` (REVISE): `disabled:opacity-N` na tag ou `button`, `btn`, `botao`, `[role="button"]` com `:disabled`, `[disabled]`
  ou `[aria-disabled="true"]` e `opacity` abaixo de 1 no CSS. Campo de formulario (`input:disabled`) fica fora.
Degrade: cetim, luz e corte de token, preto, branco e transparente passam. Roxo ou azul com 2 cores e FALHA. Outra cor literal e REVISE.
--hook: le de stdin o JSON de um hook PostToolUse e escaneia tool_input.file_path (linhas novas se rastreado, inteiro se nao).
        Com FALHA: resumo e achados em stderr e exit 2. Sem FALHA, sem arquivo de UI, JSON invalido ou erro proprio: exit 0.
Limite: botao so em `<button` e `<Button` (nao `<motion.button`, `<Button.Group`, `<button-group` nem wrapper proprio); `variant` e classe vindos de variavel nao se resolvem.
Limite: degrade feito so de var() passa sem conferir a cor; vidro, laco e acao so no ponteiro sao lidos por arquivo, nao pela tela.
Limite: variavel em whileHover={x} ou variants, curva cubic-bezier de easeIn e hex em objeto de estilo nao se resolvem por regex.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

UI = {".tsx", ".jsx", ".vue", ".svelte", ".astro", ".html", ".css", ".scss", ".sass", ".less", ".pcss", ".mdx", ".php", ".erb", ".ejs", ".hbs", ".njk"}
ESTILO = UI | {".ts", ".js"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", ".astro", ".output",
             "coverage", "storybook-static", "out", ".turbo", "venv", ".venv"}
TOKEN = re.compile(r"tailwind\.config\.\w+|globals\.css|tokens?\.\w+|theme\.\w+")
# motivo: `//` colado em `:` ou aspas e URL ou texto, nao comentario; `#` fora, pois abre href e seletor
TAG = re.compile(r"(?:(?<![:\"'\w])//|/\*|<!--|\{/\*)\s*(BRIEF|motivo):")
STATE = re.compile(r"(?<!\(hover)(?<!\(any-hover):(hover|focus(?:-visible|-within)?|active)\b(?!\s*=)")
PSEUDO = re.compile(r":(?!:)[\w-]+(?:\([^)]*\))?")
MOVE = re.compile(
    r"(?<![\w-])(transform|translate|scale|rotate|(?:margin|padding)(?:-[a-z]+)*|top|left|right|bottom|inset(?:-[a-z]+)*"
    r"|(?:min-|max-)?(?:width|height)|font-size|font-weight|border(?:-[a-z]+)?-width|(?:row-|column-)?gap|letter-spacing"
    r"|line-height|position|z-index|zoom|display)\s*:(?!\s*none\b)([^;}]*)"
)
ZERO_T = re.compile(r"\s*translate[XYZ]?\((?:\s*-?0(?:px|%)?\s*,?)+\)\s*(?:!important)?\s*")
SCALE = re.compile(r"scale(?:\(\s*|\s*:\s*)(\d*\.?\d+)")
HEX_OK = re.compile(r"--[\w-]+\s*:[^;]*$|(?:fill|stroke|stop-color|flood-color|href)\s*=\s*[\"']?$|url\(\s*[\"']?$")
EIXO = re.compile(r"translate|rotate|skew|matrix|perspective")
GIRO = ("transform", "translate", "scale", "rotate")
UPPER = re.compile(r"\buppercase\b")
APAGADO = "bot\u00e3o apagado"
NATIVO = "disabled nativo (use aria-disabled com o motivo na linha, references/acao.md)"
TRAVADO = "travado sem motivo (diga na linha e mantenha leg\u00edvel)"
SPIN_R = "spinner solto (use a barra de conclus\u00e3o, references/acao.md)"
MOVE_R, LAYOUT_R, INNER_R = "controle se move", "anima layout", "conte\u00fado interno em movimento"
BOX_R = "controle muda de caixa por estado"
ZIDX = re.compile(r"(?<![\w-])z-index\s*:")
COMP_R = "compress\u00e3o fora de 0.97 a 0.99"
# contorno: blocos aproximam Emoji_Presentation e incluem poucos pontos sem emoji, reveja quando o Unicode crescer
EMOJI = (
    r"[\u231a\u231b\u23e9-\u23ec\u23f0\u23f3\u25fd\u25fe\u2614\u2615\u2648-\u2653\u267f\u2693\u26a1\u26aa\u26ab"
    r"\u26bd\u26be\u26c4\u26c5\u26ce\u26d4\u26ea\u26f2\u26f3\u26f5\u26fa\u26fd\u2705\u270a\u270b\u2728\u274c\u274e"
    r"\u2753-\u2755\u2757\u2795-\u2797\u27b0\u27bf\u2b1b\u2b1c\u2b50\u2b55"
    r"\U0001F004\U0001F0CF\U0001F18E\U0001F191-\U0001F19A\U0001F1E6-\U0001F1FF\U0001F201\U0001F21A\U0001F22F"
    r"\U0001F232-\U0001F23A\U0001F250-\U0001F251\U0001F300-\U0001F64F\U0001F680-\U0001F6FF\U0001F7E0-\U0001F7EB"
    r"\U0001F90C-\U0001F9FF\U0001FA70-\U0001FAFF]"
)
# invariante: alternancia legada literal; so EMOJI e a variacao de emoji (U+FE0F) mudam de notacao
TELL = re.compile(
    r"transition-all|transition:\s*all|bg-gradient-to-|bg-linear-to-|bg-clip-text|(indigo|violet|purple)-\d{2,3}"
    r"|#(000000|ffffff|FFFFFF|000|fff|FFF)\b|oklch\((0|1) 0 0\)|--radius:\s*0\.625rem|border-l-[48]\b"
    r"|animate-bounce|hover:scale-1\d\d|" + EMOJI + r"|\ufe0f|Lorem ipsum|Manage your|Gerencie (seus|suas|os|as)"
    r"|Get started|Learn more|Saiba mais"
)
PALETA = re.compile(
    r"\b(?:bg|text|border(?:-[xytblrse])?|ring(?:-offset)?|fill|stroke|from|via|to|divide|outline|shadow|accent|caret"
    r"|decoration|placeholder)-"
    r"(?:slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple"
    r"|fuchsia|pink|rose|white|black)\b"
)
_BOX = (r"m[trblxyse]?-|p[trblxyse]?-|w-|h-|(?:min|max)-[wh]-|size-|top-|left-|right-|bottom-|inset-(?!ring|shadow)"
        r"|gap(?:-[xy])?-|space-[xy]-|leading-|tracking-|border(?:-[trblxy])?-\d|animate-spin"
        r"|font-(?:thin|extralight|light|normal|medium|semibold|bold|extrabold|black)|text-(?:xs|sm|base|lg|xl|\dxl|\[\d)"
        r"|(?:hidden|block|inline(?:-block|-flex|-grid)?|flex|grid|absolute|relative|fixed|static)(?![\w-])")
_ESTADO = (r"font-(?:thin|extralight|light|normal|medium|semibold|bold|extrabold|black)|text-(?:xs|sm|base|lg|xl|\dxl|\[\d)"
           r"|p[trblxyse]?-|m[trblxyse]?-|w-|h-|size-|border(?:-[trblxy])?-\d")
_GO = r"(?:hover|focus(?:-visible|-within)?)"
UTIL = re.compile(
    r"(?<![\w-])(?:hover|focus(?:-visible|-within)?|active):!?-?translate-(?!(?:[xyz]-)?0(?![\w.]))"
    r"|(?<![\w-])" + _GO + r":!?-?(?:rotate|skew)-(?!0(?![\w.]))"
    r"|(?<![\w-])" + _GO + r":!?scale-(?!100(?![\w.]))"
    r"|(?<![\w-])" + _GO + r":!?-?(?:" + _BOX + r")"
    r"|(?<![\w-])(?:hover|focus[\w-]*):\[(?:transform|translate|scale|rotate|margin|padding|(?:min-|max-)?(?:width|height)|top|left"
    r"|gap|letter-spacing|line-height|display|position)"
    r"|\[&:hover\]:!?-?(?:translate-|scale-|rotate-|skew-|" + _BOX + r")"
    r"|whileTap=\{\{[^}]*\b(?:x|y|rotate[XYZ]?|translate[XYZ]?|skew[XY]?)\s*:"
)
LP = (r"(?<![\w-])(?:(?:max-|min-)?(?:width|height)|top|left|right|bottom|inset|margin(?:-[a-z]+)*"
      r"|padding(?:-[a-z]+)*|grid-template-(?:rows|columns))(?![\w-])")
EASE = re.compile(
    r"(?<![\w-])ease-in\b(?!-)|\beaseIn(?:Quad|Cubic|Quart|Quint|Sine|Expo|Circ)?\b"
    r"|\b(?:circ|back|expo|quart|quint|cubic|quad|sine)In\b|\bpower\d\.in\b|ease:\s*\[\s*0?\.\d+\s*,\s*0\s*,\s*1\s*,\s*1\s*\]"
    r"|cubic-bezier\(\s*0?\.\d+\s*,\s*0\s*,\s*1\s*,\s*1\s*\)"
)
WORD = re.compile(
    r"(?<![.<\w-])(?:Unleash|Unlock|Supercharge|Elevate|Seamless(?:ly)?|Leverage|Dive\s+In|Tapestry|Next-generation"
    r"|Next-level)\b(?![\w-])(?!\s*[(=:.])", re.I
)

# invariante: abertura de <button|<Button, de 1 ou varias linhas; aspas e chaves (qualquer nivel) nao fecham a tag, e `>` de seta ou de `[&>svg]` fica dentro delas
_ABRE = re.compile(r"<(?:button|Button)(?![\w.:-])")


class _Tag:
    """Abertura de botao: `t` = texto da tag, `limpo` = `t` sem o que esta entre aspas ou chaves."""

    def __init__(self, ini, fim, t, limpo, string):
        self.ini, self.fim, self.t, self.limpo, self.string = ini, fim, t, limpo, string  # invariante: faz as vezes de re.Match; todo metodo que o scan chama em item de WHOLE existe (start, end, group, string)

    def start(self):
        return self.ini

    def end(self):
        return self.fim

    def group(self, _nome=None):
        return self.t


class _Botoes:
    def finditer(self, texto):
        for m in _ABRE.finditer(texto):
            fundo, aspa, limpo, i = 0, "", [], m.end()
            while i < len(texto):
                c = texto[i]
                if aspa:
                    aspa = "" if c == aspa else aspa
                elif c in "\"'`":
                    aspa = c
                elif c == "{":
                    fundo += 1
                elif c == "}":
                    fundo = max(0, fundo - 1)
                elif c == ">" and not fundo:
                    yield _Tag(m.start(), i + 1, texto[m.end():i], "".join(limpo), texto)
                    break
                if not (aspa or fundo or c in "\"'`{}"):
                    limpo.append(c)
                i += 1


BTN = _Botoes()
APAGA = re.compile(
    r"(?<![\w:-])(?:opacity-(?:\d{1,2}(?![\d.])|\[0?\.\d+\])|grayscale(?![\w-]))"
)
SEM_CORPO = re.compile(r"(?<=\s)variant\s*=\s*(?:[\"']ghost[\"']|\{\s*[\"'`]ghost[\"'`]\s*\})")
SO_PONTEIRO = re.compile(r"group-hover(?:/\w+)?:(?:opacity-100|visible)(?![\w-])")
TRAVA = re.compile(r"(?<![\w:-])(?:aria-)?disabled:(?:opacity-(?:\d{1,2}(?![\d.])|\[0?\.\d+\])|grayscale(?![\w-]))")
NATIVO_RX = re.compile(r"(?<=\s)disabled(?![\w-])")
# motivo: ancora na palavra `button|btn` (`[role="button"]` ja a contem) e limita o vao ate o fim do seletor; sem ancora o regex vira quadratico em arquivo sem chaves
CSS_OFF = re.compile(
    r"(?i:button|btn|bot[a\u00e3]o)[^{},]{0,80}?(?::disabled|\[disabled\]|\[aria-disabled=(?:\"true\"|'true')\])"
    r"\s*(?:,[^{}]*)?\{[^}]*?(?<![\w-])opacity\s*:\s*(?:0?\.\d+|0)(?![\d.%])"
)


FOCO_MOSTRA = re.compile(r"(?:group-)?focus(?:-visible|-within)?(?:/\w+)?:(?:opacity-100|visible)(?![\w-])")
_BOTAO_CSS = r"(?i:button|btn|bot[a\u00e3]o)[^{},]{0,80}(?:,[^{}]*)?\{[^}]*?"


def _apaga(m):
    t = m.group("t")
    if SO_PONTEIRO.search(t) and FOCO_MOSTRA.search(t):
        t = re.sub(r"(?<![\w:-])opacity-0(?![\w.])", "", t)
    a = APAGA.search(t)
    return a and a.group(0)


def _nativo(m):
    a = NATIVO_RX.search(m.limpo)
    return a and a.group(0)


def _na_tag(rx):
    def acha(m):
        a = rx.search(m.group("t"))
        return a and a.group(0)
    return acha


def _tell(m):
    # motivo: preto e branco puros valem no arquivo de cor, na mascara e no svg, onde nao sao cor de tela
    cru = m.group(0)[0] == "#" and re.search(r"--[\w-]+\s*:[^;]*$|(?:mask|gradient)\b[^;]*$|(?:fill|stroke)=[\"']$", m.string[:m.start()])
    return not cru and m.group(0) != "hover:scale-100"


def _mola(m):
    if m.group("pontos"):
        return any(float(x) > 1.02 for x in re.findall(r"(?<![\w.%])\d*\.?\d+(?![\d.%])", m.group("pontos")))
    if m.group("y"):
        ys = float(m.group("y0")), float(m.group("y"))
        return max(ys) > 1.02 or min(ys) < 0
    if m.group("b"):
        return float(m.group("b")) > 0
    k, d = (int(m.group(a) or m.group(b)) for a, b in (("k", "k2"), ("d", "d2")))
    return d < 1.4 * k ** .5  # motivo: abaixo disso a mola passa do alvo e volta


COR = re.compile(r"#[0-9a-fA-F]{3,8}\b|oklch\([^)]*\)|hsla?\([^)]*\)|rgba?\([^)]*\)|\b(?:indigo|violet|purple|blue|magenta|fuchsia|pink|teal|cyan|red|orange|gold|green)\b")


def _matiz(c):
    """Matiz em graus na roda HSL, ou None se a cor e neutra. Em oklch o matiz e o proprio."""
    n = [float(x) for x in re.findall(r"-?\d*\.?\d+", c)] if "(" in c else []
    if c[0] == "#":
        h = c[1:] if len(c) > 5 else "".join(x * 2 for x in c[1:])
        n = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    elif c.startswith("oklch"):
        return n[2] - 20 if len(n) > 2 and n[1] > .03 else None
    elif c.startswith("hsl"):
        return n[0] if len(n) > 2 and n[1] > 12 else None
    elif "(" not in c:
        return 250 if c in ("indigo", "violet", "purple", "blue") else 0
    if len(n) < 3:
        return None
    alto, baixo = max(n[:3]), min(n[:3])
    if alto - baixo < 24:
        return None
    i = n.index(alto)
    return (60 * (2 * i + (n[(i + 1) % 3] - n[(i + 2) % 3]) / (alto - baixo))) % 360


def _degrade(roxo):
    def acha(m):
        tons = [t for t in map(_matiz, COR.findall(m.group(1))) if t is not None]
        ruim = len(tons) > 1 and any(205 <= t <= 300 for t in tons)
        return ruim if roxo else bool(tons) and not ruim
    return acha


def _sem(falta):
    """Achado que so vale se o arquivo inteiro nao traz a contrapartida."""
    return lambda m: not re.search(falta, m.string) and m.group(0)


def _dur(m):
    n = int(m.group(1) or m.group(2))
    return n != 0 and not 120 <= n <= 600


DEGRADE = re.compile(r"(?:linear|radial|conic)-gradient\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)")
VIDRO = re.compile(r"(?<![\w-])backdrop-blur|(?i:backdrop(?:-filter|Filter))\s*:\s*[\"'`]?(?!(?:none|inherit|initial|unset|revert)\b)\S+")
LACO = re.compile(r"(?<![\w-])animation\s*:[^;{}]*\binfinite\b|\brepeat\s*:\s*Infinity|(?<![\w-])animate-(?:pulse|ping|bounce)(?![\w-])")

# invariante: tupla = (nivel, rotulo, nao roda em arquivo de token, regex, filtro opcional sobre o casamento)
RULES = (
    ("FALHA", "tell de slop", False, TELL, _tell),
    ("FALHA", "tell de slop", False, re.compile(
        r"transition-\[all\]|(?i:transition(?:-property|Property)?)[\"']?\s*:\s*[\"'`]?(?i:all)(?![\w-])"
        r"|(?:background-clip|backgroundClip)\s*:\s*[\"'`]?text|border-left(?:-width)?\s*:\s*(?:4|8)px"
        r"|(?i:&#(?:x1F[3-9A-F][0-9A-F]{2}|12(?:7[7-9]\d\d|8\d{3}|9[0-7]\d\d));)|\\u\{1F[3-9A-Fa-f][0-9A-Fa-f]{2}\}"), None),
    ("FALHA", "paleta crua", True, PALETA, None),
    ("REVISE", "hex fora do arquivo de token", True, re.compile(r"(?<![\w&#/-])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6})\b"),
     lambda m: not HEX_OK.search(m.string[:m.start()])),
    ("FALHA", MOVE_R, False, UTIL, None),
    ("REVISE", BOX_R, False, re.compile(
        r"(?<![\w-])(?:data-\[state=(?:active|on|checked)\]|aria-(?:selected|checked|pressed|current)):!?-?(?:" + _ESTADO + r")"), None),
    # motivo: `focus-visible:z-10` em grupo de botoes e certo (o anel de foco fica por cima), entao z-index em estado so pede revisao
    ("REVISE", BOX_R, False, re.compile(
        r"(?<![\w-])" + _GO + r":!?-?z-(?:\d|\[)|\[&:hover\]:!?-?z-(?:\d|\[)|(?<![\w-])(?:hover|focus[\w-]*):\[z-index"), None),
    ("REVISE", COMP_R, False, re.compile(r"(?<![\w-])active:!?scale-(?:\[(0?\.\d+|1)\]|(\d+))"),
     lambda m: not .97 <= (float(m.group(1)) if m.group(1) else int(m.group(2)) / 100) <= .99),
    ("FALHA", LAYOUT_R, False, re.compile(r"transition-\[[^\]]*" + LP), None),
    ("FALHA", "ease-in", False, EASE, None),
    ("FALHA", "travess\u00e3o", False, re.compile("[\u2013\u2014]|&[mn]dash;|&#(?:8211|8212|x201[34]);|\\\\u201[34]", re.I), None),
    ("REVISE", INNER_R, False, re.compile(r"(?:group-hover|peer-hover|group-focus|group-active):-?(?:translate|scale|rotate)-"), None),
    ("REVISE", "loop decorativo", False, re.compile(r"animate-ping"), None),
    ("REVISE", "dura\u00e7\u00e3o fora de 120-600 ms", False, re.compile(r"(?<![\w-])duration-(?:(\d+)|\[(\d+)ms\])(?![\w-])"), _dur),
    ("REVISE", "escala nasce do zero", False, re.compile(r"(?<![\w:-])scale-0\b|scale\(0\)"), None),
    ("FALHA", "degrad\u00ea roxo ou azul", False, DEGRADE, _degrade(True)),
    ("REVISE", "degrad\u00ea com cor fora do token", False, DEGRADE, _degrade(False)),
    ("REVISE", "letra abaixo de 12 px", False, re.compile(r"(?:font-size\s*:\s*|text-\[|fontSize:\s*[\"']?)(?:\d|1[01])(?:\.\d+)?(?:px|\b(?![\w.%]))"), None),
    ("REVISE", "cor acima de 0.17 de croma", False, re.compile(r"oklch\(\s*[\d.]+%?\s+(\d?\.\d+)"), lambda m: float(m.group(1)) > .17),
    ("REVISE", "chama acima de 0.095 de croma", False, re.compile(r"--(?:chama|croma)\s*:\s*(?:light-dark\(\s*)?(?:(\d?\.\d+)\s*[;}]|oklch\(\s*([\d.]+)%?\s+(\d?\.\d+)\s+([\d.]+))"),
     lambda m: float(m.group(1) or m.group(3)) > .11 - .015 * bool(m.group(1)) and not (m.group(2) and float(m.group(2)) == .64 and m.group(4) == "20")),
    ("REVISE", "brilho de neon", False, re.compile(
        r"(?:shadow|Shadow)[^;]*?\b0(?:px)?\s+0(?:px)?\s+(?:1[2-9]|[2-9]\d|\d{3})px\s+(?:-?\d+(?:px)?\s+)?(?!rgba?\(\s*0[\s,]+0[\s,]+0|#000|black|transparent|var\(--(?:sombra|shadow))[#\w]"), None),
    ("REVISE", "reveal de entrada", False, re.compile(
        r"whileInView=|data-aos=|(?<![\w:-])opacity-0\b[^\"'`]*\banimate-in\b|hidden:\s*\{\s*opacity\s*:\s*0(?![\d.])"
        r"|\.(?:reveal|fade-?in|aos)[\w-]*\s*\{[^}]*opacity\s*:\s*0(?![\d.])"), None),
    ("REVISE", "loop decorativo", False, re.compile(r"animation(?:-name)?\s*:[^;]*\b(?:bounce|float|flutuar)\b[^;]*infinite"), None),
    ("REVISE", "mock gen\u00e9rico", False, re.compile(r"John Doe|Jane Doe|\bItem [0-9]\b|\$99\b|lorem ipsum"), None),
    ("REVISE", "pop-up do sistema", False, re.compile(
        r"(?<![\w.])(?:alert|confirm|prompt)\(|\bwindow\.(?:alert|confirm|prompt)\("), None),
    ("REVISE", "CTA gen\u00e9rico", False, re.compile(
        r">\s*(?:Submit|Click here|Sign up|Enviar|Come\u00e7ar)\s*<|[\"'](?:Submit|Click here|Sign up|Enviar|Come\u00e7ar)[\"']"), None),
    ("REVISE", "mola que quica", False, re.compile(
        r"\bstiffness\s*:\s*(?P<k>\d+)[^}]*?\bdamping\s*:\s*(?P<d>\d+)|\bdamping\s*:\s*(?P<d2>\d+)[^}]*?\bstiffness\s*:\s*(?P<k2>\d+)"
        r"|\bbounce\s*:\s*(?P<b>\d*\.?\d+)|(?<![\w-])linear\((?P<pontos>[^()]*)\)|cubic-bezier\([^,()]+,\s*(?P<y0>-?[\d.]+)\s*,[^,()]+,\s*(?P<y>-?[\d.]+)\s*\)"), _mola),
    ("REVISE", "stagger acima de 40 ms", False, re.compile(r"staggerChildren:\s*(\d*\.?\d+)"), lambda m: float(m.group(1)) > 0.04),
    ("REVISE", "eyebrow", False, re.compile(r"\btracking-(?:wide|wider|widest)\b"), lambda m: UPPER.search(m.string)),
    ("REVISE", "palavra proibida", False, WORD, lambda m: not re.match(r"\s*import\b", m.string)),
    ("REVISE", SPIN_R, False, re.compile(r"(?<![\w-])animate-spin(?![\w-])"), None),
)
# invariante: regras sobre o arquivo inteiro (casam em varias linhas); o achado cai na linha onde o casamento comeca
WHOLE = (
    ("FALHA", MOVE_R, re.compile(
        r"while(?:Hover|Focus)=\{\{(?:[^{}]|\{[^{}]*\})*?\b(?:x|y|scale[XY]?|rotate[XYZ]?|translate[XYZ]?|skew[XY]?)\s*:")),
    ("FALHA", LAYOUT_R, re.compile(
        r"transition(?:-property)?\s*:[^;{}]{0,300}" + LP + r"(?!\s*:)"
        r"|\banimate=\{\{(?:[^{}]|\{[^{}]*\})*?\b(?:width|height|top|left|margin\w*)\s*:")),
    ("REVISE", "layout animado", re.compile(r"<motion\.\w+\b[^>]*?(?<![\w-])layout(?![\w-])(?!=\{false\})")),
    ("REVISE", "reveal de entrada", re.compile(r"initial=\{\{[^}]*?(?:\bopacity\s*:\s*0(?![\d.])|\by\s*:)")),
    ("REVISE", "bot\u00e3o condicional", re.compile(
        r"&&\s*\(?\s*<(?:\w*Button|button)\b|<(?:\w*Button|button)\b[^>]*\bv-if="
        r"|\?\s*\(?\s*<(?:\w*Button|button)\b[^>]*>[^:]*:\s*(?:null|undefined|false)")),
    ("FALHA", APAGADO, BTN, _apaga),
    ("REVISE", "bot\u00e3o sem corpo (use p\u00edlula transl\u00facida)", BTN, _na_tag(SEM_CORPO)),
    ("REVISE", TRAVADO, BTN, _na_tag(TRAVA)),
    ("REVISE", "a\u00e7\u00e3o s\u00f3 no ponteiro", BTN, lambda m: "focus" not in m.t and _na_tag(SO_PONTEIRO)(m)),
    ("REVISE", TRAVADO, CSS_OFF),
    ("REVISE", "a\u00e7\u00e3o s\u00f3 no ponteiro", re.compile(r":hover\)?\s+[^{},]+\{[^}]*?(?<![\w-])(?:opacity\s*:\s*1(?![\d.])|visibility\s*:\s*visible)"), _sem(r":focus-(?:within|visible)[^{]*\{[^}]*(?:opacity\s*:\s*1|visibility\s*:\s*visible)")),
    ("REVISE", "foco sem contorno", re.compile(r":focus(?:-visible)?[^{};]*\{(?P<bloco>[^}]*)\}"),
     lambda m: re.search(r"outline(?:-width|-style)?\s*:\s*(?:none|0)", m.group("bloco")) and not re.search(r"box-shadow|border|background|text-decoration", m.group("bloco")) and m.group(0)),
    ("REVISE", "bot\u00e3o com relevo", re.compile(_BOTAO_CSS + r"(?:border-bottom(?:-width)?\s*:\s*[3-9]px|(?<![\w-])box-shadow\s*:\s*0(?:px)?\s+[2-9]px\s+0(?:px)?\s+(?:0(?:px)?\s+)?(?![\d.]))")),
    ("REVISE", "eyebrow", re.compile(r"\{[^{}]*?(?:text-transform\s*:\s*uppercase[^{}]*?letter-spacing\s*:\s*\.?0?\.?\d*[1-9]|letter-spacing\s*:\s*\.?0?\.?\d*[1-9][^{}]*?text-transform\s*:\s*uppercase)")),
    ("REVISE", "vidro sem sa\u00edda opaca (@supports not)", VIDRO, _sem(r"@supports\s+not|not-supports-|prefers-reduced-transparency|supports-\[")),
    ("REVISE", "la\u00e7o sem movimento reduzido", LACO, _sem(r"prefers-reduced-motion|[uU]seReducedMotion|motion-reduce:|motion-safe:")),
    ("FALHA", NATIVO, BTN, _nativo),
)


def eh_ui(path):
    p = Path(path)
    return p.suffix in UI or bool(re.fullmatch(r"tailwind\.config\.\w+|.*(?:variants|styles?|theme|classes)\.[jt]s", p.name))


def ui(path):
    return eh_ui(path) and not SKIP_DIRS & set(Path(path).parts)


def ascii_(texto):
    return re.sub(r"[^\x00-\x7f]", lambda c: f"U+{ord(c[0]):04X}", re.sub(r"\s+", " ", texto)[:60])


def moves(body, active, inner):
    for m in MOVE.finditer(body):
        p, v = m.group(1), m.group(2)
        if p == "z-index" or inner and p not in GIRO:
            continue
        if not inner and active and (p == "scale" or p == "transform" and not EIXO.search(v)):
            continue
        if p == "transform" and ZERO_T.fullmatch(v):
            continue
        return m


def scan(path, lines):
    """Achados de 1 arquivo inteiro: [(nivel, numero, rotulo, trecho)]; lines = [(numero, texto)]."""
    p = Path(path)
    token, estilo, state, out, extra = bool(TOKEN.fullmatch(p.name)), p.suffix in ESTILO, None, [], {}
    whole = "\n".join(t for _, t in lines)
    for nivel, rotulo, rx, *ok in WHOLE:
        for m in rx.finditer(whole):
            trecho = ok[0](m) if ok else m.group(0)
            if trecho:
                extra.setdefault(lines[whole.count("\n", 0, m.start())][0], []).append((nivel, rotulo, trecho))
    for n, text in lines:
        hits = list(extra.get(n, ()))
        for nivel, rotulo, no_token, rx, ok in RULES:
            if no_token and token:
                continue
            m = next((m for m in rx.finditer(text) if ok is None or ok(m)), None)
            if m:
                hits.append((nivel, rotulo, m.group(0)))
        if estilo:
            seg = None
            if state:
                seg = text
            else:
                last = None
                for last in STATE.finditer(text):
                    pass
                brace = text.find("{", last.end()) if last else -1
                if brace >= 0:
                    state = (bool(PSEUDO.sub("", text[last.end():brace]).strip()), last.group(1) == "active")
                    seg = text[brace + 1:]
            if seg is not None:
                inner, active = state
                body = seg.split("}")[0]
                m = moves(body, active, inner)
                if m:
                    hits.append(("REVISE" if inner else "FALHA", INNER_R if inner else MOVE_R, m.group(0)))
                z = None if inner else ZIDX.search(body)
                if z:
                    hits.append(("REVISE", BOX_R, z.group(0)))
                c = next((c for c in SCALE.finditer(body) if active and not inner and not .97 <= float(c.group(1)) <= .99), None)
                if c:
                    hits.append(("REVISE", COMP_R, c.group(0)))
                if "}" in seg:
                    state = None
        # contorno: chave aninhada no bloco fecha o estado cedo e `{` na linha de baixo (estilo Allman) fica fora, trate se um repo usar
        tag = TAG.search(text)
        if tag:
            hits = [] if tag.group(1) == "BRIEF" else [h for h in hits if h[1] in (MOVE_R, APAGADO, NATIVO)]
        vistos = set()
        for nivel, rotulo, trecho in hits:
            if rotulo not in vistos:
                vistos.add(rotulo)
                out.append((nivel, n, rotulo, ascii_(trecho)))
    return out


def parse(diff):
    """Diff unificado -U0 -> {arquivo: [(numero, linha adicionada)]}."""
    # contorno: caminho com aspas, tab ou barra invertida vem entre aspas no diff e fica fora, trate com ast.literal_eval se um repo tiver
    added, path, hunk, n = {}, None, False, 0
    for line in diff.split("\n"):
        if line.startswith("diff "):
            path, hunk = None, False
        elif not hunk and line.startswith("+++ b/"):
            path = line[6:].rstrip("\t")
            added[path] = []
        elif path and line.startswith("@@"):
            m = re.match(r"@@ -\S+ \+(\d+)", line)
            hunk, n = bool(m), int(m.group(1)) if m else 0
        elif hunk and line.startswith("+"):
            added[path].append((n, line[1:]))
            n += 1
    return added


def read(path):
    return list(enumerate(Path(path).read_text(encoding="utf-8", errors="replace").split("\n"), 1))


def die(msg):
    print(f"slop_scan: {msg}", file=sys.stderr)
    sys.exit(2)


def git(*args, check=True):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, encoding="utf-8", errors="surrogateescape")
    if check and r.returncode:
        die(f"git {args[0]} falhou: {r.stderr.strip()}")
    return r


def findings(files):
    out = []
    for p, want in files.items():
        lines = read(p)
        if want is not None:
            # motivo: achado de bloco multilinha nasce na 1a linha; linha nova no meio do bloco tambem o acusa
            whole = "\n".join(t for _, t in lines)
            for _, _, rx, *_ in WHOLE:
                for m in rx.finditer(whole):
                    a, b = whole.count("\n", 0, m.start()) + 1, whole.count("\n", 0, m.end()) + 1
                    if want & set(range(a, b + 1)):
                        want = want | {a}
        out += [(nivel, p, n, rotulo, t) for nivel, n, rotulo, t in scan(p, lines) if want is None or n in want]
    return sorted(out)


def report(nfiles, out):
    fails = sum(o[0] == "FALHA" for o in out)
    rows = [f"slop_scan: {nfiles} arquivos | FALHA {fails} | REVISE {len(out) - fails}"]
    rows += [f"{p}:{n}: {nivel} {rotulo} -> {t}" for nivel, p, n, rotulo, t in out[:40]]
    if len(out) > 40:
        rows.append(f"+{len(out) - 40} achados")
    return fails, rows


def main(argv):
    sys.stdout.reconfigure(errors="replace")
    files = {}  # invariante: caminho -> numeros das linhas novas, ou None para o arquivo inteiro
    if argv:
        for a in argv:
            p = Path(a)
            if not p.exists():
                die("inexistente: " + a)
            if p.is_dir():
                for root, dirs, names in os.walk(p):
                    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                    files.update({str(Path(root, f)): None for f in names if ui(f) and Path(root, f).is_file()})
            else:
                files[a] = None
        if not files:
            die("nenhum arquivo de UI em: " + " ".join(argv))
    else:
        top = git("rev-parse", "--show-toplevel", check=False)
        if top.returncode:
            die("sem repositorio git aqui; passe ARQUIVO ou PASTA")
        os.chdir(top.stdout.rstrip("\n"))
        head = git("rev-parse", "-q", "--verify", "HEAD", check=False).returncode == 0
        added = parse(git("diff", "--no-color", "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/", "-U0", "HEAD").stdout) if head else {}
        staged = git("diff", "--name-only", "--diff-filter=A", "-z", "HEAD").stdout if head else ""
        new = [p for p in (staged + git("ls-files", "-z", "--others", "--exclude-standard", *([] if head else ["--cached"])).stdout).split("\0") if p]
        files = {p: {n for n, _ in v} for p, v in added.items() if ui(p) and Path(p).is_file()}
        files.update({p: None for p in new if ui(p) and Path(p).is_file()})
    fails, rows = report(len(files), findings(files))
    print(rows[0])
    if len(rows) > 1:
        print("\n".join(rows[1:]), file=sys.stdout if fails else sys.stderr)
    sys.exit(1 if fails else 0)


def hook():
    try:
        p = json.load(sys.stdin)["tool_input"]["file_path"]
        if not (isinstance(p, str) and eh_ui(p) and Path(p).is_file()):
            return 0
        ap, want = str(Path(p).resolve()), None
        d = str(Path(ap).parent)
        if git("-C", d, "ls-files", "--error-unmatch", "--", ap, check=False).returncode == 0:
            r = git("-C", d, "diff", "--no-color", "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/", "-U0", "HEAD", "--", ap, check=False)
            if r.returncode == 0:
                want = {n for v in parse(r.stdout).values() for n, _ in v}
        fails, rows = report(1, findings({ap: want}))
        if fails:
            sys.stderr.reconfigure(errors="replace")
            print("\n".join(rows), file=sys.stderr)
            return 2
    except Exception:  # invariante: defeito do proprio hook nunca trava a escrita, so FALHA vira exit 2
        pass
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--hook"]:
        sys.exit(hook())
    try:
        main(sys.argv[1:])
    except Exception as e:  # invariante: exit 1 significa so FALHA; erro inesperado sai como 2
        die(f"{type(e).__name__}: {e}")
