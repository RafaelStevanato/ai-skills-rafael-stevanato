#!/usr/bin/env python3
"""Self-check do slop_scan. Uso: python3 test_slop_scan.py"""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True  # motivo: o import abaixo gravaria __pycache__ dentro da skill

from slop_scan import eh_ui, parse, scan

TELL, PAL, MOVE = "FALHA tell de slop", "FALHA paleta crua", "FALHA controle se move"
LAYOUT, EASE, DASH = "FALHA anima layout", "FALHA ease-in", "FALHA travess\u00e3o"
INNER, LOOP, DUR = "REVISE conte\u00fado interno em movimento", "REVISE loop decorativo", "REVISE dura\u00e7\u00e3o fora de 120-600 ms"
ZERO, COND, EYEBROW, WORD = "REVISE escala nasce do zero", "REVISE bot\u00e3o condicional", "REVISE eyebrow", "REVISE palavra proibida"
GRAD, REVEAL, POP = "REVISE degrad\u00ea com cor fora do token", "REVISE reveal de entrada", "REVISE pop-up do sistema"
CTA, SPRING, STAG = "REVISE CTA gen\u00e9rico", "REVISE mola que quica", "REVISE stagger acima de 40 ms"
HEX, BOXST, COMP = "REVISE hex fora do arquivo de token", "REVISE controle muda de caixa por estado", "REVISE compress\u00e3o fora de 0.97 a 0.99"
LAYANIM, MOCK = "REVISE layout animado", "REVISE mock gen\u00e9rico"
APAG = "FALHA bot\u00e3o apagado"
NATIVO = "FALHA disabled nativo (use aria-disabled com o motivo na linha, references/acao.md)"
SPIN = "REVISE spinner solto (use a barra de conclus\u00e3o, references/acao.md)"
ROXO, VIDRO, LACO = "FALHA degrad\u00ea roxo ou azul", "REVISE vidro sem sa\u00edda opaca (@supports not)", "REVISE la\u00e7o sem movimento reduzido"
MIUDA, PONTEIRO, CROMA, NEON = "REVISE letra abaixo de 12 px", "REVISE a\u00e7\u00e3o s\u00f3 no ponteiro", "REVISE cor acima de 0.17 de croma", "REVISE brilho de neon"
CORPO, TRAVA = "REVISE bot\u00e3o sem corpo (use p\u00edlula transl\u00facida)", "REVISE travado sem motivo (diga na linha e mantenha leg\u00edvel)"
RELEVO, SEMFOCO, CHAMA = "REVISE bot\u00e3o com relevo", "REVISE foco sem contorno", "REVISE chama acima de 0.095 de croma"
done = 0


def check(cond, *info):
    global done
    done += 1
    if not cond:
        sys.exit("FALHOU: " + repr(info))


def hit(path, lines):
    return {f"{nivel} {rotulo}" for nivel, _, rotulo, _ in scan(path, list(enumerate(lines, 1)))}


