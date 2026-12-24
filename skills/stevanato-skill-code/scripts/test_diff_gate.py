#!/usr/bin/env python3
"""Self-check do diff_gate. Uso: python3 test_diff_gate.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

from diff_gate import parse, scan


def hit(path, line):
    return [f.split(" ", 2)[0] + " " + f.split(" ", 2)[2].split(":")[0] for f in scan(path, [(1, line)])]


CASES = [
    ("a.py", "# TODO: tratar erro", ["FALHA placeholder"]),
    ("a.py", "x = 1  # TODO", ["FALHA placeholder"]),
    ("a.ts", "// we can't skip this; TODO handle it, doesn't work", ["FALHA placeholder"]),
    ("a.py", 'status = "TODO"', []),
    ("a.js", 'const msg = "status must not be \\"TODO\\"";', []),
    ("a.py", "    TODO = 1", []),
    ("a.tsx", "return <Badge>TODO</Badge>;", []),
    ("a.py", "# motivo: lê todo o lote de uma vez", []),
    ("a.ts", "// ... existing code ...", ["FALHA elisão"]),
    ("a.ts", "// ...existing code...", ["FALHA elisão"]),
    ("a.ts", "// ... omitted for brevity", ["FALHA elisão"]),
    ("a.ts", " * ... existing code ...", ["FALHA elisão"]),
    ("a.tsx", "{/* ... */}", ["FALHA elisão"]),
    ("a.py", "# ... (código existente)", ["FALHA elisão"]),
    ("a.py", "# resto do código inalterado", ["FALHA elisão"]),
    ("a.js", "// rest of the file remains unchanged", ["FALHA elisão"]),
    ("a.ts", "const { a, ...rest } = props", []),
    ("a.ts", "// motivo: ...rest segue para o nó do DOM", []),
    ("a.ts", "// invariante: other components stay unchanged while this one renders", []),
    ("a.py", "# incrementa o contador", ["REVISE comentário sem prefixo"]),
    ("a.py", "x = 1  # incrementa", ["REVISE comentário sem prefixo"]),
    ("a.py", "x = 1  # motivo: a API devolve centavos", []),
    ("a.py", "x = 1  # noqa: E501", []),
    ("a.py", "#!/usr/bin/env python3", []),
    ("a.sh", "if [ $# -gt 0 ]; then", []),
    ("a.py", "raise NotImplementedError", ["REVISE stub"]),
    ("a.test.ts", "it.only('x', () => {})", ["REVISE teste pulado ou focado"]),
    ("a_test.go", "t.Skipf(msg)", ["REVISE teste pulado ou focado"]),
    ("test_m.py", "model.fit(x)", []),
    ("page.ts", "query.skip(10)", []),
    ("a.c", "/* TODO: free buffer */", ["FALHA placeholder"]),
    ("a.ts", " * TODO: document", ["FALHA placeholder"]),
    ("a.sh", "gh issue list --label TODO", []),
    ("a.js", "if (retries-- > 0) return Status.TODO;", []),
    ("a.c", "#define TODO 1", []),
    ("a.rs", "#[derive(Debug)] enum Status { TODO, Done }", []),
    ("a.py", "x = a // Status.TODO.value", []),
    ("a.h", " *      ...", []),
    ("a.js", "/* ........ */", []),
    ("a.ts", "// [rest of file omitted]", ["FALHA elisão"]),
    ("a.c", "*out = TODO;", []),
    ("a.js", "*gen() { yield Status.TODO; }", []),
    ("a.ts", "foo();// TODO", ["FALHA placeholder"]),
    ("a.sql", "SELECT 1;--TODO", ["FALHA placeholder"]),
    ("a.ts", "// other methods return the value unchanged", ["REVISE comentário sem prefixo"]),
    ("a.py", "# demais arquivos permanecem inalterados", ["FALHA elisão"]),
    ("a.ahk", "Sleep 50 ; TODO", ["FALHA placeholder"]),
    ("a.ahk", "; ... código existente ...", ["FALHA elisão"]),
    ("a.ahk", 'pasta := "C:\\dados\\" ; incrementa', ["REVISE comentário sem prefixo"]),
    ("a.ahk", 'MsgBox("diz `" ; TODO")', []),
    ("a.ahk", ":T:;soma::1+1=2", []),
    ("a.ahk", ";@Ahk2Exe-SetName Painel", []),
    ("a.js", ";[...existing, ...added].forEach(save)", []),
    ("README.md", "TODO", []),
    ("a.ts", "// BRIEF: cliente pediu o roxo da marca", []),
]
for path, line, want in CASES:
    assert hit(path, line) == want, (path, line, hit(path, line))
assert parse("diff --git a/x.py b/x.py\n--- a/x.py\n+++ b/x.py\n@@ -3,0 +4,2 @@\n+a\n+++ b\n") == {"x.py": [(4, "a"), (5, "++ b")]}
with tempfile.TemporaryDirectory() as repo:
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    Path(repo, "a.py").write_text("x = 1  # TODO\n")
    gate = subprocess.run([sys.executable, str(Path(__file__).with_name("diff_gate.py"))], cwd=repo, capture_output=True, text=True)
    assert gate.returncode == 1 and gate.stdout.startswith("diff_gate: 1 arquivos | FALHA 1 | REVISE 1"), (gate.returncode, gate.stdout, gate.stderr)
    Path(repo, "a.py").write_text("x = 1\n")
    gate = subprocess.run(gate.args, cwd=repo, capture_output=True, text=True)
    assert gate.returncode == 0 and len(gate.stdout.splitlines()) == 1 and "REVISE arquivo novo" in gate.stderr
with tempfile.TemporaryDirectory() as d:
    Path(d, "AGENTS.md").write_text("\n".join("x" for _ in range(100)))
    gate = subprocess.run([sys.executable, str(Path(__file__).with_name("diff_gate.py")), str(Path(d, "AGENTS.md"))], capture_output=True, text=True)
    assert gate.returncode == 1 and "FALHA" in gate.stdout and ":100 " in gate.stdout, (gate.returncode, gate.stdout, gate.stderr)
print("ok", len(CASES) + 4)
