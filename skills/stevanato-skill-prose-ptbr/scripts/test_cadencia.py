"""Testes de cadencia.py. Rode: python3 -B test_cadencia.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cadencia  # noqa: E402

SCRIPT = HERE / "cadencia.py"


def frase(n):
    return " ".join(["palavra"] * (n - 1) + ["fim."])


def frase_varia(n, tag):
    return " ".join([tag] + ["termo"] * (n - 2) + ["fim."])


class CadenciaTests(unittest.TestCase):
    def msgs(self, text, **kw):
        return [m for _, m in cadencia.check(text, **kw)[0]]

    def test_long_sentence(self):
        self.assertEqual(self.msgs(frase(32)), [])
        self.assertEqual(self.msgs(frase(33)), ["33 palavras (acima de 32)"])

    def test_max_option(self):
        self.assertEqual(self.msgs(frase(26), long_max=25), ["26 palavras (acima de 25)"])

    def test_uniform_band(self):
        text = " ".join([frase(16), frase(18), frase(21)])
        self.assertEqual(self.msgs(text), ["3 frases seguidas entre 15 e 22 palavras: 16, 18, 21"])
        self.assertEqual(self.msgs(" ".join([frase(16), frase(30), frase(21)])), [])

    def test_same_length(self):
        text = " ".join([frase(6), frase(6), frase(6), frase(9)])
        self.assertEqual(self.msgs(text), ["3 frases seguidas com 6 palavras cada"])

    def test_band_after_long(self):
        text = " ".join([frase(40), frase(16), frase(17), frase(18)])
        self.assertIn("3 frases seguidas entre 15 e 22 palavras: 16, 17, 18", self.msgs(text))

    def test_ignored_parts(self):
        text = "---\ntitulo: " + frase(40) + "\n---\n# " + frase(40) + "\n```\n" + frase(40) + "\n```\n| " + frase(40) + " |\n"
        self.assertEqual(self.msgs(text), [])

    def test_list_breaks_sequence(self):
        text = frase(6) + "\n- " + frase(6) + "\n\n" + frase(6) + "\n"
        self.assertEqual(self.msgs(text), [])

    def test_paragraphs_join_sequence(self):
        text = frase(6) + "\n\n" + frase(6) + "\n\n" + frase(6) + "\n"
        self.assertEqual(self.msgs(text), ["3 frases seguidas com 6 palavras cada"])

    def test_word_count(self):
        self.assertEqual(cadencia.count_words("Rode `git commit -F msg.txt` na v1.2 com nota 4.8 em https://exemplo.com/a b."), 10)

    def test_line_number_and_asl(self):
        found, asl = cadencia.check("Curta aqui.\n\n" + frase(33) + "\n")
        self.assertEqual(found[0][0], 3)
        self.assertAlmostEqual(asl, 17.5)

    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], capture_output=True,
                              stdin=stdin, timeout=10)

    def test_cli_codes(self):
        with tempfile.TemporaryDirectory() as d:
            ok = Path(d, "ok.md")
            ok.write_text(frase_varia(5, "a") + " " + frase_varia(25, "b") + "\n", encoding="utf-8")
            bad = Path(d, "bad.txt")
            bad.write_text(frase(40) + "\n", encoding="utf-8")
            r = self.run_cli(str(ok))
            self.assertEqual(r.returncode, 0)
            self.assertIn(b"ASL 15.0", r.stdout)
            r = self.run_cli(str(bad))
            self.assertEqual(r.returncode, 1)
            self.assertIn(b"bad.txt:1: 40 palavras", r.stdout)
            self.assertEqual(self.run_cli(str(Path(d, "nao-existe.md"))).returncode, 2)
            self.assertEqual(self.run_cli("--max", "x", str(ok)).returncode, 2)
            self.assertEqual(self.run_cli("--help").returncode, 0)

    def test_no_args_with_open_stdin(self):
        r = self.run_cli(stdin=subprocess.PIPE)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=0).result
    if result.wasSuccessful():
        print(f"ok {result.testsRun}")
    sys.exit(0 if result.wasSuccessful() else 1)