def run(args, stdin=None, cwd=None, env=None):
    return subprocess.run([sys.executable, *args], input=stdin, cwd=cwd, capture_output=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8", **(env or {})})


CASES = [
    ("transition-all", "a.tsx", ['class="transition-all"'], [TELL]),
    ("transition: all", "a.css", ["transition: all .2s;"], [TELL]),
    ("bg-gradient-to-", "a.tsx", ["bg-gradient-to-r"], [TELL]),
    ("bg-linear-to-", "a.tsx", ["bg-linear-to-b"], [TELL]),
    ("bg-clip-text", "a.tsx", ["bg-clip-text"], [TELL]),
    ("branco cru", "a.css", ["color: #fff;"], [TELL]),
    ("hex que comeca como branco", "a.css", ["color: #fff8e1;"], [HEX]),
    ("oklch cinza", "a.css", ["--background: oklch(1 0 0);"], [TELL]),
    ("radius padrao", "a.css", ["--radius: 0.625rem;"], [TELL]),
    ("border-l-4", "a.tsx", ["border-l-4"], [TELL]),
    ("border-l-2", "a.tsx", ["border-l-2"], []),
    ("backdrop-blur", "a.tsx", ["backdrop-blur"], [VIDRO]),
    ("backdrop-filter css", "a.css", [".glass { backdrop-filter: blur(12px); }"], [VIDRO]),
    ("animate-bounce", "a.tsx", ["animate-bounce"], [TELL, LACO]),
    ("emoji astral", "a.tsx", ["<p>\U0001F680 Novo</p>"], [TELL]),
    ("emoji com variacao", "a.tsx", ["<p>\u2764\ufe0f Curtir</p>"], [TELL]),
    ("seta de UI nao e emoji", "a.tsx", ["<p>\U0001F80A</p>"], []),
    ("Lorem ipsum", "a.tsx", ["Lorem ipsum"], [TELL]),
    ("Gerencie seus", "a.tsx", ["Gerencie seus pedidos"], [TELL]),
    ("Saiba mais", "a.tsx", ["Saiba mais"], [TELL]),
    ("indigo: tell e paleta", "a.tsx", ["text-indigo-500"], [TELL, PAL]),
    ("scale-105: tell e movimento", "a.tsx", ["hover:scale-105"], [TELL, MOVE]),
    ("BRIEF isenta", "a.tsx", ['<div className="bg-violet-600"> {/* BRIEF: marca roxa */}'], []),
    ("motivo isenta", "a.css", ["backdrop-filter: blur(8px); /* motivo: flutua sobre video */ backdrop-blur"], []),
    ("motivo nao isenta controle", "a.tsx", ["hover:-translate-y-1 {/* motivo: x */}"], [MOVE]),
    ("BRIEF isenta controle", "a.tsx", ["hover:-translate-y-1 {/* BRIEF: x */}"], []),
    ("motivo como chave", "a.tsx", ["{ motivo: 1, cls: 'transition-all' }"], [TELL]),
    ("bg-zinc-100", "a.tsx", ["bg-zinc-100"], [PAL]),
    ("apply em css", "a.css", ["@apply bg-zinc-100;"], [PAL]),
    ("token isento: tailwind.config", "tailwind.config.js", ['safelist: ["bg-zinc-100"]'], []),
    ("token isento: globals.css", "globals.css", ["@apply bg-zinc-100;"], []),
    ("border-b-zinc", "a.tsx", ["border-b-zinc-800"], [PAL]),
    ("shadow cru", "a.tsx", ["shadow-red-500/50"], [PAL]),
    ("tokens semanticos", "a.tsx", ["bg-primary text-muted-foreground border-border"], []),
    ("hover:-translate-y", "a.tsx", ["hover:-translate-y-1"], [MOVE]),
    ("md:hover:translate-x", "a.tsx", ["md:hover:translate-x-2"], [MOVE]),
    ("active:translate-y", "a.tsx", ["active:translate-y-px"], [MOVE]),
    ("hover importante", "a.tsx", ["hover:!-translate-y-1"], [MOVE]),
    ("hover:scale-[]", "a.tsx", ["hover:scale-[1.02]"], [MOVE]),
    ("focus:scale", "a.tsx", ["focus:scale-105"], [MOVE]),
    ("hover arbitrario", "a.tsx", ["hover:[transform:translateY(-2px)]"], [MOVE]),
    ("hover via [&:hover]", "a.tsx", ["[&:hover]:-translate-y-1"], [MOVE]),
    ("hover padding", "a.tsx", ["px-4 hover:px-6"], [MOVE]),
    ("focus largura", "a.tsx", ["w-10 focus:w-full"], [MOVE]),
    ("hover peso", "a.tsx", ["hover:font-bold"], [MOVE]),
    ("hover zera", "a.tsx", ["hover:translate-y-0 hover:rotate-0"], []),
    ("whileHover y", "a.tsx", ["whileHover={{ y: -2 }}"], [MOVE]),
    ("whileHover scale", "a.tsx", ["whileHover={{ scale: 1.05 }}"], [MOVE]),
    ("whileHover multilinha", "a.tsx", ["<motion.button", "  whileHover={{", "    y: -2,", "  }}", "/>"], [MOVE]),
    ("whileFocus scaleX", "a.tsx", ["whileFocus={{ transition: { duration: .1 }, scaleX: 1.1 }}"], [MOVE]),
    ("whileHover opacity passa", "a.tsx", ["whileHover={{ opacity: .8, transition: { duration: .1 } }}"], []),
    ("whileTap y", "a.tsx", ["whileTap={{ y: 1 }}"], [MOVE]),
    ("active:scale passa", "a.tsx", ["active:scale-[0.97]"], []),
    ("whileTap scale passa", "a.tsx", ["whileTap={{ scale: 0.97 }}"], []),
    ("translate-y-px parado", "a.tsx", ["translate-y-px"], []),
    ("group-hover interno", "a.tsx", ["group-hover:translate-x-1"], [INNER]),
    ("css hover proprio", "a.css", [".btn:hover { transform: translateY(-2px); }"], [MOVE]),
    ("css hover em 3 linhas", "a.css", [".btn:hover {", "  transform: scale(1.03);", "}"], [MOVE]),
    ("css transform none", "a.css", [".btn:hover { transform: none; }"], []),
    ("css media hover:hover", "a.css", ["@media (hover:hover) {", "  .btn:hover {", "    transform: translateY(-2px);", "  }", "}"], [MOVE]),
    ("css hover:not(:disabled)", "a.css", [".btn:hover:not(:disabled) { transform: translateY(-2px); }"], [MOVE]),
    ("css hover:enabled", "a.css", [".btn:hover:enabled { translate: 0 -2px; }"], [MOVE]),
    ("css propriedade translate", "a.css", [".btn:hover { translate: 0 -2px; }"], [MOVE]),
    ("css margin em hover", "a.css", [".btn:hover { margin-top: -2px; }"], [MOVE]),
    ("css largura em focus", "a.css", [".btn:focus-visible { width: 120%; }"], [MOVE]),
    ("css peso em hover", "a.css", [".btn:hover { font-weight: 700; }"], [MOVE]),
    ("css hover em less", "a.less", [".btn:hover { top: -2px; }"], [MOVE]),
    ("css hover em styled", "a.tsx", ["const B = styled.button`", "  &:hover {", "    transform: translateY(-2px);", "  }", "`;"], [MOVE]),
    ("css v-bind nao e estado", "a.vue", ['<Tab :active="on" :style="{ transform: \'translateX(2px)\' }" />'], []),
    ("css active scale passa", "a.css", [".btn:active { transform: scale(0.97); }"], []),
    ("css active propriedade scale passa", "a.css", [".btn:active { scale: 0.97; }"], []),
    ("css active translate", "a.css", [".btn:active { transform: translateY(1px); }"], [MOVE]),
    ("css active margin", "a.css", [".btn:active { margin-top: 1px; }"], [MOVE]),
    ("css hover descendente", "a.css", [".btn:hover .icon { transform: translateX(2px); }"], [INNER]),
    ("css hover pseudo-elemento", "a.css", [".btn:hover::before { transform: translateX(100%); }"], [INNER]),
    ("css hover sem transform", "a.css", [".btn:hover { background: var(--primary-hover); }"], []),
    ("css bloco fecha antes", "a.css", [".btn:hover {", "  color: red;", "}", ".x { transform: translateX(4px); }"], []),
    ("css lista de seletores", "a.css", [".a:hover, .a:focus-visible { transform: rotate(2deg); }"], [MOVE]),
    ("anima height", "a.tsx", ["transition-[height]"], [LAYOUT]),
    ("anima max-height", "a.css", ["transition: max-height .2s;"], [LAYOUT]),
    ("anima height em motion", "a.tsx", ['animate={{ height: "auto" }}'], [LAYOUT]),
    ("anima multilinha", "a.css", ["a {", "  transition:", "    color .2s,", "    width .2s;", "}"], [LAYOUT]),
    ("anima padding", "a.css", ["transition: padding .2s;"], [LAYOUT]),
    ("anima grid rows", "a.css", ["transition: grid-template-rows .2s;"], [LAYOUT]),
    ("anima border-left-color passa", "a.css", ["transition: border-left-color .2s;"], []),
    ("transition opacity e transform", "a.tsx", ["transition-[opacity,transform]"], []),
    ("transition-colors", "a.tsx", ["transition-colors"], []),
    ("animate opacity", "a.tsx", ["animate={{ opacity: 1 }}"], []),
    ("ease-in", "a.tsx", ["ease-in"], [EASE]),
    ("ease-in-out", "a.tsx", ["ease-in-out"], []),
    ("ease-out", "a.tsx", ["ease-out"], []),
    ("easeIn", "a.tsx", ['ease: "easeIn"'], [EASE]),
    ("easeInQuad", "a.tsx", ['ease: "easeInQuad"'], [EASE]),
    ("easeInOut", "a.tsx", ['ease: "easeInOut"'], []),
    ("cubic-bezier de entrada", "a.css", ["transition: opacity .2s cubic-bezier(.4,0,1,1);"], [EASE]),
    ("cubic-bezier de saida", "a.css", ["transition: opacity .2s cubic-bezier(0.23,1,0.32,1);"], []),
    ("travessao", "a.tsx", ["<h2>Planos \u2014 escolha</h2>"], [DASH]),
    ("meia-risca", "a.tsx", ["<p>10\u201320</p>"], [DASH]),
    ("animate-ping", "a.tsx", ["animate-ping"], [LOOP, LACO]),
    ("duration-500", "a.tsx", ["duration-500"], []),
    ("duration-75", "a.tsx", ["duration-75"], [DUR]),
    ("duration-700 solto", "a.tsx", ["className=\"duration-700\""], [DUR]),
    ("duration-150", "a.tsx", ["duration-150"], []),
    ("duration-0 passa", "a.tsx", ["motion-reduce:duration-0"], []),
    ("duration arbitraria", "a.tsx", ["duration-[900ms]"], [DUR]),
    ("scale-0", "a.tsx", ["scale-0"], [ZERO]),
    ("botao condicional jsx", "a.tsx", ["{isAdmin && <Button>Excluir</Button>}"], [COND]),
    ("botao condicional prettier", "a.tsx", ["{isAdmin && (", "  <Button>Excluir</Button>", ")}"], [COND]),
    ("botao condicional ternario", "a.tsx", ["{ok ? <IconButton>x</IconButton> : null}"], [COND]),
    ("botao condicional vue", "a.vue", ['<button v-if="ok">Salvar</button>'], [COND]),
    ("eyebrow", "a.tsx", ["text-xs uppercase tracking-wider"], [EYEBROW]),
    ("palavra proibida", "a.tsx", ["<h1>Unlock your potential</h1>"], [WORD]),
    ("palavra minuscula", "a.tsx", ["<p>dive in and leverage it</p>"], [WORD]),
    ("palavra como chamada", "a.tsx", ["unlock(); const x = { unlock: 1 };"], []),
    ("palavra como icone", "a.tsx", ["import { Unlock } from 'lucide-react';", "<Unlock />"], []),
    ("gradiente css", "a.css", [".a { background: linear-gradient(#6366f1, #8b5cf6); }"], [ROXO, HEX]),
    ("reveal initial", "a.tsx", ["initial={{ opacity: 0, y: 8 }}"], [REVEAL]),
    ("reveal initial opaco passa", "a.tsx", ["initial={{ opacity: 0.5 }}"], []),
    ("reveal whileInView", "a.tsx", ["<motion.div whileInView={{ opacity: 1 }} />"], [REVEAL]),
    ("pop-up alert", "a.tsx", ["alert('salvo')"], [POP]),
    ("pop-up window.confirm", "a.tsx", ["if (window.confirm('certo?')) go()"], [POP]),
    ("aviso com desfazer passa", "a.tsx", ["toast.success('Arquivado', { action: desfazer })"], []),
    ("CTA generico em tag", "a.tsx", ["<button>Submit</button>"], [CTA]),
    ("CTA generico em string", "a.tsx", ['label: "Come\u00e7ar"'], [CTA]),
    ("mola que passa do alvo", "a.tsx", ["transition={{ type: 'spring', stiffness: 100, damping: 5 }}"], [SPRING]),
    ("mola contida", "a.tsx", ["transition={{ type: 'spring', stiffness: 400, damping: 30 }}"], []),
    ("stagger acima", "a.tsx", ["staggerChildren: 0.08"], [STAG]),
    ("stagger dentro", "a.tsx", ["staggerChildren: 0.03"], []),
    ("linha longa nao e cortada", "a.tsx", ["x" * 3000 + " transition-all"], [TELL]),
    ("transition de objeto nao acusa a chave vizinha", "a.tsx", ['style={{ transition: "opacity 150ms", width: "9rem" }}'], []),
    ("transition de objeto com layout real", "a.tsx", ['style={{ transition: "opacity 150ms, width 150ms" }}'], [LAYOUT]),
    ("transition all em objeto", "a.tsx", ['style={{ transition: "all 200ms" }}'], [TELL]),
    ("transition-property all", "a.css", ["a { transition-property: all; }"], [TELL]),
    ("transition arbitrario all", "a.tsx", ["transition-[all]"], [TELL]),
    ("transition ALL", "a.css", ["a { transition: ALL .2s; }"], [TELL]),
    ("hover borda lateral", "a.tsx", ["border-b hover:border-b-2"], [MOVE]),
    ("hover gap", "a.tsx", ["hover:gap-4"], [MOVE]),
    ("hover tracking", "a.tsx", ["focus-visible:tracking-wider"], [MOVE]),
    ("hover leading", "a.tsx", ["hover:leading-tight"], [MOVE]),
    ("hover min-w", "a.tsx", ["hover:min-w-40"], [MOVE]),
    ("hover max-h", "a.tsx", ["hover:max-h-32"], [MOVE]),
    ("hover z", "a.tsx", ["hover:z-50"], [BOXST]),
    ("focus-visible z", "a.tsx", ["focus-visible:z-10"], [BOXST]),
    ("hover display", "a.tsx", ["hover:hidden"], [MOVE]),
    ("hover position", "a.tsx", ["hover:absolute"], [MOVE]),
    ("hover font-normal", "a.tsx", ["hover:font-normal"], [MOVE]),
    ("hover animate-spin", "a.tsx", ["hover:animate-spin"], [MOVE, SPIN]),
    ("hover flex-col nao e display", "a.tsx", ["hover:flex-col"], []),
    ("hover inset-ring nao e posicao", "a.tsx", ["hover:inset-ring-2"], []),
    ("group-hover display e interno", "a.tsx", ["group-hover:block"], []),
    ("estado com peso", "a.tsx", ["data-[state=active]:font-semibold"], [BOXST]),
    ("estado com padding", "a.tsx", ["aria-selected:px-6"], [BOXST]),
    ("estado com borda", "a.tsx", ["data-[state=on]:border-b-2"], [BOXST]),
    ("estado com cor passa", "a.tsx", ["data-[state=active]:bg-background data-[state=active]:text-foreground"], []),
    ("estado com translate passa", "a.tsx", ["data-[state=checked]:translate-x-4"], []),
    ("css min-width em hover", "a.css", [".btn:hover { min-width: 140px; }"], [MOVE]),
    ("css line-height em hover", "a.css", [".btn:hover { line-height: 2; }"], [MOVE]),
    ("css gap em hover", "a.css", [".btn:focus-visible { gap: 8px; }"], [MOVE]),
    ("css z-index em hover", "a.css", [".btn:hover { z-index: 2; }"], [BOXST]),
    ("css display em hover", "a.css", [".btn:hover { display: block; }"], [MOVE]),
    ("css letter-spacing em hover", "a.css", [".btn:hover { letter-spacing: .05em; }"], [MOVE]),
    ("css translate zero em hover passa", "a.css", [".btn:hover { transform: translateY(0); }"], []),
    ("whileTap rotate", "a.tsx", ["whileTap={{ rotate: 3 }}"], [MOVE]),
    ("motion layout", "a.tsx", ["<motion.div layout />"], [LAYANIM]),
    ("motion layout multilinha", "a.tsx", ["<motion.div", "  className=\"a\"", "  layout", "/>"], [LAYANIM]),
    ("motion layoutId passa", "a.tsx", ['<motion.div layoutId="x" className="layout-grid" />'], []),
    ("motion layout false passa", "a.tsx", ["<motion.div layout={false} />"], []),
    ("hex em css", "a.css", [".badge { background: #16a34a; }"], [HEX]),
    ("hex com alfa", "a.tsx", ['style={{ color: "#16a34a80" }}'], [HEX]),
    ("hex em custom property passa", "a.css", [":root { --ok: #16a34a; }"], []),
    ("hex em atributo svg passa", "a.tsx", ['<path fill="#16a34a" stroke="#0f172a" />'], []),
    ("hex em href passa", "a.html", ['<a href="#abcdef">x</a>'], []),
    ("hex em arquivo de token passa", "tokens.css", [".badge { background: #16a34a; }"], []),
    ("travessao em entidade", "a.html", ["<p>Pedidos &mdash; hoje</p>"], [DASH]),
    ("meia-risca em entidade numerica", "a.html", ["<p>10&#8211;20</p>"], [DASH]),
    ("travessao em entidade hex", "a.html", ["<p>a &#x2014; b</p>"], [DASH]),
    ("travessao em escape", "a.tsx", ['const s = "a\\u2014b";'], [DASH]),
    ("backdrop-filter sem blur", "a.css", [".g { backdrop-filter: saturate(180%) blur(20px); }"], [VIDRO]),
    ("backdrop-filter var", "a.css", [".g { backdrop-filter: var(--glass); }"], [VIDRO]),
    ("backdrop-filter none passa", "a.css", [".g { backdrop-filter: none; }"], []),
    ("background-clip text", "a.css", [".g { -webkit-background-clip: text; }"], [TELL]),
    ("border-left 4px", "a.css", [".g { border-left: 4px solid var(--acento); }"], [TELL]),
    ("border-left 2px passa", "a.css", [".g { border-left: 2px solid var(--acento); }"], []),
    ("active scale diferente", "a.tsx", ["active:scale-95"], [COMP]),
    ("active scale ponto", "a.tsx", ["active:scale-[.985]"], []),
    ("css active scale diferente", "a.css", [".btn:active { transform: scale(0.95); }"], [COMP]),
    ("css active scale 0.97 passa", "a.css", [".btn:active {", "  transform: scale(.97);", "}"], []),
    ("hover:scale-100 e reset", "a.tsx", ["md:hover:scale-100"], []),
    ("scale-100 e reset", "a.tsx", ["scale-100"], []),
    ("ease circIn", "a.tsx", ['transition={{ ease: "circIn" }}'], [EASE]),
    ("ease gsap in", "a.tsx", ['gsap.to(a, { ease: "power2.in" })'], [EASE]),
    ("ease array de entrada", "a.tsx", ["ease: [0.42, 0, 1, 1]"], [EASE]),
    ("reveal opacity-0 animate-in", "a.tsx", ['<div className="opacity-0 animate-in fade-in slide-in-from-bottom-4">'], [REVEAL]),
    ("reveal css", "a.css", [".reveal { opacity: 0; transform: translateY(20px); }"], [REVEAL]),
    ("reveal initial y", "a.tsx", ["initial={{ y: 20 }}"], [REVEAL]),
    ("reveal initial multilinha", "a.tsx", ["initial={{", "  opacity: 0,", "}}"], [REVEAL]),
    ("reveal variants hidden", "a.tsx", ["variants={{ hidden: { opacity: 0 }, show: { opacity: 1 } }}"], [REVEAL]),
    ("opacity-0 de hover passa", "a.tsx", ['<span className="opacity-0 group-hover:opacity-100">'], []),
    ("emoji entidade decimal", "a.html", ["<p>&#128640; Novo</p>"], [TELL]),
    ("emoji entidade hex", "a.html", ["<p>&#x1F680; Novo</p>"], [TELL]),
    ("emoji escape js", "a.tsx", ['const s = "\\u{1F680}";'], [TELL]),
    ("entidade comum nao e emoji", "a.html", ["<p>&#169; &#8226; &#x2192;</p>"], []),
    ("BRIEF em string nao isenta", "a.tsx", ['<a href="https://x.com/#BRIEF: y" className="hover:-translate-y-1" />'], [MOVE]),
    ("motivo em string nao isenta", "a.tsx", ['const s = "// motivo: x"; const c = "bg-violet-600";'], [TELL, PAL]),
    ("palavra em nome de classe passa", "a.tsx", ['<p className="elevate-section">x</p>'], []),
    ("mock John Doe", "a.tsx", ["<p>John Doe</p>"], [MOCK]),
    ("mock preco 99", "a.tsx", ["<p>$99</p>"], [MOCK]),
    ("loop css bounce", "a.css", [".a { animation: bounce 1s infinite; }"], [LOOP, LACO]),
    ("laco com movimento reduzido passa", "a.css", [".a { animation: pulso 1s infinite; }", "@media (prefers-reduced-motion: reduce) { .a { animation: none; } }"], []),
    ("sem corpo: variant ghost", "a.tsx", ['<Button variant="ghost">Ver</Button>'], [CORPO]),
    ("sem corpo: variant ghost em chaves", "a.tsx", ["<Button variant={'ghost'}>Ver</Button>"], [CORPO]),
    ("apagado: opacity baixa", "a.tsx", ['<button className="px-4 opacity-50">Ver</button>'], [APAG]),
    ("apagado: opacity arbitraria", "a.tsx", ['<button className="opacity-[.4]">Ver</button>'], [APAG]),
    ("travado: disabled:opacity", "a.tsx", ['<button className="bg-primary disabled:opacity-40">Ver</button>'], [TRAVA]),
    ("apagado: grayscale", "a.tsx", ['<Button className="grayscale">Ver</Button>'], [APAG]),
    ("apagado: tag de varias linhas", "a.tsx", ["<button", '  className="px-4"', "  onClick={() => go()}", '  data-x="a>b"', "  variant=\"ghost\"", ">", "  Ver", "</button>"], [CORPO]),
    ("apagado: opacity em chaves e [&>svg]", "a.tsx", ["<button className={cn('[&>svg]:size-4', ok && 'opacity-60')}>x</button>"], [APAG]),
    ("apagado: opacity-100 passa", "a.tsx", ['<button className="opacity-100 hover:opacity-90">Ver</button>'], []),
    ("apagado: variant link passa", "a.tsx", ['<Button variant="link">Ver</Button>'], []),
    ("apagado: a com classe parecida passa", "a.tsx", ['<a className="opacity-50 grayscale" variant="ghost">Ver</a>'], []),
    ("apagado: opacity fora da tag do botao passa", "a.tsx", ['<div className="opacity-50"><button className="p-4">x</button></div>'], []),
    ("apagado: ButtonGroup passa", "a.tsx", ['<ButtonGroup className="opacity-50" />'], []),
    ("apagado: Button.Group passa", "a.tsx", ['<Button.Group className="opacity-50" disabled>x</Button.Group>'], []),
    ("apagado: Button.Icon ghost passa", "a.tsx", ['<Button.Icon variant="ghost" />'], []),
    ("apagado: button-group passa", "a.tsx", ['<button-group className="opacity-50">x</button-group>'], []),
    ("nativo: chaves em 4 niveis", "a.tsx", ["<button disabled onClick={() => { setForm({ ...f, extra: { a: 1 } }) }}>Ver</button>"], [NATIVO]),
    ("apagado: chaves em 4 niveis", "a.tsx", ['<button onClick={() => { setForm({ ...f, extra: { a: 1 } }) }} className="opacity-50">Ver</button>'], [APAG]),
    ("apagado: BRIEF isenta", "a.tsx", ['<Button variant="ghost"> {/* BRIEF: pedido do usuário */}'], []),
    ("apagado: motivo nao isenta", "a.tsx", ['<Button className="opacity-50"> {/* motivo: x */}'], [APAG]),
    ("apagado: BRIEF na linha do botao em tag de varias linhas", "a.tsx", ["<button {/* BRIEF: x */}", '  className="opacity-50"', ">"], []),
    ("travado css: button:disabled", "a.css", ["button:disabled { opacity: .5; }"], [TRAVA]),
    ("travado css: button[disabled] em 3 linhas", "a.css", ["button[disabled] {", "  cursor: not-allowed;", "  opacity: 0;", "}"], [TRAVA]),
    ("travado css: .btn:disabled", "a.css", [".btn:disabled {", "  opacity: 0.4;", "}"], [TRAVA]),
    ("travado css: opacity 1 passa", "a.css", ["button:disabled { opacity: 1; }"], []),
    ("travado css: outra classe passa", "a.css", [".card:disabled { opacity: .5; }"], []),
    ("travado css: classe com button acusa", "a.css", [".social-secondary-button:disabled { opacity: .5 }"], [TRAVA]),
    ("travado css: aria-disabled aspas simples", "a.css", ["button[aria-disabled='true'] { opacity: .5 }"], [TRAVA]),
    ("travado css: aria-disabled aspas duplas", "a.css", ['.BTN[aria-disabled="true"] { opacity: 0 }'], [TRAVA]),
    ("travado css: role button", "a.css", ['[role="button"]:disabled { opacity: .5 }'], [TRAVA]),
    ("travado css: lista de seletores", "a.css", ["button:disabled, input:disabled { opacity: .5 }"], [TRAVA]),
    ("travado css: input passa", "a.css", ["input:disabled { opacity: .5 }", "select:disabled { opacity: .5 }"], []),
    ("travado css: sem disabled passa", "a.css", [".btn:hover { opacity: .5; }"], []),
    ("travado css: BRIEF isenta", "a.css", ["button:disabled { opacity: .5; } /* BRIEF: x */"], []),
    ("travado css: motivo isenta", "a.css", ["button:disabled { opacity: .5; } /* motivo: x */"], []),
    ("nativo: disabled solto", "a.tsx", ["<button disabled>Ver</button>"], [NATIVO]),
    ("nativo: disabled com valor", "a.tsx", ["<Button disabled={busy} onClick={() => go()}>Ver</Button>"], [NATIVO]),
    ("nativo: tag de varias linhas", "a.tsx", ["<button", '  type="button"', "  disabled", ">", "  Ver", "</button>"], [NATIVO]),
    ("nativo: aria-disabled passa", "a.tsx", ['<button aria-disabled="true">Ver</button>'], []),
    ("nativo: data-disabled passa", "a.tsx", ["<Button data-disabled={x}>Ver</Button>"], []),
    ("nativo: variante disabled em classe passa", "a.tsx", ['<button className="disabled:cursor-not-allowed" aria-disabled>Ver</button>'], []),
    ("nativo: input passa", "a.tsx", ["<input disabled />"], []),
    ("nativo: BRIEF isenta", "a.tsx", ["<button disabled> {/* BRIEF: x */}"], []),
    ("nativo: motivo nao isenta", "a.tsx", ["<button disabled> {/* motivo: x */}"], [NATIVO]),
    ("degrade: cetim passa", "a.css", [".p { background: linear-gradient(transparent, rgb(0 0 0 / .12)), var(--tinta); }"], []),
    ("degrade: barra do botao passa", "a.css", [".p { background: linear-gradient(90deg, var(--tinta) var(--feito), color-mix(in oklab, var(--tinta) 60%, var(--ficha)) 0); }"], []),
    ("degrade: mascara do anel passa", "a.css", [".p { mask: conic-gradient(from calc(var(--volta) * -1), #000 calc(var(--volta) * 2), transparent 0); }"], []),
    ("degrade: oklch azul", "a.css", [".p { background: linear-gradient(oklch(.6 .15 265), oklch(.6 .15 300)); }"], [ROXO]),
    ("degrade: cor quente fora do token", "a.css", [".p { background: linear-gradient(oklch(.6 .1 48), transparent); }"], [GRAD]),
    ("degrade: motivo isenta", "a.css", [".p { background: linear-gradient(oklch(.6 .15 265), oklch(.6 .15 300)); /* motivo: foto do ceu */ }"], []),
    ("vidro com saida opaca passa", "a.css", [".v { backdrop-filter: blur(24px); }", "@supports not (backdrop-filter: blur(1px)) { .v { background: var(--ficha); } }"], []),
    ("preto em token passa", "a.css", [":root { --chao: #000; }"], []),
    ("letra miuda css", "a.css", [".x { font-size: 11px; }"], [MIUDA]),
    ("letra miuda tailwind", "a.tsx", ['<p className="text-[10px]">x</p>'], [MIUDA]),
    ("letra de 12 passa", "a.css", [".x { font-size: 12px; }"], []),
    ("acao so no ponteiro", "a.tsx", ['<button className="group-hover:opacity-100">Abrir</button>'], [PONTEIRO]),
    ("acao no ponteiro e no foco passa", "a.tsx", ['<button className="group-hover:opacity-100 group-focus-within:opacity-100">Abrir</button>'], []),
    ("apagado: disco da capa no ponteiro e no foco passa", "a.tsx", ['<button className="opacity-0 group-hover:opacity-100 focus-visible:opacity-100" />'], []),
    ("apagado: disco com foco do grupo passa", "a.tsx", ['<button className="opacity-0 group-hover:opacity-100 group-focus-within:opacity-100" />'], []),
    ("apagado: disco so no ponteiro acusa", "a.tsx", ['<button className="opacity-0 group-hover:opacity-100" />'], [APAG, PONTEIRO]),
    ("apagado: opacity-40 com foco segue acusado", "a.tsx", ['<button className="opacity-40 group-hover:opacity-100 focus-visible:opacity-100" />'], [APAG]),
    ("travado css: botao", "a.css", ['.botao[aria-disabled="true"] { opacity: .4; }'], [TRAVA]),
    ("mola antiga em linear()", "a.css", [':root { --elastico: .68s linear(0, .28 7%, .78 16%, 1.12 26%, 1.19 32%, 1); }'], [SPRING]),
    ("linear sem passar do alvo", "a.css", ['.x { transition: opacity .3s linear(0, .5 20%, 1.01 60%, 1); }'], []),
    ("linear-gradient nao e mola", "a.css", ['.x { background: linear-gradient(90deg, var(--a) 0, var(--b) 2px); }'], []),
    ("relevo por borda", "a.css", ['.botao { border-bottom-width: 6px; }'], [RELEVO]),
    ("relevo por sombra solida", "a.css", ['.btn { box-shadow: 0 4px 0 var(--fundo-tom); }'], [RELEVO]),
    ("sombra neutra de botao passa", "a.css", ['.botao { box-shadow: 0 5px 16px var(--sombra); }'], []),
    ("acao so no ponteiro em css", "a.css", ['.obra:hover .tocar { opacity: 1; }'], [PONTEIRO]),
    ("acao no ponteiro e no foco em css", "a.css", ['.obra:hover .tocar, .obra:focus-within .tocar { opacity: 1; }'], []),
    ("foco sem contorno", "a.css", ['button:focus-visible { outline: none; }'], [SEMFOCO]),
    ("foco com outro sinal passa", "a.css", ['button:focus-visible { outline: none; box-shadow: 0 0 0 2px var(--tinta); }'], []),
    ("eyebrow em css", "a.css", ['.kicker { text-transform: uppercase; letter-spacing: .12em; }'], [EYEBROW]),
    ("caixa alta sem espaco passa", "a.css", ['.sigla { text-transform: uppercase; letter-spacing: 0; }'], []),
    ("chama neon", "a.css", [':root { --chama: oklch(.69 .16 300); }'], [CHAMA]),
    ("croma alto na cor", "a.css", [':root { --croma: .12; }'], [CHAMA]),
    ("chama de rubi passa", "a.css", [':root { --chama: oklch(.64 .14 20); }'], []),
    ("croma no limite passa", "a.css", [':root { --croma: .095; }'], []),
    ("croma alto", "a.css", [":root { --a: oklch(.7 .2 48); }"], [CROMA]),
    ("croma do padrao passa", "a.css", [":root { --a: oklch(.69 .095 20); }"], []),
    ("brilho de neon", "a.css", [".x { box-shadow: 0 0 24px var(--chama); }"], [NEON]),
    ("sombra neutra passa", "a.css", [".x { box-shadow: 0 0 24px rgb(0 0 0 / .2), 0 5px 16px var(--sombra); }"], []),
    ("curva que passa do alvo", "a.css", [".x { transition: opacity .3s cubic-bezier(.34, 1.56, .64, 1); }"], [SPRING]),
    ("mola do padrao passa", "a.css", [":root { --mola: cubic-bezier(.16, 1, .3, 1); }"], []),
    ("spinner: animate-spin", "a.tsx", ['<Loader2 className="size-4 animate-spin" />'], [SPIN]),
    ("spinner: animate-spinner passa", "a.tsx", ['<i className="animate-spinner" />'], []),
    ("spinner: BRIEF isenta", "a.tsx", ['<Loader2 className="animate-spin" /> {/* BRIEF: x */}'], []),
    ("spinner: motivo isenta", "a.tsx", ['<Loader2 className="animate-spin" /> {/* motivo: x */}'], []),
]
for nome, path, lines, want in CASES:
    check(hit(path, lines) == set(want), nome, hit(path, lines))
check([n for _, n, _, _ in scan("a.css", list(enumerate([".btn:hover {", "  transform: scale(1.03);", "}"], 1)))] == [2], "numero da linha")
check(eh_ui("src/button-variants.ts") and eh_ui("a.php") and eh_ui("a.mdx") and not eh_ui("logica.ts"), "extensoes e .ts de estilo")
check(parse("diff --git a/x.tsx b/x.tsx\n--- a/x.tsx\n+++ b/x.tsx\n@@ -3,0 +4,2 @@\n+a\n+++ b\n") == {"x.tsx": [(4, "a"), (5, "++ b")]}, "parse")
gate = Path(__file__).with_name("slop_scan.py")


def hook(p):
    return run([str(gate), "--hook"], stdin=json.dumps({"tool_input": {"file_path": str(p)}}))


with tempfile.TemporaryDirectory() as repo:
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True, capture_output=True)
    git("init", "-q")
    Path(repo, "a.tsx").write_text('export const A = () => <div className="p-4" />;\n')
    git("add", ".")
    git("commit", "-qm", "base")
    with open(Path(repo, "a.tsx"), "a") as f:
        f.write('export const B = () => <div className="hover:-translate-y-1" />;\n')
    r = run([str(gate)], cwd=repo)
    check(r.returncode == 1 and r.stdout.split("\n")[0] == "slop_scan: 1 arquivos | FALHA 1 | REVISE 0", "modo git", r)
    r = hook(Path(repo, "a.tsx"))
    check(r.returncode == 2 and "controle se move" in r.stderr and not r.stdout, "hook: arquivo rastreado, linha nova ruim", r)
    git("commit", "-qam", "aceita")
    with open(Path(repo, "a.tsx"), "a") as f:
        f.write('export const C = () => <div className="p-2" />;\n')
    check(hook(Path(repo, "a.tsx")).returncode == 0, "hook: violacao antiga fora das linhas novas")
    Path(repo, "m.tsx").write_text("<motion.button whileHover={{\n  opacity: 0.8,\n}} />\n")
    Path(repo, "m.css").write_text(".btn:hover {\n  color: red;\n}\n")
    git("add", ".")
    git("commit", "-qm", "blocos")
    Path(repo, "m.tsx").write_text("<motion.button whileHover={{\n  opacity: 0.8,\n  y: -2,\n}} />\n")
    Path(repo, "m.css").write_text(".btn:hover {\n  color: red;\n  transform: translateY(-2px);\n}\n")
    r = run([str(gate)], cwd=repo)
    check(r.returncode == 1 and "FALHA 2 |" in r.stdout.split("\n")[0], "modo git: linha nova no meio de bloco multilinha", r)
    check(hook(Path(repo, "m.tsx")).returncode == 2 and hook(Path(repo, "m.css")).returncode == 2, "hook: linha nova no meio de bloco multilinha")
    # invariante: tag de botao em arquivo rastreado passa pelo mapa de linhas do diff (chama end() no item de WHOLE); de 1 linha e de varias
    Path(repo, "b.tsx").write_text("export const X = 1;\n")
    git("add", ".")
    git("commit", "-qm", "botoes")
    with open(Path(repo, "b.tsx"), "a") as f:
        f.write("export const D = () => <button disabled>Ver</button>;\nexport const E = () => (\n  <button\n    className=\"p-4\"\n    disabled\n  >Ver</button>\n);\n")
    r = run([str(gate)], cwd=repo)
    check(r.returncode == 1 and r.stdout.split("\n")[0] == "slop_scan: 1 arquivos | FALHA 2 | REVISE 0" and not r.stderr, "modo git: tag de botao de 1 e de varias linhas", r)
    r = hook(Path(repo, "b.tsx"))
    check(r.returncode == 2 and "FALHA 2 | REVISE 0" in r.stderr, "hook: tag de botao de varias linhas", r)
    Path(repo, "b.tsx").write_text("export const X = 1;\nexport const F = () => (\n  <button\n    className=\"p-4\"\n  >Ver</button>\n);\n")
    git("add", ".")
    git("commit", "-qm", "limpa")
    with open(Path(repo, "b.tsx"), "a") as f:
        f.write("export const G = () => <Button className=\"opacity-40\">Ver</Button>;\n")
    r = run([str(gate)], cwd=repo)
    check(r.returncode == 1 and "FALHA 1 |" in r.stdout.split("\n")[0], "modo git: botao apagado em tag de 1 linha", r)
    r = hook(Path(repo, "b.tsx"))
    check(r.returncode == 2 and "bot\u00e3o apagado" in r.stderr, "hook: botao apagado em arquivo rastreado", r)
