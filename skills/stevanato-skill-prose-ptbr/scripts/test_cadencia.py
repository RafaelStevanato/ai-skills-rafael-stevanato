"""Testes de cadencia.py. Rode: python3 -B test_cadencia.py"""
import io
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
        wrapped, _ = cadencia.check("Só uma\nfrase.\n" + frase(33))
        self.assertEqual(wrapped[0][0], 3)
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

    def test_catalog_protects_quotes_code_and_only_reports(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "voz.md")
            raw = ('"No final do dia" e inconclusivo.\n`alavancar` e https://x.com/sinergia.\n'
                   'ISSO É SOBRE confiança.\nUma JORNADA de trabalho.\n'
                   'Sem\nfricção. É importante considerar que está pronto.')
            p.write_text(raw, encoding="utf-8")
            r = self.run_cli("--catalogo", p)
            self.assertEqual(r.returncode, 1, r.stderr)
            messages = [m for m in r.stdout.decode("utf-8").splitlines() if "léxico" in m]
            self.assertEqual([m.split("voz.md:")[1].split(" ->")[0] for m in messages],
                             ["3: léxico isso é sobre", "4: léxico jornada",
                              "5: léxico sem fricção", "6: léxico é importante considerar que"])
            self.assertEqual(p.read_text(encoding="utf-8"), raw)

    def test_catalog_distinguishes_uncertainty_from_staged_contrast(self):
        sample = "Não é possível afirmar com certeza.\nNão é sorte, é treino."
        found = list(cadencia.alerts(sample, *cadencia.catalog()))
        self.assertEqual([line for line, _ in found], [2])

    def test_catalog_repeated_starts_across_cuts(self):
        text = ('Imagina um bar. A mesa está livre.\nAgora imagina a fila.\n'
                '"Imagina que fechou." Segue.\nE imagina a volta.\nSó que chove. Só que passa.')
        hits = list(cadencia.alerts(text, *cadencia.catalog()))
        self.assertEqual([n for n, msg in hits if "abertura" in msg], [4])
        close = "Agora vem. Agora vai. Só por hoje. Agora pare."
        self.assertTrue(any("abertura" in msg for _, msg in cadencia.alerts(close, *cadencia.catalog())))
        for gap in ("\n# Outra cena\n", " Ele saiu." * 12 + " "):
            far = "Agora vem. Agora vai." + gap + "Agora pare."
            self.assertEqual(list(cadencia.alerts(far, *cadencia.catalog())), [])

    def test_catalog_all_sections(self):
        terms = ("holística", "extremamente", "liberar todo o potencial", "virar a chave",
                 "imagine se", "destarte", "em suma", "passando por", "ótima pergunta!",
                 "a verdade é que", "estudos apontam", "ponta de lança")
        results = list(cadencia.alerts("\n".join(terms), *cadencia.catalog()))
        self.assertEqual([line for line, _ in results], list(range(1, 13)))

    def test_no_args_with_open_stdin(self):
        r = self.run_cli(stdin=subprocess.PIPE)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    log = io.StringIO()
    result = unittest.main(exit=False, testRunner=unittest.TextTestRunner(stream=log)).result
    if result.wasSuccessful():
        print(f"ok {result.testsRun}")
    else:
        print(log.getvalue(), end="", file=sys.stderr)
    sys.exit(0 if result.wasSuccessful() else 1)
