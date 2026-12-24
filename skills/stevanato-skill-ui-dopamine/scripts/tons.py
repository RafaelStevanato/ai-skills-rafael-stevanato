#!/usr/bin/env python3
"""Converte a tabela de tons em hex e confere contraste. `tons.py` mostra tudo. `tons.py cobre` ou `tons.py 48 .085` gera uma cor. Sai 1 se algum par reprovar e 2 com croma acima de .095."""
import math
import sys

CORES = {"rubi": (20, .095), "cobre": (48, .085), "dourado": (84, .08), "oliva": (120, .065), "verde": (158, .07),
         "turquesa": (222, .076), "azul": (256, .085), "violeta": (296, .085), "rosa": (352, .085), "grafite": (250, .012)}
# papel: (claridade, fator do croma) no escuro e no claro. invariante: iguais a assets/kit/kit.css
TONS = {"ceu": ((.28, .5), (.94, .2)), "chao": ((0, 0), (.975, .03)), "ficha": ((.196, .16), (.992, .01)), "tinta": (None, (.22, .2)),
        "apoio": ((.83, .13), (.4, .2)), "detalhe": ((.71, .17), (.47, .2)), "onda": ((.8, .5), (.62, .9)), "chama": ((.69, 1), (.47, 1.1)), "sobre": ((.163, .3), (.985, .02))}
FIXOS = {"tinta": ("#f7f7f8", None), "vermelho": ("#ff8886", (.49, .17, 25)), "ambar": ((.8, .095, 78), (.48, .1, 70)), "melhora": ((.8, .095, 158), (.45, .095, 158))}
MARGEM = .05  # motivo: céu e vidro variam ao vivo


def rgb(l, c, h):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    x, y, z = (l + .3963377774 * a + .2158037573 * b) ** 3, (l - .1055613458 * a - .0638541728 * b) ** 3, (l - .0894841775 * a - 1.291485548 * b) ** 3
    linear = (4.0767416621 * x - 3.3077115913 * y + .2309699292 * z, -1.2684380046 * x + 2.6097574011 * y - .3413193965 * z, -.0041960863 * x - .7034186147 * y + 1.7076147010 * z)
    return tuple(min(1, max(0, 12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)) for v in linear)


def tom(v):
    return tuple(int(v[i:i + 2], 16) / 255 for i in (1, 3, 5)) if isinstance(v, str) else rgb(*v)


def hexa(c):
    return "#" + "".join(f"{round(v * 255):02x}" for v in c)


def luz(c):
    return sum(p * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for p, v in zip((.2126, .7152, .0722), c))


def contraste(a, b):
    a, b = sorted((luz(a), luz(b)), reverse=True)
    return (a + .05) / (b + .05)


def oklab(c):
    r, g, b = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)
    x, y, z = ((.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3), (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3), (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3))
    return .2104542553 * x + .793617785 * y - .0040720468 * z, 1.9779984951 * x - 2.428592205 * y + .4505937099 * z, .0259040371 * x + .7827717662 * y - .808675766 * z


def mistura(a, b, p):
    """Cor `a` a `p` sobre `b`: `color-mix` com `transparent`, que o navegador compõe em sRGB."""
    return tuple(x * p + y * (1 - p) for x, y in zip(a, b))


def funde(a, b, p):
    """`color-mix(in oklab, a p, b)` entre duas cores cheias."""
    l, x, y = (u * p + v * (1 - p) for u, v in zip(oklab(a), oklab(b)))
    return rgb(l, math.hypot(x, y), math.degrees(math.atan2(y, x)))


def paleta(matiz, croma, claro):
    p = {k: rgb(v[claro][0], v[claro][1] * croma, matiz) for k, v in TONS.items() if v[claro]}
    p.update({k: tom(v[claro]) for k, v in FIXOS.items() if v[claro]})
    if not claro and (matiz, croma) == CORES["rubi"]:
        p["chama"] = rgb(.64, .14, 20)  # motivo: no escuro o rubi apagado se confunde com o vermelho de erro
    return p