with tempfile.TemporaryDirectory() as pasta:
    Path(pasta, "a.tsx").write_text('<div className="bg-zinc-100" />\n')
    Path(pasta, "b.py").write_text('x = "bg-zinc-100"\n')
    Path(pasta, "c.js").write_text('x = "transition-all"\n')
    for skip in ("coverage", "storybook-static"):
        Path(pasta, skip).mkdir()
        Path(pasta, skip, "i.html").write_text("<style>a{transition:all .2s}</style>\n")
    link = Path(pasta, "quebrado.tsx")
    try:
        link.symlink_to("inexistente")
    except OSError as erro:
        if getattr(erro, "winerror", None) != 1314:
            raise
        import _winapi
        with tempfile.TemporaryDirectory(dir=pasta) as alvo:
            _winapi.CreateJunction(alvo, str(link))
    check(os.path.lexists(link) and not link.exists(), "link quebrado na pasta de UI")
    r = run([str(gate), pasta])
    check(r.returncode == 1 and r.stdout.split("\n")[0] == "slop_scan: 1 arquivos | FALHA 1 | REVISE 0", "pasta: so UI, sem skip, sem link quebrado", r)
    r = run([str(gate), str(Path(pasta, "c.js"))])
    check(r.returncode == 1, "arquivo .js passado como argumento e lido", r)
    Path(pasta, "u.tsx").write_text("<p>\u2014 x</p>\n", encoding="utf-8")
    r = run([str(gate), str(Path(pasta, "u.tsx"))], env={"PYTHONUTF8": "0", "LC_ALL": "C", "PYTHONCOERCECLOCALE": "0"})
    check(r.returncode == 1, "leitura em utf-8 sob locale C", r)
    Path(pasta, "a.tsx").write_text('<i className="animate-spin"/>')
    r = run([str(gate), str(Path(pasta, "a.tsx"))])
    check(r.returncode == 0 and r.stdout.splitlines() == ["slop_scan: 1 arquivos | FALHA 0 | REVISE 1"] and "REVISE spinner" in r.stderr, "revisao preservada", r)
