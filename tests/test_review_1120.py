"""
test_review_1120.py — Achado da revisão automática de 20/11/2026:
  M4 — print com caractere que o console não codifica não derruba o processo.
(B6 está em tests/test_resume.py, classe TestEstadoIlegivelB6.)
Rodar:  python3 -m unittest tests.test_review_1120 -v
"""

import io
import os
import re
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)

import console
from controller import KilnController


def _cp1252_stream():
    return io.TextIOWrapper(io.BytesIO(), encoding="cp1252", write_through=True)


class TestConsoleM4(unittest.TestCase):

    def test_sem_correcao_cp1252_quebra(self):
        # Controle: confirma que o cenário reproduz o problema
        out = _cp1252_stream()
        with redirect_stdout(out), self.assertRaises(UnicodeEncodeError):
            KilnController().start_preheat(200, 25)

    def test_start_preheat_com_stdout_cp1252(self):
        out = _cp1252_stream()
        console.make_tolerant(out)
        with redirect_stdout(out):
            KilnController().start_preheat(200, 25)       # não pode levantar
        text = out.buffer.getvalue().decode("cp1252")
        self.assertIn("Pré-aquecimento \\u2192 200°C", text)

    def test_streams_sem_reconfigure_sao_ignorados(self):
        console.make_tolerant(None, io.StringIO())        # não pode levantar

    def test_processo_com_saida_cp1252(self):
        # Processo real com PYTHONIOENCODING=cp1252 (strict), como um locale
        # não-UTF-8 no Pi ou o console do Windows redirecionado
        code = ("import console; console.make_tolerant(); import controller; "
                "controller.KilnController().start_preheat(200, 25); print('ok 🔥')")
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env,
                           capture_output=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr.decode("cp1252", "replace"))
        self.assertIn(b"\\u2192", r.stdout)
        self.assertIn(b"ok \\U0001f525", r.stdout)

    def test_main_ajusta_console_antes_dos_outros_imports(self):
        with open(os.path.join(ROOT, "main.py"), encoding="utf-8") as f:
            src = f.read()
        fix = src.index("console.make_tolerant()")
        first_local = re.search(r"^(from|import) (relays|config|controller)\b",
                                src, re.M).start()
        self.assertLess(fix, first_local)

    def test_unidade_systemd_define_pythonioencoding(self):
        with open(os.path.join(ROOT, "deploy", "kiln-controller.service"),
                  encoding="utf-8") as f:
            unit = f.read()
        self.assertRegex(unit, r"(?m)^Environment=PYTHONIOENCODING=utf-8:backslashreplace$")


if __name__ == "__main__":
    unittest.main()
