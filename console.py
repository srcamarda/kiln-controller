"""
console.py — Saída de log que nunca derruba o controlador (achado M4).

Os `print` usam `→`, `°`, `—` e emojis. Se o stdout/stderr não for UTF-8
(locale ISO-8859-1 no Pi, console cp1252 no Windows), o `print` levantaria
UnicodeEncodeError no meio do controle. Com errors="backslashreplace" o
caractere vira `\\u2192` e o processo segue.
"""

import sys


def make_tolerant(*streams):
    """Troca o tratamento de erro de codificação para backslashreplace.

    Sem argumentos, ajusta sys.stdout e sys.stderr. Streams sem
    reconfigure() (None, StringIO, wrappers de teste) são ignorados.
    """
    for s in streams or (sys.stdout, sys.stderr):
        reconfigure = getattr(s, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(errors="backslashreplace")
        except (OSError, ValueError):
            pass