with tempfile.TemporaryDirectory() as vazia:
    Path(vazia, "x.py").write_text("x = 1\n")
    check(run([str(gate), vazia]).returncode == 2, "pasta sem arquivo de UI e erro de uso")
with tempfile.TemporaryDirectory() as tmp:
    ruim, bom = Path(tmp, "ruim.tsx"), Path(tmp, "bom.tsx")
    ruim.write_text('<button className="hover:-translate-y-1" />\n')
    bom.write_text('<button className="p-4" />\n')
    check(hook(Path(tmp, "ausente.tsx")).returncode == 0, "hook: arquivo inexistente")
    check(run([str(gate), "--hook"], stdin="nao e json").returncode == 0, "hook: json invalido")
    check(hook(Path(tmp, "x.py")).returncode == 0, "hook: nao e UI")
    check(hook(bom).returncode == 0, "hook: arquivo limpo")
    r = hook(ruim)
    check(r.returncode == 2 and "FALHA" in r.stderr and not r.stdout, "hook: arquivo fora do git com FALHA", r)
    cva = Path(tmp, "button-variants.ts")
    cva.write_text('export const v = cva("transition-all hover:-translate-y-1");\n')
    check(hook(cva).returncode == 2, "hook: .ts de estilo")
with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "p.tsx").write_text("".join("transition: x " + "abc " * 20 + "\n" for _ in range(5000)))
    t0 = time.time()
    check(run([str(gate), str(Path(tmp, "p.tsx"))]).returncode == 0 and time.time() - t0 < 3, "desempenho: transition sem ponto e virgula")
