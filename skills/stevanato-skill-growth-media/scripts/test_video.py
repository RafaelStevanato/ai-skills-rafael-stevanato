#!/usr/bin/env python3
"""Self-check do template do anúncio e dos scripts de vídeo. Uso: python3 test_video.py

Confere os invariantes de assets/template.html, a sintaxe dos scripts de vídeo, a URL do render e o contact sheet com .avif; não abre browser nem rede.
Saída: `ok N` (N cai em 3 sem node no PATH e em 1 sem Pillow, com aviso no stderr). Exit: 0 | 1 na 1ª checagem que falha.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # motivo: nenhuma execução deste teste pode gravar __pycache__ dentro da skill

S = Path(__file__).resolve().parent.parent
ARQUIVOS = ["assets/template.html", "scripts/render.cjs", "scripts/fetch-images.cjs", "scripts/contact-sheet.py",
            "scripts/package.json", "scripts/package-lock.json", "scripts/.gitignore"]
PROIBIDOS = [chr(c) for c in (0x2014, 0x2013, 0x00A0, 0x00AD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF)]
# invariante: contrato de render; render.cjs chama seek, DURATION e ready e abre a página com ?render
CONTRATO = [
    "window.seek = t => { tl.seek(t, false); return true }",
    "window.DURATION = 15",
    "window.ready = Promise.all([document.fonts.ready, ...$$('img').map(i => i.decode().catch(() => {}))])",
    "if (!/render/.test(location.search)) { tl.play(); tl.eventCallback('onComplete', () => setTimeout(() => tl.restart(), 800)) }",
]
# invariante: o guard mantém a timeline com pelo menos 15 s; cta.chip nulo remove a linha e o tween dela não roda
TEMPLATE = [
    "tl.to({}, { duration: 0.01 }, 15)",
    "gsap.timeline({ paused: true })",
    '<script src="gsap.min.js"></script>',
    "chip: null",
    "else $('#endChip').remove()",
    "if (has('#endChip .chip'))",
]
# invariante: padrões do render (4:5 em 1080x1350, 30 fps, H.264 com -crf 15) e a metade do contrato que mora no script
RENDER = ["'1080x1350'", "'libx264'", "'-crf', '15'", "arg('fps', 30)", "'?render'", "pathToFileURL(PAGE)", "if (code !== 0)"]
done = 0


def check(cond, *info):
    global done
    done += 1
    if not cond:
        sys.exit("FALHOU: " + repr(info))


def erro(fn, *args):
    try:
        fn(*args)
    except (SyntaxError, ValueError) as e:
        return str(e) or type(e).__name__
    return ""


texto = {}
for nome in ARQUIVOS:
    bruto = (S / nome).read_bytes()
    check(b"\r" not in bruto, "CR no arquivo", nome)
    texto[nome] = bruto.decode("utf-8")
    check(not any(c in texto[nome] for c in PROIBIDOS), "caractere proibido", nome)

html = texto["assets/template.html"]
linhas = html.split("\n")
for linha in CONTRATO:
    check(linha in linhas, "template sem a linha do contrato de render", linha)
for trecho in TEMPLATE:
    check(trecho in html, "template sem o trecho", trecho)
check("No credit card" not in html, "template com afirmação sem lastro")

node = shutil.which("node")
if node:
    for nome in ("scripts/render.cjs", "scripts/fetch-images.cjs"):
        r = subprocess.run([node, "--check", str(S / nome)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        check(r.returncode == 0, "node --check", nome, r.stderr)
else:
    print("AVISO: node ausente no PATH; node --check pulado", file=sys.stderr)
falha = erro(compile, texto["scripts/contact-sheet.py"], "contact-sheet.py", "exec")
check(not falha, "sintaxe de contact-sheet.py", falha)
for nome in ("scripts/package.json", "scripts/package-lock.json"):
    falha = erro(json.loads, texto[nome])
    check(not falha, "JSON inválido", nome, falha)
for trecho in RENDER:
    check(trecho in texto["scripts/render.cjs"], "render.cjs sem o trecho", trecho)
# invariante: imagem que trava o curl vira "skipped" em 60 s, sem parar o passo 2
check("'--max-time', '60'" in texto["scripts/fetch-images.cjs"], "fetch-images.cjs sem --max-time")
# invariante: fetch-images.cjs salva .avif; o contact sheet tem de listar a mesma extensão
check("'.avif'" in texto["scripts/contact-sheet.py"], "contact-sheet.py ignora .avif")
if node:  # invariante: pasta com "#" ou "?" vira URL file:// escapada, não fragmento nem query
    r = subprocess.run([node, "-e", "console.log(require('url').pathToFileURL('/a #1 ?q/index.html').href + '?render')"],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    esperado = Path("/a #1 ?q/index.html").absolute().as_uri() + "?render"
    check(r.returncode == 0 and r.stdout.strip() == esperado, "pathToFileURL escapa # e ?", r.stdout, r.stderr)
with tempfile.TemporaryDirectory() as tmp:  # invariante: .avif ilegível vira tile "unreadable" e entra na contagem
    (Path(tmp) / "a").mkdir()
    (Path(tmp) / "a/00.avif").write_bytes(b"nao e imagem")
    r = subprocess.run([sys.executable, "-B", "-c", "from PIL import Image; Image.new('RGB', (8, 8)).save('a/01.png')"], cwd=tmp, capture_output=True)
    if r.returncode == 0:
        r = subprocess.run([sys.executable, "-B", str(S / "scripts/contact-sheet.py"), "images", "a"], cwd=tmp, capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
        check(r.returncode == 0 and r.stdout == "wrote images.jpg (2 images)\n" and (Path(tmp) / "images.jpg").is_file(), "contact sheet conta o .avif", r)
    else:
        print("AVISO: Pillow ausente; contact sheet pulado", file=sys.stderr)
print("ok", done)
