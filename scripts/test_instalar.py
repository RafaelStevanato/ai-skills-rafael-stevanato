#!/usr/bin/env python3
"""Testa o instalar.py contra um REPO falso e uma HOME temporária; imprime `ok N` no fim."""
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REAL = Path(__file__).resolve().parent / "instalar.py"
SKILL = "---\nname: {nome}\ndescription: {desc}\n---\n# {nome}\n"


class Caso(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        tmp = Path(self._tmp.name)
        self.repo, self.home = tmp / "repo", tmp / "home"
        self.home.mkdir()
        for nome in ("alfa-skill", "beta-skill"):
            self.skill(nome)
        alfa = self.repo / "skills" / "alfa-skill"
        (alfa / "agents").mkdir()
        (alfa / "agents" / "openai.yaml").write_text("interface: {}\n")
        (alfa / "scripts").mkdir()
        (alfa / "scripts" / "test_x.py").write_text("print('ok 1')\n")
        (self.repo / "kernel").mkdir()
        (self.repo / "kernel" / "CLAUDE.md").write_text("kernel claude\n")
        (self.repo / "kernel" / "AGENTS.md").write_text("kernel agents\n")
        (self.repo / "kernel" / "GEMINI.md").write_text("kernel gemini\n")
        (self.repo / "scripts").mkdir()
        shutil.copy(REAL, self.repo / "scripts" / "instalar.py")

    def tearDown(self):
        self._tmp.cleanup()

    def skill(self, nome, pasta=None, desc="Faz coisas."):
        d = self.repo / "skills" / (pasta or nome)
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(SKILL.format(nome=nome, desc=desc))

    def rodar(self, *args):
        env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)}
        return subprocess.run([sys.executable, "-B", str(self.repo / "scripts" / "instalar.py"), *args],
                              env=env, capture_output=True, text=True, encoding="utf-8")

    def backups(self):
        return self.home / ".stevanato-backup"

    def test_claude_sem_agents_e_roda_teste(self):
        r = self.rodar("--plataforma", "claude", "--kernel")
        alfa = self.home / ".claude" / "skills" / "alfa-skill"
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertTrue((alfa / "SKILL.md").is_file())
        self.assertFalse((alfa / "agents").exists())
        self.assertEqual((self.home / ".claude" / "CLAUDE.md").read_text(), "kernel claude\n")
        self.assertIn("teste ok: alfa-skill/test_x.py (ok 1)", r.stdout)
        self.assertIn("exit 0", r.stdout.splitlines()[-1])

    def test_claude_improve_alias_e_conflito(self):
        nome = "stevanato-skill-improve"
        self.skill(nome)
        scripts = self.repo / "skills" / nome / "scripts"
        scripts.mkdir()
        (scripts / "test_destino.py").write_text("from pathlib import Path\nprint(Path(__file__).parents[1].name)\n")
        alias = self.home / ".claude" / "skills" / "improve"
        canonico = alias.with_name(nome)
        r = self.rodar("--plataforma", "claude")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual((alias / "SKILL.md").read_text(), SKILL.format(nome=nome, desc="Faz coisas."))
        self.assertFalse(canonico.exists())
        self.assertIn("teste ok: improve/test_destino.py (improve)", r.stdout)

        alheia = SKILL.format(nome="improve", desc="Outra skill.")
        (alias / "SKILL.md").write_text(alheia)
        r = self.rodar("--plataforma", "claude")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn(f"aviso: {alias} ocupado, use /{nome}", r.stdout)
        self.assertEqual((alias / "SKILL.md").read_text(), alheia)
        self.assertTrue((canonico / "SKILL.md").is_file())
        self.assertIn(f"teste ok: {nome}/test_destino.py ({nome})", r.stdout)
        self.assertFalse(self.backups().exists())

    def test_migra_improve_sem_duplicar(self):
        nome, legado = "stevanato-skill-improve", "stevanato-improve"
        self.skill(nome)
        antiga = SKILL.format(nome=legado, desc="Anterior.")
        for plataforma, raiz, pastas, destino in (
            ("claude", ".claude/skills", [".claude/skills/improve", f".claude/skills/{legado}"], "improve"),
            ("codex", ".agents/skills", [f".agents/skills/{legado}", f".codex/skills/{legado}"], nome),
            ("gemini", ".gemini/config/skills", [f".gemini/config/skills/{legado}"], nome),
        ):
            base = self.home / raiz
            origens = [self.home / p for p in pastas]
            for p in origens:
                p.mkdir(parents=True)
                (p / "SKILL.md").write_text(antiga)
            args = ("--plataforma", plataforma, "--sem-testes")
            r = self.rodar(*args, "--simular")
            self.assertEqual(r.returncode, 0, r.stdout)
            for p in origens:
                self.assertEqual((p / "SKILL.md").read_text(), antiga)
            r = self.rodar(*args)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual((base / destino / "SKILL.md").read_text(), SKILL.format(nome=nome, desc="Faz coisas."))
            for p in origens:
                if p != base / destino:
                    self.assertFalse(p.exists())
                copias = self.backups().glob(f"*/{p.relative_to(self.home).as_posix()}/SKILL.md")
                self.assertEqual([c.read_text() for c in copias], [antiga])
            self.assertIn("backup nenhum", self.rodar(*args).stdout)

    def test_code_guarda_as_skills_absorvidas(self):
        self.skill("stevanato-skill-code")
        base = self.home / ".claude" / "skills"
        antigas = ("stevanato-skill-autohotkey", "stevanato-skill-rust-windows")
        for nome in antigas:
            (base / nome).mkdir(parents=True)
            (base / nome / "SKILL.md").write_text(SKILL.format(nome=nome, desc="Anterior."))
        args = ("--plataforma", "claude", "--sem-testes")
        self.assertEqual(self.rodar(*args, "--simular").returncode, 0)
        self.assertTrue(all((base / n).is_dir() for n in antigas))
        r = self.rodar(*args)
        self.assertEqual(r.returncode, 0, r.stdout)
        for nome in antigas:
            self.assertFalse((base / nome).exists())
            self.assertEqual(len(list(self.backups().glob(f"*/.claude/skills/{nome}/SKILL.md"))), 1)
        self.assertIn("backup nenhum", self.rodar(*args).stdout)

    def test_codex_com_agents_e_move_copia_antiga(self):
        antiga = self.home / ".codex" / "skills" / "alfa-skill"
        antiga.mkdir(parents=True)
        (antiga / "SKILL.md").write_text("velha\n")
        (self.home / ".codex" / "AGENTS.override.md").write_text("x\n")
        r = self.rodar("--plataforma", "codex", "--kernel")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertTrue((self.home / ".agents" / "skills" / "alfa-skill" / "agents" / "openai.yaml").is_file())
        self.assertFalse(antiga.exists())
        movida = list(self.backups().glob("*/.codex/skills/alfa-skill/SKILL.md"))
        self.assertEqual(len(movida), 1)
        self.assertEqual((self.home / ".codex" / "AGENTS.md").read_text(), "kernel agents\n")
        self.assertIn("aviso:", r.stdout)
        self.assertTrue((self.home / ".codex" / "AGENTS.override.md").exists())

    def test_gemini_kernel_move_config(self):
        cfg = self.home / ".gemini" / "config"
        cfg.mkdir(parents=True)
        (cfg / "GEMINI.md").write_text("duplicado\n")
        r = self.rodar("--plataforma", "gemini")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual((self.home / ".gemini" / "GEMINI.md").read_text(), "kernel gemini\n")
        self.assertFalse((cfg / "GEMINI.md").exists())
        self.assertEqual(len(list(self.backups().glob("*/.gemini/config/GEMINI.md"))), 1)
        self.assertFalse((cfg / "skills" / "alfa-skill" / "agents").exists())

    def test_reinstalacoes_preservam_cada_backup(self):
        kernel = self.home / ".codex" / "AGENTS.md"
        kernel.parent.mkdir()
        versoes = ["primeira", "segunda"]
        for texto in versoes:
            kernel.write_text(texto)
            r = self.rodar("--plataforma", "codex", "--sem-testes")
            self.assertEqual(r.returncode, 0, r.stderr)
        self.assertCountEqual([p.read_text() for p in self.backups().glob("*/.codex/AGENTS.md")], versoes)

    def test_segunda_execucao_igual_sem_backup(self):
        self.rodar("--plataforma", "claude")
        r = self.rodar("--plataforma", "claude", "--kernel")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn(f"igual: {self.home / '.claude' / 'skills' / 'alfa-skill'}", r.stdout)
        self.assertIn(f"igual: {self.home / '.claude' / 'CLAUDE.md'}", r.stdout)
        self.assertFalse(self.backups().exists())
        self.assertIn("backup nenhum", r.stdout.splitlines()[-1])

    def test_name_diferente_da_pasta(self):
        self.skill("outro-nome", pasta="gama-skill")
        r = self.rodar("--plataforma", "claude")
        self.assertEqual(r.returncode, 1)
        self.assertIn("erro: gama-skill:", r.stdout)
        self.assertFalse((self.home / ".claude").exists())

    def test_nome_duplicado_antes_da_copia(self):
        self.skill("gama-skill", desc="Teste.\nname: gama-skill")
        r = self.rodar("--plataforma", "codex")
        self.assertEqual(r.returncode, 1)
        self.assertIn("chave duplicada: name", r.stdout)
        self.assertFalse(list(self.home.iterdir()))

    def test_description_com_sinal_menor(self):
        self.skill("gama-skill", desc="Usa <tag> aqui.")
        r = self.rodar("--plataforma", "claude")
        self.assertEqual(r.returncode, 1)
        self.assertFalse((self.home / ".claude").exists())

    def test_simular_nao_cria_nada(self):
        r = self.rodar("--plataforma", "codex", "--simular")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("simular: instalada:", r.stdout)
        self.assertIn(f"simular: kernel: {self.home / '.codex/AGENTS.md'}", r.stdout)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_kernel_invalido_antes_da_copia(self):
        fonte = self.repo / "kernel/GEMINI.md"
        fonte.unlink()
        for dados in (None, b" \n", b"\xff"):
            if dados is not None:
                fonte.write_bytes(dados)
            r = self.rodar("--plataforma", "gemini")
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("erro: kernel", r.stdout)
            self.assertEqual(list(self.home.iterdir()), [])

    def test_kernel_compartilhado(self):
        raiz = REAL.parents[1] / "kernel"
        comum, _, _ = (raiz / "AGENTS.md").read_text(encoding="utf-8").rpartition("\n## ")
        self.assertTrue(comum)
        for nome in ("CLAUDE.md", "GEMINI.md"):
            texto = (raiz / nome).read_text(encoding="utf-8")
            self.assertEqual(texto.rpartition("\n## ")[0], comum, nome)

    def test_invocacao_manual(self):
        self.skill("stevanato-skill-improve", desc="Manual.\ndisable-model-invocation: true")
        for plataforma in ("claude", "codex", "gemini"):
            r = self.rodar("--plataforma", plataforma, "--kernel", "--simular")
            self.assertEqual(r.returncode, 0, r.stdout)
        self.skill("stevanato-skill-improve", desc='Manual.\ndisable-model-invocation: "true"')
        r = self.rodar("--plataforma", "claude")
        self.assertEqual(r.returncode, 1)
        self.assertIn("disable-model-invocation", r.stdout)
        self.assertFalse(list(self.home.iterdir()))

    def test_code_sem_kernel_global(self):
        self.skill("stevanato-skill-code")
        local = self.home / ".agents/skills/stevanato-skill-code/references/kernel.md"
        args = ("--plataforma", "codex", "--sem-kernel")
        self.assertEqual(self.rodar(*args).returncode, 0)
        self.assertEqual(local.read_text(), "kernel agents\n")
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())
        self.assertIn("backup nenhum", self.rodar(*args).stdout)
        self.assertEqual(self.rodar("--plataforma", "codex", "--kernel").returncode, 0)
        self.assertFalse(local.exists())
        (self.home / ".codex/AGENTS.override.md").write_text("local")
        self.assertEqual(self.rodar("--plataforma", "codex", "--kernel").returncode, 0)
        self.assertEqual(local.read_text(), "kernel agents\n")

    def test_sem_kernel_preserva_os_dois_arquivos_gemini(self):
        self.skill("stevanato-skill-code")
        base = self.home / ".gemini"
        (base / "config").mkdir(parents=True)
        (base / "GEMINI.md").write_text("pessoal")
        (base / "config/GEMINI.md").write_text("outras regras")
        r = self.rodar("--plataforma", "gemini", "--sem-kernel")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual((base / "GEMINI.md").read_text(), "pessoal")
        self.assertEqual((base / "config/GEMINI.md").read_text(), "outras regras")
        local = base / "config/skills/stevanato-skill-code/references/kernel.md"
        self.assertEqual(local.read_text(), "kernel gemini\n")
        self.assertFalse(self.backups().exists())

    def test_plataforma_invalida(self):
        self.assertEqual(self.rodar("--plataforma", "vim").returncode, 2)

    def test_synced_intocado(self):
        synced = self.home / ".claude" / "skills" / "synced"
        synced.mkdir(parents=True)
        (synced / "a.txt").write_text("espelho\n")
        r = self.rodar("--plataforma", "claude", "--kernel")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual([p.name for p in synced.iterdir()], ["a.txt"])
        self.assertEqual((synced / "a.txt").read_text(), "espelho\n")
        self.assertFalse(list(self.home.rglob("manifest.json")))


if __name__ == "__main__":
    res = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromTestCase(Caso))
    for _, tb in res.failures + res.errors:
        print(tb, file=sys.stderr)
    if not res.wasSuccessful():
        sys.exit(1)
    print(f"ok {res.testsRun}")