here = Path(__file__).parent
with tempfile.TemporaryDirectory() as vazio:
    sib = lambda *a: run([str(here / a[0]), *a[1:]], stdin="", cwd=vazio)
    check("axis score = 25" in sib("score.py", "axis", "1", "2", "3").stdout, "score axis")
    check("overall = 59.00" in sib("score.py", "overall", "--cap", "59", "1:80:2", "2:65:2", "7:NA:3").stdout, "score overall")
    check("13,914" in sib("revenue_math.py", "sample-size", "--baseline", "0.03", "--mde", "0.20").stdout, "revenue_math")
    r = sib("rcd.py", "conversao", "CTA microcopy", "5-second test")
    check(r.returncode == 0 and r.stdout.count("## ") == 3 and r.stdout.count("[fonte]") == 3 and "richardrx" in r.stdout, "consulta por titulo em dois arquivos", r)
    check(sib("rcd.py", "preco", "middle plan", "ausente").returncode != 0, "consulta incompleta")
    check(sib("check_usage_boundary.py", "tela de pedidos de pizzaria").returncode == 0, "boundary limpo")
    check(sib("check_usage_boundary.py", "landing de cassino").returncode == 2, "boundary cassino")
    for entrada, sai in ((b"", 0), ('{"prompt": "site de cassino e pôquer"}'.encode(), 2)):  # motivo: agente e hook deixam o stdin aberto, sem fim de arquivo
        with subprocess.Popen([sys.executable, str(Path(__file__).with_name("check_usage_boundary.py")), "loja de pão"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as p:
            p.stdin.write(entrada)
            p.stdin.flush()
            try:
                check(p.wait(15) == sai, "boundary com stdin aberto", sai, p.returncode)
            finally:
                p.kill()
    r = sib("tons.py")
    check(r.returncode == 0 and r.stdout.rstrip().endswith("tons: ok") and r.stdout.count(" claro: ") == 10, "tons: dez cores nos dois temas", r)
    check(sib("tons.py", "48", ".085").stdout.split("\n")[1].split(": ")[1] == sib("tons.py", "cobre").stdout.split("\n")[1].split(": ")[1], "tons: cor propria")
    check(sib("tons.py", "roxo").returncode == 2, "tons: cor desconhecida")
    check(sib("tons.py", "256", ".3").returncode == 2, "tons: croma de neon")
kit = here.parent / "assets" / "kit"
if kit.is_dir():
    r = run([str(gate), str(kit), *map(str, kit.glob("*.js"))])
    check(r.returncode == 0 and "FALHA 0" in r.stdout, "kit sem FALHA", r)
    import tons  # invariante: a tabela do script e a do kit sao a mesma
    css = (kit / "kit.css").read_text(encoding="utf-8")
    n = lambda v: f"{v:g}".replace("0.", ".")
    for nome, (h, c) in tons.CORES.items():
        check(nome == "cobre" and f"--matiz: {h}; --croma: {n(c)}" in css or f'[data-cor="{nome}"] {{ --matiz: {h}; --croma: {n(c)}; }}' in css, "cor do kit", nome)
    for papel, temas in tons.TONS.items():
        for t in filter(None, temas):
            if t[0]:
                fator = "var(--croma)" if t[1] == 1 else f"calc(var(--croma) * {n(t[1])})"
                check(any(f"--{papel}: light-dark(" in x and f"oklch({n(t[0])} {fator} var(--matiz))" in x for x in css.split("\n")), "tom do kit", papel, t)
print("ok", done)