def pares(p):
    """nome, texto, fundo, mínimo. Fundo de pílula e de pastilha já composto."""
    pilula = mistura(p["tinta"], p["ficha"], .15)
    return [("tinta na ficha", p["tinta"], p["ficha"], 7), ("tinta no céu", p["tinta"], p["ceu"], 7), ("apoio no céu", p["apoio"], p["ceu"], 4.5), ("detalhe na ficha", p["detalhe"], p["ficha"], 4.5),
            ("detalhe no céu", p["detalhe"], p["ceu"], 4.5), ("detalhe na lista acesa", p["detalhe"], mistura(p["tinta"], p["ficha"], .08), 4.5), ("tinta na pílula", p["tinta"], pilula, 7), ("tinta na pastilha", p["tinta"], mistura(p["tinta"], p["ficha"], .25), 4.5),
            ("sobre na tinta", p["sobre"], mistura((0, 0, 0), p["tinta"], .12), 7), ("sobre na barra parada", p["sobre"], mistura((0, 0, 0), mistura(p["tinta"], p["ficha"], .6), .12), 4.5), ("ícone na ficha", p["chama"], p["ficha"], 3), ("visto no disco", p["sobre"], p["chama"], 3),
            ("detalhe na principal travada", p["detalhe"], mistura(p["tinta"], p["ficha"], .09), 4.5), ("chave desligada na ficha", funde(p["detalhe"], p["ficha"], .78), p["ficha"], 3), ("trilho da faixa na ficha", funde(p["detalhe"], p["ficha"], .78), p["ficha"], 3),
            ("fio da opção escolhida", mistura(p["tinta"], mistura(p["tinta"], mistura(p["tinta"], p["ficha"], .07), .18), .5), p["ficha"], 3), ("fio do campo", mistura(p["tinta"], mistura(p["tinta"], p["ficha"], .06), .45), p["ficha"], 3),
            ("vermelho na ficha", p["vermelho"], p["ficha"], 4.5), ("vermelho na pílula de sair", p["vermelho"], mistura(p["vermelho"], p["ficha"], .16), 4.5),
            ("vermelho no céu", p["vermelho"], p["ceu"], 4.5), ("âmbar na ficha", p["ambar"], p["ficha"], 4.5), ("melhora na ficha", p["melhora"], p["ficha"], 4.5)]


def main(argv):
    if len(argv) == 2:
        cores = {"sua cor": (float(argv[0]), float(argv[1]))}
        if float(argv[1]) > .095:
            print("tons: croma acima de .095 vira neon. Use .095 e deixe a cor exata no logotipo", file=sys.stderr)
            return 2
    elif argv and argv[0].lower() in CORES:
        cores = {argv[0].lower(): CORES[argv[0].lower()]}
    elif argv:
        print("use: tons.py [" + " | ".join(CORES) + "] ou tons.py MATIZ CROMA", file=sys.stderr)
        return 2
    else:
        cores = CORES
    pior, falhas = {}, 0
    for nome, (matiz, croma) in cores.items():
        for claro in (0, 1):
            p = paleta(matiz, croma, claro)
            print(f"{nome} {'claro' if claro else 'escuro'}: " + " ".join(f"{k}={hexa(v)}" for k, v in p.items()))
            for par, a, b, minimo in pares(p):
                c = contraste(a, b)
                if par not in pior or c / minimo < pior[par][0] / minimo:
                    pior[par] = (c, minimo, nome, "claro" if claro else "escuro")
                if c < minimo + MARGEM:
                    falhas += 1
                    print(f"FALHA {par} em {nome}: {c:.2f} (mínimo {minimo})")
    print("\npior caso de cada par")
    for par, (c, minimo, nome, tema) in pior.items():
        print(f"{par}: {c:.2f} em {nome} {tema} (mínimo {minimo})")
    print("tons: ok" if not falhas else f"tons: {falhas} falhas")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
