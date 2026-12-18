#!/usr/bin/env python3
"""Exercite a instalação em um repositório descartável, sem remoto."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

SCRIPTS = Path(__file__).resolve().parent
env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
git = shutil.which("git")
if not git:
    sys.exit("Teste requer Git.")
bash = shutil.which("bash")
if os.name == "nt":
    bin_git = Path(git).parents[1] / "usr/bin"
    if (bin_git / "sh.exe").exists():
        bash = str(bin_git / "sh.exe")
        env["PATH"] = str(bin_git) + os.pathsep + env["PATH"]
if not bash:
    sys.exit("Teste requer Bash.")


def rodar(*args, codigo=0):
    p = subprocess.run(args, cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    saida = p.stdout.decode("utf-8", errors="replace")
    assert p.returncode == codigo, (args[0], p.returncode, saida)
    return saida


with TemporaryDirectory(prefix="improve teste ") as pasta:
    repo = Path(pasta)
    rodar(git, "init", "-q", "-b", "main", "--template=")
    commit = (git, "-c", "user.name=Teste", "-c", "user.email=teste@example.org", "commit", "-qm")
    py = (sys.executable, "-B")
    gate = (bash, SCRIPTS / "verify_gate.sh")
    doc = repo / "AGENTS.md"
    for n in (0, 1, 60, 61, 99, 100):
        doc.write_bytes(b"linha\r\n" * (n - 1) + b"fim" if n else b"")
        rodar(*py, SCRIPTS / "check_doc_budget.py", codigo=int(n in (0, 100)))
    guia = repo / "guia.md"
    guia.write_bytes(b"linha\n" * 100)
    rodar(*py, SCRIPTS / "check_doc_budget.py", guia, codigo=1)
    assert json.loads(rodar(*py, SCRIPTS / "baseline_metrics.py", guia))["docs_de_instrucao"] == {"guia.md": 100}
    doc.write_bytes(b"linha\n" * 61)
    (repo / ".gitignore").write_bytes(b"dist/\n")
    (repo / "app.py").write_bytes(b"if __name__ == '__main__':\n    print(42)\n")
    rodar(git, "add", ".")
    rodar(*commit, "base")
    base = rodar(git, "rev-parse", "HEAD").strip()
    etapas = ("--lint", git, "diff", "--check", "--typecheck", "N/A", "sem tipos",
              "--test", *py, "app.py", "--build", *py, "-c",
              "from pathlib import Path; Path('dist').mkdir(exist_ok=True); Path('dist/app').write_bytes(b'42')")
    args = (*gate, "--base", base, "--bundle", "dist")
    sucesso = rodar(*args, "2", *etapas)
    assert len(sucesso.splitlines()) == 1 and "gate: OK" in sucesso
    assert "build_segundos=" in sucesso and "bundle_bytes=2" in sucesso and "typecheck: N/A" in sucesso
    rodar(*args, "1", *etapas, codigo=1)
    erro = rodar(*args, "2", *etapas[:-1], "print('x' * 500); print('causa'); raise SystemExit(7)", codigo=7)
    assert "causa" in erro and "build falhou" in erro and "x" * 301 not in erro
    dados = json.loads(rodar(*py, SCRIPTS / "baseline_metrics.py", "--bundle", "dist"))
    assert dados["docs_de_instrucao"] == {"AGENTS.md": 61}
    assert dados["loc_total"] == 2 and dados["bundle_bytes"] == 2
    rodar(git, "switch", "--detach", "-q")
    assert "main" in rodar(*gate, "--scan", codigo=2)
    rodar(git, "switch", "-q", "main")
    modelo = repo / ".env.example"
    modelo.write_bytes(b"# API_KEY=\nPORT=8787\n")
    rodar(git, "add", modelo)
    rodar(*gate, "--scan")
    rodar(*commit, "modelo vazio")
    rodar(*gate, "--scan", "--base", base)
    modelo.write_bytes(b"# API_KEY=abc\n")
    rodar(git, "add", modelo)
    assert "credencial" in rodar(*gate, "--scan", codigo=1)
    rodar(git, "restore", "--staged", "--worktree", modelo)
    (repo / ".env").write_bytes(b"local\n")
    rodar(git, "add", ".env")
    assert ".env" in rodar(*gate, "--scan", codigo=1)
    rodar(git, "rm", "-qf", ".env")
    chave = "ghp_" + "x" * 36
    (repo / "local.txt").write_text(chave)
    rodar(git, "add", "local.txt")
    rodar(*commit, "introduz marcador")
    rodar(git, "rm", "local.txt")
    rodar(*commit, "remove marcador")
    falha = rodar(*gate, "--base", base, "--scan", codigo=1)
    assert "credencial" in falha and chave not in falha

print("ok 1")
